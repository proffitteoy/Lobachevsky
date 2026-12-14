# Milnor 猜想与 Lobachevsky 函数的有理角值

**2026-12-14 · 当前主线为圆分路径与固定直线判据。** [主证明 §§1–6](proof/MAIN.md) 给出覆盖所有分母的条件论证。两项预印本输入及其在圆分路径上的应用仍待独立核验。[待核验事项](proof/BLOCKER.md) · [Lean 复核](formalization/README.md) · [研究状态](research/status.md)

Milnor 问，所有 $\Lambda(\pi r)$（$r\in\mathbb Q$）之间的有理线性关系，能否都由周期性、奇性和分布公式推出？[问题说明](docs/problem.md) 给出等价的固定分母表述。对每个 $N\ge 3$，令

$$
I_N=\{a\in\mathbb Z:0<a<N/2,\ \gcd(a,N)=1\}.
$$

要证明的就是 $\bigl(\Lambda(\pi a/N)\bigr)_{a\in I_N}$ 在 $\mathbb Q$ 上线性无关。

## 关键在指定的那一行

以 $N=12$ 为例，记 $A=\Lambda(\pi/12)$、$B=\Lambda(5\pi/12)$。完整调节子矩阵为

$$
R=2\begin{pmatrix}A&B\\ B&A\end{pmatrix}.
$$

由 $A>B>0$ 可知 $R$ 可逆。于是非零有理列 $q$ 不会同时被两行消去。Milnor 猜想却要求**只看第一行**就能排除每个这样的 $q$。即使第二行非零，第一行仍需单独论证。这个区别贯穿一般分母的证明。

1. [圆分路径](proof/MAIN.md#words)把给定方向 $q$ 写成二维扩张 $W_q$ 中的一个非零向量。直线路径在这个向量上的求值恰为原线性组合的 $4i$ 倍。
2. [全体嵌入](proof/MAIN.md#nonsplit)给出扩张的调节子 $2Rq$。其非零性经[同一扩张的 $2$ 进实现](proof/MAIN.md#etale)传到每个有限扩域。
3. [固定直线判据](proof/MAIN.md#test)把轨道张成转为指定嵌入上求值的单射性。由此排除第一行的有理零关系，得到[条件结论](proof/MAIN.md#conclusion)。

[十二分角专题](docs/N12_CURRENT_STATE.md)把同一问题写成两个标准双曲体积之比的无理性。Lean 已直接证明 $N=3,4,6$，并证明 $\det R_{12}>0$。十二分角与一般分母的独立性仍有显式前提。

## 查证与接续

| 想做什么 | 入口 |
|---|---|
| 对照原命题、记号和文献 | [用户原稿](猜想命题.md) · [恒等式](notes/identities.md) · [文献版本和核读范围](literature/README.md#cyclotomic-fixed-line) |
| 沿证明复核每个推论 | [证明地图](research/structural-period/ACTIVE_PROOF_MAP_ZH.md) · [审读顺序](docs/research-main-direction-action.md) · [Lean 声明](formalization/Checks.lean) |
| 查其他方法、代码和原始材料 | [方法对照](research/methods-overview.md) · [分类归档](archive/README.md) · [实验复算](experiments/README.md) · [历史记录](history/README.md) |
| 维护本仓库 | [文档归属](docs/research-plan.md) · [工作约定](AGENT.md) |

旧 [Rodrigues 证明](archive/rodrigues/MAIN.md)通过整数范数寻求矛盾，仍缺[无限子列上的分母估计](archive/rodrigues/BLOCKER.md)。当前证明独立于该估计。
