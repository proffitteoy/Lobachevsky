# 四色逐点绝对值方法限制：独立复核及共轭处补充

阅读维护说明（2026-10-18）：本页完整保留[METHOD_LIMIT_REVIEW_ZH.md](METHOD_LIMIT_REVIEW_ZH.md)的正文、公式、论证及原有复核陈述，只规范公式分隔符和空行。原稿字节与指纹不变。本批按用户要求只整理已有本地结果，没有复跑计算程序，也未新增独立数学审稿；范围、版本差异和证据入口见[本地成果整理记录](../../../history/docs/local-research-organization-2026-10-18.md)。

---

2026-10-18。复核 [METHOD_LIMIT_ZH.md](METHOD_LIMIT_READABLE_ZH.md)、[check_method_limit.py](check_method_limit.py)、[method_limit_result.json](method_limit_result.json)。本报告另证明第4节的实际共轭行列式双边指数界；该补充未修改冻结正文或 JSON。

## 1. 结论和方法边界

**单色测度见证及逐点绝对值积分的下界成立。** 对可能原关系方向，真实展开确含非零正实颜色项；取两侧概率密度均为 $6x^5$，其能量严格大于 $-11/3$。因此，由双 Andréief 后按每个颜色列表在积分前逐点取绝对值形成的整个非负和，不能获得超过 $11/3$ 的二次衰减率。

这不是实际行列式的下界。以下结论只约束明确的逐项、逐点绝对值包络；保留单项积分中的复相位、先利用颜色间抵消，或使用不同辅助对象，均不在排除范围。

与 [GENERAL_BLOCKS_ZH.md](GENERAL_BLOCKS_READABLE_ZH.md) 的真实分母下界 $48/13$ 合用，该包络不能完成整数范数反证。第4节进一步证明：即使另一个嵌入使用其**实际行列式值**，此障碍仍成立；不必依赖可能过宽的共轭处上界。

## 2. 单色项与能量的独立核算

若 $q_1=0$、$q_5\ne0$，核 $q_5/(1+\sqrt3t+t^2)$ 在实区间恒有同一非零符号，其二重积分 $\xi_q$ 不可能为零；同理排除 $q_5=0$。所以任何可能非零关系的正色残数

$$
c_1=\frac{q_1\zeta}{\zeta-\bar\zeta}=-iq_1\zeta\ne0,\qquad\zeta=e^{i\pi/6}
$$

确实出现，不能因固定残数很小而删去其二次率贡献。

对 $\rho_r(dx)=rx^{r-1}dx$，分区域并令 $x=yt$ 得

$$
E_1(\rho_r)=-\frac1{2r}+r\int_0^1t^{r-1}\log(1-t)\,dt.
$$

因此 $r=6$ 给 $E_1=-H_6-1/12=-38/15$。$x^{12}$ 推前对应 $r=1/2$，再代 $t=u^2$ 得 $E_{12}=-3+2\log2$。没有遗漏两侧能量的 $1/2$ 系数：当 $\mu=\nu=\rho$ 且单色时，两侧相加后正是 $E_{12}+E_1$。

对 $t=xy$，令 $z=\sqrt3t-t^2\in[0,3/4]$。正项级数给

$$
-\tfrac12\log(1-z)\ge z/2+z^2/4.
$$

写 $m_k=(6/(6+k))^2$，矩项分别为

$$
\frac{\sqrt3}{2}(m_1-m_3)=\frac{64\sqrt3}{441},\qquad
\frac14(m_2+m_4)=\frac{369}{1600}.
$$

合并得冻结正文中的能量下界。用 $\log2>6931/10000$、$\sqrt3>433/250$ 得

$$
\mathcal F_\rho> -\frac{64653287}{17640000}
=-\frac{11}{3}+\frac{26713}{17640000}.
$$

本次另用更粗的 $\log2>69/100$、$\sqrt3>17/10$ 独立验证了相对 $-48/13$ 的正有理余量 $149621/9172800$；它与作者更强的 $-11/3$ 比较一致。

## 3. 从测度到绝对值积分：方向核对

令 $I_n$ 为全正色项在积分前取绝对值后的实际积分，包含 $(n!)^{-2}|c_1|^n$。密度 $6x^5\le6$ 给 Lebesgue 积分的下界 $6^{-2n}$ 倍乘积测度期望。绝对值被积函数在几乎处处严格正且对数可积，所以 Jensen 的方向为

$$
\log\mathbb E e^X\ge\mathbb E X.
$$

四个 Vandermonde 的期望合计是 $n(n-1)(E_{12}+E_1)$，分母有 $n^2$ 对点，故准确给

$$
\liminf n^{-2}\log I_n\ge\mathcal F_\rho>-11/3.
$$

全部颜色绝对值积分的非负和 $S_n^{\rm abs}\ge I_n$，因此同样成立。这是对明确非负包络本身的下界，不只是对变分 $\sup\mathcal F$ 的观察；固定残数、密度和阶乘的贡献仅为 $o_q(n^2)$。

