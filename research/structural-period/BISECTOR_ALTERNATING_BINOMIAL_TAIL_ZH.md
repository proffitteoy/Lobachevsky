# 同一移动素数消去族的交错尾：精确 Beta 表示及真实指数增长

2026-10-01。已独立审读通过，准确范围见配套审读。前置 BISECTOR_BINOMIAL_TAIL_CANCELLATION_ZH.md 的数学源保持冻结。本稿完成该具体 family 的交错版本，而非一般 signed-filter 不可能性定理。

## 1. 原对象、原 period 和有限处 saving 不变

先清固定有理分母，固定非零整数原方向q，整体变号使最高端点密度正。令lambda为其唯一最大率，J_n∼C lambda^n/n，C>0，1/16≤lambda<1。设

ceil((n+1)/2)≤d≤2n，d/n→delta∈[1/2,2]，
L=3n+1，N=3(n+d)+1，B=binom(N,L)。

现在取交错 tails

t_j=(−1)^j binom(N,L+3j)，0≤j<d，
c_0=1−t_0，c_j=t_(j−1)−t_j，c_d=t_(d−1)。

所有c_j仍整数、Σc_j=1。记

F_(n,d)=Σc_j J_(n+j)=Xi+u_(n,d)。

对B₁(q)≠0的方向，前置 exact step residue 和binomial factorial crossing完全不变，因为添符号不改变p整除性。故同一个全prime合法格

[D_(n+d)/∏_(2(n+d)<p≤3(n+d)+1,good)p]u_(n,d)∈O_K

仍成立，产生 h(n+d)+o(n+d) 的log norm节约。

## 2. 实际滤波 polynomial 的精确积分表达

令

T_(n,d)(x)=Σ_(j=0)^(d−1)(−1)^j binom(N,L+3j)x^j，
f_(n,d)(x)=T_(n,d)(x)/B。

对任意x≥0，令alpha遍历alpha³=−x的三个根。则严格有

f_(n,d)(x)=(L/3)Σ_(alpha³=−x)∫₀¹(1−t)^(L−1)(1+alpha t)^(3d)dt −(−x)^d/B。 (I)

证明：展开(1+alpha t)^(3d)。根平均在k不是3倍数时为0，在k=3j时等于(−x)^j。又

L·binom(3d,k)∫₀¹t^k(1−t)^(L−1)dt
=binom(N,L+k)/binom(N,L)。

所以积分给j=0,…,d，最后减去j=d项；该项binom(N,N)=1。公式在x=0也通过连续延拓直接成立，不需把立方根分支作为新的系数域。

## 3. 全实区间的统一界和最高端的局部极限

固定任意0<lambda<1，写s=x^(1/3)∈[0,lambda^(1/3)]。三个根为−s和 e^(±iπ/3)s。

对复根alpha=e^(±iπ/3)s及0≤t≤1，由d≤2n，

|(1−t)^(3n)(1+alpha t)^(3d)|
=[(1−t)|1+alpha t|^(d/n)]^(3n)
≤[(1−t)(1+st+s²t²)]^(3n)
≤[1−(1−s)t]^(3n)
≤exp(−3n(1−lambda^(1/3))t)。 (Dom)

第一步用|1+alpha t|≥1及d/n≤2。第二步展开得到1−(1−s)t−s(1−s)t²−s²t³。对实根−s，直接用|1−st|≤1和(1−t)≤e^(−t)，同样有(Dom)。

因此(I)在整个[0,lambda]上统一O(1)，减去的最后项也≤1/B。它是degree d−1的真正polynomial，不是只定义在带立方根的cover上。

在任何固定闭区间[a,lambda]、0<a<lambda上，以t=y/(3n)代换，(I)的积分部分由(Dom)支配；L/(3n)→1，并且

(1−y/(3n))^(3n)(1+alpha y/(3n))^(3d)
→exp[−(1−delta alpha)y]。

三个分支在该正区间均解析，Re(1−delta alpha)≥1−lambda^(1/3)>0。对任意固定阶x导数，微分被积式产生的是(n t)^j乘有界系数；在y变量中由固定polynomial(y) e^(−c y)支配（t=1或出现1+alpha t的分母可先把原多项式直接微分，或使用t≤1/2与其余指数小部分分割）。因此收敛在[a,lambda]的每个固定C^k范数中成立。减去的项(−x)^d/B及任意固定阶导数均指数趋零。

根平均给

f_(n,d)(x)→(1/3)Σ_(alpha³=−x)1/(1−delta alpha)
=1/(1+delta³x)。 (Limit)

最后等式是三个根的有限rational identity。这里不存在未控制的交错和相消。

## 4. 把n依赖滤波放回真实signed分布

前置已审稿给J_n=⟨T_q,x^n⟩，T_q是support⊂[0,lambda]的固定order≤2分布，且在lambda左侧有正解析非零密度w，w(lambda)>0。

取0<b<a<lambda，在[a,lambda]上使用该密度，将余下部分放入support⊂[0,a]的固定有限阶分布（可用smooth cutoff在b,a间衔接）。

由于§3的全区间sup界和degree≤d，Markov不等式给f_(n,d)的任意固定阶导数至多poly(n)。因此低support部分配对 x^n(x−1)f_(n,d) 至多poly(n) a^n，是相对于lambda^n/n指数小的。

最高端使用(Limit)的局部统一收敛与endpoint Laplace，得到

⟨T_q,x^n(x−1)f_(n,d)(x)⟩
∼[(lambda−1)/(1+delta³lambda)]J_n。

该系数严格负且非零。实际恒等式为

F_(n,d)=J_n+B⟨T_q,x^n(x−1)f_(n,d)(x)⟩。

由于B指数增长，第一项可忽略，最终得到

F_(n,d)∼−[(1−lambda)/(1+delta³lambda)]B J_n。 (Actual)

此结论针对实际signed分布；没有把它误认为全局正measure，也没有仅证明formal coefficient pointwise limit后直接交换极限。

## 5. 全参数失败的严格指数

由前置Stirling计算

lim (1/n)log B=3[(1+delta)log(1+delta)−delta logdelta]=F(delta)。

结合(Actual)，

lim (1/n)log|F_(n,d)|=F(delta)+loglambda
≥log(3^(9/2)/8)−log16>0。

所以交错版也最终为负并指数增长。两种尾符号确实都取消整段moving-prime双层，却都不满足小量条件。这是该具体binomial-tail构造的完整无限参数验收失败，不否定其它signed tails。

## 阅读导航

[独立审读与准确范围](BISECTOR_ALTERNATING_BINOMIAL_TAIL_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
