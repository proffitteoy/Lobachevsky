# 改变 neutral 像：偶 quadratic twist 与 winding −N−3 的 mixed word

2026-10-01。已独立审读通过的接口。给出已知零 target period 的不同输入、真实 p²-new forcing 像和新的完整五行。尚未解出新 word 的 kernel，故不是新固定环或 CDT 证书。

## 1. Primary reading 导出的零 period 构造

Berndt–Straub, *On a secant Dirichlet series and Eichler integrals of Eisenstein series*, arXiv:1406.2273，§§4–6，给出带 characters 的 Eisenstein Fourier/L 函数分解及其 Eichler period 表达式。本文具体使用其 parity/trivial-zero 机制；为避免 characters 或 normalization 的扩大，以下对所需 periodic sequence 直接计算。

Primary source: https://arxiv.org/pdf/1406.2273

固定奇 M、原有理 odd coefficient direction d，令

a(m)=Σ_a d_a(ζ_M^(am)−ζ_M^(−am))，
F_d(τ)=Σ_(m,n≥1) a(m)q^(mn)/m²，q=e^(2πiτ)。

原 period normalization 严格采用 REPORT §6：η_d=(1/2)L(2,a)，F_d 的 target 常数为 −η_d，G_d=F_d−2F_d(2τ) 的 target 常数为 +η_d。以下 twist 的零常数就是这个原 η 规范中的精确零，不替换或重新定义用户的未知关系。

取 p≡1 mod4、p∤M 的 prime，χ 为模 p 的 quadratic character，χ(0)=0。定义 coefficient twist

F_(d,χ)(τ)=Σ_(m,n≥1) a(m)χ(m)χ(n)q^(mn)/m²。

这就是将 F_d 的第 k 个 q 系数乘 χ(k)。因此所有 q 系数仍在 K=Q(ζ_M)，没有扩大 Taylor 字段，也不引入新的超越常数。

令 b(m)=a(m)χ(m)，它是 odd periodic sequence，period Mp。二阶 q 导数的 Dirichlet series 为

L(s,b)L(s−2,χ)。                                    (1.1)

而 F_(d,χ) 的 Mellin integrand 是

Γ(s)(2πy)^(−s)L(s+2,b)L(s,χ)。                       (1.2)

χ 是非平凡 even character，所以 L(0,χ)=0。b odd 意味着其 periodic Dirichlet series 无 s=1 pole。于是 τ→0 时的常数项精确为零，不需要任何 η_d=0 假设。

s=−1 的 residue 给唯一可能的线性项

F_(d,χ)(τ)=C_(d,χ)τ + rapidly decaying cusp terms，
C_(d,χ)=2πi L(1,b)L(−1,χ)。                          (1.3)

其余非正整数 residues 都因 parity 消失：负偶数处由 L(s,χ) 消失，负奇数≤−3 处由 L(s+2,b) 消失。该展开亦可由 weight-3 Eisenstein modularity 得到 convergent cusp Puiseux 展开。

剩余线性 row 是已知 algebraic π² row，不能省略：

L(1,b)=π/(2Mp) Σ_(r=1)^(Mp−1) b(r)cot(πr/(Mp))，
L(−1,χ)=−B_(2,χ)/2。

这里没有将一个未知 η 共轭设为零；新的 target 常数本来就恒等于零。

## 2. 与 canonical G、同字段、half-mode 的连接

记原 canonical G_d=F_d−2F_d(2τ)，并定义

G_(d,χ)=Tw_χ G_d=F_(d,χ)−2χ(2)F_(d,χ)(2τ)。

它的 target 常数仍为零，线性 row 为 (1−4χ(2))C_(d,χ)。若 E_(d,χ)=Θ_q²F_(d,χ)，其实际 weight-3 forcing numerator 是 E_(d,χ)−8χ(2)E_(d,χ)(2τ)：dilation 二阶导数的 4 因子已经保留。这个 2/8 normalization 与已审原 G 完全相同。

为了精确清除线性 row，选任意奇 q₀>1，gcd(q₀,pM)=1 且 χ(q₀)=1；例如 q₀=1+6pM。这里 q₀ 不必为 prime，仅使用已知 Kubert distribution 在任意整数处的恒等式。

沿用已审 M-level operators B_M=(I−2R_M)⁻¹、A_M=−2R_MB_M，写 u=A_Md、v=B_Md。取

