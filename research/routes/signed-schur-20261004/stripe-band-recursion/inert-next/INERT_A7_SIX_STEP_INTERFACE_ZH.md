# A7：完整 high-2p 项及六步后的精确边界接口

2026-10-04。本文件是已证的接口，不宣称 A7 第二 image 成立。A1 的 all-rank 定理见同目录 INERT_A1_SECOND_BOUNDARY_RANK_ZH.md。

设 p=12m+e，e5或7，k=m+r，R=L−p，m≥2r。A7 正臂第一 radical 恰为

p−6≤U≤L，0≤n≤Y7=p−R−10，U−n≡0 mod12。

反向两臂 p¹ pairing 为零。固定正臂实际 p¹ kernel v，定义

F_n(T)=Σ_(j:p−6≤12j+n≤L) v_(12j+n,n)/(T+12j)，n∈[0,Y7]，其它n置0；
H_b(T)=Σ_(j:0≤p−6+b−12j≤Y7) v_(p−6+b,p−6+b−12j)/(T+12j)，b=0,…,5，其它b置0。

F表示固定low坐标的切片，H表示固定high坐标的六层切片，不能将H漏掉。

对真实内部 column (U′,n′)=(p−6+b,p−6+b−12ell)，定义

K_b(ell)=F_(12ell−1−b)(12ell)−(1/2)H_(5−b)(12ell)。       (1)

这是 v 对该 column 的 ordinary-moment p¹ pairing：第一项是 low坐标=p 的 pole，第二项是 high坐标=2p 的 pole；后者的另一个分母模p为−12(j+ell)，故系数精确为−1/2。

实际 Q-weighted kernel 方程因此是

K_b(ell)−zK_(b+1)(ell)+K_(b+2)(ell)=0                 (2)

对全部实际允许的 column b 成立。合法b区间为

max(0,12ell−p+6) ≤ b ≤ min(R+6,12ell−R−4)。             (3)

## 1. 第一单位修正后的真实 boundary

对有 head 的 noncentral 正 boundary，完整 unit response 仍是截断 α-series，所以余项为

−v_(ell,1)，e5；
−z v_(ell,0)+v_(ell,1)，e7，

其中 v_(ell,b)=x^(p−6+b)y^(p−6+b−12ell)。于是其 residual boundary 分别是

−K1(ell)，e5；   −zK0(ell)+K1(ell)，e7。              (4)

中央 boundary |ell|≤r−1 的 corrected cross 对两臂为零；其完整逆余项 (t^p−1/4)(c0+c1t) 的分母范围直接避开p和2p。对外部 ell≥m+1，原 boundary 本身等于 v_(ell,bmin)，其中 bmin≥11；式(1)的H项为零、F项下标p−7>Y7，故原cross亦为零。

唯一的 head/no-head 特例：e5且ell=m时原boundary本身是v_(m,1)，无head response，其cross为+K1(m)。e7且ell=m仍有一个head coordinate，继续使用(4)。

## 2. 六步恒等式完整消去 high-2p 强迫

由 z²=3，recurrence(2)的 companion matrix 满足 C^6=−I。因此，若相应 b 区间含所需0,…,5，则

K0=−K6=−F_(12ell−7)(12ell)，
K1=−K7=−F_(12ell−8)(12ell)。                            (5)

(3)保证：

- e5，r+1≤ell≤m−1：可用(5)全部；ell=m时虽b0不合法，但b1,…,5合法，K1等式仍有效
- e7，r+1≤ell≤m：可用(5)全部

因此除首次transition ell=r以外，A7真实第二 boundary 化为

F_(12ell−8)(12ell)，             e5，r+1≤ell≤m−1；
−F_(12m−8)(12m)，               e5，ell=m；
zF_(12ell−7)(12ell)−F_(12ell−8)(12ell)， e7，r+1≤ell≤m。(6)

初始ell=r的合法b只有e5的0、1，或e7的0,…,3，故不能在这里偷用六步递推。

式(6)保留了全部真实 high-2p 及 first-unit 修正，是下一步准确需要消灭的boundary函数。

## 3. 高 columns 给出的精确节点，及为何 A1 证明不能原样迁移

只取 U′≥p 的内部 columns，则 high-2p 项消失。置N=p−7−n′，合法N区间[R+3,p−7]，仍有

S_N(T)=F_N(T)−zF_(N−1)(T)+F_(N−2)(T)

在下列节点为零。写N=12q+s：

- e5：s0…5的ell=q+1…q+r；s6…9为q+2…q+r；s10、11为q+2…q+r+1
- e7：s0…5的ell=q+1…q+r；s6…11为q+2…q+r

所有rows的F_n可能pole集是：

- e5：s0为[m−q,k−q]；s1…10为[m−q,k−1−q]；s11为[m−q−1,k−1−q]
- e7：s0为[m+1−q,k−q]；s1…11为[m−q,k−1−q]

因此不能直接宣称 S_N 在全部s3…11为rational identity。已自动足够的 residue 只有 e5的3、4、5、10，和e7的0、3、4、5。其余必须使用low六层的方程或额外结构。

同一个p67,r2的已构造kernel中，低六层high-coordinate p−6,…,p−1的kernel系数全部为零；(6)中完整后续块的rational函数亦为零。这只是既有单例的结构诊断，不是全阶定理。

逐层独立的 scalar Cauchy filter 会遇到实际维数障碍：e7每个low层只有r−1个可用x^12平移，但若干层对应r个low-p节点。因此若要从low六层正交化闭合证明，需要耦合这六层的Q递推，不能直接复制旧bulk的scalar beta滤波。

## 4. 全矩形上的合法 Cauchy 滤波，压到 h1

这是比仅取bulk更精确的低六层化简，但本节本身仍不给boundary rank上界。

对每个真实low monomial v_(ell,b)，0≤b≤5，固定其low坐标，所有 q=0,…,r−1 的x^(12q)平移都仍是原arm的真实monomial。它们的high坐标参数变成b+12q。令β0=1并取

β_q=(−1)^q binom(r−1,q) ·∏_(h=2)^r[12(q+h)−e]/∏_(h=2)^r(12h−e)。

于是 Σ_(q=0)^(r−1) β_q/[12(q+h)−e]=0，h=2,…,r。所有节点差、分母均为p单位；这是真实有限Cauchy消元。用

f_(ell,b)=Σ_(q=0)^(r−1) β_q v_(ell+q,b+12q)

替换所有low monomial，保留high strip，换基为三角det1，因为q≥1项都在high strip。

其与high row v_(j,c)，c≥6，的high-2p pairing本来为零；low-p命中条件是

b+c+u+e−5=12h。

该条件对q平移不变，分母只变为12(q+h)−e。h2,…,r全部被滤掉，仅h1可能留下。因此：

- e7的剩余low/high cross仅支撑high坐标参数c6,…,10，系数图案Q_(10−b−c)
- e5的剩余low/high cross仅支撑c6,…,12，图案Q_(12−b−c)

对应σ1=Σqβq/(12(q+1)−e)是p单位，由增添h1节点的Cauchy determinant商可证。

e7的b5因此完全正交整个high strip。e5的b0、b1各自还可合法再用第r个x^12平移，改取q0…r、消h1…r的完整Cauchy系数，使这两个low层各自完全正交high strip。

注意：只剩5或7个high坐标层不等于boundary rank≤5或7，每层仍带许多chain自由度。仍须控制真实剩余low/low Cauchy配对与(6)的boundary函数；不能把层数当成共同rank。
