# universal residue扩张的实际6×6 monodromy与完整origin正则平面

2026-10-01。已通过独立审查，见 EULER_RESIDUE_NORMAL_CLOSURE_REVIEW_ZH.md；新模块的矩阵接口，不宣称原Y全rank等于6。

## 1. 原三维输入可作精确常数gauge

取f_*为 L₂,Θ f_*=x/(1−x)、f_*(0)=0 的ordinary Taylor解，另取H、τH。该空间在全部monodromy下封闭，因为forcing有理。origin固定f_*；target simple pole迫f_*有非零log²，所以target cocycle的H系数p≠0。对f_*作非零常数缩放并加常数倍H，可以将完整monodromy规范为

A₀=[[1,2,0],[0,1,0],[0,0,1]]，
A₁=[[1,0,1],[−2,1,0],[0,0,1]]。

这个gauge改变f_*的具体常数项，却不改变origin正则平面span{H,f_*}。没有把未知connection值假称有理；这里只选择等价基，随后可填子空间对该gauge不变。

## 2. 第一Euler的6→4是实际零period商

对z=e(β)按已审full公式构造6维B₀,B₁。target零列为k=(0,0,0,0,1,0)：对应τH在target全纯。

另有w=(0,−1,2)∈ker(A₀A₁−I)，l=(A₁w,w)=(2,−1,2,0,−1,2)。这条∞-cycle的period也为0：实际输入组合在∞的1-eigenbranch为O(x⁻¹)，因为非齐次forcing在∞有限、Legendre齐次指数是1/2，故F_w(x)/x没有∞ residue。Euler twist和moving参数在该residue中恰相消。这里直接使用Cauchy residue，不依赖irreducible rank定理。

用列基(k,l,e₁,e₂,e₃,e₄)商去前两列，得到实际四维矩阵

C₀=[[1,2,0,0],[0,1,0,−2],[0,0,1,0],[0,0,0,1]]，
C₁=[[1,0,(1−z)/z,0],
 [0,1,(z−1)/(2z),0],
 [0,0,z⁻¹,0],
 [(z−1)/z,2,0,z⁻¹]]。

该商没有进一步scalar period kernel：它已包含不可约rank3的T_βH齐次模块；而T_βf_*满足

[Θ³−x(Θ+1/2)²(Θ+β)]T_βf_*
 =ΘT_β[x/(1−x)]=βx(1−x)^(−β−1)≠0，

所以再增加至少一维。上界为4，故实际恰为4。

## 3. 第二Euler的8→6及明确矩阵

C₁的1-eigenspace二维，基为

v₁=(−2z/(z−1),1,0,0)，v₂=(1,0,0,1)。

这些实际germs全纯：第一Euler的非analytic target指数为1−β>0（log链至多一次），其余single-valued分支无负整数幂。故第二次target K列(0,v₁),(0,v₂)都是实际零period。

对8维full矩阵使用列基((0,v₁),(0,v₂),e₁,e₂,e₃,e₄,e₅,e₇)，商去前两列。实际六维矩阵为

M₀=
[[1,2,0,0,0,(1−z)/z],
 [0,1,0,−2,0,(z−1)/(2z)],
 [0,0,1,0,0,(1−z)/z],
 [0,0,0,1,(z−1)/z,0],
 [0,0,0,0,1,0],
 [0,0,0,0,0,1]]，

M₁=
[[1,0,0,0,0,0],
 [0,1,0,0,0,0],
 [0,0,1,0,0,0],
 [0,0,0,1,0,0],
 [1−z,2−2z,0,(z²−6z+1)/(z−1),1,1],
 [0,0,1−z,0,0,1]]。

rank4子模块由e₁,e₂,e₄,e₅张成，正是已审homogeneous calibration矩阵。商的e₃,e₆两维为

[[1,(1−z)/z],[0,1]]，[[1,0],[1−z,1]]，

即Gauss contiguous模块。实际Y_*的forcing是Θ²k_β的非零倍数，后者的继续张成不可约rank2；因此实际像至少有4+2=6维。上述6维商遂忠实，没有额外scalar period kernel。

## 4. origin全部可填向量，不只最高log

ker(M₀−I)=span{e₁,e₃}。实际局部指数均为整数且无负幂，所以经有限cover全纯恰等价于monodromy不变；完整origin正则子空间正是这个二维平面。

在canonical函数规范中，它对应NORMAL_CLOSURE_RESIDUE_INTERFACE §1的H_β和P_β。原gauge只在这个平面内换基。故任何已严格证明落在该universal residue模块的实际差函数，一旦求得其六维坐标，origin可填就变成第2、4、5、6坐标同时为0，而不是仅检查一个quartic候选根。

仍须求原大系统normal-closure差函数进入此六维模块的实际坐标/归一化。本文提供忠实小模块与正确正则平面，没有将尚未计算的embedding当作免费有理投影。
