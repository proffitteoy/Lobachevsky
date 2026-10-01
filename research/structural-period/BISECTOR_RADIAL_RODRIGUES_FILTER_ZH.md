# 独立径向 Rodrigues filter：整系数、完整 moving-prime 消去和全M小量

2026-10-01。已独立审读通过。角向Q_n、原域K及原period Ξ全部沿用已审 BISECTOR_INDEPENDENT_RADIAL_BETA_ZH.md。本文不使用增长阶Hankel逆。给出一个真正整系数径向Rodrigues族、完整代数余项、全部有限处格、所有共轭的小量和原关系方向的非零选择。现有估计仍不赢范数；这里没有声称实际最小denominator ideal渐近。

## 1. 文献输入边界

阅读 Heimonen–Matala-aho–Väänänen, “An application of Jacobi type polynomials to irrationality measures”, Bull. Austral. Math. Soc. 50 (1994), 225–243, DOI 10.1017/S0004972700013691，特别§3和§4。其Jacobi Padé误差及系数content针对相应完整Beta/Markov积分；原triangle的径向上限是q(v)，不能直接替换为该文的积分或复制其prime集合。以下Rodrigues、tail、prime消去均对本族重新证明。

https://www.cambridge.org/core/services/aop-cambridge-core/content/view/249C98E58A8F5967C24F7999398BDBCE/S0004972700013691a.pdf/an-application-of-jacobi-type-polynomials-to-irrationality-measures.pdf

## 2. 精确period-one整系数族

令m=3n+1，1≤d≤m，定义

p_(m,d)(s)=s^(d−m)/d! · (d/ds)^d [s^m(s−1)^d]
 =Σ_(h=0)^d c_h s^h，
c_h=(−1)^(d−h) binom(d,h) binom(m+h,d)。 (R)

逐项微分即证第二式；m≥d保证右边多项式。所有c_h∈Z。s=1处Leibniz仅有对(s−1)^d微分d次的项，故p(1)=Σc_h=1。

设J_(n,h)=Ξ+A_(n,h)为已审独立径向族。定义

F_(n,d)(U)=Σ_(h=0)^d c_h J_(n,h)(U)=Ξ(U)+B_(n,d)(U)。

所以B=Σc_h A_(n,h)∈K，原period系数精确为1。

这里Jacobi参数是m−d，而非m。后者虽亦整系数和period-one，但在§4同一prime窗口保留双层，不能混同。

## 3. 完整余项与一个L_d-integral Beta correction

记q(v)=1−Vv(1−v)，R_0(v)为已审原P_n构成的polynomial，且v(1−v)|R_0。则完整余项是

B=−½ Σ_(h=0)^d c_h Σ_(j=1)^(m+h) j^−1∫₀¹q(v)^(j−1)dv
 −∫₀¹ (2v−1)² R_0(v)p_(m,d)(q(v))/[v(1−v)]dv。 (A)

没有遗漏angular remainder。

更紧凑的Beta接口如下。设t_h=Σ_(j=h+1)^d c_j、0≤h<d，并置

g_(m,d)(s)=Σ_(h=0)^(d−1) [t_h/(m+h+1)]s^h。

由已审实际径向增量，

F_(n,d)=J_(n,0)−β_n/4 · E_n[(s₀q+Us₂)g_(m,d)(q)]。 (B)

这里E_n是Beta(n+1/2,2n+1)的真实q=(U+Vx)/4平均，非替代moment。

有显式式子

g_(m,d)(s)=Σ_(j=0)^(d−1) binom(m+j,j)b_(d,j)(1−s)^j，
b_(d,j)=Σ_(k=j)^(d−1) (−1)^k binom(d,k+1)/(k+1)。 (G)

从而L_d g∈Z[s]，特别g(1)=b_(d,0)=H_d。

证明：p(s)=Σ_(j=0)^d (−1)^j binom(d,j)binom(m+j,j)(1−s)^j，由(R)的二项式变换或Rodrigues得出。又

(s∂_s+m+1)g=(1−p)/(1−s)。

在(1−s)^j基下，令系数为binom(m+j,j)b_j，则该微分方程化为

b_j−b_(j+1)=(−1)^j binom(d,j+1)/(j+1)，b_d=0，

恰给(G)。式(B)是整个原小量的恒等式；它不把den(βS)误当成den(B)。

## 4. 完整prime窗口的双层消去

