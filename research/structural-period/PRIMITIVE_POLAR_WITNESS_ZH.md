# 规范Mellin插值与−1处的最高pole取消

2026-10-01。独立审定稿；见 [PRIMITIVE_POLAR_WITNESS_REVIEW_ZH.md](PRIMITIVE_POLAR_WITNESS_REVIEW_ZH.md)。本文只关闭一个具体检验：试图让ηF在n=−1的pole阶高于所有原F entries，从而得到饱和polar witness。结论不排除更精细Laurent线性组合、其它点或其它dual witness。

## 0. 同一对象与分支

M≠4，R=2r，d=2r+1。原圈偶矩阵

E_z(i,k)=∫_(b_i)^(b_(i+1)) u^(k−1/2)(4−u)^(z−1/2)|f̂(u)|^(2z)du，

采用正实量的实log定义所有复幂。Re z>−1/2时绝对收敛并holomorphic。ℓ^+是原固定角长列，s(z)=E_z^−1ℓ^+，在z=n≥0时恰为S_n系数。

实际最终偶齐次次数s固定；为避免与参数列混名，下文用s₀表示这个次数，m_z=dz+s₀/2。固定某一个原triangle内的完整真实chord lobe B=[a,b]⊂[0,1]；q在其内部严格小于1，且在整个B有正下界，只有原顶点0、1可能有q=1。H=κg²≥0，两个端点是相邻简单g根，采用H^z=exp(z log H)的正支。令

I_j(z)=∫_B H(v)^z v^j dv，0≤j≤e−2，e=deg g；
F_(j,k)(z)=I_j(z)s_k(z)。

triangle lobe插值定义为前稿同一径向F_(m_z)(q)的角积分，记J_B(z)。初先在Re z足够大成立，以下均取其唯一meromorphic延拓，不从整数值相同擅自选择延拓。

## 1. Dixon Γ式在非整数区间成立

Dixon–Anderson残数坐标的证明是正单纯形上的Dirichlet积分。它对全部complex参数Re α_i>0成立，而非仅对整数参数成立。将α₀=1/2、α_inner=2z+1、α_last=z+1/2代入，所有节点差取正实log，得到

D_+(z)=π√(BCΔ̂) Γ(2z+1)^(r+1) B^(2z)C^(3z)Δ̂^(2z)
/[Γ(z+1)Γ(dz+r+1)]。 (1.1)

所以这与E_z的真实holomorphic determinant在Re z>−1/2恒等，再meromorphically延拓。不存在只在整数成立却误用Gamma插值的步骤。

圈exact积分在同一收敛域端点为0，因此E_(z+1)=E_z A_+(z)、s(z+1)=B(z)s(z)也是这些规范插值的meromorphic恒等式。

## 2. tail关系确实提升为meromorphic恒等式

令r_(j,k)(z)∈K(z)，并假设Σr_(j,k)(n)F_(j,k)(n)=0对所有足够大整数n。乘D_+(n)、清掉r的分母后，每个Cramer cofactor是固定r重circle积分；再乘I_j，是一个固定紧支撑、可能有符号的measure μ_(j,k)的Mellin moment。所有n依赖仅在非负phase^n中，角长常数不变。

故得到Σp_(j,k)(n)〈μ_(j,k),t^n〉=0，p为多项式。若density采用dt规范，n对应distribution算子−(t∂_t+1)。令T为相应多项式differential组合，它紧支撑且有限阶。尾部全部moments为0，故t^N T=0、supp T⊂{0}；可用紧支撑distribution的多项式逼近或Fourier整函数证明。

当Re z大于T的阶数时，t^z在0有足够阶零jet，故〈T,t^z〉=0。由此原Mellin关系在一个右半平面恒等；各单变量simple-root积分及有限乘积均有规范meromorphic延拓，故关系处处meromorphically为0。

同一证明去掉ordinary I因子可用于s_k：若实际最终次数为s₀，则k>s₀/2时s_k(n)最终为0；其Cramer numerator的紧支撑Mellin表示迫使s_k(z)恒等于0。由s(z+1)=B(z)s(z)，两侧次数都不超过s₀。故degree-compatible的原triangle增量公式先在右半平面成立，再给出η(z)F(z)=J_B(z+1)−J_B(z)的同一meromorphic延拓。

