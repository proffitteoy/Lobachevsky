# 同 conductor 的 even quadratic neutral orientation：保留原 η 的半秩选择

2026-10-01。已独立审读通过。本文仅覆盖 M=pM₀、p∤M₀、p≡1 mod4、奇 M₀≥3（故 M 为奇数）的 even quadratic p-sector；不覆盖 prime-only 原 conductor。给出实际 neutral companion、selected-field descent、forcing rank 选择与 p=5 的 shared-field 剩余行。尚无新 scalar fixed loop 或正 CDT 预算。

## 1. 文献与原关系协议

Berndt–Straub, *On a secant Dirichlet series and Eichler integrals of Eisenstein series*, https://arxiv.org/pdf/1406.2273 ，§§4–6 的 Eisenstein L-factorization/period parity 提供已知零 period 的出发点。有限 quadratic principal-series 的背景可参见 Garrett 的作者讲义 *Heisenberg groups over finite fields*, §7，https://www-users.cse.umn.edu/~garrett/m/repns/notes_2014-15/05_finite_heisenberg_ssw.pdf 。本文需要的有限 intertwiner 及其谱均直接证明。

原规范严格为 G=F−2F(2τ)，η=(1/2)L(2,a)，F 的 target 常数 −η、G 的 target 常数 +η。只允许原完整 η_c=0。下面所有新增 companion 的 target 常数都独立地恒等于零。

χ 是模 p 的 quadratic character，χ(−1)=1，gχ=Σ_tχ(t)e(t/p)，gχ²=p；以下取这个实际 Gauss sum 作为 √p 的规范。

原 odd c 在 CRT 的 χ_p 部分可写 χ(t)d(a)，其中 d 是 M₀ 上的 odd primitive direction。χ_p 投影是 rational operator

Pχ=(p−1)⁻¹Σ_(u∈F_p×)χ(u)U_u，

U_u 在 p 因子作 unit 重标、M₀ 因子不动。对 mixed c 只用 Pχc 来选择添加什么已知零-period 函数，绝不推断 η_(Pχc)=0。

因为 χ even，global oddness 必须由 M₀ 提供。若 M=p 为 prime，则 Pχc=0；该构造不能冒充 all-M 方案。

## 2. 同一个实际 finite forcing 模块中的两个 origin 通道

在 F_p²\{0} 的 χ-homogeneous coefficient 空间 Vχ 中，定义

α=Σ_(t≠0)χ(t)e_(t,0)，
β=Σ_(b≠0)χ(b)Σ_(a∈F_p)e_(a,b)。

Vχ 的维数为 p+1。X_p=[[1,−2],[0,1]]，所以 α、β 都 X_p-fixed，且是 Fix(X_p) 的基。计数内积为

||α||²=p−1，||β||²=p(p−1)，⟨α,β⟩=0。

令 P_p=p⁻¹ΣX_p^j，J_W=[[0,−1],[1,0]]。直接在 long affine orbit 上求平均得

P_p J_W α=β/p， P_p J_W β=α，
(P_p J_W P_p)²=p⁻¹I 在 Fix(X_p) 上。                (2.1)

因此 Fix(X_p) 与 J_W Fix(X_p) 两个子空间的 principal angles 均为 arccos(1/√p)，由 compressed Weyl operator 的 singular values 确定。α 与 β 本身仍然正交；这里不是说它们之间的夹角为上述数值。这也不同于前一 p²-new trace 模型中互相正交的两个 cusp fibers。

更精确，若 g=[[a,b],[c,d]]∈SL₂(F_p)，在 normalized α/√(p−1)、β/√(p(p−1)) 基上，压缩 P_p g P_p 为

c=0： χ(a) I；
c≠0： χ(c)/√p · [[0,1],[1,0]]。                    (2.2)

证明：c=0 保持 axis 与 affine 支撑，各自产生 χ(a)=χ(d)。c≠0 时同支撑的 character sum 为零；cross term 则为 (p−1)χ(c)。

## 3. determinant intertwiner 和真正的半秩选择

在 primitive vector coefficient 模型中定义有理矩阵

J₀(v,w)=χ(det(v,w))/(p−1)，
J=J₀/√p。

它与 SL₂(F_p) 作用交换，且

J₀α=β，J₀β=pα。

α 的群轨道张成 Vχ；因此 J₀²=pI、J²=I 在全 Vχ 成立。χ even 使 J self-adjoint。两个 eigenspaces Vχ⁺、Vχ⁻ 正交。

J 的 trace 为零，因为 kernel 对角线 det(v,v)=0（在 homogeneous quotient 中也可逐条 projective line 取基直接看出 diagonal 为零）。故