T_d(τ)=[q₀G_u(τ)−G_u(q₀τ)+q₀G_v(2τ)−G_v(2q₀τ)]/(q₀−1)，
Ψ_d(τ)=Tw_χ T_d(τ)。

由 χ(q₀)=1，精确展开为

Ψ_d=[q₀G_(u,χ)−G_(u,χ)(q₀τ)
       +χ(2){q₀G_(v,χ)(2τ)−G_(v,χ)(2q₀τ)}]/(q₀−1)。 (2.1)

每项 target 常数都是零；每个 q₀-pair 的线性 row 又分别按 q₀−q₀=0 消失。因此 HΨ_d 是已知零 target-period、零 infinity half-mode 的 neutral correction。其 q/Taylor 字段保持 K，q₀−1 等固定 rational denominators 必须计入。

可将 (2.1) 加到原输入而仍只使用原 η_c=0。这里没有把 η_d=0 当作附加假设，也没有通过有限 jets 的维数猜测来清除 half-mode。

## 3. 真实 torsion 展开：新的 local vector 是 tχ

先对单个 additive weight-3 forcing A_(a/M,0) 核算。设

gχ=Σ_(u mod p)χ(u)e(u/p)，
Tw_χ E=gχ⁻¹Σ_(u≠0)χ(u)E(τ+u/p)。

把 E(τ+u/p) 的 lattice indices 改为 m′=pm、n′=pn+um。两个 congruence indicators 作 Fourier 展开后，精确得到 p 倍的 additive basis 和，参数为

(a/(pM)+j/p−ku/p², k/p)，j,k mod p。

k=0 项属于 p-old 部分；k≠0 的 primitive p² 部分沿 projective line

(1,py)， y=−u⁻¹ mod p，

其所有 unit 倍数各出现一次。M 标签按 literal common numerator 是原标签的 p 倍。因此在 p²-new quotient 中

π_new(Tw_χ A_axis(d))
  =(p/gχ) tχ⊗R_p v_M(d)，
tχ=Σ_(y≠0)χ(y)e_(1,py)。                            (3.1)

χ even 且 Σχ=0，故 tχ 已在 infinity fiber 的 centered 子空间内。换用其他 CRT convention 只增加固定可逆 unit 重标。

为了跟踪 mod4，可等价使用

Tw_χ E=χ(2)gχ⁻¹Σ_uχ(u)E(τ+2u/p)。

对应的 rational matrix [[p,2u],[0,p]] 在 mod4 属于 Γ(2)，因为 p≡1 mod4；它保留已审 (+1,−1) character。该写法中的两个 χ(2) 相消，(3.1) 的 p/gχ 不变。

推广到完整 old vector 必须保留 old factor 的上三角作用。对一般 old 参数 (a/L,b/L)，同样的 lattice/indicator 计算在共同 p²L numerator 中给

(A,B)=(pa−2ub+jpL−2ukL, pb+kpL)。

其 mod L 分量是 R_p X^(u p⁻¹)(a,b)，而 primitive p² 分量仍是 y=−(2u)⁻¹，所有 unit 倍数各出现一次。因此只有使用输入的实际 Xv_old=v_old 后，u-dependent old action 才消失。此时再求 χ 加权和得到

p²-new input = (p/gχ) tχ⊗R_p v_old。

其中 v_old 是 T_d 的真实 old-level forcing input；不能将它替换成任意 ambient vector。它的 p 局部向量不等于先前 trace 家族的 t∞。

Gauss normalization 可能使 torsion-basis coefficients 位于 K(gχ)，但 q 系数仍精确在 K；这两个字段概念必须区分。实际 forcing cover 包含 4p²q₀M 层，不能只按 K 收费。

## 4. 原 scalar 固定性质及适用的完整行

原 T_d 的 forcing 位于已审 mod4 (+1,−1) sector；上述 even-shift 展开保留该 sector。取共同奇 level N=p²q₀M，实际 forcing 因而满足 X^N=I、S^N=−I、(SX)^N=I。

(2.1) 的 target 常数与 infinity half-mode 都已严格为零，所以沿 infinity 的原 scalar N 次返回差为 Legendre 齐次函数，又衰减快于最慢 half-mode；该差为零。这里只得到旧式 cyclic 固定环，不把它当作新的 root-budget 改进。

canonical G 在奇分母 cusps 的 pole cancellation 在 odd rational translations 与 odd dilations 下保持。因此整个实际 branch module 满足已审 even complete criterion 的局部增长假设，允许使用完整 E1–E4 / F1–F5，而非只检查最高 symbol。

