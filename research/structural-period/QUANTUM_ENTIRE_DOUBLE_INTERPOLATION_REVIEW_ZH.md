# 整参数双解唯一性与局部谱网格插值障碍的独立审稿

相关：[根单位联合边界](QUANTUM_ROOT_UNITY_PAIRING_ZH.md)及[审定](QUANTUM_ROOT_UNITY_PAIRING_REVIEW_ZH.md)、[局部谱投影](QUANTUM_LOCAL_PROJECTORS_ZH.md)及[审定](QUANTUM_LOCAL_PROJECTORS_REVIEW_ZH.md)、[整双解唯一性](QUANTUM_ENTIRE_DOUBLE_INTERPOLATION_ZH.md)及[审定](QUANTUM_ENTIRE_DOUBLE_INTERPOLATION_REVIEW_ZH.md)、[多对数收缩](POLYLOGARITHM_CONTRACTION_ZH.md)及[审定](POLYLOGARITHM_CONTRACTION_REVIEW_ZH.md)。

2026-09-30。最终裁决：修正 determinant 规范错误后的 QUANTUM_ENTIRE_DOUBLE_INTERPOLATION_ZH.md 通过。任意 flat twist 的全纯截面计算、丛次数与对偶方向、Atiyah 分类的适用条件、整双解与 Hom 的对应，以及 rank-one 网格的整 μ 插值障碍均成立。直接有限 descendant 整延拓的非零 q 缺陷论证也通过。

首次修订审定版 SHA256：fa298e6da5d9e6a59f2f278ecd87df26973895e0de4ea76a1a08f1e48618a69e。

初版 9636e336ada58dace69e72351d4115ea23f3287cfcf5c3fb4a26d93575b0abf2 的 §5 有一项实质错误：将 D×D 矩形 detY 的乘子错取为 detA 的 D 次幂。经审定指出后已修正并读回确认；此错误不用于 §§2–4 的唯一性证明，修正不改变主结论。以下独立核查而非承袭先前局部投影报告的结论。

## 1 丛定义及方向

两个 companion 矩阵的最高标量系数是 −Lh^D、−VH^(D+2nr)，常数项均为1，D 偶。因此

 det A_+=−h^(−D)L^(−1)，det A_−=−H^(−D−2nr)V^(−1)。

矩阵及逆在 μ 平面全纯，L、V 从不为零。交叉周期严格成立，因为 L(μ+1)=L(μ)、V(μ+τ)=V(μ)，后一个恒等式使用固定 logQ=2πi/τ。

E+ 在坐标 μ、正向格基 (1,τ) 上，det 的 L^(−1) 是 degree1 theta 乘子。E− 在反向 nome Q 中不能直接按 |Q|<1 套用同一结论。取其对偶并改正向格基 (τ,−1)、坐标 μ/τ，nome 为 T=e^(−2πi/τ)，其乘子为 A_−(V/Q)^t，行列式 −H^(2−D−2nr)V^(−1)。故 deg(E−*)=1、deg(E−)=−1，方向与正文相符。

所有讨论在复椭圆曲线上进行，特征为0；Atiyah 原文说明这里的解析向量丛与代数向量丛一致，所以后续代数分类可用于这些全纯 cocycle。

## 2 所有平坦 twist 的 E+ 截面

任意 degree-zero 线丛可选择一个周期的常数乘子为1，另一周期为任意 γ∈C*。对 companion 的首坐标 f，其他状态坐标可按 γ 的幂消去；等价得到以 c=γ^(−1) 表示的标量算子 a_+(cS_q)−Lb_+(cS_q)。因此正文的任意 c 确覆盖全部 Pic⁰，不只覆盖一个预选 character。

其 Laurent 系数递推为

 a_+(cq^m)d_m=b_+(cq^(m−1))d_(m−1)。

a_+ 只有 −h 这一根，重数 k。其 q 轨道上未约 b_+ 分子的零条件是 (n+1)/2+nm+j=0；j∈[0,n−1] 唯一给 m=−1、j=k/2，恰为已约掉的 −h^(−1)。由于 |q|<1，q 的整数幂等于1只可能指数0。这排除了所有 c 的 a/b 共轨共振。

b_+ 的任意两非零根若相差 q^N，则比较 n 次方得 j₁−j₂=nN；区间长度小于 n，迫使同一 j、N=0。剩余各根简单、各占不同 q 轨道。零点 z=0 来自 z^A，但 c、q 非零，永不进入 Laurent 递推，不能额外算作共振。

所以每个固定 c：无共振时是一条双边一阶序列；a 零时只截去负尾、留下一个起始系数；b 零时只截去正尾、留下一个起始系数。a 的 k 重数不会产生 k 个固定 c 的 Laurent 自由参数。此前的 k 个对数解属于另一函数范畴，不能作为此处额外全纯截面。