令P_(m,d)=∏_(m<p≤m+d) p。对于充分大n，该窗口所有prime均大于固定坏prime，且p>d、p>2n、m+d<2p、p²>2(m+d)。

固定窗口prime p，k=p−m∈[1,d]。当h≥k时，m+h=p+(h−k)，其中0≤h−k<d<p。Lucas公式给

binom(m+h,d)≡binom(h−k,d)=0 mod p。

因此c_h≡0 mod p对所有h≥k成立，特别t_(k−1)=0 mod p。

逐项检查完整(A)：P_n系数在p处整，故angular remainder只有一个积分分母p层；第一项的双层只可能来自j=p，因为m+d<2p。它的系数正是Σ_(h≥k)c_h≡0 mod p，故也最多一层。此检查在每个𝔭|p成立，且不需要原top-residue B₁≠0，也不需要方向q的generic假设。

原完整格为D=2T L_(m+d)L_(2m+2d−1)。窗口内v_p(D)=2，故

[D/P_(m,d)] B_(n,d)(U)∈O_K。 (I)

对任意预先清掉固定有理分母的原方向q，(I)同样成立。此整数同时覆盖全部prime ideals，未引入任何未知Jacobi值或Hankel numerator的分母。它是完整clearing ideal，不冒称最小ideal。

若d/n→κ∈(0,3]，则PNT给

log Norm((D/P_(m,d)))=h_K(9+2κ)n+o(n)。

对比：若错误改用参数m，即系数(−1)^(d−h)binom(d,h)binom(m+d+h,d)，则h<k的系数mod p为0，而Σc=1，故threshold tail为1。单角时(A)的双层残数为−½(−UV)^((p−1)/2)，在全部good 𝔭|p非零。因此该不同参数族实际保留两层。

## 5. 全部共轭的严格小量范围

定义

C(κ)=κ log2+(3+κ)log(3+κ)−3log3−κlogκ。

(R)给Σ|c_h|≤2^d binom(m+d,d)，因此当d/n→κ时其log/n至多C(κ)+o(1)。注意C(κ)→0，当κ→0+。

原physical积分在所有h≥0都只是多乘r^(2h)≤1。原circle inverse Laplace bounds和原phase max给

|J_(n,h)(U)|≤n^O(1) λ₀(U)^n，

且该估计对h≥0一致：取原integrand的绝对值不会改变phase最大值；S_n系数只有已审min-circle exponential及polynomial因子。故

|F_(n,d)(U)|≤exp[(logλ₀(U)+C(κ)+o(1))n]。 (S)

对每个固定M，所有原角的λ₀(U)<1。可取一个固定正有理κ<3，使C(κ)<−log max_a λ₀(U_a)。在d=κn为整数的无限子列上，全部角、全部Galois embeddings的小量都指数趋0。式(A)的covariance给全部B共轭有界。

此处(S)是严格上界，不是signed asymptotic；未声称该Jacobi family有改善后的真实rate或角间rate separation。

## 6. 任意原关系方向的最终非零选择

固定非零原integer direction q，并在原反证假设Ξ_q=0下工作。已审原J_(n,0)(q)=A_n(q)最终非零。定义period-one形式

E_n(q)=F_(n,d)(q)，若B_(n,d)(q)≠0；
E_n(q)=[F_(n,d)(q)+J_(n,0)(q)]/2，若B_(n,d)(q)=0。

于是原反证假设下E_n最终非零；其所有角period coefficient仍为1。两分支均满足(S)型小量和全部代数共轭有界。

原D_n=2T L_m L_(2m−1)整除D/P_(m,d)：窗口内D_n最多一层，窗口外由LCM单调性。故

[2D/P_(m,d)] E_n(q)∈O_K

在Ξ_q=0下成立。非零选择只增加固定因子2，不重新引入窗口的双层，也没有隐藏的大系数或其他embedding成本。

## 7. 当前边界

这是原all-M协议中的一个不同的whole-family径向构造，并且其double-layer取消、原period、最终非零选择及全prime格在同一个对象上成立。但现有严格小量界只保证gain至少−logλ−C(κ)，而显示clearing成本是h_K(9+2κ)。这不提供范数矛盾。

下一缺口是本Rodrigues族剩余单层的真实取消及signed真实rate；不得把β-state的sharp常数、经典完整Beta Padé error、或小prime有限实验直接填到这两处。

## 阅读导航

[独立审读与准确范围](BISECTOR_RADIAL_RODRIGUES_FILTER_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。
