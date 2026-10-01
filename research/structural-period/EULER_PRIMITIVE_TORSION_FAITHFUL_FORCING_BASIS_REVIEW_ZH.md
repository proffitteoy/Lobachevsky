# Primitive torsion forcing 忠实基：独立源哈希审读

2026-10-01。审读源 EULER_PRIMITIVE_TORSION_FAITHFUL_FORCING_BASIS_ZH.md，SHA256
ec44ddb7f16a8f82dab6ab63f161cb54de3527c7cfe4b0afd1c01f0851553066。

初审版本为 8dfd0794f11d5ce05bfd64f3c31ca798ae0b59e70c66e71e389955508e787ba2；最终版本仅明确了下述奇系数范围，已完整重读确认，本审结论绑定上面的最终哈希。

**结论：在原 canonical 奇系数方向的规定范围内通过。** primitive additive 基的复独立性、有理消元、实际 forcing 的忠实性，以及 canonical 的 (1,0) sector 投影式均成立。没有修改被审源，本结论不证明新 word 的 OC1–OC4 成立，也不消去原 η-cocycle。

## 1. 精确归一化独立重算

核对 EULER_FULL_MONODROMY_ZH.md §6 的 F、E 及普通/2-old 指定向量。对 Im z>0、0<b<1，扭曲 Lipschitz 核的三次分母展开为

Σ_n e(nb)/(z+n)^3 = 4π³i Σ_(j≥0)(j+1−b)² e((j+1−b)z)。

对正、负第一格点坐标分别使用该式，负坐标重标产生源文所示负号。m=0 项为 (4π³i/3)B₃(b)。故 A 的常数恰 B₃(b)/3，而原 quadratic correction 的二阶导数恰 −4π²B₃(b)/3。正频逐项二阶导数也恰 −4π² 倍 A；b=0 时把 j=0 的零项去掉，得到同一轴公式。因此 E''=−4π²A 的符号及尺度通过。

由 Θ²−x(Θ+1/2)² 的二阶导数系数 x²(1−x)，及 x'=πi x(1−x)H²，L₂(HG) 中 G'' 的系数为

