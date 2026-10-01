# 全部2幂导子的平方弦：完整wreath群、Ind不可约与ordinary Mellin不可约

2026-10-01。新的全参数证明，已通过独立审定，见 [PRIMITIVE_INDUCED_IRREDUCIBILITY_REVIEW_ZH.md](PRIMITIVE_INDUCED_IRREDUCIBILITY_REVIEW_ZH.md)。前置为 [PRIMITIVE_CHORD_MONODROMY_ZH.md](PRIMITIVE_CHORD_MONODROMY_ZH.md) 已审的dyadic reduction及g的2-transitive monodromy；不修改该冻结稿。这里独立解决其中此前保留的Ind(L)是否分裂问题。

## 0. 结论与对象

令M=4R=2^k，k>=3，R=2r，e=R+1。对任一本原上半角theta=2pi a/M，取

z(v)=1+(zeta-1)v，g_a(v)=v Re(z(v)^R)，H_a(v)=kappa_a g_a(v)^2，kappa_a>0。

g_a与原真实弦仅差已知固定非零尺度；所有系数在原实圆分域。令L_a是g_a(v)=s的degree-e置换局部系统去掉常数线后的rank e-1部分，平方推前记N_a=Ind(L_a)。

证明以下全族断言：

1. g_a有一个简单非零critical value c_a，使-c_a不是critical value。其char0 monodromy因而是完整S_e
2. L_a与[-1]^*L_a不同构，N_a不可约，rank为2(e-1)。更精确，H_a的degree-2e有限覆盖monodromy是S_e wreath C2
3. N_a的middle extension经同一代数Mellin局部化仍非零且不可约，C(n)维数恰e-1=R；它就是原ordinary chord差分模
4. 这不证明ordinary与circle-dual的joint差分Galois群为直积，也不判tensor的指定周期求值或原bad extension中的像

第1项只对最小角作实大小比较；再以branch判别式运输至所有本原角。没有共轭实不等式，没有有限导子扫描。

## 1. 最小角下全部有界lobes的准确参数化

先取a=1。置theta=pi/(2R)、alpha=theta/2。写

z(v)=rho exp(i phi)，rho=cos alpha/cos(phi-alpha)，
v=sin phi/[2 sin alpha cos(phi-alpha)]。

v从负无穷到正无穷时，phi在(alpha-pi/2,alpha+pi/2)上严格递增，因为

dv/dphi=cos alpha/[2 sin alpha cos(phi-alpha)^2]>0。

于是

g_1(v(phi))=C_alpha sin phi cos(R phi)/cos(phi-alpha)^e，
C_alpha=cos(alpha)^e/sin theta>0。 (1.1)

g_1的根为phi=0和

phi=±theta, ±3theta, ..., ±(R-1)theta。

共有R+1个简单实根，degree也为R+1，故没有遗漏。这里最外lobe始终指最外两相邻根之间的有界区间，不包括越过最外根到无穷的无界段。

在每个相邻根区间，g′恰有一个简单零：Rolle给e-1个不同零，已耗尽degree e-1。也可用(log|g|)′=sum 1/(v-root)在每个区间严格递减。因此该lobe上的|g|有唯一严格正的最大值，全部finite critical points恰来自这些lobes。

## 2. 负侧最外有界lobe严格主导所有critical values

设psi=|phi|。两侧的有界根间区间有相同psi列表：

I_0=[0,theta]；
I_j=[(2j-1)theta,(2j+1)theta]，1<=j<=r-1。

I_0是半lobe；r=1时只有它。定义两侧正包络

A_-(psi)=sin psi/cos(psi+alpha)^e，
A_+(psi)=sin psi/cos(psi-alpha)^e。

所有这些区间都在0<=psi<=pi/2-theta内。其内部cos分母为正；对psi>0，

A_-(psi)>A_+(psi)，
(log A_-)′=cot psi+e tan(psi+alpha)>0。 (2.1)

由(1.1)，负、正侧的|g|分别等于C_alpha A_-(psi)|cos Rpsi|、C_alpha A_+(psi)|cos Rpsi|。因此每个负侧lobe的峰严格大于同索引正侧峰。

r=1时这已经证明唯一负侧lobe的峰严格大于唯一正侧峰。

r>=2时，最后完整区间是I_(r-1)。任一较早完整I_j平移2(r-1-j)theta后恰为该区间；|cos Rpsi|不变，而A_-严格增加，故其峰严格增大。对首半区间I_0，平移2(r-1)theta后得到最后区间的右半段[(R-2)theta,(R-1)theta]；同样在原峰点严格增大。这单独处理了首段，未把半lobe当成完整period。

于是负侧最外有界lobe的峰严格大于全部其它负侧峰，也严格大于每个正侧峰。令其唯一critical point为v_*、c_*=g_1(v_*)，则

c_*不为0，且|c_*|>|g_1(v_c)|对所有其它critical points v_c。 (2.2)

因此c_*是一个简单branch value，且-c_*不是branch value。无界段虽可使|g|趋无穷，但没有新的critical point，根本不参加这项比较。

## 3. Galois运输及完整S_e

令D_a(T)=disc_v(g_a(v)-T)。D_a的非零根正是finite critical values，根的重数为同值simple critical points的个数。第2节说明D_1在c_*有简单根，且D_1(-c_*)非零。

对任一本原a，sigma_a(zeta)=zeta^a把g_1的全部系数送到g_a；扩张至代数闭包后有sigma_a(D_1)=D_a。于是c_a=sigma_a(c_*)满足

D_a(c_a)=0，D_a′(c_a)不为0，D_a(-c_a)不为0。 (3.1)

