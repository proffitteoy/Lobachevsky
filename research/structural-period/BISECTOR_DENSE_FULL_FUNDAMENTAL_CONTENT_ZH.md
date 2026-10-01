# 完整五状态 fundamental matrix、所有素数的 Plücker content 界与 scalar norm 检查

状态：已独立审读通过。依赖已审 BISECTOR_DENSE_ZERO_START_PLUCKER_ZH.md、BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_ZH.md、BISECTOR_DENSE_FIVE_STATE_TRANSFER_ZH.md。这里补上真实 solutions 与 denominator bounds，不只从 determinant 推 entries。主 conjecture 仍未证明。

## 1. 新增 simple-pole state，但原目标 period 不变

沿用 R_[j],N=(t+2N)^jR_N，j=0,…,4，完整 double-pole derivative sum E=Q Li₂+B。再定义 canonical Abel simple-pole sum

F_[j],N(z)=Abel Σ_(k≥1)z^k R_[j],N(k)=Q_[j],N(z)Li₁(z)+C_[j],N(z)，

其中完整代数余项是

C_[j],N(z)=−Σ_(h=0)^(4N) a_[j],h z^(−h) Σ_(k=1)^h z^k/k
 + Abel Σ_(k≥1)z^k P_[j],N(k)。

P是 monic division 得到的 integer polynomial，degree≤3。故 polynomial tail只用 Li_0,…,Li_(−3)，分母最高(1−z)^4。simple-pole proper part是条件收敛/Abel可求值的标准Li₁ tail，不被删除。

同一个24-move transfer作用于F：对shift certificate只需S(1)=0，前置已证明的S′(1)=0来自double zero，特别也保证S(1)=0；N0两个起始steps已逐项验证。Abel shift余项趋于0的证明与derivative case相同。因此F、Q以及C都由同一actual matrix传递。

在z=ζ^a、δ=z−z^−1上，施加z^(2N) gauge及S=diag(1,δ^−1,1,δ^−1,1)。记得到的complex C、B列为c_N、b_N，real period coefficient列为W_N^col（避免与下文 factorial W_N混淆）。前置real transfer T_N^R∈Mat_5(K)于是同时传递c_N,b_N及其conjugates。

定义完整real fundamental matrix

Y_N=[ W_N^col, Re(c_N), ℓ(c_N), Re(b_N), ℓ(b_N) ]，
ℓ(x)=(x−conj x)/δ。

最后一列D_N^col=ℓ(b_N)正是五个原 Ξ auxiliaries的完整代数余项。其余logarithmic columns只作algebraic bookkeeping：由显示的finite sums定义，不把Li₁值或新的logarithmic关系加进原假设。

## 2. 实际初值与精确 determinant

令V=2−z−z^−1∈(0,4)。N0的Y_0为

row0: (1,0,0,0,0)
row1: (0,1/(2V),1/[V(4−V)],0,0)
row2: (0,−1/V,0,1/2,−1/V)
row3: (0,−1/V²,0,0,−4/[V²(4−V)])
row4: (0,(6−V)/V²,0,0,6/V²)。

直接展开给 detY_0=1/[V⁴(4−V)²]，所以每个原primitive角都可逆。由完整transfer，Y_N=T_(N−1)^R⋯T_0^R Y_0。

令 factorial integer

W_N=(6N+1)!/[(N!)²(4N)!]。

则精确有

detY_N=W_N⁴/[V⁴(4−V)²]。 (FundDet)

这是实际五个algebraic columns的determinant，不是尚未找到solutions的abstract Casoratian。

## 3. 完整 column clearing 与 product entries

令c=Φ_M(1)，c′=Φ_(M/gcd(M,2))(1)，固定integer C_M=2c⁴(c′)²，L=L_(4N)。原rational q若需要先乘固定integer清分母；本节列本身不含q。

每个embedding下都成立

W_N^col∈O_K^5，
C_M L·Re(c_N), C_M L·ℓ(c_N)∈O_K^5，
C_M L²·Re(b_N), C_M L²·ℓ(b_N)∈O_K^5。 (Columns)

理由分别是harmonic cutoff、integer polynomial part、(1−ζ)最高四次、δ最高二次，以及Re的固定factor2。所有conductor primes均在C_M里；所有其它primes的层数由L而非factorial product清除。

因此Y_N与Y_0的真实关系给整个forward product一个 C′_M L² clearing，C′_M是仅依赖M的固定integer。逆矩阵的cofactors最多取两列L和两列L²，所以至多L⁶。用(FundDet)，inverse product有 C″_M W_N⁴ L⁶ clearing。这是actual entries的证明，不能仅由balanced determinant猜得。

Archimedean同样只有linear exponential界。每个residue满足

|a_(N,j)|≤binom(4N,2N)binom(3N,N)^4，

因为 binom(N+j,N) 与 binom(5N−j,N) 的乘积是对称log-concave、在j=2N达最大，而 binom(4N,j) 也在j=2N达最大；两个单独的前述binomial factors本身是相反方向的monotone函数。finite harmonic sums、四阶moments与constant-degree polynomial tails只增加N的固定幂（以及固定M常数）。所以所有σ下

