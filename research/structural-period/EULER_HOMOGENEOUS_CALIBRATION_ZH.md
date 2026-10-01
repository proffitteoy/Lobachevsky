# 双 full convolution 的实际 rank4 quotient：全互补参数校准

2026-10-01。已通过独立审定，见 [EULER_HOMOGENEOUS_CALIBRATION_INDEPENDENT_REVIEW_ZH.md](EULER_HOMOGENEOUS_CALIBRATION_INDEPENDENT_REVIEW_ZH.md)。不据此给可约原函数擅自减秩。

取 Legendre 行 (H,τH)，输入 A₀=[[1,2],[0,1]]、A₁=[[1,0],[−2,1]]，z=exp(2πiβ)≠1。第一步完整4维矩阵按主稿式子构造。origin Taylor向量是 e₁。

第一步 period row 的第四列恒零：它是 target-invariant 的 τH 沿1的Pochhammer积分，u^(β−1)τH在1全纯，且 moving-point圈与该不变量的commutator积分为0。因而可商去 span(e₄)，得到实际3维矩阵

C₀=[[1,2,0],[0,1,−2],[0,0,1]]，
C₁=[[1,0,0],[0,1,0],[1−z⁻¹,2,z⁻¹]]。

这里不是对一般可约输入套 rank公式。第一步实际 homogeneous 函数是 y₃={}_3F₂(1/2,1/2,β;1,1;x)，y₃(0)=1。直接计算 rank(C₀C₁−C₀)=1、charpoly(C₀)=(X−1)³、charpoly(C₀C₁)=(X+1)²(X−z⁻¹)。因 z≠1 两组谱不交，Heckman Theorem3.8 给三维商不可约。其实际 period map 非零，不变 kernel 因而为零；这先证明商确为完整3F₂解空间。

该实际三阶方程在target正则奇点的指数为0、1、1−β，且 (C₁−I)(C₁−z⁻¹I)=0。故其二维1-eigenspace的 scalar germs 单值，log项消失；可能的 Laurent 最低整数阶只能是indicial roots 0或1，不能有极点。因此全部1-eigenvectors均为target全纯。这里同时使用了忠实period map、单值性和非负指数，而不以整数指数孤立排除log。

第二步full6维矩阵为

D₀=[[C₀,C₁−I],[0,I]]，D₁=[[I,0],[C₀−zI,zC₁]]。

因上一段的全纯性，第二步 period map杀掉下三块内的 ker(C₁−I)，显式基为

v₁=(−2z/(z−1),1,0)^tr，v₂=(1,0,1)^tr。

将6维基改为 ((0,v₁),(0,v₂),e₁,e₂,e₃,e₄)，商去前两列，得到

M₀=
[[1,2,0,0],
 [0,1,−2,0],
 [0,0,1,(z−1)/z],
 [0,0,0,1]]，

M₁=
[[1,0,0,0],
 [0,1,0,0],
 [0,0,1,0],
 [1−z,2−2z,(z²−6z+1)/(z−1),1]]。

实际指定 Taylor向量在该商中仍为e₁。全部变基和不变子空间只用 z≠1，因此对整个 0<β<1有效。

商中实际输出为已审

{}_4F₃(1/2,1/2,β,1−β;1,1,1;x)。

其最小阶已由Levelt/Heckman特征值不相交判据证明为4，故上述4维商没有进一步实际 scalar period kernel。这是在 homogeneous块内严证的完整quotient；不可搬到含forcing的原函数。

直接矩阵核验：M₀为一个4阶unipotent Jordan块；rank(M₁−I)=1，(M₁−I)²=0；

charpoly(M₀M₁)=(X+1)²(X−z)(X−z⁻¹)。

β=1/2时 z=−1，M₀超对角为(2,−2,2)，M₁最后一行为(2,4,−4,1)，∞特征多项式为(X+1)⁴。它与 Brav–Thomas 表的 d=16,k=8 的同一rigid homogeneous monodromy类型匹配，表中群为 Z*Z。

本短稿展示full矩阵与真实Taylor向量经实际零period子空间得到正确rank4。它不计算可约原函数的全部period-row kernel，也不从rank4的free群推指定inhomogeneous向量稳定子。

半参数还有不依赖rigidity口号的显式有理校准。置

P=[[0,0,−1,0],[0,0,0,−2],[0,8,−16,0],[−4,−8,8,0]]，det P=64。

则 P M₀=U_BT P、P M₁=T_BT P，其中

U_BT=[[1,1,0,0],[0,1,0,0],[16,16,1,0],[0,−8,−1,1]]，
T_BT=I+E_{2,4}。

因此这确为 Brav–Thomas p4同一 d=16,k=8矩阵，而非仅匹配局部exponents。
