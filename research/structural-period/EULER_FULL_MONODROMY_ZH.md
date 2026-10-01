# 完整双 Euler monodromy 与实际返回 zero-cusp 的全参数障碍

2026-10-01。已通过独立审定，见 [EULER_FULL_MONODROMY_REVIEW_ZH.md](EULER_FULL_MONODROMY_REVIEW_ZH.md)；

核心新结论见§7：对 canonical 非零 primitive 圆分方向，仅假设原单一 η_c=0，新卷积沿 target 绕 m 圈返回的 origin可填，当且仅当 M|m。证明使用完整log系数与原代数forcing的有限monodromy正交投影；不依赖未知period独立性。§6给可直接执行的全部可约输入矩阵，§§1–2给实际Taylor向量。

## 1. 可立即使用的输入，及不能省去的核

令 X=P¹\{0,1,∞}，f(x)=B_c(x/16)。取 f 的全部解析继续所张成的有限维标量函数空间 V，基组成行 F(x)，f=Fv。相对于 Dettweiler–Reiter §3 的同一标准路径，F 继续为 F A_i，i=0,1。V 允许可约，N=dim V；此处不能把 N 替换成齐次 companion 的4。因为 f 的原点指定 germ 全纯，A₀v=v。

对 0<β<1，z=exp(2πiβ)，先作输入 twist x^β，再以 μ=1−β 作 Euler。其输入 monodromy 为 (zA₀,A₁)，moving-point monodromy 为 z⁻¹。DR 的 full convolution 矩阵严格为

B₀=[[A₀,A₁−I],[0,I]],
B₁=[[I,0],[A₀−z⁻¹I,z⁻¹A₁]].

此结论来自 §2.1 的定义及 Theorem3.3 的 crossed-homomorphism 公式，不需要 irreducibility。DR §6.8 使用不可约性以证明 period matrix 满秩；本文不使用该满秩结论，也不将实际 kernel 偷换成其 K+L。

令 P_β(x) 是下列两个 N 块组成的 period row：

P_{β,i}(x)=c_β∫_[α_x,α_i] u^{β−1}F(u)(x−u)^−β du， i=0,1。

commutator 用 DR 的 [a,b]=a⁻¹b⁻¹ab；采用其正向 lollipop 及 (0,x) 上正实幂支。对原点不变向量 v，缩小 endpoint 圆后，第一块精确等于

c_β (z−1)(1−z⁻¹) ∫₀ˣu^{β−1}f(u)(x−u)^−βdu。

因此取 c_β=g_β/[(z−1)(1−z⁻¹)]，g_β=sin(πβ)/π，就有

P_β(x)(v,0)^tr=T_βf(x)。

这固定了实际 Taylor germ；没有自由 connection 常数。积分缩圈成立是因为指定 f 在0全纯且 0<β<1；其它列保留闭 Pochhammer 积分，不强行换成可能发散的开区间积分。

对于整个 row，解析继续严格为 P_β B_i。实际函数空间是 C^{2N}/ker(P_β)，ker 指恒等为零的函数关系，是 B_i 稳定子空间。无须 period row 本身满秩。

## 2. 第二次 reciprocal 参数与指定向量

对上一整行 P_β 再作 T_{1−β}，同样保留闭轮廓的四块 period row Q(x)。这是合法的，即使第一行列不独立；Theorem3.3 按行作用，不需要 fundamental matrix。

D₀=[[B₀,B₁−I],[0,I]],
D₁=[[I,0],[B₀−zI,zB₁]].

指定向量 e=(v,0,0,0)^tr 给

Q(x)e=T_{1−β}T_β f=f⊙{}_2F_1(β,1−β;1;x)。

第二个归一化常数仍为 c_{1−β}=c_β。由于 B₀(v,0)^tr=(v,0)^tr，第二次 origin Pochhammer 的开区间识别再次成立。

故这是原可约系统的实际两次 full convolution 和实际 Taylor 向量，而不是仅形式候选。其完整返回枝为 Q(x)D_w e，w∈π₁(X)；实际 stabilizer 精确为

