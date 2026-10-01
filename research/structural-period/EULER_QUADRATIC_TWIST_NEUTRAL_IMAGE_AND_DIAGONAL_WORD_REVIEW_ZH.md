# quadratic twist neutral 像与 diagonal word：独立复核

2026-10-01。结论：PASS，针对纠正后的冻结源；初稿未获通过。

源：`EULER_QUADRATIC_TWIST_NEUTRAL_IMAGE_AND_DIAGONAL_WORD_ZH.md`

源 SHA256：`ba9554dd7c3cc1a61df07c248944a80ec38ae9a3608e8bb739094cbe08628037`

初稿 SHA256 `f6eb3860f47500463b256508e592c877f3a3d474d1d1511dcccca977600ad1c9` 的 canonical G 系数有误，且旧 exchange 的纯轴排除被扩大到未证明的完整 old 输入。作者已分别修正 normalization、补明原 η 常数、补出一般 old vector 的 twist 作用，并收回扩大后的排除。以下审定只绑定新哈希。

## 1. Primary source 与 Mellin 计算

直接读取 Berndt–Straub, *On a secant Dirichlet series and Eichler integrals of Eisenstein series*, arXiv:1406.2273，§§4–6：

https://arxiv.org/pdf/1406.2273

其 Eisenstein Fourier/L 分解、Eichler period 与 parity 机制是相关背景。本证明所需 weight-3 periodic 序列并非直接套用某个不匹配的 character 定理；其 residue 计算可独立完成。

对 y>0，F_(d,χ)(iy) 的双级数绝对收敛。在 Mellin 直线 Re s>1，可绝对交换积分与双和，得到 Γ(s)(2πy)^−s L(s+2,b)L(s,χ)。二阶 q 导数的 Dirichlet series 同时确为 L(s,b)L(s−2,χ)：二阶导数将 m⁻² 乘 (mn)²，剩下 n²。

b 是 odd periodic，故均值为零，其 Hurwitz-zeta 表达式在 s=1 的 residue 消失，延拓为 entire。χ 是非平凡 even Dirichlet character，其 L 函数亦 entire。因而 Mellin 只有 Gamma 在非正整数处可能留下 residues。

s=0 由 L(0,χ)=0 消掉，故 target 常数严格为零。s=−1 的 Gamma residue 为 −1，给 −2πyL(1,b)L(−1,χ)，换成 τ=iy 正是源稿 Cτ。负偶数由 χ 的 trivial zeros 消失；负奇数≤−3 由 odd b 的 L(s+2,b) 消失。因此仅余线性项。

每个固定竖带上 periodic L 函数有多项式增长，Gamma 有指数衰减，故 Mellin contour 可向左移过任意有限个 poles，并给任意阶的径向余项界。要得到所用的 convergent cusp 展开，还需 modularity：§3 的有限 additive-lattice 展开直接证明二阶导数是有限 level 的 weight-3 Eisenstein 形式。其变换后的 Fourier 展开积分两次给 Eichler cusp 展开；Mellin 已识别并消去了 pole/常数及其他多项式项。这补足了从 residue 渐近到实际 cusp half-mode 的逻辑，不把形式 Mellin 展开冒充收敛展开。

L(1,b) 的 cotangent 公式由 odd pairing 和 Σ_(k∈Z)(r+kMp)⁻¹=π cot(πr/(Mp))/(Mp) 得到，系数 π/(2Mp) 正确。L(−1,χ)=−B_(2,χ)/2 亦正确，所以 C 是已知 algebraic π² row。

## 2. 原 η 与纠正后的 2/8 规范

按 REPORT §6 与本文 a(m) 的定义，η_d=L(2,a)/2。原 F 的 target 常数是 −η_d；G=F−2F(2τ) 的常数是 +η_d。原 F 的 pole 在 G 中也正好取消。初稿的 F−4F(2τ) 不满足这个原对象规范，故必须修正。

现在 TwχG=Fχ−2χ(2)Fχ(2τ)，线性系数为 (1−4χ(2))C。二阶 q 导数的 dilation 又乘 4，故 forcing 为 Eχ−8χ(2)Eχ(2τ)。冻结版本的三个系数都正确。

χ(q₀)=1 使 twist 与 q₀-dilation 按源稿 (2.1) 精确交换。各 twisted 项的常数先已为零；q₀-pair 的线性项再因 q₀−q₀=0 分别取消。无需 η_d=0，也不需要对未知原 η_c 作 Galois 或 character 投影。

整数 q₀ 不必为 prime；完整 distribution 和直接 dilation 恒等式适用于任意这样的正整数。q₀=1+6pM 确为奇数、与 pM 互素、χ(q₀)=1，且不被 3 整除。新 word 仍要求 3∤M，不能借 q₀ 的选择删除这一条件。

## 3. 忠实 p²-new 像及 old action

先核单轴：m′=pm、n′=pn+um 的 lattice 换元给 p³，两个 congruence indicators 各给 1/p，所以净系数为 p。所得 additive 参数与源稿一致。primitive p² 项在 y=−u⁻¹ 的 projective line，每个 unit 倍数恰出现一次；χ 为 even 使权重变成 χ(y)。其和为零，故 tχ 已是 centered fiber 向量，非零。

