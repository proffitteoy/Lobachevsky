# Mixed forcing 的实际多生成元群与填点曲面

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。依赖 MIXED_NEUTRAL_RANK 的rank计算；新增几何证明已通过独立审定。只在指定嵌入的η_c=0假设下使用B_*。

## 0. 准确结论

旧T²仍固定B_*；旧目标parabolic一般已被破坏。真正可用群是

H_* =⟨ A=T², P=(1,0;C,1), γ ⟩，C=2J_new=4Nd³。

下面的显式圆盘排列给一个自由秩3、两cusps、两funnels的genus0群。填入两个合法cusps后得到annulus，而非直接一个disk。其universal disk上的t模板真实存在，且容量严格大于同一新J_new的旧两parabolic模板。这不比较旧小level的模板，也不提供完整CDT能量收益。特别§6证明该具体新群仍满足最近两punctures的TP上界。

## 1. 为什么不能保留旧C

所有G函数有q周期1，A_theta也有τ周期1，故A=T²固定所有V_j及B_*。

原C_old=U^(J_old)在S坐标u=−1/τ上作用u→u+2J_old。新B_*在η_c=0下有非零δ^(1/J_new)项，J_new=2Nd³。因此C_old固定B_*当且仅当其周期是J_new倍数；旧J_old=lcm(M,2)不满足。更重要的是C_old通常不固定新增level的forcing，故其误差不是同一个二坐标一次cocycle，不能强填两个R数。

具体误差由共同root-order J_new的精确S级数H_*(u)给出：
B_*(U^hτ)−B_*(τ)=H_*(u+2h)−H_*(u)。
其最小非恒定项乘上e( h/J_new )−1，在h=J_old时非零。

取h=J_new则整条S级数固定；其lower矩阵为U^(J_new)=(1,0;−C,1)，所以P及P⁻¹确实固定B_*。第三个γ由rank2精确消cocycle后固定。这里保留新P，没有把旧群偷加γ。

## 2. 显式Ford圆盘

沿用 N=4M、M<d<2M、L=2Nd、H=2d²、C=LH。令
m=1（若N<3d），m=2（若N>3d），
γ₀=A^(−m)γ。

N=3d不可能，因为(d,N)=1且d>1。γ₀也固定B_*，不改变Kummer character，并与A、P生成同一群。

取竖条−1<Reτ<1。P的两条isometric circles半径1/C，圆心为−1/C和1/C，在0相切。γ₀两圆的半径同为1/C，圆心为

x_−=−1/H−1/C，
x_+=N/d−1/H+1/C−2m。

它们都严格位于竖条内，并与前两圆、彼此及竖条边界严格分离。验证只需：N/d到相邻整数的距离至少1/d；1/H=1/(2d²)，1/C更小。特别x_−圆盘的右端为−1/H，而P左圆盘的左端为−2/C，且1/H>2/C。x_+与0、x_−、±1的相应间距至少1/d−1/H−2/C>2/C。

把四个半圆内部从竖条删除，分别由A、P、γ₀配对。每个Möbius变换把其source圆外侧映入target圆内侧，故disjoint-domain ping-pong给自由群的三个生成元；配对边与不相交的实轴区间构成完整基本域。有限顶点只有P两圆在0的切点；竖条两边在∞汇合，分别给P与A的parabolic cusp。其余间隔严格正，给geodesic funnels，没有新增parabolic循环。

实轴上的配对区间不交错：当x_+>0，P对位于γ₀两区间之间；当x_+<0，γ₀两区间同在P左侧。竖条配对在最外层。因此商面genus0。自由秩3、两cusps与Euler特征给两funnels（2g+p+f−1=3）。

## 3. 全部合法填点及t的lifts

H_*⊂Γ(2)，上半平面内t=λ/16无0、1/16、∞值。刚证商面只有∞、0两个cusps，其Γ(2) cusp类型分别是t=0、t=1/16；没有t=∞的内部cusp需要删去。

∞的primitive宽度为2，因为A已在群中且Γ(2)最小宽度为2。0的primitive宽度恰为C：P给上界，而B_*的primitive jet强迫任何更小parabolic周期不存在。故t在这两个填点的阶分别为1、J_new。

B_*在∞由q级数全纯，在0由η_c=0及完整Puiseux级数全纯，实际scalar不变性保证商面单值。填入二者后Y_*是genus0、两funnels的annulus；t在Y_*全纯，恰有一个simple零点和一个1/16点（后者order J_new），没有pole。

