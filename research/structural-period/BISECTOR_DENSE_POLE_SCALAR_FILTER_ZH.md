# Dense integer poles：reciprocal period、固定阶整shift filter和实际prime非零

2026-10-01。已独立审读通过。已检查本项目primitive Hermite权重、cyclotomic inverse-remainder核及Brown balanced-pole报告；下面的对象是对称hypergeometric rational function的dense整数pole族，不是这些报告的原A或其state。主猜想仍未证明；本文建立闭合的原period和完整算术，不预先声称实处预算获胜。

## 1. 对称dense-pole有理函数

取N≥1、L≥4N、L≡0 mod2M。定义

R_(L,N)(t)=L!/(N!)⁴ ·[(t−N)_N(t+L+1)_N]²/(t)_(L+1)。

它是proper rational function，degree≤−1，且在每个t=1,…,N有double zero。其simple-pole decomposition为

R(t)=Σ_(j=0)^L a_j/(t+j)，
a_j=(−1)^j binom(L,j)binom(N+j,N)²binom(L−j+N,N)²∈Z。 (a)

Leven给a_(L−j)=a_j。令g=gcd_j |a_j|>0，bar a_j=a_j/g，bar R=R/g。以下在取任何resultant之前先除去这个真实公共content。

对|z|=1、z≠1，通常绝对收敛的series

E(z)=−Σ_(k≥1)z^k bar R'(k)
=Q(z)Li₂(z)−T(z)，
Q(z)=Σ_j bar a_j z^(−j)，
T(z)=Σ_j bar a_j z^(−j)Σ_(k=1)^j z^k/k²。 (E)

没有polynomial part、Abel差项或Li₁。

## 2. 所有原角的period coefficient都是非零实数

设A(z)=Σ_j a_j z^j，E_z=z∂_z。由(a)，

A(z)=(N!)^(−4)∏_(i=1)^N(E_z+i)²(L−E_z+i)²(1−z)^L。

每个E_z+i及L−E_z+i都保持degree L多项式的全部roots为正实数。证明可用

zP'(z)/P(z)=Σ_r z/(z−r)，

它在相邻正roots间严格递减；方程分别等于−i和L+i，给出interlacing roots。多重root的multiplicity降1，其余保持；degree不降，因为i>0。

因此

A(z)=(1−z)^(L−4N)B(z)，

B∈Z[z]、degree4N，全部roots正实且不为1。a的reciprocity给B reciprocal。故存在H∈Z[X]、degree2N，使

B(z)=z^(2N)H(z+z^−1)。

H的全部roots为r+r^−1>2，leading coefficient为正，因此

H(X)>0，−2≤X≤2。

content(A)=content(B)=content(H)=g，前两等式来自primitive monic因子及单位三角basis转换。置bar H=H/g∈Z[X]。

令s=(L−4N)/2、X_a=2cosθ_a、V_a=2−X_a。由于L≡0 mod2M，在z=ζ^a有

Q(ζ^a)=(-1)^s V_a^s bar H(X_a)=:mathcal Q(X_a)∈K\{0}。 (Q-real)

所以取(E)的imaginary part不会混入Li₂的real π²部分。已证明的是全部原角非零，不依赖generic specialization。

## 3. 全部原q的精确scalar filter

始终保留原ν_a=sinθ_a/sinθ₁以及原有理q。定义

E_a=Im E(ζ^a)/sinθ_a=mathcal Q(X_a)Ξ(θ_a)+B_a，
B_a=−Σ_j bar a_j Σ_(k=1)^j [sin((k−j)θ_a)/sinθ_a]/k²。

所有括号是O_K中的Chebyshev值，所以L_L² B_a∈O_K。

设Ψ_M(X)为X₁的首一实圆分最小多项式，degree h。mathcal Q modΨ_M没有零点，因此它在Z[X]/(Ψ_M)上的乘法矩阵有非零整数determinant。用adjugate可构造

P_(L,N)(X)∈Z[X]，degP<h，c_(L,N)∈Z_{>0}，
P mathcal Q≡c_(L,N) modΨ_M，
c_(L,N)=|Norm_(K/Q)(mathcal Q(X₁))|。

于是

mathcal E(q)=Σ_a q_aν_a P(X_a)E_a
=c_(L,N) Ξ_q+mathcal A(q)，
L_L² mathcal A(q)∈O_K。 (Scalar)

这是真正对同一原q的scalar action，不是把q暗换成另一个代数方向，也没有把数值Cl₂关系Galois共轭。P(S+S^−1)是对periodic coefficient sequence的固定阶integer shift filter；order仅依赖M，系数依赖L,N，其高度在下一节完整计入。

归一化后mathcal E/c=Ξ_q+mathcal A/c。明确整数c L_L²清掉整个代数余项。实际denominator ideal仍是

(c L_L²)/((L_L² mathcal A)+(c L_L²))，

包括c的所有new numerator primes，不能只保留L_L²。

## 4. Resultant和inverse coefficient没有免费

由(Q-real)，

c_(L,N)=Φ_M(1)^s Res(Ψ_M,bar H)，

其中后一个resultant是正整数，包含剩余的所有未知new primes。已知V^s是unit时仅去掉其finite-place成本，不能把inverse coefficients的其它embedding高度也删掉。