dim Vχ⁺=dim Vχ⁻=(p+1)/2。

α±β/√p=(I±J)α 分别只生成相应半维空间。等式 (2.2) 也直接证明两个生成的子模块正交；α 的 cyclicity 给出它们的和为全空间。

对 det(g)≠0 的矩阵，还必须保留

Jρ(g)=χ(det g)ρ(g)J。                              (3.1)

所以 odd/dyadic isogeny scale L 的 companion 必须带 χ(L)，不能不分 χ(2) 就把相同系数抄到 Fβ(2τ)。

## 4. 实际 weight-3 lattice normalization 与零 η

设 a₀(m)=Σ_a d_a(e(ma/M₀)−e(−ma/M₀))。在已审 A_(a,b) lattice normalization 下，取 E=Θ_q²F（由已审 E_p″=−4π²A_p 和 Θ_q=(2πi)⁻¹∂τ，严格有 Θ_q²E_p=A_p；这里两通道的 origin 常数项均为零，故 E_p=F_p 的相应组合）。α 通道的 normalized Eichler series 为

Fα,d=√p Σ_(m,n≥1) a₀(m)χ(m)q^(mn)/m²。

β 通道则严格为

Fβ,d=(1/p)Σ_(m,n≥1)a₀(pm)χ(n)q^(mn)/m²。           (4.1)

核算：Σ_a e(ma/p)=p·1_(p|m)，Σ_bχ(b)e(nb/p)=gχχ(n)。令 m=ph 后，对 n-lattice 用 primitive-character Lipschitz expansion，得到另一因子 gχ/p³。总因子 p·gχ²/p³=1/p，且 M₀ 标签变成 a₀(ph)。这也说明两个通道在同一个 conductor pM₀ 的实际 faithful module 中，而非辅助 p² 新块。

β 的 weight-3 Dirichlet series 为

p⁻¹L(s,a₀(p·))L(s−2,χ)。

因此其 target 常数精确为零，因为 L(0,χ)=0。其线性 cusp row 保留为

Cβ=(2πi/p)L(1,a₀(p·))L(−1,χ)，                     (4.2)

为已知 algebraic π² row。它不必自行为零。

## 5. 对已审全输入构造实际 neutral companion

预先选已审 all-directions Kubert 输入的辅助 odd integer q₀，与 M 互素，并满足 χ(q₀)=1。可以选择 q₀≡1 mod p；仍须支付真实 q₀ conductor/rank。令其 χ_p 部分的 τ 输入按已知 rational operators 展开为

Tχ=Σ_L Fα,d_L(Lτ)，

其中 L 只含原 dyadic scales 和 q₀ scales，所有 L 与 p 互素；rational coefficients 已吸收到 d_L。定义

Nχ=Σ_L χ(L) Fβ,d_L(Lτ)/√p。                        (5.1)

由 (3.1) 及实际二阶 dilation derivative，H Nχ 的 forcing 严格等于 J 作用于 H Tχ 的 forcing；不是只在 formal symbol 上相等。每个 (5.1) 项的 target 常数都为零，所以 η(Nχ)=0 独立成立。

q₀-pairs 的 coefficients 是 q₀F(Lτ)−F(q₀Lτ)。χ(q₀)=1 保证 companion 的线性 row 也按 q₀L−q₀L=0 精确相消。因此无需假设某个 projected η 或另一个 L-value 为零。

对原完整 base input f_base，构造

f_±=f_base±H Nχ。

其 target η 仍是原 η_c。χ_p forcing component 由 vχ 变成 (I±J)vχ，其他 p-character components 不变。J 与实际 X,S 及 mod4 sector 交换，故继承原 even-sector forcing 条件；已清除的原 infinity half-mode给出相同的 scalar cyclic infinity return。

这里没有从 forcing 投影直接推 scalar fixedness。对任何欲新增的 mixed word，仍须完整 F1–F5；只有旧 cyclic return 使用上述已经明确消掉的原 target/half-mode rows。

在该 χ-sector 原 cyclic module 是 Vχ⊗W_other 时，geometric forcing rank 从 (p+1)dim W_other 降为 (p+1)dim W_other/2。若原 c 含其他 sectors，总 rank 只降低这一部分，不能宣称整体减半。

## 6. 实际 selected Taylor field 的下降证明

不能仅因为 √p∈Q(ζ_M) 就说它属于原 selected field K_c。以下不需要这个假设。

原 q/Taylor 系数可通过 G=F−2F(2τ) 的 rational recursion 及 Lambert Möbius inversion 恢复全部原 a(n)，所以 K_c 含这些周期数据。K_c 是 cyclotomic field 的子域，因而是 abelian Galois field。Pχ 是 cyclotomic conjugations 的 rational combination，故 projected 数据

