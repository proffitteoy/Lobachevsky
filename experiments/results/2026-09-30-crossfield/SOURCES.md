# 来源与审读范围

读取日期：2026-09-30。下列来源为本轮迁移所用；没有把“打开摘要”记为“审定全文”。本报告中的命题 1—3、局部模推导与具体 A_m 自动机证明是本轮针对仓库对象写出的推导，不归功为外部文献已经证明了本项目。

## 仓库来源

基线：`f69af396ea53c66467f48f1902ad3dbff0cf91de`（#025）。

**[R1]** `proof/BLOCKER.md` 与 `research/methods-overview.md`。读取固定对象、量词、完整净量、旧新构造边界。

- https://github.com/proffitteoy/Lobachevsky/blob/f69af396ea53c66467f48f1902ad3dbff0cf91de/proof/BLOCKER.md
- https://github.com/proffitteoy/Lobachevsky/blob/f69af396ea53c66467f48f1902ad3dbff0cf91de/research/methods-overview.md

**[R2]** `research/routes/combined-tail-hankel.md` 与 `experiments/results/2026-09-28-all-routes/REPORT_ZH.md`，重点读取 §§3–6、符号变化、原子表示和式 (5.2)–(6.4)。报告自身早期基线为 #024，与本轮仓库读取基线不要混淆。

- https://github.com/proffitteoy/Lobachevsky/blob/f69af396ea53c66467f48f1902ad3dbff0cf91de/research/routes/combined-tail-hankel.md
- https://github.com/proffitteoy/Lobachevsky/blob/f69af396ea53c66467f48f1902ad3dbff0cf91de/experiments/results/2026-09-28-all-routes/REPORT_ZH.md

## 外部来源

**[S1]** Stanford ENGR207C，*Smith–McMillan Form*，版本标识 `2008.11.13.02`。阅读并查看 PDF 第 3–4 页，§§8.3–8.5；内容为有理矩阵的不变因子、约消后的极点及其重数。它没有直接给出本项目数域分母的无限阶估计。

https://lall.stanford.edu/engr207c/lectures/smith_2008_11_13_02.pdf

**[S2]** Nick Higham，*What Is the Schur Complement of a Matrix?*，2023-06-01，博客页另列 2023-06-06 更新。阅读文章正文，特别是消元、分块行列式公式以及非奇异块的适用条件。报告用伴随矩阵写秩一行列式恒等式，避免不必要的可逆性假设。

https://nhigham.com/2023/06/01/what-is-the-schur-complement-of-a-matrix/

**[S3]** Ingrid Daubechies、Rayan Saab，*A Deterministic Analysis of Decimation for Sigma-Delta Quantization of Bandlimited Functions*，arXiv:1506.00179v1，2015-05-30。读取引言、稳定差分关系、Theorem 1 及证明开头。带限、稳定性和重构核条件不能省略；信号重构误差不是代数高度结论。

https://arxiv.org/html/1506.00179v1

**[S4]** Eric Rowland、Reem Yassawi，*Automatic congruences for diagonals of rational functions*。arXiv v1 2013-10-31，v2 2014-04-23；正式发表：Journal de Théorie des Nombres de Bordeaux 27 (2015), 245–288。核对摘要、版本及适用范围：有理对角线序列、固定素数幂以及例外素数限制。本轮模 p 的具体构造另给了独立证明，不依赖将该摘要当成完整定理。

https://arxiv.org/abs/1310.8635

**[S5]** Narad Rampersad、Jeffrey Shallit，*Congruence properties of combinatorial sequences via Walnut and the Rowland–Yassawi–Zeilberger automaton*，arXiv:2110.06244v1，2021-10-12。读取引言的常数项输入类和最低位优先约定、Theorem 1 的 Walnut 全称验证示例，以及相关后续例子。本轮实现 Cartier 状态机，未运行 Walnut，也未声称 Walnut 已验证本项目完整分母命题。

https://arxiv.org/html/2110.06244v1

**[S6，背景]** Mihaly Petreczky、Laurent Bako、Jan H. van Schuppen，*Realization theory of discrete-time linear switched systems*，arXiv:1103.1343；v1 2011-03-07，v2 2012-02-23。仅核对摘要中的 Hankel 秩、可达/可观测与最小实现框架。未调用其中定理证明本项目的无限阶算术结论。

https://arxiv.org/abs/1103.1343