x²(1−x)H/(x')² = −1/[π²(1−x)H³]。

G、G' 系数分别由 L₂H=0、L₂(τH)=0 消失。于是实际 h=L₂(HE)=4A/[(1−x)H³]。此公共非零因子没有 torsion 方向依赖，确实保留所有复线性关系。

## 2. 实际函数维数与独立性，不从符号偷渡

在全部 L² 个 residue indices 上 Fourier 变换可逆；即使两个列表本身有奇性冗余，其实际函数跨度仍相同。每个非零整数 pair 按正 gcd 分解，使全部 G_v 位于 primitive C_w 的有限线性包。

对 primitive v，正 gcd 必与 L 互素，因此 G_v=Σ_(d,L)=1 d^−3 C_(d^−1 v)。单位群作用在奇空间上仅出现 χ(−1)=−1 的字符。每个字符的卷积乘子是 L(3,χ) 或共轭标记形式；绝对收敛 Euler 乘积无零点，包括非本原字符。故 primitive G 和 primitive C 的跨度一致，不存在未证明的秩假设。

取一个将所需 primitive residue 行送至 (0,1) 的 SL₂(Z) 矩阵。在相应 cusp 的 slash 后常数行，C 只在该 residue ±轨道非零，并取 odd 符号。这给对角非零的常数项检测矩阵，故半组 C 独立。于是全部 additive 空间维数确为

D_L = (L²/2) ∏_(p|L)(1−p^−2)。

L≥3 时 primitive ±轨道无固定点。关于 regular cusp，严格理由可表述为：Γ(L) 正规，若一个共轭 −T^h 属于 Γ(L)，则 −T^h 自身属于 Γ(L)，其对角迫 L|2。这样避免误读为“任意共轭后的对角仍等于 −1”。源文结论正确。

## 3. primary source 直接核对

直接读取 Soumyadip Sahu, arXiv:2312.10627v2（15 July 2024）：
https://arxiv.org/html/2312.10627v2

核对 Proposition 2.1 的 cusp ±参数化、(2.3) 的 primitive residue/gcd-one 换基、(2.7) 的带 odd 符号常数项、Construction 2.4 的常数项独立性、以及 §7.1 的 G-series 基与 general G-series 区别。以上来源与源文所需内容一致。特别没有把 Sahu 的 residue 基直接当成 additive 基，也没有错误宣称 residue/additive Fourier 换基本身在 Q 上。

## 4. 有理 distribution 与完整关系空间

对 p|L、p u=a 的 p² 个 preimages 求和，格点 Fourier 正交性只留下两个坐标同时被 p 整除的项。重标产生 p²·p^−3=p^−1，故准确关系为

A_a = p Σ_(pu=a) A_u。

若共同 p-valuation 为 0<r<e，则每个 preimage 的共同 valuation 为 r−1。若局部坐标为零，则只有一个 preimage 的 p-local component 仍为零；其它 prime components 乘 p^−1，构成有限置换 R。于是 I−pR 在 Q 上可逆，逆为有限几何和除以 1−p^h。其它素数的 primitivity 不被破坏，逐 prime 消元有效，包括非 squarefree level。

可把这一论证严格提升为实际关系完备性：以全部 additive 符号为生成元、奇性与上述 distribution 为关系所得 Q-quotient 由 D_L 个 primitive 半组符号张成，故维数至多 D_L；它向实际函数 Q-span 满射，而实际 primitive 半组的复跨度维数已经为 D_L。因此没有剩余 kernel，张量 C 后同构。此处确实证明了忠实性，而非只构造一个方便的自由模型。

## 5. 原 canonical 向量与三个 parity sectors

在 L=2M、M 奇时，primitive pairs 恰分成三个非零 mod-2 sectors。±不改变 parity，X、S 也分别保持 parity。由已证明的 primitive 基独立性，三个子空间是真正的 invariant direct sum，不是冗余表的人工拆分。

REPORT 原输入为 H(F_w−2F_w(2τ))。直接轴 Fourier 奇偶分组给 F_w(2τ)=2Σ_(z²=w)F_z，故原 forcing 确是源文的 E(c)−4E(Rc)−4U(c)。没有在此更换 scalar 输入。

R 按推送指标 a↦2^−1a 定义。设 Q=(I−2R)^−1，则 distribution 给 pr_(1,0)E(c)=2U(Qc)。代入 canonical 向量，投影的系数算子是

2Q−8QR−4I = −2Q，

其中 Q−2QR=I。因此 (5.1) 的 −2、R 的方向与逆算子均正确。Q 保持奇空间且在 Q 上可逆；U 在奇 primitive 轴空间上单射，所以原非零奇方向的这一投影必非零。W 无须被 sector 投影保持：实际 W 向量若零，它在忠实 ambient 的每个投影必零，已足以支持必要条件检测。

**奇系数范围已明确：**最终源 §5 已写明 c_−a=−c_a，非零指该奇空间中非零。这正确排除了 c_a=c_−a 的非零偶数组合被 U 消去这一伪反例。初审提出的措辞澄清已落实，没有未解决的范围缺口。

## 6. 使用边界

与已审 EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md 及其 review 一致，新的 primitive reduction 只把 π 的实际 forcing 判零变成忠实有限坐标判零。它不把 F 或双 Euler 行变成自由基，不消去 H、τH 的真实 cocycle，不替代 OC2–OC4，也不添加 η 关系。

有理 inverse 中出现的分母属于检测坐标变换，不改变原 Taylor 系数、物理分母账本或 Q(ζ_M) 系数域。任何把投影轴向量重新用作另一 scalar 输入的尝试，仍须重新审查算术与 period 条件。