## 4. 补充：实际共轭行列式也只有线性对数规模

此节固定 N12 的可能非零关系

$$
\xi_q=\frac43aG+\frac{3\sqrt3}{8}bL(2,\chi_{-3})=0.
$$

两个特殊值均正，且 $a,b\ne0$，所以 $ab<0$。令 $\sigma(\sqrt3)=-\sqrt3$。只对有限有理系数矩阵作代数共轭，并乘整体符号 $\operatorname{sgn}(a)$ 后，$\sigma A_n$ 变为正方向块

$$
D_{0,n}(a_+,b_+),\qquad a_+=|a|>0,\quad b_+=|b|>0.
$$

这没有把指定实处的超越周期零关系运输为共轭零关系。

采用 GENERAL_BLOCKS 的同一有限矩阵，写

$$
D_{0,n}=\begin{pmatrix}0&c^T\\c&-H\end{pmatrix},\qquad
H=-D_{12,n-1},\quad c_j=\frac{S_{1,+}(12j)}{12j}\quad(1\le j<n).
$$

定义固定正常数

$$
C_+=4a_++2\sqrt3b_+,\qquad
\xi_+=a_+\xi_A+\sqrt3b_+\xi_B,
$$

$$
h_-=\frac{17a_+}{27}+\frac{\sqrt3b_+}{288}>0,\qquad
h_+=\xi_++\frac5{36}C_+>0.
$$

GENERAL_BLOCKS §§1–2 的逐元素 Abel 界对所有 $v\ge2$ 给

$$
-P_{v,m}\ge(17/27)I,\quad -Q_{v,m}\ge(1/288)I,
$$

且 $\|a_+M^A_{v,m}+\sqrt3b_+M^B_{v,m}\|\le(5/36)C_+$。取 $v=12$，因此同一尾块满足

$$
h_-I\le H\le h_+I.
$$

正方向周期的全局前缀和介于 $0$ 与 $C_+$；有限 Abel 求和给 $0<S_{1,+}(12j)\le C_+$。严格正性也可由每个半周期的正项配对直接得到。因此 $c_1=S_{1,+}(12)/12>0$ 是与 $n$ 无关的固定常数，而且

$$
\|c\|^2\le\frac{C_+^2}{144}\sum_{j\ge1}j^{-2}<\frac{C_+^2}{72}.
$$

对 $n\ge2$，Schur 补 $\tau_n=c^TH^{-1}c$ 满足固定正双边界

$$
\frac{c_1^2}{h_+}\le\tau_n\le\frac{C_+^2}{72h_-}.
$$

又 $h_-^{n-1}\le\det H\le h_+^{n-1}$，故

$$
\boxed{
\frac{c_1^2}{h_+}h_-^{n-1}
\le|\det\sigma(A_n)|
\le\frac{C_+^2}{72h_-}h_+^{n-1}.}
$$

所以实际 $\log|\det\sigma(A_n)|=O_q(n)$，并非仅有单边 $O_q(n)$ 上界。该估计也明确保证此嵌入对 $n\ge2$ 非零。

结合已保存的全素数分块下界

$$
\liminf n^{-2}\log N\mathfrak d(\det A_n)\ge48/13,
$$

和第3节，有

$$
\boxed{
\liminf n^{-2}\log\left(N\mathfrak d(\det A_n)\,S_n^{\rm abs}\,|\det\sigma(A_n)|\right)
\ge\frac{48}{13}-\frac{11}{3}=\frac1{39}>0.}
$$

因而即使用共轭处精确值，也不能使该逐点绝对值包络沿任何无限子列给出净量趋零。仍未得到实际指定实处 $|\det A_n|$ 的下界；真正的复相位取消保持开放。

## 5. 新证据重放与版本

仅重放本次新增 `check_method_limit.run()`，没有重跑此前 dense 或四色上界证据。Python `3.12.0rc3`、Fraction 精确算术、assertions 启用；返回字典与冻结 `method_limit_result.json` 全部字段一致。第4节双边界来自上面的全阶推导，不由这份有限常数程序替代。

| 文件 | 审查时 SHA-256 |
|---|---|
| METHOD_LIMIT_ZH.md | `665be306b3a16dbd9ca260358f6019ad9694ae1a78893d009f1e62b9dfd5abb2` |
| check_method_limit.py | `2732abd5bbd91fc79c9aadad0aa0660d7c23155c815258088b8c165541166c53` |
| method_limit_result.json | `36adf0f0a36b18330f3c8eae86a0b83c113bc4ac4378262188826c38fd806ed0` |
| GENERAL_BLOCKS_ZH.md | `e0fefd300855d167ef07ff619d7d3789318f9928e9b13e82d62d51f1211cfcad` |

本报告为内部独立数学复核及明示补充；不是外部同行审稿，也未证明 Milnor 主猜想。