m→+∞ 时相邻比为非零常数乘 q^(Am)(1+O(q^m))；m→−∞ 时为非零常数乘 q^(Cm)(1+O(q^(−m)))。向负方向必须取反比迭代，结果同样为衰减 Gaussian，而非增长。截断情形剩余的一端仍衰减。由此全部序列在 C* 的每个紧环带正常收敛，任意有限阶导数也正常收敛。

反向取 Laurent 展开是唯一的，故对所有 flat twists 确有 h⁰=1，没有遗漏共振点，也没有仅证明 generic twist。

## 3 逆向伴随与 Serre 交叉核查

原 dual 标量方程记为 Σ_(j=0)^D p_j(μ)f(μ+j)=0。若对偶状态满足 z(μ−1)=A_−(μ−1)^t z(μ)，用

 g(μ)=z_D(μ+1)/p_D(μ)

消元，会得到 Σ_j p_j(μ−j)g(μ−j)=0。以 D=2 展开可直接验证各项的移位位置；一般 D 由 companion 首列与余下移位列递归得到同一式。p_D 在全 μ 平面无零，反向重构也全纯。

令 Sg(μ)=g(μ−1)，SV=TVS。则伴随是 a_−(S)−Vb_−(TS)，因 p_j(μ−j) 的 V 项多出 T^j。任意 twist 的 Laurent 递推因此是

 a_−(cT^m)d_m=b_−(cT^m)d_(m−1)，

正文两个 b 取值指标的差别正确，不能擅自换成 m−1。

在 a_− 根轨道 z=−HT^m 上，b_− 未约分子零条件为 (n+1)/2+r+j−nm=0。由 0<r<k/2，唯一解 m=1、j=k/2−r，恰为被约掉的根 −H^(−1)。其余非零根的 T 轨道互异。前述三种一阶序列情形再次覆盖全部 c，两尾分别有 T^(Am²/2+O(|m|))、T^(Cm²/2+O(|m|)) 衰减。因此 h⁰(E−*⊗L₀)=1。

独立地，对 E− 在 |Q|>1 的正向递推，任何未截断的正尾或负尾都出现 Gaussian 增长；a/b 无共轨性排除同时截断两端。故任何 flat twist 的 h⁰(E−)=0。Riemann–Roch 的 χ=degree=−1 给 h¹=1；椭圆曲线 canonical bundle 平凡，Serre 对偶再次给对偶 twists 的 h⁰=1。这一交叉检查支持对偶方向及次数的符号。

## 4 Atiyah 的精确适用范围

已读取 Atiyah 正式原文：Lemma15、Theorem5、Theorem7 Corollary、Lemma22。原文公开来源为 https://math.berkeley.edu/~nadler/atiyah.classification.pdf 。

对 degree1 丛 E，所有 flat twists 的 h⁰=1 足以证明不可分解：分解成 indecomposable summands 后，每个正度块贡献其正整数 degree；负度块不贡献截面，却会迫使正度总和至少2；零度块按 Theorem5 经过某个 flat twist 后贡献截面，而正度块仍至少贡献1。后二者均矛盾，所以只有一个 degree1 正度块。

由此 E+、E−* 都是 rank D、degree1 indecomposable。秩与度互素，Theorem7 Corollary 说明两丛相差某个 degree-zero line twist。Lemma22 的 End 分解确是 D² 个互异 D-torsion 线丛的直和，适用于当前复数特征0情形。

因此 Hom(E−*,E+) 的全纯截面维数至多1；若非零，相应 twist 必为 D-torsion，Theorem7 Corollary 又说明两丛同构，且 End 的全纯截面只有标量。故每个非零 Hom 截面均为处处可逆的丛同构。这里没有从先前 C(L) 差分模块简单性直接跳到解析丛简单性。

## 5 整双解与 Hom 的完全对应

对整 μ 双解 f，矩形 Y_(j,a)=f(μ+jτ+a) 的 q 方向是左乘 A_+，dual 方向是右乘 A_−^t；右乘转置来自“列编号是 a”，并非 inverse transpose。

作为 Hom(E−*,E+) 的矩阵，它在 μ→1 时应右乘 E−* 乘子的逆，正好是 A_−^t；在 μ→τ 时应左乘 A_+。因此 Hom 的方向与转置都正确。

反向从此 automorphy 矩阵出发，companion 首 D−1 行、列逐一强制所有条目由 (0,0) 条目的两种移位得到；最后一行、列给两条标量方程。由此是双向线性同构，而非只有一个注入。

所以整双解空间至多1维。原 I 在所用域非零时，所有整双解是 cI，c 对 μ 为常数；Y_I 是非零 Hom，故每个 μ 处均满秩。这不需要额外 Fourier 边界，也不要求先验证明有限配对块独立。

