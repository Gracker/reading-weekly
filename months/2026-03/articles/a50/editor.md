适用边界（本书编者，AI 辅助）

协程有助于把任务纳入明确生命周期，但「没有内存泄漏风险」不能理解为普遍保证。作用域选错、引用持有过久或不配合取消的任务，仍可能造成泄漏或生命周期问题。viewModelScope.launch 本身也不会自动把阻塞工作移出主线程，loadData 的实现仍需正确选择调度方式。

业务层是否直接使用 Handler 是设计取舍；仅看到 Handler(...).post 不能据此认定生命周期失控。作者的核心建议可理解为：让异步任务的拥有者、取消时机和线程边界明确。

第4幅原图可见内容止于 Handler(Looper.getMainLooper()).post，属于示意片段，不是完整调用。这里不根据上下文替作者补齐。

## 配图说明（本书编者，AI 辅助）

媒体范围：四幅代码图为原页面所引用的 q75 WebP，未认证为上传原图字节。核读第一图可见 Handler(Looper.getMainLooper()).post、updateUI()；第二图可见 viewModelScope.launch、val data = loadData()、// stateflow、updateUI(data)。代码截图的 Tab、尾空格无法由像素确定，不伪装为原文件字节恢复。；第四图止于 .post 的原图限制继续保留。。