令π:D→Y_*为universal cover，基点取∞填点的一个lift。φ_*=t∘π是真实holomorphic disk模板。φ_*的0-lifts和1/16-lifts均无限，来自annulus deck群；各自阶均如上。不能把它们当只有一个lift。

## 4. 与同一新J的两parabolic模板严格比较

H₀=⟨A,P⟩。其填两cusps后的曲面Y₀是已审thin disk，模板φ₀满足|φ₀′(0)|>1。商映射H/H₀→H/H_*在这两个填点局部延拓，∞处宽度相同，所以导数非零。把它提升到D的universal cover得到f:D→D，f(0)=0，并有

φ₀=φ_*∘f。

f不是automorphism：φ₀只有一个零点，φ_*有无限个零点。Schwarz lemma因此严格给

|φ_*′(0)|>|φ₀′(0)|>1。

这是实际模板间的比较，不把一个容量上界冒称可达。它没有量化增幅，也不与原小J_old模板作比较。

Annulus的基本群由新增γ的类生成（填点杀掉A、P的循环）。其Kummer character为1−d² modJ_new，非零。所以全局J_new次root在universal disk上虽然存在，不同t=0 lifts上的root值不全为1。“所有非1根均省去”在此失败，但这不是TP所需的最弱条件。事实上最近±1两根仍省去，见§6；所以不能据此声称摆脱TP上界。

## 5. 系数域、共轭与积分链的边界

一个包含H_*、并使全部原与新增forcing逐项模性的安全congruence群为
Γ_eff={γ∈Γ(2): C_γ≡0 mod2nL，a_γ≡d_γ≡1 modL}。

L被4整除，所以theta特征在此平凡。它固定各个g_w及n²g_w(nτ)，也固定相应代数forcing系数；因此不必误说整个principal Γ(4nL)字段都已被H_*固定。可以选择实际Γ_eff的代数系数子域；其degree及整数basis仍需在CDT预算中计入。

所有代数forcing系数的Galois共轭也在此群模性范围内。但B_*的共轭函数未被证明具有同一γ核，且其它原η方向未被设零。不能把指定嵌入的填点模板自动用于全部archimedean places。

即使B_*在所有t=0 lifts均按t²消失，原函数U=B_*/t^s的第一积分也只是在universal disk全纯；其在不同zero lifts的值可能有annulus period差。迭代积分需要重新核这些值，不能沿用旧“唯一zero lift”论证。本文不将原长积分链免费移植到Y_*。

完整CDT证书仍缺：适用的全共轭模板、明确代数行数、全部地方分母成本、以及实际能量积分。单个scalar symmetry和严格容量增幅均不能替代它们。


## 6. 非零相位还不够：最近两punctures仍严格省去

置J=J_new=2Nd³。填点后的annulus基本群仅由γ生成，故所有φ_*的t=0 lifts上，规范root w=(1−16φ_*)^(1/J)的值恰在相位子群

{exp(2πik(1−d²)/J):k∈Z}。

但d奇、N=4M，所以

g=gcd(J,1−d²)=gcd(2N,1−d²)≥8。

因此ζ_J与ζ_J⁻¹均不在这个子群。令ψ=(1−w)/16，则φ_*=P_J∘ψ，且ψ全局省去y_±=(1−ζ_J^{±1})/16。注意这里是通过**全部lifts**推出真正的像域省点，不是只算指定坏分支。

于是已审两穿孔TP严格适用：

|φ_*′(0)|≤25π/32<e。

这与§4的严格增容相容：它只是从同一新J的旧thin容量进一步上升，仍未越过e。

结合MIXED_NEUTRAL_RANK已保证m₀=1，原显示的两half-column分母证书仍有率1；加同图整数行时已审能量基线要求S>1+u/m≥1（任何额外τ♯只增加门槛）。故这个具体新群与上述既有证书仍不能完成CDT矛盾。此处不排除未证明的更优分母矩阵、不同群或不同forcing。

更一般，在所用公共congruence群Γ_eff内，C_γ被4整除，而Γ(2)的character满足κ(γ)≡C_γ/2 mod2。故该整个congruence群的κ都是偶数。若继续只填base∞轨道及已核target轨道，且不额外引入其它t=0 cusp轨道，这些新增kernel元素仍不会让最近±1相位出现。这一结论不能推广到任意新增合法填点：另一个t=0 cusp轨道的规范root初值可能本来就是奇相位（Γ(4)全模曲线的两个sqrt(1−λ)符号已显示这种可能）。因此除了寻找odd-κ实际symmetry，还可真正核查是否能合法填入另一个zero-cusp轨道；必须计算该分支的period/log项，不能只用群包含关系排除。
