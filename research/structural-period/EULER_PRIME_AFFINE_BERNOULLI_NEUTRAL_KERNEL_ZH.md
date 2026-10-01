# Prime conductor 的 affine Bernoulli neutral kernel：两条合法性行与确切维数

2026-10-01。已独立审读通过。奇 prime p≥3。只给 independently zero-period neutral 函数及其实际像，不宣称 mixed-word fixedness 或 CDT 收益。

主要结论：在同一个奇 conductor p、dyadic level 4p，可以构造有理 Taylor 系数的 affine neutral 空间。其合法 origin 输入需先消除一条 B₃/log² row；在此合法空间上，target period 的 kernel 才是 codimension 1。最终维数为 (p−5)/2（p≥5）；p=3,5 无非零方向，p=7 已有一维。没有向 Taylor 系数中减去 π²。

## 1. 原实际 lattice 与 affine Eichler normalization

采用已审 REPORT / faithful-basis 的

E_(a,b)=F_(a,b)−(2π²/3)B₃(b)τ²， Θ_q²E_(a,b)=A_(a,b)，q=e^(2πiτ)。

取 rational odd array d_b，b∈F_p×，d_(−b)=−d_b，d_0=0。定义真实 affine coefficient vector

β_d=Σ_(b≠0)d_b Σ_(a mod p)e_(a,b)。

它是 X-fixed，但其 origin constant forcing 一般不为零。直接对 a 求和得到 normalized q-series

F_d^aff(τ)=−(2/p)Σ_(m,n≥1)d_n q^(mn)/m²，             (1.1)

d_n 按 mod p 延拓。实际 finite-forcing Eichler lift 则是

E_d^aff=F_d^aff−C₃(d)τ²，
C₃(d)=(2π²p/3)B₃[d]， B_j[d]=Σ_(b=1)^(p−1)d_b B_j(b/p)。 (1.2)

因此不能只看到 (1.1) 有 algebraic coefficients 就忽略 (1.2)：若不消掉这个 τ² 项，便没有同时得到原点全纯和所声称的 finite forcing。

(1.1) 可由原 F_(a/p,b/p) 展开直接核验：Σ_a e(ma/p)=p·1_(p|m)，再用 d_(p−b)=−d_b，得到 −2/p 因子。

## 2. target 的已知 π² period row

(1.1) 的 weight-3 Fourier Dirichlet series 为

−(2/p)ζ(s)L(s−2,d)。

Mellin 展开在 τ→0 的常数是

C₀(d)=−(2/p)ζ(2)L(0,d)=(π²/(3p))B₁[d]。            (2.1)

这是 rational·π² 的已知 row，不是原未知 dilogarithm 关系。E_d^aff 的 target 常数与 F_d^aff 相同。

τ-linear row 一般含 L′(−1,d)，不能假设它为零；以下会按函数恒等式消掉它。τ² row 正是 C₃(d)，与 (1.2) 相容。higher power residues 由 periodic oddness 与 ζ 的 trivial zeros 消失，因此 E_d^aff 的 target 展开为常数、线性项加收敛 cusp Puiseux 项。

这些 Mellin/period 计算使用与 Berndt–Straub §4–6 相同的 Eisenstein factorization，https://arxiv.org/pdf/1406.2273 ；本式的 −2/p、B₁、B₃ normalization 已直接从原 lattice 得到。

## 3. 显式 mod4 (+1,−1) 投影

令 Dd 的定义是 (Dd)_b=d_(b/2)，其中 2⁻¹ 在 F_p 中取值。于是 B_j[Dd]=Σ_b d_b B_j({2b/p})，花括号取 fractional part（本文涉及重标后的 Bernoulli 值均按 periodic Bernoulli function 理解）。

写 E_d=Θ_q²E_d^aff。其 level-p affine module 中 origin X 固定。设 γ=[[1,0],[2p,1]]；在共同 level4p 上，它与原记号 S^p 的有限作用相同（inverse 的差别在此 involution 上消失）。

分解

4γτ=δ(τ−1/2)， δ=[[2,1],[p,(p+1)/2]]。

δ⁻¹ 在 affine coefficient 上作用为 D。weight-3 denominator 给 1/8，因此

E_d(4τ)|₃γ=(1/8)E_(Dd)(τ−1/2)。                    (3.1)

从 Fourier divisor sum 直接有

U₂E_d=E_d+4E_(D⁻¹d)−4V₂E_(D⁻¹d)，
E_d(τ−1/2)=2V₂U₂E_d−E_d。

于是

E_d(4τ)|₃γ=−E_d(4τ)+(E_(Dd)/4+E_d)(2τ)−E_(Dd)(τ)/8。 (3.2)

E_d(τ)、E_d(2τ) 均由 γ 固定。因此其真正 S^p=−1 component，乘以16后，是

h_d^num=E_(Dd)(τ)−(2E_(Dd)+8E_d)(2τ)+16E_d(4τ)。     (3.3)

相应实际 original Eichler input为

Φ_d=E_(Dd)^aff(τ)−(E_(Dd)^aff/2+2E_d^aff)(2τ)+E_d^aff(4τ)。 (3.4)

