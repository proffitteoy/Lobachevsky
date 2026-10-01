# 规范Mellin插值的最高pole检验：独立审稿

2026-10-01。审读 [PRIMITIVE_POLAR_WITNESS_ZH.md](PRIMITIVE_POLAR_WITNESS_ZH.md) §§0–6，初审源 SHA256：b7099a8ef46dba1250f0b91b7fda87bfd5d0cc4063f05dc19c343e924619cfe1。

**最终裁决：全文通过。终版已落实下列三处限定。** 第一，triangle lobe必须属于原线段[0,1]；第二，实际degree-saving的尾部零系数须先用Cramer/Mellin论证延拓成恒零；第三，初稿§2关于“每个Laurent系数正交”的句子过强，终稿已改为只有最高非零列的饱和特化正交性可直接推出。第三项有明确反例，下文说明。该修正不影响正文最高pole-order结论。

本审只确认指定规范在z=-1不能提供“增量比全部F entries多一阶pole”的witness，不判定整个实际quotient，不排除同阶Laurent分离、其它点或其它dual witness。

## 1. 非整数参数的直接Dirichlet证明

圈积分采用正实量的实log，内部fhat简单根的权为距离^(2z)，u=4的权为距离^(z-1/2)。因此Re z>-1/2正好保证全部相关端点绝对收敛，紧子半平面上的对数幂majorant也保证关于z全纯。

Dixon–Anderson残数坐标证明本身是正单纯形Dirichlet积分，允许所有Re alpha_i>0的复参数；节点差的幂按正实log取值。代alpha_0=1/2、内部2z+1、末端z+1/2，参数和是dz+r+1。Gamma duplication将Gamma(z+1/2)转成Gamma(2z+1)/Gamma(z+1)，与节点尺度合并后得到正文(1.1)。所以此式在开放半平面上直接成立，绝非从整数序列随意插值。

圈的exact端点项在同一收敛域消失，故E(z+1)=E(z)A_+(z)首先在开放域由积分恒等式成立，然后meromorphically延拓。不能仅凭整数contiguity推出该复参数恒等式。

## 2. compact distribution如何提升尾关系

乘det E并清rational系数后，Cramer各项是固定有限重circle积分，再乘一个ordinary lobe积分。n依赖只在非负紧支撑phase的n次幂；各基准权在z=0已可积，故得到有限复signed measures。角长常数虽可超越，仍只是固定复权，不妨碍此解析论证。

若使用dt密度，n乘法的伴随算子为-partial_t composed t=-(Theta+1)。有限次作用后仍为紧支撑有限阶distribution T。高阶moments全零使t^N T的全部moments为零，其Fourier–Laplace整函数的全部Taylor系数为零，故t^N T=0。因此T支撑于0。

Re z足够大时，t^z在0具有超过T阶数的零jet（可在负实轴一侧以0延拓），所以该distribution配对为零。由此关系在右半平面上成立。simple-root Mellin积分经端点幂级数逐项延拓为meromorphic函数，有限乘积及Cramer商亦然，故关系处处meromorphic为零。这一步没有把无限整数零点误作复解析identity theorem的聚点。

相同证明去掉ordinary I因子可用于单个s_k：若最终实际degree为s0，则k>s0/2的s_k(n)对全部充分大n为0，其Cramer numerator的规范Mellin函数恒零，故s_k(z)恒零。这保证原degree-compatible增量在复参数下仍是同一对象。

### Laurent列必须保留relation jets

初稿“每个适当统一清pole后的Laurent系数都正交于真实tail relation kernel”不成立。F(z)=(1,z)^T、r(z)=(z,-1)满足rF=0，但z=0处F的下一系数(0,1)^T不正交于r(0)=(0,-1)。

精确结论如下：令R是z0处局部DVR，在R^N内取rational relation空间的饱和格。若F=epsilon^(-h)(F_0+epsilon F_1+...)且F_0非零，则对每个regular relation r=r_0+epsilon r_1+...，有r_0 F_0=0。较低阶满足sum_(i+j=k) r_i F_j=0，不是r_0 F_k=0。本文后续只使用首个最高pole列，因此不受这项收紧影响。

## 3. 圈的pole上界及最高CRT列

在z=-1，内部simple fhat节点的Mellin展开最多simple pole。u=4的pole序列为负半整数，u=0没有参数相关零，所以它们不产生-1处的pole。

Gamma式的分子Gamma(2z+1)^(r+1)给r+1阶pole；分母Gamma(z+1)、Gamma(dz+r+1)各给一阶pole，净阶r-1。每个cofactor最多r阶pole，所以s(z)=E(z)^(-1)ell最多simple pole。这里只是cofactor估计，绝不由det阶断言residue matrix rank。