Stab(e)={w:(D_w−I)e∈ker Q}。

在任何返回枝，0/1 cusp 的有限 monodromy 条件分别为存在 n≥1使 (D_i^n−I)D_w e∈ker Q；可填还须该有限覆盖上的 Laurent 主部为零。只检查矩阵的 eigenvalues 或把 ker Q 丢掉都不够。

## 3. 当前边界

后文§6补全了原系统的 finite-forcing 输入，§7完成一个无限返回族；任意 mixed word 的实际 period kernel 仍需计算，才能给出更大的可填集合。不能从 homogeneous rank4 群 free 得到指定 inhomogeneous 向量 stabilizer cyclic；也不能直接继承旧多 cusp 模板。

DR 原文：`../euler-hadamard-convolution/dettweiler-reiter-0305311.pdf`，§2.1 pp6–7、§3.2 Theorem3.3 pp11–12、§6.1 pp18–20、§6.2 pp21–24，已逐读。原 arXiv v1 为2003-05-22；PDF自身另印2018-10-30，未据此虚构arXiv版本。

## 4. 实际 target 返回后 zero cusp：整族精确公式

令 Σ 是1的正圈，δ_m f=(Σ^m−1)f，m为正整数。已冻结稿的 Pérez–Marco 公式和 Δk_β=−2πi g_β k_β(1−x) 直接给实际指定向量的返回枝

Y_m(x)−Y(x)=g_β∫₁ˣ δ_m f(u) k_β(1−x/u)du/u。       (4.1)

这里 Y(x)=Q(x)e 是 x 规范，路径从1返回到0的固定正实 corridor；并非只比较局部 exponents。(4.1) 等于 Q(D₁^m−I)e，可作为四块矩阵和实际 period-row 的独立校准。

假设在该 zero corridor 上

δ_m f(u)=Σ_{j=0}^k a_j(log u)^j+O(u^ε |log u|^s)，a_k≠0，ε>0。

由 k_β(1−v)=g_β[−log v+2ψ(1)−ψ(β)−ψ(1−β)]+O(v|log v|)，严格得到

Y_m(x)−Y(x)=−g_β² a_k (log x)^{k+2}/[(k+1)(k+2)]
 +O(|log x|^{k+1})，x→0⁺。                       (4.2)

证明：取固定小 ε₀，将积分拆为[x,2x]、[2x,ε₀]、[ε₀,1]。第一段 O(|log x|^k)；中段 kernel 的误差积分同阶，主项用 s=log u 积分 s^k(−log x+s)；末段至多 O(|log x|)，fractional remainder 也至多此阶。各圈后的有限 Puiseux 展开使该估计合法。因非零 log 无法由有限 ramification 消去，这是真正的可填障碍。

尤其，旧返回枝即使全纯，若其 zero cusp 值不为0（原 f(0)=0），新卷积也有非零 log²，不能继承该填点。

若全部 a_j=0，δ_m f=O(u^ε |log u|^s)，则进一步有精确首个新 period

Y_m(x)−Y(x)=g_β² I_m log x+O(1)，
I_m=∫₀¹δ_m f(u)du/u。                            (4.3)

积分绝对收敛；在1处原 branches 的 log/Puiseux 仍可积。在0处由 ε>0保证。故新填点至少另需 I_m=0；它不是原 η 关系，也没有证明其自动非零。I_m=0 仍不宣称所有后续 log coefficient 都消失。

## 5. 全部后续 log coefficient，不能用有限旧 jet 代替

在旧返回枝本身已经经有限覆盖全纯时，写其差的收敛展开

δ_m f(u)=Σ_{λ∈(1/L)Z_{≥0}} c_λ u^λ。

令

J_n=FP_{ε→0}∫_ε¹δ_m f(u)u^(−n−1)du，
d_n=2ψ(n+1)−ψ(n+β)−ψ(n+1−β)。

FP 是删去 cutoff 展开的所有负幂及 log 项后留下的常数；它的规范由上限1与所选 corridor 固定。则完整 zero-cusp 展开具有如下所有 logarithmic 项：

