# 输入、来源与核查范围

## 仓库基准

- [固定提交](https://github.com/proffitteoy/Lobachevsky/tree/935a4c23eff36c5a49731caa20adf50d16f000c3)
- [N12 精确约化](https://github.com/proffitteoy/Lobachevsky/blob/935a4c23eff36c5a49731caa20adf50d16f000c3/docs/N12_REDUCTION.md)
- [主攻行动文档](https://github.com/proffitteoy/Lobachevsky/blob/935a4c23eff36c5a49731caa20adf50d16f000c3/docs/research-main-direction-action.md)
- [原研究方案](https://github.com/proffitteoy/Lobachevsky/blob/935a4c23eff36c5a49731caa20adf50d16f000c3/notes/n12-mainline-proposal-2026-09-23.txt)

读取了 README、AGENT、problem、N12 约化、行动文档和原方案的相关内容。远程提交时间为 2026-09-23T08:27:17Z。通过 GitHub 连接读取；没有修改远程内容。本包不是完整仓库副本。

## 主要原始文献

**Sun–Zhou**，*Fast converging irrational series for L(2,(d/·))*，arXiv:2506.01865v3，2025-07-14。

- [HTML](https://arxiv.org/html/2506.01865v3)
- [PDF](https://arxiv.org/pdf/2506.01865v3)

实际核查了 Theorem 1.2(b)、两条指定级数公式、Guillera–Rogers 的归一化以及 Table 2 的两个 CM 点。PDF 第 3 页与第 14 页进行了图像查看；HTML 与 PDF 式号存在排版差异。本文的特殊值公式引用该文，后续同时逼近和预算是本轮推导。

**Arithmetic holonomy bounds and effective Diophantine approximation**，arXiv:2510.04156v1。

- [HTML](https://arxiv.org/html/2510.04156v1)

实际核查范围为 §2.1、Theorem 2.1 及其有关分母类型、线性无关、亚纯拉回和容量差的条件。没有声称已读完全部论文，更没有声称已经对 N12 应用成功。

另核对了 CDT 特殊 L 值工作 arXiv:2408.15403 的摘要和研究对象；它不是本包 N12 结论的现成证明。

## 数学基础与原创性边界

阶乘赋值使用 Legendre 公式；逐项分母渐近使用素数定理；对称平方使用标准 Clausen 恒等式；同时消失证明使用整数阶有限差分。这些是标准工具。本包给出了指定对象的具体组合与完整推导，但没有进行穷尽性优先权调查，不能据此声称某个构造首次出现。

## 结果来源

所有 CSV/JSON 结果由附带脚本实际执行产生。精确整数/有理核查与 mpmath 显示预算分开记录。原始草稿中低精度的高阶 Hermite–Padé 输出已被排除；附带的有效版本使用 1600 位精度并有精确有理区间交叉核查。