同理，全 μ 全纯、1 周期且连接相容的矩阵 Π 属于 H⁰(End E+)，只能为标量。此禁制严格包含其全纯性及周期性前提，不能移用于 meromorphic 或离散网格投影。

## 6 已修正的 determinant 公式

初版误将矩形 detY 与向量化 rank D² 系统的 determinant 混淆。修正后应为

 Δ(μ+τ)=−h^(−D)e^(−2πiμ)Δ(μ)，
 Δ(μ+1)=−H^(−D−2nr)e^(−2πiμ/τ)Δ(μ)。

取

 E(μ)=exp{−πi[μ²/τ+(D−1)μ+(D+2nr−1)μ/τ]}。

μ→τ 时 E 比值为 exp(−2πiμ−πiDτ)exp[−πi(D+2nr−1)]；末因子为 −1。μ→1 时比值为 exp[−2πiμ/τ−πi(D+2nr)/τ]exp[−πi(D−1)]，末因子也为 −1。故与正确乘子逐项匹配。

Δ/E 是全纯双周期函数，因此为常数 K(τ)。对于 Y_I，满秩给 K≠0。这里不需要把两个负号省去，也没有括号外额外的 D。终版已准确修正，读回通过。该式没有求出 K 的算术性质。

## 7 rank-one 网格的插值障碍

在 I 非零的上侧根邻域，Y_I(m₀) 可逆；Π₀ 为 rank-one 投影，故 Π₀Y_I(m₀) 的秩恰1。运输 q 方程保证这确是投影网格的 D×D 初始 descendant 矩形，而不只是随意拼出的矩阵。

若全网格存在满足原连续双系统的整 μ 插值 f，则 f=cI；投影矩形非零排除 c=0，因而其矩形必须秩 D，与秩1矛盾。D>1，所以排除严格成立。

这不否定此前逐坐标的 ε 收敛 germ、形式双网格相容或可能的亚纯插值。新障碍确实来自同时要求连续方程与 μ 整性；没有暗中加入未证的全网格增长假设。

## 8 有限 descendant 整延拓的缺陷

pε(Sτ)I 是固定有限次 descendant 组合，μ 整性及 Fourier 参数线上的 Schwartz 性质由原 Gaussian 控制保留；因 Sτ 不改变 V，它保持 dual 方程。

q 方程作用后，利用 Lb_+(u)Fμ(t)=Jμ(t+ib)，再将 t+ib 换元回原轮廓，p 的参数成为 u/q，故缺陷确为

 ∫_C Jμ(t)[pε(u)−pε(u/q)]dt。

k 阶权重消去所跨 k 阶极点，多项式只增加线性指数，不破坏端部衰减。沿合法斜线将 μ 选成纯 Fourier 参数，除去中心的非零指数因子后，缺陷是一个 Schwartz 函数的 Fourier 变换。若缺陷对 μ 恒零，Fourier 注入性迫使乘积核为零；J 不恒零，再由解析恒等原理得到 pε(u)=pε(u/q)。|q|<1 时有限多项式只能是常数。

根点 p₀ 若为常数，则首行是 a e₁ᵗ；非零过滤值给 a≠0，幂等性给 a=1。再用 Π₀M_ℓ=−xΠ₀，得到 (M_ℓ)₁₁=−x。左边在 Q(ζ_ℓ)，右边属于 Q(ζ_M) 且非有理；互素导数下这两圆分域交为 Q，矛盾。因此至少一个非常数系数在足够小邻域保持非零，缺陷确不是零整函数。

此结论是“缺陷作为 μ 函数不恒零”，不是“每个 μ 点都非零”；终版已经正确限定。

## 9 最终结论

修正 determinant 后，报告给出有效且独立的解析障碍：rank-one 局部谱网格无法同时保留原连续双系统及 μ 整性。它比纯有理投影禁制更强，但仍允许带极点、扇区或其他放松条件的连接。

该障碍不能改写成主猜想证明、全局 thimble 分类或 Kummer 下降。所有算术边界保持原状。

## 10 非零域补强的最终读回

终版又以 Fourier 注入性证明：在每个已核准 Gaussian 轮廓 C=t_c+dR 上，取 μ=iξb/d，去掉 exp(2πμt_c/b) 后 I 是非恒零 Schwartz 核 dF₀(t_c+ds) 的 Fourier 变换，因此 I 不可能对 μ 恒零。这一补充通过；它将前述唯一性和矩形满秩结论覆盖到全部已核准轮廓域，不必另取鞍点非零假设。当前最终审定源稿 SHA256：f5cdbd93edb89d7288319c2aa480673498880efc3e8eac0ac4bf759fbd732470。

源稿指纹记录审定版本；路径与行文整理后的副本指纹见本目录 MANIFEST.sha256。