aχ(m)=√p·a₀(m)χ(m)

仍在 K_c。

对任意 m，选 CRT index m′≡pm mod M₀、m′≡1 mod p，则

aχ(m′)=√p·a₀(pm)。

于是 (4.1) 除以 √p 后的 coefficient data 为

a₀(pm)/(p√p)=aχ(m′)/p² ∈K_c。                      (6.1)

所以 (5.1) 每个 q coefficient 都在实际 K_c；H、nome/t 变换与各 rational coefficient operators 保持这一点。无需加入 √p 本身；例如 K_c 可能只是某个 quadratic product field。

固定 rational denominators p²、p−1、q₀−1 等仍须记录。该 descent 不证明 moving-good-prime lower rate 或所有 bad-prime exact radii保持，后者须对最终 f_± 单独核算。

## 7. 完整 residual 的作用与 rational σ 的限制

J 只作为 finite forcing intertwiner 使用。若 Rσ 表示某个 word 的任一完整 forcing row operator，则

Rσ(vχ±Jvχ)=(I±J)Rσ(vχ)。                            (7.1)

对于 σ∈Q（特别 σ=1,2,3）和 rational vχ，Rσ(vχ) 是 rational vector。若 (I±J)Rσ(vχ)=0，则 J₀Rσ(vχ)=∓√p Rσ(vχ)。左边 rational，所以 Rσ(vχ)=0。

因此半秩 neutral 选择不能凭空救活 rational σ 下一个原本非零的 forcing row。它仍可能改变 rank/cost 或原 low-log rows，但不能把这个必要条件限制删掉。

原 F3–F5 必须对真实输入 f_± 分别计算；不能把 J 当成原 Eichler extension 上的 commuting operator。若 full c 含多个 sectors，其所有 residual 都要保留；没有将 projected unknown η 分别置零。

## 8. p=5 的 genuinely shared-field 参数接口

p=5 时 χ(2)=−1。直接 trace 计算给

tr(X_p|Vχ^ε)=(1+εχ(2)√5)/2=(1−ε√5)/2。

因 dim=3，且 X_p 的阶为5，其 spectrum 是 {1,z,z⁻¹}，其中

ε=−1 对应 z=e(1/5)，ε=+1 对应 z=e(2/5)。

故选 σ=(5+ε√5)/2 时有实际局部恒等式

Fσ(X_p)=X_p²+(σ−2)X_p+I=σP_p。                     (8.1)

它不是完整 tensor 上的无条件替换。若 X=X_p⊗X_other，令 c=z+z⁻¹=2−σ，则正确恒等式是

Fσ(X)=σP_p⊗X_other²
 +(I⊗(X_other−I))[c X_p⊗X_other−I⊗(X_other+I)]。      (8.2)

因此其余奇 factor 的全部作用仍保留。

更具体，exchange 或 diagonal word 的 forcing polynomial 对 σ²−5σ+5 取余，写

Rσ(vχ)=A+σB，A,B 为 rational vectors。

使用 J₀²=5I，沿同号参数 σ=(5+ε√5)/2，完整投影 forcing row 消失当且仅当

2A+5B+J₀B=0。                                      (8.3)

证明：令 U=A+5B/2、V=εB/2，展开 (I+εJ)(U+√5V)；两个 rational coefficients 等价，得到 (8.3)。该式分别用于 F1、F2，不替代 F3–F5。

这是一个具体、有限、rational 的新剩余条件，且不由前一 rational-σ no-go 自动排除。尚未证明它对允许 d 有非零解。

## 9. Prime-only 与预算边界

M=p 时 global oddness 排除 even χ 通道。若改用 odd character，L(0,χ)一般非零，affine orientation 的 target 常数也一般非零；直接做 ± selection 会改变原 η 关系。这里不给该情形的 neutral 替代。

p=5 的 β=1/5 或2/5 具有 Euler kernel 自身的 bad-prime cost：单 kernel 为 5^(5/4)，complementary pair 为 5^(5/2)。这些是 kernel factors，尚未等同于最终输入的 exact local costs；因5已在 conductor内，不能套用旧的 parameter-prime-coprime-to-conductor半径证明。

尚无新 fixed loop，故也无新增 root 填点、capacity 数值或 CDT 正预算。本文提供的是同 conductor、原 η 保留、实际 selected-field 不扩大的一条 neutral rank-selection操作，以及具体 shared-field forcing 行 (8.3)。

## 阅读导航

[独立审读与准确范围](EULER_SAME_CONDUCTOR_EVEN_QUADRATIC_NEUTRAL_SELECTION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。
