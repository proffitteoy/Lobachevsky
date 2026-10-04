# p≡1 mod12 全 band 的精确 arm 第二 radical 与全部 boundary 第二像关系

2026-10-04。新精确引理，接 GENERAL_ARM_FINITE_TERMINAL_ZH.md 的实际 pole/Cauchy 证明；请独立核验后使用。假设 p=12m+1，k=m+r，r≥1，m≥2r+1，p≠241；w=12r，A=a+1，a=0或6，z²=3。所有等式为各分裂素理想的 residue field 中等式；所有 Cauchy 分母和 basis 系数均逐一验证 p 整。第一中央角使用已证 GENERAL_CORNER_EFFECTIVE_PAIRING_ZH.md。

## 0. 结论

第一 p²-unit 消元后，整个 p¹ 形式的 radical 精确为：

- A1：原中央 G_p 角12r²维，加两个高低角，各12r²维；总36r²
- A7：上述三个角，加每臂一个明确 Cauchy 终端 W_±；总36r²+2

全部这些方向的真实 first-Schur boundary p-cross 都为0。所以第一 Schur 后的 h_eff∈image(G)。这证明的是第二像关系；不声称更深 terminal 单位、height 小或最终 denominator 已足够。

## 1. 全部 arm 的合法窗与完整 pole

正臂 monomial 统一写为

v_(j,b)=x^(p−a+b)y^(p−a+b−12j)，r<j≤m+r，
max(0,12j−p+a)≤b≤min(w+a−1,12j−w−3)。                   (1.1)

负臂交换 x,y。这正是原 head/tail 之间的第一 radical；不是仅 bulk 子窗口。

两臂在 p¹ 层互相正交。以正、负 arm 的 b,c,j,ell 为例，对每个 Q 位移 u∈{0,1,2}，跨臂 high+low 的2p条件为12ell=b+c−a+1+u；但 c≤12ell−w−3、b≤w+a−1、u≤2，右端≤12ell−1。其p条件为12ell=p+b+c−a+1+u；由 c≥12ell−p+a、u≥0，右端≥12ell+b+1。另一坐标交换同理。

同臂的完整形式是

G_(j,b;ell,c)=−Q_(a−1−b−c)/[24(j+ell)]
 +Σ_h 1_(j+ell=m+h) Q_(12h+a−2−b−c)/[12(j+ell)]。        (1.2)

这是 high=2p 和 low=p 两个 single-p spike。low=2p由(1.1)同样排除；high=p、3p由 p≥2w+13 排除。中央第一 radical 对全部 arms 的 p¹ cross 已由已证角定理为0。

## 2. 两个真正高低角是零行，且其余 high strip 为整单位

定义

C_+=span{x^(p+U)y^V:0≤U,V<w，p+U−V≡0 mod12}，C_−=swap(C_+)。

注意 U−V≡−1 mod12，**不是**中央低角的同余0。每个 V 有恰 r 个 U，故 dim C_±=12r²。

整个 high strip x≥p 的实际 arm 正好是

p≤x≤p+w−1，0≤y≤p−w−a−3，x−y≡0 mod12。                  (2.1)

其中 y<w 的 C_+ 在 G 中为零行：与同臂的 x和加A+u严格在2p与3p之间；y和加A+u≤(w−1)+(p−w−a−3)+(a+3)=p−1。反臂由§1，中央角由已证定理。

剩余 active high strip 的 y窗口是

w≤y≤p−w−a−3。                                           (2.2)

每个 y 恰有 r 个合法 x∈[p,p+w−1]。按 y 排序，Q2=1 的 low-p反对角满足

y+y′=p−A−2=p−a−3，

恰把(2.2)的两端互换。Q1和Q0只给反对角同一侧的 y+y′=p−a−2,p−a−1，因此 G 为 block 反三角。

每个反对角块是 r×r Cauchy 矩阵

1/(U+U′+a+3)，x=p+U，x′=p+U′。

节点差为非零12(q−q′)，分母在 a+3,…,2w+a+1，均非零且小于p。所以每个反对角块是 p-unit，整个 active high strip 是 p-unit。A1没有其它低层，因此其 arm radical 已恰为 C_+⊕C_−。

## 3. A7 全 arm 的低六层，只余每臂一维

取上一稿已证的 β0=1，