各内部节点左右的线性Taylor残数相反，故E的各行residue相加为0。若s(z)全列至少一阶零，则E_res s_1=ell；左乘全1行得到0=sum ell_i，而原总角长非零，矛盾。因此存在p=0或1，s=epsilon^(-p)(P_*+O(epsilon))，P_*非零。

s(z+1)在z=-1处由E(0)可逆而全纯。B(z)=V/(2epsilon)+regular，所以最高系数必满足VP_*=0。已审CRT给V(P)=D(Z_P)；D在多项式上单射，因为degree h的首项经D变成非零(h+1)次首项。故Z_(P_*)=0。这既不假设s必有pole，也不需要V的rank。

## 4. ordinary rows确实达到所比较的最高阶

固定全部相邻simple实根lobes，H=κg²取正支。相同Dirichlet证明给

D_g(z)=κ^(z(e-1)) Delta_g^(2z+1/2) Gamma(2z+1)^e/Gamma(e(2z+1))。

在-1处净pole阶为e-1，而矩阵大小e-1、每个entry最多simple pole，故residue determinant非零。这一次可以推出residue matrix满rank，因为净阶等于完整矩阵大小，与第3节的r-1情况不同。

于是每个lobe row至少有一个I_j真正simple pole；与非零P_*的某坐标相乘，F_(j,k)=I_j s_k的最大pole阶精确为p+1，leading tensor列非零。挑选原triangle内的lobe只是这些已核rows的子集，不改变此结论。

## 5. triangle的double pole为何恰经过Z_P

必须取原triangle的完整lobe B包含于[0,1]，其内部q<1，且q有固定正下界；只有原顶点0、1能有q=1。这样正支及径向积分没有未指定的跨q=1延拓。

z=-1时m_z=-d+s0/2+d epsilon，是一个负整数加d epsilon，且d-s0/2>=1。径向级数唯一的共振项为q^(d epsilon)/(2d epsilon)，所以它的residue是与q无关的1/(2d)。更强地，在q=1附近可以写

F_(m_z)(q)=1/(2d epsilon)-1/2 log(1-q)+A(epsilon,q)，

A关于两变量全纯。可从partial_q F=q^m/[2(1-q)]减去1/[2(1-q)]直接验证此完整局部形式；没有隐藏的epsilon-dependent log coefficient。

因而double pole只有两类：常数radial pole乘circle simple pole；或q=1端点的log乘circle密度的线性Taylor项。内部q<1端点的剩余radial振幅全纯，只给simple pole。phi=0处W(phi)^z P(2cos phi)是phi^(2z)乘偶幂级数，所需一次Taylor系数为0，所以该端点没有-1处的double pole。其radial全纯部分的奇项仍可能给simple pole，正文没有把它删掉。

在f的simple根alpha处，直接Laurent展开得

Res P dX/[A^(3/2)f²]
= [P′+(3alpha/A-f″/f′)P]/[A^(3/2)f′²]
= sqrt(A(alpha)) Z_P(alpha)。

最后一步是CRT的Q_1=Af Z_P及规定的一阶jet。转回角积分有方向及固定尺度因子，但只改变该线性组合的系数，不改变通过Z_P因子化。因此Z_P=0时所有double-pole项消失。若其Taylor coefficient只在epsilon=0消失，除epsilon²之后至多剩simple pole，参数导数并未遗漏。

## 6. 最终pole比较及严格边界

代s(z)=epsilon^(-p)(P_*+epsilon P_1+...)，第5节给V_z(P_*)至多simple pole，其它固定列至多double pole，因此J_B(z)至多p+1阶。J_B(z+1)在参数0附近有限：此时radial次数非负，q=1的log可积，E(0)可逆。于是增量的pole阶也至多p+1，恰不超过所有F entries中实际达到的最大阶。

在degree约束已按第2节延拓后，inverse-CRT与角分部积分先于一个右半平面给原增量等于eta(z)F(z)，再meromorphically继续。故比较确涉及同一原实际增量。

这关闭最高额外pole的饱和witness；没有证明形式trace Ext分裂，没有定位其在实际bad quotient中的像，也没有排除同阶jet分离、其它pole或其它dual witness。determinant pole与residue rank始终分别核算。

最终读回（2026-10-01）：正文已落实原triangle lobe范围、degree尾零的规范meromorphic延拓及最高Laurent列/低阶relation jets区别。最终正文 SHA256：1a0bc06191ac336e33bf2e1cc04917c910fc09d2803da19a5f4a980130f8ca60。全文在上述严格范围内通过并冻结。
