# 一篇OSDI2025性能优化论文

介绍 OSDI 2025 的串行性能优化研究，围绕移除、替换与重排三项原则展示批处理、缓存等方法，并提及用于提供优化建议的 SysGPT。

---

USENIX OSDI '25 的论文：《Principles and Methodologies for Serial Performance Optimization》挺有意思的。

![](images/001.jpg)

该论文旨在为串行性能优化提供一个结构化的理论框架。其主要贡献包括：

1，定义了串行性能优化的三个基本原则。移除 (Removal)，替换 (Replacement)，重排 (Reordering)。

2，八种具体的优化方法论，并验证其完备性。参考上图

3，开发了一个名为 SysGPT 的 AI 模型，将该框架应用于实践，为开发者提供优化建议。
