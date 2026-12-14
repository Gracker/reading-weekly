async () => {
  await Promise.all([...document.images].map(im=>im.decode().catch(()=>null)));
  await document.fonts.ready;
  await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
  const all=s=>Array.from(document.querySelectorAll(s));
  const rect=e=>e.getBoundingClientRect();
  const issue=(e,reason)=>[e.tagName,e.id||e.className,e.textContent.trim().slice(0,45),reason];
  const overflow=[], overlap=[], clipped=[], missing=[], runs={};
  for (const im of document.images)
    if(!im.complete||!im.naturalWidth||!rect(im).width) missing.push(im.getAttribute('src'));
  const block='article,section,header,nav,div,h1,h2,h3,h4,h5,h6,p,ul,li,ol,pre,table,td,th,blockquote,aside,figure,figcaption,img';
  let boxes=0;
  for(const e of all(block)){
    const b=rect(e), cs=getComputedStyle(e);
    const k=e.tagName+(e.className?'.'+e.className:'');
    const metric=[cs.fontSize,cs.lineHeight,cs.fontWeight].join(' / ');
    (runs[k]??={})[metric]=(runs[k][metric]||0)+1;
    if (b.left < -1 || b.right>innerWidth+1 || (e.clientWidth && e.scrollWidth>e.clientWidth+2))
      overflow.push(issue(e,[b.left,b.right,e.clientWidth,e.scrollWidth]));
    if (['clip','hidden'].includes(cs.overflowY)&&e.scrollHeight>e.clientHeight+1)
      clipped.push(issue(e,[e.clientHeight,e.scrollHeight]));
    let prev=null;
    for(const c of e.children){
      if(!c.matches(block)||!['block','list-item'].includes(getComputedStyle(c).display)) continue;
      const q=rect(c);
      if(!q.height) continue;
      if(prev && prev.bottom>q.top+1) overlap.push(issue(c,[prev.bottom,q.top]));
      prev=q;
    }
  }
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  const r=document.createRange();
  while(w.nextNode()){
    const n=w.currentNode;
    if(!n.data.trim()) continue;
    r.selectNodeContents(n);
    let bottom=0, top=-1e6;
    for(const q of r.getClientRects()){
      if(!q.width) continue;
      boxes++;
      if(q.left < -1 || q.right>innerWidth+1) overflow.push(issue(n.parentElement,[q.left,q.right]));
      if(q.top>top+q.height*.6 && q.top<bottom-1) overlap.push(issue(n.parentElement,['line',bottom,q.top]));
      top=q.top;
      bottom=q.bottom;
    }
  }
  const style = e=>{const c=getComputedStyle(e);return [c.fontSize,c.fontWeight,c.lineHeight,c.fontFamily,c.color,c.backgroundColor]};
  const specimens={};
  for(const s of ['h1','h2','h3','h4','h5','h6','section p','li','aside','figcaption','pre','pre code','p code','td','strong']){
    const e=document.querySelector(s);
    if(e)specimens[s]=style(e);
  }
  const selection=getSelection(), copyMismatch=[], selectionOmitsFinalLF=[], innerTextMismatch=[];
  all("pre code").forEach((el,num)=>{
    r.selectNodeContents(el);
    selection.removeAllRanges();
    selection.addRange(r);
    const copied=selection.toString();
    if(el.innerText!==el.textContent)innerTextMismatch.push(num);
    if(copied!==el.textContent){
      if(copied+"\n"===el.textContent)selectionOmitsFinalLF.push(num);
      else copyMismatch.push([num,copied.length,el.textContent.length]);
    }
    selection.removeAllRanges();
  });
  return {innerTextMismatch,selectionOmitsFinalLF,copyMismatch,overflow,overlap,clipped,missing,boxes,runs,specimens,height:document.documentElement.scrollHeight,
    width:document.documentElement.scrollWidth,images:document.images.length,fonts:[...document.fonts].map(f=>[f.family,f.weight,f.status]),
    code:all('pre code').map(e=>e.textContent),text:document.body.textContent};
}