## 5. 与已排除 trace 像的准确区别

若 old factor 本身恰是纯 primitive-axis vector，则原 exchange 的 M-axis residual 是 weighted convolution 再乘 fiber dilation 1/16；tχ 的非零 fiber Fourier coefficients 是 gχχ(k)，全部非零，且 χ(16)=1。这种纯轴特例仍受同一 convolution 障碍约束。

但是 (2.1) 的完整 old vector 含 imprimitive 分量，其 primitive reduction 不必留在 axis。因此不能把上述特例的排除直接套到 tχ⊗R_p v_old；原 exchange 在这个完整 twist 像上的 kernel 尚未判定。这里不声称新输入已成功救活旧 word，也不声称它已被排除。

以下另给一个具有合适 winding 的 mixed word，供在完整实际像上检验。

## 6. diagonal mixed word 及其真实 winding

这里限 gcd(N,3)=1，因目标 winding 要与 N 互素。选偶 r,t 满足

8r≡1 mod N，4t≡−1 mod N，

并选奇 a 满足 2a≡1 mod N。D=A^r B A^t B^(−a) 的 finite action 是 diag(1/2,2) mod N，且为 I mod4。于是取 K=N+4，

W=D B D⁻¹ B^(−K)
 =A^r B A^t B A^(−t) B⁻¹ A^(−r) B^(−K)。

它在 mod4N 的 forcing action 为 I，B-winding 为 1−K=−N−3。这个 winding 与 N 互素。若 3|N，则该 word 不能去掉剩余 3-root，所以不在本目标范围内。

finite congruence 仍不保证 scalar 返回。去掉最左 A^r 后，用实际 full recurrence 计算：

k₀=σH_(−K)(S)v，
a₁=v+T_(−r)(X)(S−I)k₀，b₁=−rk₀；
k₁=S⁻¹k₀+H_(−1)(S)(Fσa₁+Gσb₁)；
a₂=X^(−t)a₁+H_(−t)(X)(S−I)b₁+T_(−t)(X)(S−I)k₁，
b₂=b₁−tk₁；
k₂=Sk₁+Fσa₂+Gσb₂；
a₃=X^t a₂+H_t(X)(S−I)b₂+T_t(X)(S−I)k₂，
b₃=b₂+tk₂；
k₃=Sk₂+Fσa₃+Gσb₃。

Fσ=(X−I)²+σX，Gσ=(X−I)(S−I)−σI。

完整 forcing 条件是

F1=(XS−I)k₃=0，F2=P[(S−I)b₃−k₃]=0。

用同一递推在原模块得到 a₃⁰,b₃⁰,κ₃，令 ρ=J_C E_C(Sk₃)。完整剩余条件为

F3=(S₀−I)κ₃−(I−X₀)ρ=0；
F4=4f₂a₃⁰−Tc((S₀−I)b₃⁰−ρ)=0；
F5=2Tc(a₃⁰)−4f₂a₃⁰+Hc((S₀−I)b₃⁰−ρ)=0。

这些是 full actual rows，原 η 及 known neutral identities 均按字面保留。

## 7. 一个已经应用的必要行与未解部分

在 p²-new module 上，F1 仍给 Pk₃=0，故 F2 化为 P(S−I)b₃=0。由于 S^N=−I、K=N+4，且 p 为奇数，

P(S−I)k₀=σP(S^(−K)−I)v=−σv。

因此新的第一必要行精确为

rσv+t P(S−I)(k₂−k₁)=0。                            (7.1)

它与旧 exchange 的单个 weighted-fiber convolution 不同：包含两个相反 A^t blocks 的完整 transfer。必须在 (3.1) 的实际输入像上求解，并同时检查 F3–F5。目前没有证明存在非零解，也没有证明不存在。

成本方面只已确认 Taylor 字段不扩大、固定 rational denominators 可显式追踪；新 conductor/rank、最终 first frequency、Euler bad-prime exact radii 及非cyclic cover capacity 全都须在真正取得 fixed loop 后重新核算。没有从 quadratic twist 的零 target period直接推出正预算。

## 阅读导航

[独立审读与准确范围](EULER_QUADRATIC_TWIST_NEUTRAL_IMAGE_AND_DIAGONAL_WORD_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#12-r33真实渐近受限排除与cofactor理想)。