Σ_(q=0)^r βq/[12(q+h)−1]=0，h=1,…,r；
βq=(−1)^q binom(r,q)∏_(h=1)^r[12(q+h)−1]/∏_(h=1)^r(12h−1)。

σ=Σβq/(12q−1)=−∏_(q=1)^r[12q/(12q−1)]² 是p-unit。

令 I={r+1,…,m−1}。对 j∈I、b=0,…,5，定义

f_(j,b)=Σ_(q=0)^r βq v_(j+q,b+12q)。                       (3.1)

合法性直接由(1.1)：上界 b≤12j−w−3 对 j≥r+1、b≤5成立；下界 b≥12j−p+6 对 j≤m−1成立，平移 q 后两式完全相同。最高 b+12q≤w+5。q≥1的项均在 high strip，故换基三角、det1。

与全部 high strip 的 cross 为0：若 b+c+u−4=12h，则 c≥6、c≤w+5、b≤5 强迫1≤h≤r；chain/radial 同移后 spike 条件不变，系数之和就是 Σβq/[12(q+h)−1]=0。跨反臂由§1（每个合法lift项本就跨臂正交）。

在 f_(j,b),j∈I 上，精确式为

C_I⊗K6+σ J_m⊗K6′， C_jell=−1/[24(j+ell)]，
K6[b,c]=Q_(5−b−c)，K6′[b,c]=Q_(4−b−c)，J_m=1_(j+ell=m)。

K6′=K6S，S e_b=e_(b+1),S e5=0，所以这是 unit Cauchy⊗K6 乘 nilpotent-unipotent，全部6|I|维为单位。

(1.1)中剩余的低 b≤5 只有 v_(m,5)=x^(p−1)。可将它换成

f_(m,5)=Σ_(q=0)^r βq x^(p−1+12q)，

因为 q≥1 项均在 C_+，其 G 为零。此换基仍det1。

取 c_m=1，并唯一解出 c_j,j∈I，使

Σ_(j=r+1)^m c_j/(j+ell)=0，ell∈I。                       (3.2)

这是另一 p-unit Cauchy 系统：节点差、j+ell均非零模p，2m<p。可用

Σ_j c_j/(s+j)=C·∏_(ell∈I)(s−ell)/∏_(j=r+1)^m(s+j)，
C=(m−r−1)!/∏_(ell=r+1)^(m−1)(m+ell)

直接核验归一化c_m=1。

最后的正臂终端是

W_+=Σ_(j=r+1)^m c_j f_(j,5)
 =Σ_(j=r+1)^m Σ_(q=0)^r c_jβq x^(p−1+12q)y^(p−1−12j)。    (3.3)

K6′的第5行列为0，故(3.2)消去W对所有低unit的cross。其self为0，因为K6[5,5]=0。它与 high strip 全正交：f_j5,j∈I 已证；剩余x^(p−1)与 high strip 的两个可能pole都越界。于是每臂精确只余 W 一维，连同C角给A7结论。

## 4. C_± 对实际 boundary 的 p-cross 精确抵消

取 f=x^(p+U)y^V∈C_+。考察第一 unit 的 chain首项 x^C y^D，C+D=d、CD=0，径向s。置 δ=U−V+C−D。

δ≡−1 mod12，且|δ|<2p，故δ modp=0只可能δ=−p。此时f与该chain互为对链，两个分母相同且严格在p与2p之间，故F=pD(f,U_unit)=0。

其余情况，两个 single-p 位置及residue为

x=2p：s=p−U−C−A−u，系数−Q_u/(2δ)；
y=p： s=p−V−D−A−u，系数+Q_u/δ。

定义 J(e)=e_e（e≥0），J(e)=4e_(p+e)（e<0），并删去越界/第一radical坐标。在相反chain上，

x_f=[J(V−C)−(1/2)J(U−D)]/δ                              (4.1)

满足 A0 x_f=F。证明与已证中央角的稀疏响应相同：low J通过第一spike，high J通过第二spike；另一spike由0≤U,V<w和p≥2w+13严格越界。这里canonical坐标越出原chain时，所需spike亦越界；例如负index的高坐标越过chain末端需要U或V≥w，已排除。

对正 boundary x^d，Y0在相反chain径向 c=p−d−A。与(4.1)相乘，只有J(U)可能命中c；条件d=p−U−A，此时

x_fᵀY0=1/[2(V+A)]。

