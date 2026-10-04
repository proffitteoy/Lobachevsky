# 二次 isogeny 塔的精确算术和几何入口

2026-10-03。本稿证明每一级的函数域、整数 germs、共同 Legendre 方程及 cusp ramification。type 的缩小同时伴随实际 degree、genus 与 analytic-domain 的变化；本文没有得到正的 CDT budget。

## 1 定义与一级恒等式

沿用共同曲线

r²=(1−x)(1+3x)，s²=(1+x)(1−3x)，w=rs，R=(1−x)r，

S=(1+x)s/[(1−x)r]，y=(1−S)/8，F=R A_C(x²)=A_E(y)。

所有根在 x=0 取值1。模参数满足 x=x(τ)、F=F(τ)=A_E(t_E(3τ))。令

z=(1−3x²−w)/2，h=(5−9x²+3w)/8，a=1−4y=(1+S)/2。

则精确地

x(2τ)=z，F(2τ)=aF(τ)，J₁=F(τ)/F(2τ)=a⁻¹，

r(z)=R a/[(1−z)h]，s(z)²=(1+z)(1−3z)。

其中 r(z) 已在 K₀=Q(x,r,s) 内；只需加入 s(z) 一个平方根。下面两个 polynomial/rational identities 在 w²=(1−x²)(1−9x²) 上成立：

D(x)a²=(1−z)³(1+3z)h²，

λ(z)=[(1−S)/(1+S)]²，λ(x)=16x³/D(x)。

