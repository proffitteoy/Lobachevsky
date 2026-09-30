# 全参数二列 rank witness：非稀疏的 period-neutral 混合与真实 scalar escape

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。依赖已审 REPORT、RATIONAL_DESCENT 的公式；本文为新增自足推导，已通过独立审定。旧文均未改。

## 0. 结论

对每个M≥3及原有理方向c，可显式加入三个已知distribution零period辅助，其中两个的blind-cocycle评估矩阵行列式严格非零，第三个已在该cocycle核。于是能用有理系数精确消去同一个blind元素的两个cocycle坐标，同时保留原η_c，并保证所得函数有非零q首项及非零primitive目标jet。

这不是用λ=1把整个原G替换成一个G(nτ)：最终函数q首项非零，包含原尺度和d²尺度的真实混合。所得新forcing在原t=λ(τ)/16坐标下确有非零Kummer相位的scalar symmetry。它尚未构造CDT可用曲面的全部filled lifts，也未证明容量或能量净收益。

重要成本：新函数共同分母主率仍为1，不是1/d²；Taylor字段增为Q(ζ_{8Md})，安全principal level增至32Md³。

## 1. 全参数对象

取Bertrand素数 M<d<2M。令

N=4M，L=2Nd=8Md，H=2d²，n=d²，C=LH=4Nd³。

于是N>2d，d为奇素数且(d,N)=1。设

γ=(a,b;C,D)=(1−L+L²,2N²;C,1+L)，
s=N mod d∈{1,…,d−1}，t=2N mod d∈{1,…,d−1}，
j₁=floor(N/d)，j₂=floor(2N/d)。

j₁∈{2,3}，j₂∈{4,5,6,7}。γ∈Γ(N)，其整数Kummer exponent为κ(γ)=1−d²（前稿blind word给出）。

令 w_j=ζ_L^j，U_j=G_{w_j}(nτ)−G_{w_j}(τ)。定义

V_j=U_{j+1}−2U_j+U_{j−1}。

每个U、V都由无条件distribution关系构成，η均为0；V₁中U₀=0。

## 2. 适用群及评估坐标

原Mellin公式实际只需要：root-order m|C、C/m为偶数、a≡D≡1 modm；b不参与Mellin计算。对E_z−8E_z(2τ)，该群也是实际forcing模群：γ∈Γ₁(m)，且( a,2b;C/2,D )∈Γ₁(m)，由Bol identity仍得到同一一次cocycle。故已审推导原样适用于Γ₁(m)∩Γ₀(2m)，不要求principal Γ(4m)。

在这里m=L，γ满足C/L=H偶、a≡D≡1 modL。γ^(n)=(a,nb;C/n,D)的C/n=2L，也满足同条件；它未必在Γ(4L)，这点不能偷用。

以一对R为坐标：Qγ(τ)=R_C(a)(Cτ+D)+R_C(D)。此坐标到一次多项式的线性变换可逆。对U_j的评估列是

(R_{2L,j}(a)−R_{C,j}(a), R_{2L,j}(D)−R_{C,j}(D))。

R_{C,j}表示root w_j 的单方向有限和。V_j对应上述列对j的二阶差分。

## 3. 精确的二列矩阵

记 A=H−2ds−1，B=2(dt+1)。则

col(V_{j₁})=−4/C·(1,A)，
col(V_{j₂})=−4/C·(H−2,B)，
col(V₁)=(0,0)。                                    (3.1)

所以

W=−4/C [[1,H−2],[A,B]]，
detW=16/C²·Δ，Δ=B−(H−2)A<0。                       (3.2)

严格负号不靠样本：A≥2d−1，B≤2d(d−1)+2，而
(H−2)(2d−1)>2d(d−1)+2（d≥3）。

以下给完整DFT推导。

## 4. 二阶差分把长Dedekind和局部化

对root w_j，在RATIONAL_DESCENT的规范写

T_k=(-1)^k B̄₁(e k/C)，e≡a⁻¹ modC。

B₂的分段二次式直接给

R_{C,j}(a)=(2j/L)Σ_{k=1}^{C−1}T_k(2k/C−1)
 +(4/C)Σ_{k=1}^{jH−1}T_k(jH−k)，0≤j≤L/2。

故

Δ_j²R=(4/C)Σ_{r=-H+1}^{H−1}(H−|r|)T_{jH+r}。        (4.1)

这只剩局部三角权重，且三角权重对交错常数和交错一次函数的和均为0。

本blind参数下，R_C(a)用e=D=L+1，而R_C(D)用e=a=L²−L+1。写N=dq+s，则两个e/C模整数分别为

1/H+1/C，p/H+1/C，p=2ds−1。

p与H互素且奇。令k=1,2，j=floor(kN/d)，t_k=kN mod d。对(4.1)中的r，分数部分的自变量为

(p r+k)/H +(r−2dt_k)/C，                            (4.2)