以下边界完全显式：

bar H(2)=L!/[(L−4N)!(N!)⁴g]，
0<bar H(2)≤bar H(X_a)≤bar H(−2)
≤2^(4N)binom(L/2+N,N)^4/g=:H_max。

首式由Euler operator的最高阶项在z=1取得；最后式用a_j绝对值求和及(j+i)(L−j+i)≤(L/2+i)²。

因此

Φ_M(1)^s bar H(2)^h≤c_(L,N)≤Φ_M(1)^s H_max^h。

固定的Lagrange basis或乘法矩阵给一个仅依赖M的有效常数C_M，使

max_i|[X^i]P|≤C_M max_a ∏_(b≠a)|mathcal Q(X_b)|
≤C_M Φ_M(1)^s V_min^(−s) H_max^(h−1)，
V_min=min_a V_a>0。

这同时覆盖全部inverse-filter coefficients；当需要实处范数时必须保留。本文没有把resultant上界冒称实际A的最小denominator。

## 5. 真正共同content的全部大prime公式

若p>sqrt(L+N)，则

v_p(g)=2，若p≤L且 (L modp)+2(N modp)≥2p−1；
v_p(g)=0，其余情形。 (Carry)

证明：p²超过所有factorial参数，故令a=N modp、b=L modp、x=j modp，可直接把v_p(a_j)写为

δ+2·1_(x+a≥p)+2·1_(b−x+pδ+a≥p)，
δ=1_(x>b)。

当p≤L，j覆盖全部residues x。对δ=0，存在value0当且仅当b≤2(p−a)−2；若不存在，取x=0可得value2。对δ=1，value1需要b≤2(p−a)−p−2，这与前面无value0条件不相容，所以minimum恰是0或2。若p>L，则j=N的三个binomial参数都<p（L≥4N），给unit coefficient。

特别p>2N总不贡献。对固定L/N→r≥4，small primes的log贡献为o(N)，因为g整除a₀=binom(L+N,N)²，其fixed-prime valuations仅O(log N)。因此PNT还给

logg/N→2∫₀² 1_({r/x}+2{1/x}≥2) dx。

边界是measure zero；x靠近0的部分先用θ(εN)控制再令ε→0。该content能从完整R、period coefficient和全部B_a同时除掉，已在§1做了，不只属于某个state。

## 6. 原全q的内生非零：outer prime变成cotangent basis

固定一个r≥4且2M|r，沿prime p≡−1 modr取L=p+1、N=(p+1)/r。Dirichlet定理保证无穷多个。忽略固定有限prime后p>2N、p²>L+N、p∤M(r+1)。

Lucas给a_j modp只可能在j=0,1,p,p+1非零，且

A(z)≡(N+1)²(1−z)(1−z^p) modp。

a_L≡(N+1)²≠0保证p∤g。又ζ^p=ζ^−1，因此

mathcal Q(X_a)≡[(N+1)²/g] V_a mod𝔭。

这在每个𝔭|p都是unit：V_a的prime只在固定Φ_M(1)上。故c_(L,N)也是p-unit。

完整B_a的p²残数只有k=p、j=p或p+1；前者的sine factor为0，后者为−1。因此

p² B_a≡(N+1)²/g mod𝔭，
p²[mathcal A(q)/c_(L,N)]
≡Σ_a q_aν_a/V_a=:S₀(q) mod𝔭。 (Residue)

没有遗漏inverse-filter/new-resultant的p层，因为刚才已证明c为p-unit。

关键是S₀(q)对每个原非零有理q都非零：

S₀(q)=[2sinθ₁]^−1 Σ_a q_a cot(πa/M)。

经典primitive cotangent values在Q上线性独立。也可直接用其代数conjugates的odd Dedekind determinant证明：对每个odd Dirichlet character χ modM，cotangent sum为(2M/π)L(1,χ)，非零；故矩阵可逆。这里合法共轭的是代数cotangent relation，不是待证Cl₂关系。相关primary背景可见Yang–Wang–Kanemitsu, Kyushu J. Math.77 (2023),237–254，§1关于composite modulus的Chowla cotangent independence及其Dedekind/Dirichlet框架，DOI10.2206/kyushujm.77.237。

排除固定非零有理数Norm(S₀(q))的分子、分母素因子后，(Residue)在每个𝔭|p都非零。p≡−1 modM在原实域完全分裂，故归一化完整余项在每个分支赋值恰为−2。

因此在原假设Ξ_q=0下，mathcal E(q)/c=mathcal A(q)/c在该无限子列本身非零，无需旧族fallback、无需generic q，也没有把weight-one定理误当weight-two独立性。

## 7. 当前剩余任务

本稿完成dense integer cutoff L、无π²污染的原period、所有角的非零Q、固定阶integer shift filter、primitive content、完整resultant账本及全q内生非零。尚未证明归一化误差与这些真实算术成本给出负净量。下一步必须计算同一对象的实处行为，并继续处理Res(Ψ_M,bar H)与完整A之间的真实gcd；不能再用“固定阶inverse”四字省掉resultant。

## 阅读导航

[独立审读与准确范围](BISECTOR_DENSE_POLE_SCALAR_FILTER_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#12-r33真实渐近受限排除与cofactor理想)。