这里只运输代数等式与非零性；不声称sigma保存大小或把最大峰送到最大峰。

g_a的已审monodromy为2-transitive。简单branch value c_a的局部monodromy是单个transposition。2-transitivity能把这对被交换的根送到任意一对根，因此其共轭包含全部transpositions，故monodromy恰为S_e。这一步无需调用有限群分类。

## 4. L与其负拉回不同构，Ind不可约

在s平面删去0、g_a的critical values及其负值。额外删普通点不改变g_a monodromy的像，L_a仍为S_e的不可约reduced标准表示。

在s=c_a处，L_a的monodromy是非平凡reflection（减恒等阵rank1）；[-1]^*L_a在那里是恒等，因为-c_a不是critical value。所以两局部系统不可能同构。

沿t=s²作index2推前，其限制到cover子群为

L_a direct-sum [-1]^*L_a。

两项不可约且不同构。Mackey的index2计算给End(Ind L_a)维数1；这里是有限覆盖所给的有限monodromy，Maschke半单性适用，故Ind L_a不可约。也可直接看：任何子表示限制到子群后是两不可约块的某个和，而交换sheet的元素排除只取一块。

此前“单coset中的特定lobe cycle是循环向量”本身未保证Ind不可约；本稿新增的必要信息正是(3.1)排除了两个子群表示同构。

## 5. 完整平方覆盖的wreath群

在s平面同时考虑g_a(v)=s及g_a(w)=-s。联合splitting group G是S_e×S_e的subdirect product，两投影都满。

围绕c_a的小圈在第一覆盖是transposition，在第二覆盖是恒等，故G含(tau,1)。利用第一投影满射共轭它，其正规闭包含S_e×1。再利用第二投影满射，得到G=S_e×S_e。

t=s²再加入交换两块的loop。完整H=g²覆盖群包含完整block kernel S_e×S_e，且block商为C2，故恰为自然imprimitive置换群S_e wreath C2。固定kappa只是t坐标的非零尺度，不改变该结论。

这描述的是有限代数覆盖的monodromy，不是Mellin之后与circle模的联合Picard–Vessiot群。

## 6. 0、无穷与非零branch值的准确局部对象

N=Ind L的rank为2e-2。

- t=0：g在其e个零点都未分歧；平方使两sheet交换。完整degree-2e置换表示的特征值+1、-1各e次，去掉平方推前的常数线与sign线后，N的+1、-1各e-1次，且半单
- t=无穷：H是degree 2e多项式，完整覆盖是一条2e-cycle；N的特征值是全部2e次单位根除去+1和-1，每个一次。逆向loop只将这一集合取逆，集合不变
- t=c_a²：由(3.1)只有一处simple ramification，所以N的局部monodromy为一个rank-one reflection；其它critical squares可能合并多处ramification，本文不把它们都当成单reflection

这些局部数据与具体N一致。可以作Kummer twist来移动局部特征值，但任何进一步的middle convolution/Katz rank公式必须另外检查其具体条件；不能仅由上述谱宣称得到了某个超几何模块或完整新tensor桥。

## 7. 同一ordinary Mellin模的不可约性与维数

取N在G_m上的middle extension。第4节不可约性使其为简单holonomic D-module，无点支撑子模或商。

有限H直接像的其余两项是平凡与半整数Kummer线，它们在n=-t partial_t的Mellin规范下为C[n]-torsion，局部化至C(n)后消失。Loeser–Sabbah §1.2–1.3的同对象投影公式把N的Mellin局部化识别为源端

d+2n dg/g

的generic Aomoto/de Rham空间。源端有e个simple finite punctures及无穷远，generic residues均非整数、H0为0；Euler characteristic给H1维数e-1。与直接exact reduction一致：

T_n(Q)=gQ′+(2n+1)g′Q，

其最高项系数degree(Q)+(2n+1)e在C(n)中非零，基可取v^j dv，0<=j<=e-2。

因此局部化非零。简单模块经此Ore局部化仍简单或0：非零子模可清C[n]分母与原模块相交，原简单性排除proper子模。故这里得到不可约C(n)差分模，rank恰e-1=R；它就是原ordinary chord的contiguity模。固定kappa^n仅是可逆rank1差分twist，不改变不可约性。于是也在原K(n)上不可约，并已在常数扩张至C后核准；未声称任意代数函数域扩张后仍不可约。

作为一致性核验，原单lobe求值是到尾序列空间的差分模同态，I_0(n)>0说明它非零；本不可约性再次推出其kernel为0。这只是已审忠实性的另一证明，不将它无条件传给circle-dual tensor。

## 8. 已证明与仍缺的接口

本稿解决全部2幂导子的g与-g负拉回问题，确定完整wreath群，并给同一ordinary差分模不可约性。下一步若要处理ordinary与circle-dual的tensor，仍须证明其真实joint群/子商结构，或者直接控制指定周期的求值核。有限cover的wreath群不能代替这些证明。

同样，完整形式trace Ext的非分裂、实际bad cyclic quotient及原方向累加后的period项仍是不同问题。没有新增分母净量、目标/误差非零或主猜想结论。

## 一手接口

- 前置dyadic reduction、2-transitive与同一Mellin规范见本目录已审主报告及REVIEW
- Loeser–Sabbah，41页作者稿，§1.2第7–8页、§1.3第11页，使用t↔shift、-t partial_t↔n及Aomoto投影公式：[原文](https://perso.pages.math.cnrs.fr/users/claude.sabbah/articles/det.pdf)
- 本稿第1–6节均为上面的显式包络、判别式及有限群证明，不依赖外部多项式monodromy分类，也不依赖参数扫描