Y_m−Y=−(g_β²/2) (log x)² Σ_{n≥0}k_n c_n x^n
 +g_β² log x Σ_{n≥0}k_n(J_n+d_n c_n)x^n
 +一个在 x^(1/L) 上全纯的函数。                    (5.1)

这里 c_n 指 δ_m f 的整数指数部分，不是所有 Puiseux 系数。两个 displayed 级数在充分小圆盘收敛。故该实际返回枝可填的充分必要条件恰为

c_n=0 且 J_n=0，对所有 n≥0。                    (5.2)

这是完整函数条件。第一行已经要求旧 branch 差的整个整数指数投影为零；消掉旧 cusp 值仅处理 n=0。即使第一行全零，第二行仍是全局正则化矩条件。

证明用标准 zero-balanced connection 级数

k_β(1−z)=g_β Σ_{n≥0}k_n z^n(d_n−log z)

代入(4.1)。对局部单项 c_λu^λ，λ≠n 的 lower-limit log 互相抵消，只留下合法 x^λ；λ=n 时精确留下 −c_n(log x)²/2+d_n c_n log x。远离0的积分贡献正是 FP 常数 J_n。取局部 Puiseux 级数收敛半径内的 cutoff，分母 |λ−n| 的非零下界为1/L，并用 k_n=O(1/n)、d_n=O(1/n)，得到收敛与逐项积分。x=1 的端点仍按完整 integrable continuation 处理。

特别若 δ_m f 是非零 ordinary Taylor germ，则其整数投影就是本身；(5.1) 的 log² coefficient 不为零，新返回枝必不可填。这是对完整系数函数的严格障碍，不是首项扫描。

不宣称 J_n 系统必迫使 δ_m f=0。例如不同分数 λ 的 u^λ(1−u)^(r−λ) 组合可有有限支撑的 FP 整数矩，说明一般函数空间确允许进一步的精确消去。必须使用本项目实际 monodromy，而不能把单 log 的存在说成无条件非零。

## 6. 原可约系统的完整有限输入：不留下抽象 A₀,A₁

以下构造可直接代入§§1–2，允许函数行有冗余；冗余全部进入实际 period kernel。取 p=(a,b)∈(M⁻¹Z/Z)²，定义

F_{a,0}(τ)=Σ_{m≥1}(e(ma)−e(−ma))q^m/[m²(1−q^m)]；
F_{a,b}(τ)=Σ_{m≥1}[e(ma)q^{m(1−b)}−e(−ma)q^{mb}]/[m²(1−q^m)]，0<b<1；
E_p(τ)=F_p(τ)−(2π²/3)B₃(b)τ²。

用 E 字母仅在本节表示完整原函数，不与此前 weight3 lattice series 混同。其二阶 Θ 导数是实际 weight3 torsion lattice form。因此对 S,T，weight−1 slash 的差严格是一次多项式，不含未写出的函数 remainder。

定义有限常数

C_{a,0}=−η_a，η_a=½Σ_{m≥1}(e(ma)−e(−ma))/m²；
C_{a,b}=2π² B̄₁(b)B₂(a)，0<b<1。

直接 Mellin 常数计算给 E_p(τ)=−(2π²/3)B₃(a)/τ+C_p+O(τ) 在0的径向展开。这里 B₂、B₃采用周期化边值，B̄₁仅用于非整数 b；η₀=0。

令 pS=(b,−a)、pT=(a−b,b)。有精确 functional equations

E_p|_{−1}S=E_{pS}+C_p τ−C_{pS}，              (6.1)
E_p|_{−1}T=E_{pT}−(2π²/3)B₃(b)(2τ+1)。      (6.2)

(6.2) 直接来自 q级数和 quadratic correction。(6.1) 的 τ系数由上述 Mellin 常数确定；常数项用 S²=−I、E_{−p}=−E_p 严格确定，故不需要猜其连接常数。

