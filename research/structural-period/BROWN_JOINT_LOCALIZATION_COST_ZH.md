# 全几何联合域的大定位强度主项与整数 column 证书的必要改进

2026-10-01。独立新稿，已独立审定通过，见 BROWN_JOINT_LOCALIZATION_COST_REVIEW_ZH.md；输入为同目录已审 signed matrix/full norm 构造及 CT_FIBER_GRID_LOCALIZATION 的circle估计。固定M及非零q，仍只在指定嵌入反设Ξ_q=0。本文不计算真实Γ或det polynomial coefficient ideal。

## 0. 结论范围

对原单项式module R^iV^(J+j)、J/D→κ，指定主嵌入几何域的真实Vandermonde率，在κ→∞时是

2κlog S_id + O_(M,q)(log(κ+2))，

其中S_id是该域上V的最大值。每个其它嵌入，如果使用已审CT联合域并在所有圆半径上优化，则相应下、上极限均为

2κlog max(S_σ,C_L)+O_(M,q)(log(κ+2))。                 (JointLaw)

这里没有预设D极限存在；陈述分别适用于liminf与limsup。CT支路如果其系数Ξ_σ恰为0，可以省去，该嵌入改用2κlogS_σ。同一结论不自动推广非圆轮廓。

全部S_σ≥π²/4>1。因此只靠持续增大κ来加强signed定号性、同时仍使用I_D≥1的整数column正规化，不能使这个完整Vandermonde全norm证书为负。要走这条大κ路径，必须得到真实fractional/content负成本或更精确的实际det消去；本结论不排除这两种改进，也不是整个Brown路线的no-go。

## 1. 真实几何image满足有限维容量所需的局部条件

每个原三角形的(R,V)映射在圆顶点经已审blow-up后延伸到紧实半代数域；其image是compact semialgebraic subset of R²。取内部极坐标，有

R=r²，V=4r^(2L)sin²(Lθ)/(1−r²)²。

其Jacobian在r>0、sin(2Lθ)≠0处非零。这些点在每个三角形内部稠密；所有blow-up边界值都是内部值的极限。因此image是fat，即等于其内部的闭包。有限个这样的image之并仍fat。

本文可用已审全norm界中的几何image包围域K_σ；若进一步删去signed推前密度的零集，最大V附近仍有唯一最高角的非零同号密度，所以下述最大值局部论证仍可保留。本文不在没有证明的地方假设整个推前密度处处非零。

一手输入：Pleśniak, Nearly optimal meshes in subanalytic sets, Numerical Algorithms 60 (2012), DOI 10.1007/s11075-012-9578-6，Corollary3及其后对Pawłucki–Pleśniak结果的说明：fat compact subanalytic sets是uniformly polynomially cuspidal（UPC）。原PDF https://link.springer.com/content/pdf/10.1007/s11075-012-9578-6.pdf ，印刷p547。这里使用的是该局部内尖条件，不是未核的任意set Bernstein–Markov结论。

## 2. 一般fat semialgebraic几何域的高κ lemma

设K⊂R² compact、fat、semialgebraic，V≥0，S=max_K V>0。考虑同一module R^i V^(J+j)。则其归一化容量的上下极限满足

2κlog S−C_Klog(κ+2)−C'_K
 ≤ liminf_D 2log t_(M_D)(K)/(DN)
 ≤ limsup_D 2log t_(M_D)(K)/(DN)
 ≤2κlog S+C''_K。                                    (RealLaw)

上界：逐column用 |R|≤max_K|R| 与V≤S，然后Hadamard；若R界小于1也可放大到1，常数与κ无关。

下界：取V=S的点z。UPC给一条从z进入K的多项式内尖弧，距补集至少ct^a，且距z为O(t)。故对每个足够小ε，有边长≥c'ε^a的R,V轴平行正方形contained in K，并且整个方形V≥S−Cε。缩小ε并把常数吸收，可令V≥S(1−ε)。

在这个方形内取tensor Fekete grid。普通两坐标Vandermonde给领先下界log(width_R·width_V/16)，V^J的共同节点权给2κlog(S(1−ε))。取ε=(κ+2)^−1，得到(RealLaw)。这并非固定某个矩形后把其V最大值误当S：矩形随κ靠近最大值，而其缩小成本仅O(logκ)。固定κ后先令D→∞，次序没有交换。

## 3. 圆轮廓联合域的线性主项

对K_σ∪K_CT(ρ)，Vandermonde至少等于任一子域的值。RealLaw与FIBER_GRID的全ρ统一下界分别给

≥2κlogS_σ−O(logκ)，
≥2κlogC_L−O(logκ)。

取较大者即JointLaw的下界，并允许ρ_D逐D优化。

反向，L>2选择ρ=2/(L−2)，联合域满足固定 |R|≤B_σ 和 |V|≤max(S_σ,C_L)。原basis的Hadamard给匹配线性上界。L=2选择ρ=κ+1，R界仅带O(logκ)，CT Vsup=4(1+1/(κ+1))²，其额外贡献仍O(1)。于是得到(JointLaw)。

注意未知Ξ_σ只在原复Gram表示的总变差常数中；固定M,q,κ、D→∞时贡献O(N)=o(DN)。本稿没有把Ξ_σ称为代数共轭，也没有从Ξ_id=0推出它为0。

## 4. 全M的S下界及整数column证书的精确限制

已审full-grid角端极限给

S_σ≥L²cot²(θ_*/2)，

其中θ_*为该嵌入非零几何支持中最小角。所有允许上半角均满足θ_*≤π−π/L。因此

S_σ≥L²tan²(π/(2L))≥π²/4>1。

原q非零且运输系数不为0；最大V的独占角不会被其它角完全取消。

令r=[K:Q]。若每个非指定嵌入均保留CT支路，则总analytic领先率随κ为

2κ[logS_id+Σ_(σ≠id)log max(S_σ,C_L)]+O_(M,q)(logκ)，

严格正。如果某些CT支路可省去，把对应max换成S_σ后仍严格正。

因此对所有足够大κ，任何采用这些真实support Vandermonde、总变差与整数column index I_D≥1的显示证书，都不能有负D³率。这里被限制的是这一证书：实际det可能小于Andréief的sup界，fractional Γ或det coefficient content也可能有负log成本。本稿绝不把I_D≥1搬给这些fractional正规化。

## 5. 未闭合处

本稿真正确定的是所有实/复几何域在大定位强度方向上的linear cost。当前缺口仍是同一q、同一A/B的actual content在该尺度的增长，或固定有限κ处足够强的真实capacity/actual determinant估计。不能因为largeκ不免费就宣布所有κ失败，也不能把指数式下界当成实际Norm辅助数的下界。
