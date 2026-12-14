# Milnor 猜想与 Lobachevsky 函数的有理角值

所有 $\Lambda(\pi r)$（$r\in\mathbb Q$）之间的有理线性关系，是否都能由周期性、奇性和分布公式推出？[Milnor 的两个等价表述](docs/problem.md)把问题化到每一个固定分母。

**[阅读主稿 · 为什么完整调节子还不够](proof/MAIN.md)**

从十二分角开始。两行组成的矩阵可逆，说明两行不能同时消去同一个非零向量。猜想要求只用第一行就排除非零有理向量。主稿沿一条圆分路径追踪这两件事的区别，从[路径积分](proof/MAIN.md#words)读到[指定嵌入](proof/MAIN.md#conclusion)，技术计算可按需展开。

**2026-12-14 · 条件证明。** 一般分母仍须核验[三种实现的一致性](proof/MAIN.md#realization)和[双过滤的测量规则](proof/MAIN.md#sizes)。继续独立证明时，重点是[式 (D) 的严格上界](proof/MAIN.md#transfer)。[式 (E)](proof/MAIN.md#distance) 给出一条足够的单向估计，仍待证明。

| 用途 | 入口 |
|---|---|
| 接着证明 | [待核验事项](proof/BLOCKER.md) · [审读顺序](docs/research-main-direction-action.md) · [简短状态](research/status.md) |
| 复查机器证明 | [主稿与 Lean 对照](research/structural-period/ACTIVE_PROOF_MAP_ZH.md) · [构建和前提](formalization/README.md) · [检查声明](formalization/Checks.lean) |
| 查原文 | [原始命题](猜想命题.md) · [恒等式](notes/identities.md) · [文献和核读范围](literature/README.md#cyclotomic-fixed-line) |
| 查旧方法和证据 | [归档目录](archive/README.md) · [实验复算](experiments/README.md) · [历史记录](history/README.md) |
| 维护文稿 | [文档分工](docs/research-plan.md) · [工作约定](AGENT.md) |