二阶 derivative 中的 1、4、16 factors 已保留；不是用 q-series 的系数直接冒充 forcing coefficients。

## 4. Origin 与 target 的两条独立 rational rows

将 (1.2) 代入 (3.4)，其 origin τ² coefficient 是

C₃(Dd)−8C₃(d)=(2π²p/3)(B₃[Dd]−8B₃[d])。           (4.1)

故 origin 全纯恰须 B₃[Dd]−8B₃[d]=0。此时 (3.4) 严格等于纯 q-series

F_(Dd)^aff(τ)−(F_(Dd)^aff/2+2F_d^aff)(2τ)+F_d^aff(4τ)。 (4.2)

没有留下 π² Taylor coefficient。

其 target 常数是

C₀(Φ_d)=π²/(6p)·(B₁[Dd]−2B₁[d])。                 (4.3)

因此 independently zero target period 还须 B₁[Dd]−2B₁[d]=0。

用 odd representatives a=1,…,k，k=(p−1)/2，这两行完全等价于

Σ_(a=1)^k d_a=0，
Σ_(a=1)^k a(p−2a)d_a=0。                            (4.4)

核算：0<x<1/2 时 B₁(2x)−2B₁(x)=1/2，
B₃(2x)−8B₃(x)=−3x(1−2x)；再配对 a 与 p−a。

特别 origin τ² coefficient 精确为 −4π²/p Σ_a a(p−2a)d_a，target 常数精确为 π²/(6p)Σ_a d_a。

对于 p≥5，两行独立：a=1、2 的第二行值为 p−2、2p−8，它们相等只可能 p=6。因此合法 neutral 空间维数

k−2=(p−5)/2。

p=3 时 k=1，两行有相同零 kernel。p=5 也只有零方向。p=7 时 d_(1,2,3)=(3,−2,−1) 是明确非零方向；其余 d 按 oddness 定义。

这不是 finite jet 的任意满射猜测，而是实际 affine module、原完整 lift和确切 Bernoulli rows 的 kernel 计算。

## 5. Infinity 线性 row 自动消失及完整局部性质

记 F_d^aff 在整数 cusp 的 linear coefficient 为 C₁(d)，允许它包含未知 L′(−1,d)。在 (4.2) 中，它按

C₁(Dd)−2(C₁(Dd)/2+2C₁(d))+4C₁(d)=0

恒等消失。此处不需要假设任何 projected original η 为零。

当 (4.4) 成立，常数和 quadratic coefficients 也为零；(4.2) period1，所以 τ=−1 与 τ=0 使用同一个展开。于是 HΦ_d 没有 infinity half-mode。

由 (3.3)，finite forcing 的整个 cyclic module 位于 mod4 (+1,−1) sector：X^p=I、S^p=−I、(SX)^p=I。S 没有 fixed forcing channel，排除了 target simple-pole 例外。holomorphic weight-3 lattice 在各 cusp 的其他增长界给出已审 even complete criterion 的 origin 非负 Puiseux/log² 和 infinity x^(1/2) forcing bound。

原 scalar p 次 infinity 返回差为 Legendre 齐次函数；其 half-mode 已严格消掉，故该差为零。这只确认旧式 cyclic return，不宣称新的 odd-root 相位。

非零 d 的 Φ_d 不会变成零函数：若 (4.2) 恒零，其所有 odd q coefficients 就是 F_(Dd)^aff 的对应 coefficients。对 odd indices 作 Lambert Möbius inversion 得 (Dd)_n=0 对所有 odd n；p 为奇数，每个 residue class 都有 odd representative，故 d=0。

## 6. 原单 η、字段、实际像和后续五行

可向原完整输入加任意有理线性组合 HΦ_d，d 满足 (4.4)。每个新增函数的 target 常数都已独立证明为零，因此只保留原 η_c=0；没有 subtract π²H，也没有要求 η_d=0。

所有新增 q/Taylor coefficients 都在 Q，故包含于原实际 selected field K_c。固定分母来自 p、2 及已显示的 coefficients；实际 forcing level 为4p。没有引入额外 odd prime、character field或 Gauss field。

新增 actual input 像是 (3.3) 的 mod4 character vector乘以完整 affine vector β_d，并附带已显示的 D 重标；它不是所有 origin-fixed forcing，也不是任意 character component。其 parameter dimension正是 (p−5)/2。

欲利用它修复一个 mixed word，必须实际验证原残差在这些 Φ_d 的完整 F1–F5 像中。它们的 p-character 分解可能混合多个 odd characters；(4.4) 不允许将各 character 的 target period 分别置零。原半秩 even-quadratic theorem不适用于这里。

First frequency、moving-good-prime profile、所有 bad-prime exact radii及最终 cover/capacity 都尚须针对成功的组合重算。目前没有新 mixed fixed loop，也没有正 CDT certificate。

## 阅读导航

[独立审读与准确范围](EULER_PRIME_AFFINE_BERNOULLI_NEUTRAL_KERNEL_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。