max |σ(Y_N)_(i,j)| ≤ poly_M(N) exp(αN)，
α=12log3−4log2=2w，w=6log6−4log4=6log3−2log2=5.20537937089…。

故actual forward product的同样上界为exp(2wN+o(N))；inverse product由adjugate和(FundDet)给exp(4wN+o(N))。不宣称这些粗界sharp。

## 4. 实际 pair 的 all-prime ideal bounds

选取实际原-period coefficient W_N^col与最后一列D_N^col，设十个minors为Δ_(i,j)。它们均被C_M L²清成integers。记

J_N=( C_M L² Δ_(i,j) : i<j )⊂O_K。

把Y_N按(1,C_ML,C_ML,C_ML²,C_ML²)逐列清成integral matrix Z_N。所选pair的minors恰为C_ML²Δ，所以其ideal J_N divides(detZ_N)。而

detZ_N=C_M⁴ L⁶ W_N⁴/[V⁴(4−V)²]。

V、4−V是algebraic integers，故得到完整actual bound

J_N | (C_M⁴ L⁶ W_N⁴)。 (IdealBound)

对p不在固定conductor/2支持内，以v_𝔭(p)=e_𝔭，ℓ_p=floor(log_p(4N))，d_𝔭=min_(i<j)v_𝔭(Δ_(i,j))，等价的unscaled bounds为

−2e_𝔭ℓ_p ≤ d_𝔭 ≤ 4e_𝔭 v_p(W_N)+4e_𝔭ℓ_p。

固定primes则按显示C_M、V、4−V保留其常数valuation。balanced factorial使v_p(W_N)=O(log_pN)，而不是O(N/p)的未抵消累计。取norm有

log Norm J_N ≤ h(4w+24)N+o(N)
=h·44.8215174836…N+o(N)。

它是共同cleared-minor ideal的divisibility upper bound，并不等于一个精确Bezout solution的height。

## 5. primitive normalization必须在五列同时进行

令g_N=gcd_j a_(N,j)，前置已审有log g_N/N→γ=1.09177456754…。由于R_N/g_N的全部residues是integers，它的proper numerator也是integer polynomial；乘(t+2N)^j再做monic division仍给integer polynomial part。因此同一(Columns) clearing适用于barY_N=Y_N/g_N。

此时

det barY_N=W_N⁴/[g_N⁵ V⁴(4−V)²]，
barΔ_(i,j)=Δ_(i,j)/g_N²。

不能只在pair上减去g_N²而忘记其余三列也被primitive化。重做同一个integral determinant展开，得

barJ_N | (C_M⁴ L⁶ W_N⁴/g_N⁵)。 (PrimitiveBound)

右边显示的rational number实际为integer：它等于integral determinant det(barZ_N)乘algebraic integers V⁴(4−V)²，且属于Q。因此这里是合法principal integral ideal，不是未清分母的formal ratio。

常数为

4w−5γ=15.36264464585…，
log Norm barJ_N ≤ h(4w−5γ+24)N+o(N)
=h·39.36264464585…N+o(N)。

primitive entries的粗Archimedean rate为2w−γ=9.31898417424…。这些是explicit线性界，数值仍很大。

## 6. 一个完整同-q scalar norm测试，结果为neutral

不能把可逆Y_N当成免费scalar isolation。设r_0、r_4是Y_N^−1的第一行与最后一行。由column定义，r_0W=1,r_0D=0,r_4W=0,r_4D=1。

取合法K-row

b_N(X)=r_0+(V W_N⁴)^−1 r_4。

对五个真实原 Ξ auxiliaries组成的列 E_real=W Ξ+D，有exact identity

b_N E_real=Ξ(θ_a)+1/(V_a W_N⁴)。

用同一个原rational q与ν权重求和，得到

Ξ_q+S₀(q)/W_N⁴，S₀(q)=Σq_aν_a/V_a≠0。

所以在原假设Ξ_q=0下，它确实是非零的all-M infinite auxiliary。但完整norm预算恰好不赢：固定S₀(q)的实际denominator ideal只有固定primes，故S₀(q)/W_N⁴的actual denominator norm是

exp(4h w N+o(N))，

而全部embeddings的绝对值product为|Norm S₀(q)|/W_N^(4h)。清分母之后的nonzero norm在固定正上下界之间，不能趋于0。固定numerator primes的gcd只改变O(1)，没有漏掉一个可获胜的指数saving。

这个测试不排除其它更好选择的rows；它明确排除了“已找到fundamental inverse，所以scalar-q norm已经赢”的推论。若使用更粗的cofactor/LCM clearing，预算只会更差。

## 7. 仍然缺少什么

现有结论已经是实际完整pair的all-prime linear content界与actual entry bounds，补上了仅有determinant时的缺口。它还没有给出兼顾所有原q、所有embeddings、目标小误差和global coefficient height的优良scalar isolation。也未sharp计算某个最终scalar auxiliary或旧Hankel cofactor的denominator ideal。主无限定理仍待进一步机制。

## 阅读导航

[独立审读与准确范围](BISECTOR_DENSE_FULL_FUNDAMENTAL_CONTENT_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