关于Laurent列，必须保留relation的Taylor jets。令ε=z−z₀，取该点局部DVR中真实有理relation空间的饱和格。若统一清pole后F=ε^(−h)(F₀+εF₁+⋯)，F₀≠0，则每个regular relation r=r₀+εr₁+⋯只保证r₀F₀=0；较低列满足Σ_(i+j=k)r_iF_j=0，不能逐列声称r₀F_k=0。因此只有首个非零Laurent列自动正交于饱和relation格的特化。本文后续只使用这一最高列。以上提升不是把整数零点直接套identity theorem。

## 3. 圈系数在−1最多simple pole，最高列被Q₁杀掉

记ε=z+1。E_z的每个entry在−1至多simple pole：内节点的|f̂|^(2z)给简单Mellin极点；u=0没有n相关零，u=4的极点在半整数，不在−1。

(1.1)在−1的净pole阶是r−1。cofactor最多r阶，故s(z)最多simple pole。不能由det阶推residue matrix rank=r−1；例如r=1可以是rank1 pole块加另一个zero方向。

s(z)也不能全体至少一重零：若s=εs₁+…，则E_(−1),res s₁=ℓ^+。但E各行residue相加为0（内部节点两侧的奇Taylor系数抵消），而Σℓ_i^+=π≠0，矛盾。

所以存在p∈{0,1}及非零列P_*，使

s(z)=ε^(−p)(P_*+O(ε))。

由s(z+1)在z=−1holomorphic及

B(z)=V/(2ε)+holomorphic，V(P)=D(Z_P)，Q₁(P)=Af Z_P，

最高阶给V(P_*)=0。D在多项式上单射，因此

Z_(P_*)=0。 (3.1)

该结论不要求先证明s确有pole，也不假设V的rank。

## 4. ordinary单lobe entries确有simple pole

每个I_j(z)在−1至多simple pole。将所有e−1个相邻g根区间组成moment矩阵，采用同一正支，Dixon式为

D_g(z)=κ^(z(e−1)) Δ_g^(2z+1/2) Γ(2z+1)^e/Γ(e(2z+1))。

它在−1的pole阶恰e−1。矩阵大小也是e−1，而每entry最多simple pole，因此其residue matrix满rank。尤其每个lobe row至少一个I_j有simple pole。

结合P_*≠0，张量entries F_(j,k)=I_j s_k的最高pole阶精确为p+1，且其leading tensor列非零。 (4.1)

## 5. triangle row的double-pole functional通过Z_P因子化

径向函数F_(m_z)(q)=½∫₀^q t^(m_z)/(1−t)dt，在z=−1具有q无关的simple pole

F_(m_z)(q)=1/(2dε)+holomorphic part（0<q<1）。

其在q→1的剩余奇性至多−½log(1−q)。据此，任意固定偶polynomial P对应的triangle lobe row V_z(P)在−1最多double pole。

更精确，double-pole coefficient只经过原circle局部residues。理由：

- q无关的1/ε乘圈积分的simple pole；其端点residue为各f根上的Z_P值的线性组合
- 内部lobe端点q<1时，剩余radial振幅analytic，只可能再给simple pole
- unit-circle端点q=1的log项产生double pole，但其系数正是W^(−1)P dφ的线性Taylor/residue项
- φ=0处W^zP是φ^(2z)乘偶幂series，所需一次Taylor系数为0，所以那里无该double-pole项

在f根α处，直接计算

Res_(X=α) [P(X)dX/(A(X)^(3/2)f(X)²)]
=√A(α) Z_P(α)。 (5.1)

因此若Z_P=0，V_z(P)在−1至多simple pole。即使局部Taylor系数仅在ε=0为0，它与double-pole分母相乘也只剩simple pole；没有遗漏参数导数贡献。

## 6. 最高额外pole确被CRT取消

将s(z)=ε^(−p)(P_*+εP₁+…)代入J_B(z)=V_z(s(z))。由(3.1)和§5，V_z(P_*)最多simple pole；其它固定P_j最多double pole。因此

ord_pole J_B(z)≤p+1。

J_B(z+1)在z=−1附近初值参数0处有限，所以

ord_pole [J_B(z+1)−J_B(z)]≤p+1
= max_(j,k) ord_pole F_(j,k)(z)。 (6.1)

这对完整单lobe都成立；不依赖整数端点的无证analytic continuation，也不把Sn假设为regular。

因此“ηF在−1比所有F entries多一阶pole”的最直接witness，在本规范插值上不能成立。形式trace Ext的principal part非零与这个取消并不矛盾：前者是state上的rational splitting障碍，后者说明特定meromorphic period列能把额外最高阶压掉。

本稿只关闭该pole-order检验。仍可能存在同阶Laurent线性分离、其它pole点或其它饱和dual witness；也没有由此证明实际bad quotient中的Ext已经为零。