令 U_l=ST^lS⁻¹=(1,0;−l,1)，D_a=(2π²/3)B₃(a)，r_l=(b+la,−a)，pU_l=(a,b+la)。依 cocycle 乘法律得

E_p|_{−1}U_l=E_{pU_l}+A_l(p)τ+B_l(p)，
A_l(p)=−l C_p+C_{pS}−l²D_a−C_{r_l}，
B_l(p)=C_p+2lD_a−C_{pU_l}。                    (6.3)

这些是完整公式，不仅 pole 数据。参数按mod1取代表。

取实际函数行

F=(π²H,π²τH,{H E_p(τ)}_p,{H E_p(2τ)}_p)，

长 N₀=2M²+2；H=θ₃(τ)²、x=λ(τ)。各函数在 x 上为多值正则奇点函数，只有0、1、∞。这行可能线性相关；不因此丢掉任何 forcing 状态。H 的真实 theta character 在自由 lift ⟨T²,U₂⟩ 平凡。

A₀（origin T²）的前2×2块为 [[1,2],[0,1]]。对普通 p列，置换 p→(a−2b,b)，向 π²H、π²τH 分别加

−(8/3)B₃(b)， −(8/3)B₃(b)。

对2-old p列，置换 p→(a−4b,b)，向两齐次行分别加

−(32/3)B₃(b)， −(32/3)B₃(b)。

A₁（target U₂）的前块为 [[1,0],[−2,1]]。普通 p列置换 p→pU₂，向两齐次行分别加 B₂(p)/π²、A₂(p)/π²；2-old p列置换 p→pU₁，分别加 B₁(p)/π²、2A₁(p)/π²。这里 A_l(p),B_l(p) 是(6.3)的cocycle，不是同名矩阵。

故所有输入矩阵系数在明确的有限生成常数域

Q({η_a/π²:a∈M⁻¹Z/Z})。

这是有限个实际 period 生成的域，不宣称是数域。矩阵只含有限 η 向量和有理 Bernoulli 项。第二次卷积仅再加入 z=e(β)；完整四块表示维数上界4N₀，不使用任何 middle-convolution 秩公式。

指定 v 在普通 (a/M,0)列取 c_a，2-old 对应列取−2c_a，其余取0。则 Fv 是原 f，且 A₀v=v。所有矩阵和指定向量因此全参数可明写。唯一原关系 η_c=Σc_aη_{a/M}=0 只是一条实际数值约束，不能将全部 η_a 置零。通过改变 primitive 的 coboundary 规范可把这些 period 从矩阵转移到指定向量/连接矩阵，但不能同时免费消掉。

注意：完整矩阵输入已知不等于实际 period-row 数值 kernel 已知。字面 D_w e=e 是足够的固定条件；必要且充分的条件仍是 Q(D_w−I)e=0。§§4–5直接针对该实际函数，正是补上此区别。

## 7. 实际 Eisenstein 模块的交集定理：整条 target-return zero-cusp 族

**定理（全 M，全部 0<β<1 有理参数）。** 取 canonical 非零有理 primitive 圆分方向 c，并仅假设原单一 η_c=0。这里 M 是该 canonical f_c 的实际 target 阶；任意另加 neutral/dilation 的函数都须重算有效阶，本文不自动覆盖。设 Y_m 是 Y 沿 target 正向绕 m 圈后的实际分支，m≥0。则

Y_m 在 zero cusp 经某有限覆盖后全纯 ⇔ M整除m。   (7.1)

相应地，当 M不整除m，任何正整数 r 都不能使该返回分支的 origin monodromy 的 r 次幂固定 Y_m。这精确排除了这整族 conjugated-origin parabolic 的所有正幂作为新固定元；不宣称完整 stabilizer 已算完。

### 7.1 所有 target-return 原分支的 zero 展开确只有上述种类

由§6对 U_{2m}（普通块）及 U_m（2-old块）的显式式子，令 p_a=(a/M,0)：

f_m−f=H[Q₂(m)τ²+Q₁(m)τ+Q₀(m)+一个收敛的正指数 Puiseux 级数]，