第二式配合 [Landen 完全椭圆积分恒等式](https://dlmf.nist.gov/19.8.E12) 得 F(z)=aF(x)。`check_tower_algebra.py` 做精确 rational-function reduction，也直接验证下文的整个微分算子，而非只比有限系数。

## 2 一般递推与 all-prime type

记 m=2^k，x_k=x(2^kτ)，r_k=r(x_k)，s_k=s(x_k)，w_k=r_ks_k，y_k=y(x_k)，F_k=F(x_k)，并定义

x_{k+1}=(1−3x_k²−w_k)/2，

h_k=(5−9x_k²+3w_k)/8，a_k=1−4y_k，

r_{k+1}=(1−x_k)r_k a_k/[(1−x_{k+1})h_k]，

s_{k+1}²=(1+x_{k+1})(1−3x_{k+1})，

J_k=F/F_k=∏_{j=0}^{k−1} a_j⁻¹。

所有恒等式使用从 base germ 连续选定的根。x_k∈x^m Z[[x]]、首项系数1，J_k∈1+x Z[[x]]。

全素数整性证明不依赖有限检验：

x(q)=η₂²η₁₂⁴/(η₄⁴η₆²)=q·integer unit，

因此其 compositional inverse q(x) 属 xZ[[x]]，x_k=x(q(x)^m) 是整数 germ。F(q)=θ₃(6τ)²=η₆¹⁰/(η₃⁴η₁₂⁴) 是常数1的整数 q-series，故 F(q)/F(q^m) 及其 x-composition 均为整数 unit。原 source denominator theorem 与 integral composition 遂给出

U^(k)=J_k U4(x_k)=F[g₃(4mτ)]，

V^(k)=J_k V(x_k)=F[g₄(3mτ)]，

d_floor(n/(4m))² [x^n]U^(k) ∈ Z，

d_floor(n/(3m))² [x^n]V^(k) ∈ Z。

设 κ=ρ√3，ρ∈Q 为原有理关系假设，H^(k)=V^(k)−κU^(k)。其两个非代数列 H^(k)、θ_xH^(k) 均可用 d_floor(n/(3m))² 清分母；type 参数和是2/(3m)。一级是两列1/6，参数和1/3。固定数域系数只带固定分母，不改变指数 type。

## 3 所有级别仍使用同一个 Legendre operator

令 L₀=∂²+p(x)∂+q(x)，其中

p=(3x³−9x²−3x+1)/[x(x−1)(x+1)(3x−1)]，

q=36x(x+1)/[(x−1)²(3x−1)(3x+1)²]。

精确 identity 是对任意局部函数 f：

L₀[J_k f(x_k)]=J_k (x_k′)² (L₀f)(x_k)。

证明：J_kF(x_k)=F(x)，同时第二齐次 period 变成 J_k·(2^kτ)F(x_k)=2^kτF(x)，故 pullback/gauge 后两个齐次解不变，首一二阶算子相同。一级亦已用符号微分直接全阶核验。

因此

L₀H^(k)=J_k(x_k′)²[e(x_k)−κc₄(x_k)]。

新 source 是下面 K_k 内的代数函数；不能不加论证就把全部 Q(x)-differential rank 仍记为旧rank5。本文只固定两个非代数 type 列，具体代数 orbit-basis 的 rank 需按所用族计算。

## 4 函数域与实际 degree

设 N_k=24·2^k，Γ_k=Γ₀(N_k)∩kerχ₁₂。精确结论是

K_k=Q(x,r₀,s₀,…,r_k,s_k)=Q(X_{Γ_k})，

K_{k+1}=K_k(s_{k+1})， [K_{k+1}:K_k]=2，

[K_k:Q(x)]=2^{k+2}。

证明归纳如下。k=0 的 identification 已在共同曲线稿证明。递推给 x_{k+1},r_{k+1}∈K_k；新根 s_{k+1} 的模变换在 Γ_{k+1} 下平凡，故新域包含于该模曲线域。两群 index恰2。为证明 extension 没有退化，在 K_k 的选定0 cusp 使用宽 N_k：x_{k+1}=x(2^{k+1}τ) 到 X₀(12) 的0 cusp 的局部 degree 为 N_k/(12·2^{k+1})=1。x 在 X₀(12) 的该点是 uniformizer（x=1/3），所以 s_{k+1}²=(1+x_{k+1})(1−3x_{k+1}) 有奇数阶零。它不可能已是 K_k 的平方，故 degree为2，并与整个 Γ_{k+1} field 相等。

χ₁₂ 在 Γ₀(N_k) 非平凡：可取 bottom-right entry d=5，并选择 a 使5a≡1 mod N_k。另一方面，每个 cusp stabilizer 的 d≡1 mod12，因为其宽 W_N(c)=N/gcd(c²,N) 满足12|cW_N(c)。因此 χ₁₂ double cover 在所有 cusps 都不分歧；这些 groups 也没有 elliptic points，所以该 double cover 处处不分歧。

## 5 Genus 与每层 cusp ramification

令 n=k+3，并定义

C₂(n)=Σ_{j=0}^n φ(2^{min(j,n−j)})
 = 2^{(n+1)/2}（n奇），或3·2^{n/2−1}（n偶）。

Γ₀(3·2^n) 的 index是2N_k，cusp数2C₂(n)，没有 elliptic points。Riemann–Hurwitz 给

g(X₀(N_k))=1+4·2^k−C₂(n)，

g(K_k)=2g(X₀(N_k))−1=1+8·2^k−2C₂(n)。

| k | level | degree over Q(x) | genus | full cusp count |
|---:|---:|---:|---:|---:|
| 0 | 24 | 4 | 1 | 16 |
| 1 | 48 | 8 | 5 | 24 |
| 2 | 96 | 16 | 17 | 32 |
| 3 | 192 | 32 | 41 | 48 |
| 4 | 384 | 64 | 97 | 64 |

标准 index/cusp/genus 公式可对照 [Stein 的 dimension formulas](https://wstein.org/books/modform/modform/dimension_formulas.html)。这里的最终 genus 另由每层 branch count 交叉核验。

在 Γ₀(N_k) 的 denominator c|N_k cusp，每个 numerator class 有两个 χ₁₂ lifts，且宽仍为 W_N(c)。K_{k+1}→K_k 的 ramification 为2，当且仅当

2v₂(c)≤k+3；

其余cusps分成两个unramified points。每层共有2^{floor((k+3)/2)+2}个branch points，全是cusps。一级精确在 denominator c=1,2,3,6 的8个 full-curve points 分歧。

## 6 必须分开的两种 map

forgetful map π_k:K_k→K₀ 由同一τ定义，source map φ_k:K_k→K₀ 由τ↦mτ定义。二者 degree均为m，但 base/target ramification不同：

| map | base ∞ | selected target 0 |
|---|---:|---:|
| π_k | 1 | m |
| φ_k | m | 1 |

旧坐标 x 在 K_k 的base仍为一次参数；目标处 ord(x−1/3)=2m。源坐标 x_k 在目标 ord(x_k−1/3)=2。

对任意 reduced cusp a/c，设 g=gcd(m,c)，其 source image 是 (ma/g)/(c/g)，局部 ramification 精确为

e(φ_k)=g² W_{N_k}(c)/[m W₂₄(c/g)]。

χ₁₂ cover不改变这些widths。`TOWER_CUSPS_EXACT.json` 列出 k=0,…,6 的所有 denominator classes、multiplicities、widths、ramification及 gauge divisor orders。

## 7 获准的 target continuations

在原选定目标τ=0，J_k是holomorphic unit，值为m；原 G=κL 关系使H^(k)全纯。目标值为

H^(k)(0 cusp)=mπ²(ρ/9−1/16)。

此外，对于具体 canonical upper-half-plane continuation 到 τ=a/m（a∈Z），source mτ趋向整数a，而 T^a 将它带回已证明的 source0 germ。因此这些特定 cusp lifts 也可填。不能只由一个 geometric cusp 的名称推断任意其它 continuation 的 period cocycle 为零。

这里 J_k 无极点。F₀=η₆¹⁰/(η₃⁴η₁₂⁴) 是无 H 内零点的holomorphic weight1 form；F_k在这些 source0 lifts 的 cusp order为0，故 J_k cusp order非负。对 denominator c=2^j|m 的代表，J_k 的 order仅在 j=1 时为m，其余为0。特别地一级 H^(1) 真正把原 x=−1/3 上的一个指定 τ=1/2 lift 填掉；高一级又出现 denominator4 等指定 lifts。

对两列与algebraic source列，CDT若要求全纯，可共同乘常数项1的整数多项式以清除所选target的有限阶代数极点，不改变type。不能只写meromorphic就跳过该步骤。负sqrt3 embedding一般没有这些target cancellations，仍可单独取q-disk。

## 8 两-cusp pants 接口与 projection 边界

T=[[1,1],[0,1]]，U_N=[[1,0],[N,1]]。N=N_k>4 时 G_N=<T,U_N> 是两cusps与一个funnel的自由pants group；它包含于Γ_k。两个primitive stabilizers正好对应选定base∞与target0。

H^(k)在T下q-periodic。在U_N下，两source transformations分别是 [[1,0],[8,1]] 与 [[1,0],[6,1]]，其 Eichler affine terms是 Nτ·G/2 与 Nτ·L/2。因此原关系使H^(k)在U_N下严格不变。填这两个cusps后得到disk，合法映到K_k；它不命中其它未获准cusp lifts作为内点。负embedding可用q-disk且base derivative为1。

设填充后的正embedding base conformal radius为R_N，则该两map选择的平均base-radius项为(1/2)log R_N。本文未计算R_N或全部Nevanlinna energy，因而没有正budget结论。

[CDT §9，printed pp.153–154](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf) 明确证明：在对应的equivariant maps、germ descent与base完全分歧条件下，energy、log conformal radius及粗type按同一degree缩放，holonomy quotient不变；refined denominator data则可能不同。塔的type/m不能脱离这些条件单独计算收益。

具体地，原G₂₄ pants的完整pullback对应 G₂₄∩{b≡0 modm}，index=m，应检查上述projection接口。而G_N经source map的像是 <T^m,U₂₄>；m>1时它在G₂₄内是无限index的rank2 subgroup，并非那个完整finite pullback。因此两-cusp pants的R_N需要独立分析，既不能自动判正，也不能未经条件核对就套finite-cover相等式。

最后，当前最小型 algebraic-basis 加 H^(k) 的CDT族仍会受到同domain上更便宜的 log P₆(x_k) baseline 的支配。这限定现有算术使用方式，不否定已证明的塔、额外可填cusps与operator identities。

## 9 可重放证书

- `check_tower_algebra.py`：r_next、Landen参数、同一全阶微分算子
- `check_tower_series.py`：独立40阶、k=0,…,4整数germs及LCM checks；全阶全素数证明在第2节
- `check_tower_cusps.py`：exact cusp orders、degrees、genus、Riemann–Hurwitz，k=0,…,6
- 对应三个 `*_EXACT.json` 与 `*_OUTPUT.txt` 均为PASS