另加一个整数；p=1亦同。

因为N>2d，有|(r−2dt_k)/C|<1/H，故除 p r+k≡0 modH 的位置外无跨整数修正。令r₀为−kp⁻¹ modH的1,…,H−1代表。两个边界位置为r₀和r₀−H。

p=1时，r₀=H−k；
p=2ds−1时，由p⁻¹≡−2ds−1 modH，r₀=2dt_k+k。

两者均满足r₀>2dt_k，而r₀−H<2dt_k。因此只在r₀−H处发生向下跨界，增加1的fractional-part修正。该点权重为r₀，奇偶为k。

基准周期H的三角和等于H倍一周期和；乘p保持奇偶，故它为−(-1)^kH/2。线性误差项被三角交错和消掉。于是实际三角和为

S(1,k)=(-1)^k(H/2−k)，
S(p,k)=(-1)^k(2dt_k+k−H/2)。                        (4.3)

R_C两个坐标的二阶差分分别是4S(1,k)/C、4S(p,k)/C。

另一方面C'=2L，a≡D≡1+L mod2L，且(1+L)⁻¹≡1+L。对上述j以及j=1，直接取三个权重(1,2,1)给

Δ_j²R_{2L}(a)=Δ_j²R_{2L}(D)=−2/L=−2H/C。

与(4.3)相减即得(3.1)前两列。对j=1，因2H<L，所有1≤k≤2H−1的误差k/C<1/H；仅有整数点向上微移，原三角和均为−H/2，两尺度二阶差分恰相等，所以col(V₁)=0。至此(3.1)完全证明，没有有限d或M扫描。

## 5. 有理系数的显式解

令原方向在γ处的两R坐标为v=(v₁,v₂)∈Q²。设

λ₁=C/(4Δ)[Bv₁−(H−2)v₂]，
λ₂=C/(4Δ)[−Av₁+v₂]。

则W(λ₁,λ₂)^t=−v。对任意λ₀∈Q，

G_*=G_c+λ₁V_{j₁}+λ₂V_{j₂}+λ₀V₁

具有原η_c，且Q_{*,γ}=0。因此η_c=0时，B_*=A_theta(τ)G_*(τ)满足B_*(γτ)=B_*(τ)。theta规范合法，因为γ∈Γ(4M)⊂Γ(4)，而没有将A(τ)换成A(nτ)。

## 6. 明确确保非稀疏与primitive jet

令θ=2π/L。V_j的q首项为4i sin(jθ)(1−cosθ)，尤其V₁首项非零。取一个整数λ₀满足

λ₀>1+|λ₁|+|α_c(1)|/[4sinθ(1−cosθ)]
       +( |λ₁|+|λ₂| )/sinθ。                       (6.1)

右侧为明确实代数数；取其floor加2即可。于是G_*的q首项非零，绝非同一gauge下的纯G_h(q^r)、r≥2。

把全部函数按(1.1)展开到共同root-order L'=nL=2Nd³。dilation部分在root ζ_{L'}^1的系数恰为

n[-2λ₀+1_{j₁=2}λ₁]，

非零。其它原root、未dilate的辅助root、V_{j₂}都不占这个residue。故η_c=0后，目标cusp的首个primitive Puiseux项为

2in[-2λ₀+1_{j₁=2}λ₁] δ^(1/L')，

并且theta的半指数不会抵消它。L'为偶数，所以精确局部parabolic周期为J_new=L'。

而κ(γ)=1−d²不被L'整除。故新混合forcing在旧t坐标下确有root-character escape。它不声称原G_c的stabilizer增加，也不从一个γ固定推出任何容量增益。

## 7. Taylor字段、分母及几何成本

合并后G_*的q系数只在K_new=Q(ζ_L)中，不需要Q(ζ_{nL})；后者只是distribution根展开的辅助记法。因为d∤M，字段次数为φ(8M)(d−1)，相对原Q(ζ_M)至多8(d−1)。λ_i只增一次固定有理分母。

存在固定整数D_*使

D_* d_floor(k/2)²[t^k]B_*∈O_{K_new}。

(6.1)保证m₀=1，故已审prime-layer论证还给实际共同分母率1。这个真混合没有纯dilation的1/n分母率；不能沿用后者预算。

forcing为原g与n²g_w(nτ)−g_w(τ)的明确组合，上半平面无新增pole；一个安全principal level为4nL=32Md³。全level的index与cusp数分别按N'^3和N'^2增长，并有标准Euler因子。新的cusp常数项/返回germ尚须逐类核定；安全level不是最小群的宣称。

能否形成有效CDT模板，仍须证明同一曲面上全部系数函数、B_*及必要辅助行的单值性，列清t=0、1/16、∞的所有lifts及可填/必须删去者，再算真实uniformization与能量。本文只完成真正二列rank、全cocycle精确抵消、非稀疏Taylor格及新primitive jet。