Q₂=(2π²/3)Σ_a c_a[8B₃({ma/M})−B₃({2ma/M})]，
Q₁=Σ_a c_a[A_{2m}(p_a)−4A_m(p_a)]，
Q₀=Σ_a c_a[B_{2m}(p_a)−2B_m(p_a)]。

具体化后

Q₁=Σ_a c_a[2m C_{p_a}−3C_{p_aS}−C_{(2ma/M,−a/M)}+4C_{(ma/M,−a/M)}]，
Q₀=Σ_a c_a[−C_{p_a}−C_{(a/M,2ma/M)}+2C_{(a/M,ma/M)}]。

所有 a primitive，故 Q₁ 中除 C_{p_a}=−η_{a/M} 外的 C 都为 π²有理数。Q₀中第二参数是否为0仅依 M|m 或 M|2m，不依 a。于是这整个 pure-target 家族的 Q₂,Q₁,Q₀ 只含原 η_c 与 π²有理数，无须其它 period 关系。一般 mixed word 的完整矩阵仍可能含§6列出的其它 η_a。

τ=(log x−log16)/(πi)+一个 ordinary Taylor 级数，H(0)=1。若 Q₂非零，(4.2) 给新 log⁴；若 Q₂=0、Q₁非零，给 log³；若两者为0、Q₀非零，给 log²。故新返回枝可填必使全部 Q_j=0，原 δ_mf 自身成为 finite-cover holomorphic germ。此时可用§5的完整整数指数投影。

### 7.2 有限 forcing 的正交投影，消除一般 FP 核的歧义

使用项目已审的真实二阶方程 L₂f=h，L₂ 为 Legendre 有理系数微分算子，h 是有限模曲线上的非零代数函数。令 W 为 h 的所有解析继续的 C线性包。h 的分支集合有限，所以其 monodromy 有限，并可选一个正定 Hermitian 内积使其全部 monodromy 酉化。记该有限表示为 ρ₀,ρ₁。

由于原 f 在0全纯，h 在0是 ordinary Laurent germ，因此 ρ₀h=h。取 L 为 forcing 空间 W 上 origin monodromy 的有限阶与返回差的 Puiseux 分母 M 的共同倍数，令

P₀=(1/L)Σ_{j=0}^{L−1}ρ₀^j。

这是 W 上的正交投影。对 finite Puiseux scalar germs，它恰取整数指数部分。这同一绕圈平均在两个空间分别有上述解释；L₂的有理单值系数使其与每次局部解析继续、进而与这项同一平均交换。

新返回枝可填，由(5.1)中 k_n全部非零，得到 P₀(f_m−f)=0。施 L₂：

P₀ρ₁^m h=h。

而 ||ρ₁^m h||=||h||，故正交投影没有缩短范数，迫使 ρ₁^m h=h。这一步是有限 monodromy 的正定线性代数，不使用 η 的 Galois 共轭，也不使用单嵌入 regulator 单射。

因此 L₂(f_m−f)=0。Legendre 在0的齐次解只有一个 ordinary holomorphic方向 H 和一个带非零 log 的方向。f_m−f 已在有限覆盖全纯，故只能等于 aH；它的整个整数指数投影为0，又迫使 a=0。因此

新返回 zero cusp可填 ⇒ f_m=f。                 (7.2)

此处实际模块条件是关键：对任意 Puiseux函数，全部 FP整数矩为0并不迫使函数为0。我们没有使用那种错误推断，而是先用 forcing 的有限群等范数严格确定其分支，再回到二维齐次方程。

### 7.3 精确 M 阶和充分性

原已审 target 展开在 η_c=0 时具有非零 primitive 指数 a₀/M（a₀为最小非零上半 primitive支持），所以其实际 target monodromy 阶恰为M。故 f_m=f ⇔ M|m。

若 M|m，(4.1)的 integrand恒零，Y_m=Y，origin当然全纯。结合(7.2)即得(7.1)。所有 returned Y_m 在0只有有限非负 Puiseux与log，不含极点型负幂；因此“某个正幂 monodromy固定”与“经有限覆盖可填”在此族等价。

