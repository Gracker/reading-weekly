# RenderDoc 分析王者荣耀游戏

以《王者荣耀》的抓帧画面演示 RenderDoc 操作：查看顶点与管线、定位 Shader 资源、打开源码，并修改着色器观察渲染效果。

---

## ![](images/001.png)

## 顶点查看


![](images/002.png)

## 查看 shader 代码


![](images/003.png)

点击 shader 1931 进入：

![](images/004.png)

点击 View Contents 进入：

![](images/005.png)

![](images/006.png)

![](images/007.png)

## 修改 shader 代码

原来 shader 效果：

![](images/008.png)

修改 shader ，vertex shader 里面强制改为红色：

![](images/009.png)

改完后的效果：

![](images/010.png)

![](images/011.png)