这恰是实际原 pE(f,x^d) 的x=2p residue。对负 boundary y^d，只有J(V)命中，条件d=p−V−A，值1/(U+A)，恰是原y=p residue。其它情形及常数boundary均为0。故

pE_effective(C_+,B)=0，

负角交换x,y同理。计算保留两个方向全部边界，包括outer链；不使用未知period关系。

## 5. A7 的 W_± 对全部 boundary 的 p-cross 为0

记(3.3)的单项式

w_(j,q)=x^X y^Y，X=p−1+12q，Y=p−1−12j。

X,Y都是12倍数。对实际boundary，其E分母均≡7 mod12；在实际范围内只能遇p或2p，余类1或2，所以原 pE(w_(j,q),B)=0。

### 5.1 非中央 boundary 的真实 first-unit 修正

若r<|ell|<m，其Y0响应只在head，tail分量为0。写d=12|ell|、c=p−d−7≡6 mod12，head响应系数为α_(s+1),0≤s≤c；α12周期。

对chain首指数(C,D)，令 Δ=X−Y+C−D。Δ≠0时，pD的x=2p spike位于

n_x−u，n_x=2p−X−C−7≡7 mod12，residue −Q_u/(2Δ)；

y=p spike位于

n_y−u，n_y=p−Y−D−7≡6 mod12，residue +Q_u/Δ。

完整三个Q项与α的配对由recurrence为0。下端没有截断（n余类6或7）；上端y-spike也不可能部分截断，因为n_y与c同余6。唯一部分截断是n_x=c+1，其保留u1、u2，和为

−z α_(c+1)+α_c=z。

条件n_x=c+1等价X−D=p−1，即12q=D。对同向正boundary，D=0，故只q0贡献；对负boundary且|ell|>r，D=12|ell|而q≤r，不可能。Δ=0时两分母相同，第一radical保证无pole，该项为0。

因此对正ell∈I，

h_eff(w_(j,q),x^(12ell))=1_(q=0) z/[24(j+ell)]；           (5.1)

其余非中央boundary为0。|ell|≥m时head为空，Y0=0，仍为0。

### 5.2 中央 boundary 无遗漏

对|ell|≤r，第一unit用径向0,…,p−1。Δ=12(j+q+ell)是p单位（j≥r+1、|ell|≤r、j+q+ell<p）。

该unit链的F逆响应仍为

[J(Y−C)−(1/2)J(X−D−p)]/Δ。                              (5.2)

全部canonical坐标都在0,…,p−1。第二个无用spike越过p−1，第一个无用spike低于0：例如Y≤p−w−13、X≥p−1、C,D≤w分别给足至少6的余量。因此(5.2)直接乘A0即F。

其坐标模12只可能0、1、11，而boundary Y0坐标p−d−7≡6；点积为0。故全部中央boundary的h_eff为0。

最后(5.1)代入W，β0=1和(3.2)给

h_eff(W_+,x^(12ell))=(z/24)Σ_j c_j/(j+ell)=0。

所有其它boundary已为0。W_−由交换x,y同理。第二像关系遂闭合。

## 6. 实际 Schur 与范围

这些生成元是第一radical上的p整det1换基和p-unit消元结果。第一中央角已知h_eff=0；§4和§5覆盖所有新terminal。故完整第一Schur的h_eff落在G_modp的image，等价于再消p-unit后，全部第二radical对实际boundary的cross至少p²。

这允许对真实p²D的Smith指数使用第二像的四层credit接口；必须连同真实B⁰、source权重及全部更深terminal一起转移。本文不把任意raw residue矩阵当作高阶lift，不删除新numerator primes，不声称已控制总norm费用。

单一r1,m5,p61,z8的完整回归此前给arm nullity24(A1)、26(A7)及全部boundary第二image，恰与本定理吻合；全阶论证是上述合法窗、三角Cauchy和显式boundary计算，不依赖扫描。

## 末注：精确维数核对

从全 arm 合法窗、每个 active high y 对应 r 个 x，以及 A7 每臂6(m−r−1)个低层unit，得到以下完整计数（已含中央第一radical）：

- A1第一radical维数：24rm−12r²−2r；第二unit维数：2r[12(m−2r)−1]；相减为36r²
- A7第一radical维数：(24r+12)m−12r²−26r−10；第二unit维数：2r[12(m−2r)−7]+12(m−r−1)；相减为36r²+2

这些是实际分层的维数恒等式，不给剩余真实 terminal 的更高 Smith 指数或 height 上界。
