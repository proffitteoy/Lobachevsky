# Higher zero multiplicity 的先行可行性检查

状态：探索性精确phase/预算检查，不是已证signed asymptotic，也不排除该族存在尚未发现的更好arithmetic isolation。m固定后才令N→∞；下述m→∞只是随后对明确phase functions取极限。

## 1. 保留Li₂目标的不同维数族

m≥2为偶数，L=2mN，取

R_(m,N)(t)=(2mN)!/(N!)^(2m) · [(t−N)_N(t+2mN+1)_N]^m/(t)_(2mN+1)。

目标仍为 −Σ z^kR′(k)，因此只含原Li₂ period与完整代数remainder。额外 derivative orders0,…,m−1仅用于建立algebraic companion columns，不能把相应Li₁,…,Li_m加入原待证关系。

critical degree依然−1；相应hypergeometric state rank是2m+1。按已审m2机制计 contiguous factors，经过实际center gauge z^(mN)后，determinant候选（由因子乘法可验证）为

[( (2m+2)N+2 )_(2m+2) / ((N+1)²(2mN+1)_(2m))]^(m²)。

其product的balanced factorial为

W_(m,N)=[((2m+2)N+1)!/((N!)²(2mN)!)]，
det product=W_(m,N)^(m²)，
w_m=lim logW_(m,N)/N=(2m+2)log(2m+2)−2m log(2m)。

本稿不把这个factor count替代成尚未写完的全m boundary/real-projection theorem；它仅用于避免在明显不利的预算上盲目generalize。

## 2. exact leading Stirling phase及uniform stationary-action expansion

t=Nx，忽略只影响N幂的Stirling factors，exact leading phase为

f_m(x)=2m log(2m)+(m+1)x logx−m(x−1)log(x−1)
 +m(x+2m+1)log(x+2m+1)−(m+1)(x+2m)log(x+2m)。

branches由右侧real x>1出发连续延拓。中心u=x+m，base β_m=2m log(2m)，则

f′_m=(m+1)log[(u−m)/(u+m)]+m log[(u+m+1)/(u−m−1)]。

在∞有convergent expansion

f′_m=A_m/u³+O_m(u^−5)，
A_m=2m(m+1)(2m+1)/3。

不存在随m增长而出现更高阶的消失：第一个非零项永远是cubic。令u=mv，

G_m(v)=[f_m(mv−m)−β_m]/m。

在远离[−1−1/m,1+1/m]的固定compact上，含任意固定阶derivatives都有

G_m(v)→G_∞(v)=2+v log[(v−1)/(v+1)]。

因为其derivative极限为 log[(v−1)/(v+1)]+2v/(v²−1)，且G_m(∞)=0。对|v|足够大，展开与余项可在全部m≥2上一致控制。

中心Fourier phase为 f_m(x)+iθu。stationary equation是f′_m+iθ=0。小θ>0时，右上branch

u_+=e^(iπ/6)(A_m/θ)^(1/3)(1+O(θ^(2/3)))

及下方纯虚branch

u_0=−i(A_m/θ)^(1/3)(1+O(θ^(2/3)))

的stationary-action实部分别为

β_m−(3/4)A_m^(1/3)θ^(2/3)+O(mθ^(4/3))，
β_m+(3/2)A_m^(1/3)θ^(2/3)+O(mθ^(4/3))。

这里小θ范围和O常数可以取m≥2一致：A_m/m³在固定正compact内，其余scaled expansion也一致。若这两支分别支配actual error与positive period coefficient，则候选normalized gain为

g_(m,θ)=(9/4)A_m^(1/3)θ^(2/3)+O(mθ^(4/3))
=3(3/4)^(2/3)mθ^(2/3)+O(θ^(2/3)+mθ^(4/3))。

严禁省略上面的“若”：本稿证明的是stationary points/action expansion，没有证明全contour deformation、所有其他saddles压制、signed pair noncancellation，也没有将其直接作为actual error theorem。它足以指出增加m没有隐藏的m²级local saddle gain。

对lower imaginary branch，m→∞的极限还可明确参数化：v=−iy，

θ=2[arctan(1/y)−y/(1+y²)]，
G_∞(v)+iθv=2/(1+y²)，0<θ<π。

因此该positive branch的修正也只为O(m)，而不是O(m³)。

## 3. 现成certificate的代价对比

目标derivative order1的每个完整remainder仍有固定m、M常数乘L_(2mN)² clearing，显示log成本为4mN。即使暂时完全免收period isolation和其余embedding增长，这一existing-clearing norm certificate仍需支付4hmN，而小原角θ₁=2π/M的候选gain仅为O(mM^−2/3)N。增加m不会改变这个比值的方向。

若通过全(2m+1)-state fundamental matrix的cofactors做scalar isolation，higher remainder columns的清分母为两列L、两列L²、…、两列L^m。因此determinant clearing中有L^(m(m+1))，显示log代价

2m²(m+1)N。

balanced factorial另贡献m²w_mN=O(m²logm)N。primitive common content至多由endpoint binomial给

logg_(m,N)/N≤m[(2m+1)log(2m+1)−2m log(2m)]=O(m logm)，

所以除去整个fundamental matrix的g^(2m+1)至多影响O(m²logm)N，不能从这个粗cofactor certificate里消掉leading2m³N成本。用同一cofactor方法盲目增维，预算反而恶化。

## 4. 精确结论与下一机制边界

目前没有依据把这个higher-m family称为可赢的all-M构造。已知clearing/cofactor certificate对m的增长不利；即使有利的stationary branches最终得到全signed证明，它们的linear-in-m收益也不会自动战胜上述certificate。

这不是actual-denominator no-go：真实scalar numerator与LCM/period coefficients可能有尚未证明的额外cancellation；也没有排除其它height-optimal rows。要继续该族，必须先找到能在完整同-q inequality中实质消去相应LCM/cofactor成本的arithmetic identity，而不能仅重写更多higher-polylog bookkeeping或优化一个stationary constant。否则应更换机制。

## 阅读导航

[独立审读与准确范围](BISECTOR_HIGHER_MULTIPLICITY_FEASIBILITY_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