这个结果不排除更复杂 word 的新合法返回，也不声称 full convolution 的所有实际 period kernel 都已计算。它已完成一个真正全参数、作用于指定函数而非整矩阵的无限 loop 族判定。

## 8. 完整 arithmetic / growth 账本及本次实际边界

本次输入输出仍是已冻结稿的同一个指定 Taylor 函数 Y_{β,c}，没有引入任意新的标量。因而其全prime等式仍为

v_𝔭([t^n]Y)=v_𝔭([t^n]B_c)+e_𝔭·v_p((β)_n(1−β)_n/(n!)²)。

β=a/b既约时 kernel 的整数积给

v_p(k_n)=Σ_{j<n}[v_p(a+bj)+v_p(b−a+bj)]−2n v_p(b)−2v_p(n!)。

p|b 的 kernel 成本精确为 −2n(v_p(b)+1/(p−1))+O(log n)；p∤b时 kernel p整。原首个 p²坏分母的 n=2m₀p 对所有充分大 good p 仍是 kernel unit，故 odd/good-prime 共同分母率仍为1/m₀。矩阵中加根单位 z 的系数扩域，不会使实际 Taylor 域 K=Q(ζ_M)自动扩大或下降；k_n本来在Q。

β=1/2的整数 binomial²规范把 t 变为16t、target半径变为1/256，2处每项恰与4n的坐标成本相抵；不能用它声称净改善。当前实际安全模板仍是 origin与target^M（或之前的安全2M次幂）固定的两parabolic模板。本次§7说明不能只通过新增 target^m 返回的 origin填点来扩它：M不整除m时该点确不可填。

本稿没有构造任意 mixed word 的完整 filled surface，也没有证明更大 stabilizer 不存在。因此不把旧模板的容量上界推给所有新模板，不把新的矩阵维数4N₀当作CDT独立行数，也不声称完整 adelic inequality 已闭合。

## 9. homogeneous calibration 与一般 FP核反例

已实际读 Brav–Thomas, *Thin monodromy in Sp(4)*, arXiv:1210.0523v1，Theorem1及PDF p4表。参数(1/2)^4的 d=16,k=8，群是 Z*Z，并非 arithmetic Sp4。这校准已冻结的 rank4 homogeneous block。它只说明相关整模块表示没有可凭空使用的群关系，不能据此判断本可约函数的指定向量 stabilizer。本文§7的证明不使用群 free。

为显式隔离错误的一般推论，取

h(u)=(u−1/3)u^(1/3)(1−u)^(2/3)+(2/3−u)u^(2/3)(1−u)^(1/3)。

它非零、两端有界、origin没有整数Puiseux项，却对所有n≥0有 FP∫₀¹h(u)u^(−n−1)du=0。Beta展开为

B(4/3−n,5/3)−(1/3)B(1/3−n,5/3)+(2/3)B(2/3−n,4/3)−B(5/3−n,4/3)。

除Γ(1/3)Γ(2/3)后，n=0四项是(1,−2,2,−1)/9，n=1是(2,1,−2,−1)/3，n=2是(−1,0,0,1)；n≥3每项分母Gamma有pole而分子无pole，所以全为0。h首项−u^(1/3)/3不为0。

故§5完整log条件的核确可非平凡。只有§7把该核与本项目实际 finite-forcing monodromy 的交集算为平凡；没有把此反例声称为本项目某个返回枝。

## 10. 交付范围

本稿完成：原可约输入的有限 torsion/oldform 显式矩阵；两次 full convolution 的实际 period-row 与指定Taylor向量；所有words的精确但仍含实际kernel的返回判据；pure-target返回origin整族的实际可填 iff 判定；完整 log²/log coefficient functions；与旧分母及尺度成本一致的账本。

尚未完成：任意交错 word 的实际 period-row 核与新的全局可填集合。只用原η=0可以完成§7整族判定；其它word不得额外置零其它η方向。旧报告均保持冻结。