even-shift 写法有前因子 χ(2)，局部重标 y=−(2u)⁻¹ 又产生 χ(2)，二者相消，净系数仍为 p/gχ。p≡1 mod 4 使该 rational matrix 在 mod 4 为上三角 Γ(2) 元素；在已审 (+1,−1) 角色上不会混入其他角色。

一般 old 参数必须保留 u-dependent action。独立换元得到共同 numerator

(pa−2ub+jpL−2ukL, pb+kpL)。

它的 old 分量确为 R_p X^(u p⁻¹)(a,b)。p-local primitive 部分仍遍历同一个 y=−(2u)⁻¹ 的完整 unit line。因此在实际输入 Xv_old=v_old 时，且只有使用这一性质后，old action 才化成固定 R_p；源稿现已明确保留此步骤。

于是完整输入的 new 投影严格为 (p/gχ)tχ⊗R_pv_old。这里 v_old 是 T_d 自己的实际 forcing，允许有 imprimitive 分量，不是任意 ambient 向量。Gauss 因子非零且 tχ 非零，故该式也忠实检测非零 old forcing。

对于原非零 primitive d，T_d 并非零：u=A_Md 非零，旧两尺度输入在 odd nome 指数上含非零 F_u；q₀-pair 算子对零常数 nome 级数为单射，可在首个非零系数检验。乘 H 后若 forcing 为零，origin 解析性及零常数将排除两条齐次解，因此 v_old 也非零。这提供了实际非零输入，而不是仅有一个形式符号。

## 4. 字段、完整原 cusp 与旧 exchange 的范围

Twχ 将每个 nome 系数乘 χ(k)∈{0,±1}；T_d 的完整 trace/dilation 表达式已有 K 系数，H 和 nome/Taylor 换元为有理。因此所选 Taylor 字段仍可取 K。torsion-basis 展开出现 gχ 不表示 Taylor 字段必须扩大；也不能据此省略真实 4p²q₀M forcing cover/rank。

原 T_d forcing 的 mod-4 角色经 even-shift 保持，给共同奇 N 上 X^N=I、S^N=−I、(SX)^N=I。twisted q₀-pairs 在 τ=0 无常数及线性项；整数周期使 τ=1 的对应两条 half-mode 同样消失。于是 infinity 的原返回差虽先只知为 Legendre 齐次函数，比较实际 half-mode 后可判为零。这一步确实在原 scalar 上完成，而非仅凭 forcing 角色。

odd rational shifts 与 odd dilations 保持相关 cusp 的 odd-denominator 条件，纠正后的 canonical G pole cancellation 保留，故完整 even criterion 的局部增长条件适用。

冻结 §5 只将 weighted-convolution 排除用于纯 primitive-axis old factor。在此特例，fiber affine action 的 dilation 为 1/16；χ(16)=1 且 tχ 的非零频率 Fourier 系数全非零，故与 t∞ 的 convolution eigenvector 检验相同。完整 T_d 的 primitive reduction 却不必留在 axis，因此源稿现正确保留其旧 exchange kernel 为未解，未继续套用纯轴结论。

## 5. diagonal word 的完整检查

模 N 代入 8r=1、4t=−1、2a=1，直接乘矩阵得

A^r B A^t B^(−a)=diag(1/2,2)。

r、t 偶且 a 奇，使同一 D 模 4 为 I。diag(1/2,2) 将 B 共轭为 B⁴，故 K=N+4 时 W 模 N 为 I；模 4 则为 B^(1−K)，1−K=−N−3 为偶数，亦为 I。B-winding 精确为 −N−3，其与 N 互素当且仅当 3∤N。

D B D⁻¹ 中 B^(−a) B B^a 合为 B，给源稿的展开 word。去掉最左 A^r 后，按右至左依次是 B^(−K)、A^(−r)、B⁻¹、A^(−t)、B、A^t、B。逐步套用已审全整数 Laurent recurrence，得到源稿全部 a_j、b_j、k_j，没有遗漏一个中间 transfer 或 sign。

共同 sector 的 Fix(S)=0 使完整 forcing 行仍为 (XS−I)k₃ 与 P[(S−I)b₃−k₃]。在原模块重复同一递推，并取 ρ=J_C E_C(Sk₃)，得到所列 F3、F4、F5，恰是完整 even E2–E4；三条原 low-log 行没有被最高 symbol 替代。

## 6. 已应用的必要行与未解决部分

在 p²-new 部分，Fix(XS) 的局部 cusp fiber 与 X 固定 fiber 正交，所以 F1 给 Pk₃=0。S^(−K)=−S⁻⁴，而 S⁻⁴ 把 F∞ 移到另一个 mod-p cusp，因为其下坐标 −8 对奇 p 非零。因此 P(S−I)k₀=−σv。

再由 b₃=−rk₀+t(k₂−k₁)，完整 F2 给

rσv+tP(S−I)(k₂−k₁)=0，

与源稿 (7.1) 精确相同。这只是已应用的 necessary row；它既未证明核非零，也未排除其核。所有原 F3–F5 仍须同时满足。

审定结果是一条已知零原 period、同所选 Taylor 字段的合法 neutral 输入及其实际 new 像，加上新 mixed word 的准确 congruence、winding 和完整残差接口。没有取得该 mixed word 的 scalar 固定环、root/cusp capacity 或 CDT 预算。

本次未作 GitHub 修改；最终源哈希在复核结束时核对。
