# Native angular pairs 的两条 primitive branch：完整 Θ(k²) whole-wedge 因子

2026-10-04。加强 `NONRESONANT_WEDGE_FACTOR_ZH.md` 的安全子带。只认证下述两条非crossing branch；不把已被scalar content支付的crossing pair重复计入。新结论替代该子带16/49抵扣，二者不能相加。

## 1. 原始配对与三种情形

固定一个sector，N=2K≥4，alpha=1/6。取N<p<2N，p>3，先排p|N(6N+7)。后者的坏prime数及其最多O(N)个pair贡献只有O(NlogN)，不影响二次常数。

对0≤j'<j≤K、j+j'=(p−1)/2，置

`m=N−2j<m'=N−2j'`，`m+m'=2N−p+1=:S`，
`A=m+4j+1=p+m'`，`A'=m'+4j'+1=p+m`。

令h_p为6s+1的首个非负modp零点，theta=h_p+1。即p1mod6时theta=(p+5)/6，p5mod6时theta=(5p+5)/6（当前p>N≥4，固定p5可略去）。

已审scalar carry定理给：高angular列j本身总为p-primitive；低angular列j'恰在

`m<theta≤m'`                                                     (crossing)

时有一层p scalar content。本文只计下面两种情形：

(I) m'<theta；
(II) theta≤m。

两种情形的两条trial都无p scalar content。

## 2. Branch I：普通Euler反射

记phi_m=(alpha)_m/m!，

`J_m=P_m^(4j+1,alpha−1)(2t−1)`。

因为m,m'均偶，原径向式为

`J_m=phi_m F(−m,A+alpha;alpha;t)`。

Branch I的phi_m、phi_m'及所需全部(alpha)_l均unit。有限Euler恒等式给

`(1−t)^(m'−m)J_m/phi_m=J_m'/phi_m' modp`。                       (1)

另一方面Legendre有限系数交换给P_(2j)=P_(2j') modp，故homogenized angular多出(1−t)^(2j−2j')，恰与m'−m相同。于是完整原P列unit成比例，真实g=B(P)−P也同样相关。

## 3. Branch II：保留原点共振后仍有合法的第二个Euler反射

现在theta≤m<m'<p，phi_m和phi_m'的p赋值均为1。不能直接将J/phi减模p，也不使用含zero denominator的原Euler式。

考察原J的逐项hypergeometric系数。l<theta时原系数有一层p；l≥theta时phi_m与(alpha)_l中的单层p相消。由于m+m'<p，另一个上参数在全l≤m范围内没有modp零点。因此模p后

`J_m=t^theta tau_m F(theta−m,m'+1;theta+1;t)`，
`J_m'=t^theta tau_m' F(theta−m',m+1;theta+1;t)`，                  (2)

且原真实首unit系数有明确式

`tau_m=(-1)^theta binom(m',theta)`，
`tau_m'=(-1)^theta binom(m,theta)`。                             (3)

例如(3)直接来自

`phi_m(-m)_theta(A+alpha)_theta/[(alpha)_theta theta!]`：

消去(alpha)_theta后，(alpha+theta)_(m−theta)≡(m−theta)!，其它全部factorial指标均<p。故两个tau都为unit。

新denominator theta+1及其所需上升阶乘都不经过p；(2)的Euler恒等式完全合法，仍给指数m−m'。与angular因子抵消后，明确得到

`binom(m,theta) P_j −binom(m',theta) P_j' =0 modp`。              (4)

它是两个primitive trial之间的真实unit相关，不是把两条含p的原点值形式相除。Minus将整个身份乘X²−Y²即可。

## 4. Scalar提取之后仍留下whole-wedge指数

排除的p|N(6N+7)之外，lambda=N(N+7/6)为unit。已证plus mixed-coefficient恢复及minus axis恢复均在Z_p上可逆，因此P primitive等价于g primitive。两branch中成对g列都没有p scalar content。

所以在先除去全部scalar content的真正整数列格中，(1)/(4)仍是unit相关。每个不相交pair都可用整列减法再除p，使整数格扩张index p；不同pairs互不冲突。对不同prime使用同一个全饱和整数格中的对应primary部分，可以合并成明确指数I。

新的整数列仍在同一有理空间且保持degree，原所有moment clearers继续合法。完整Z和真实U同时除I²，Norm抵扣为4logI。低prime支撑p≤4k与原F及高带native反射支撑p>18k互不相交。

这一步保留了所有顶部，没有把列数减少，也没有把某个scalar因子再计一次。Crossing branch不在本结论内。

## 5. 完整prime区域的精确二次质量

置t=p/N、c=1/6或5/6。m以步长2遍历0至S/2，忽略O(1)端点。每个prime中非crossing pair数除以N为

`d_c(t)=|2−(1+2c)t|/4`，当ct≤2−t；
`d_c(t)=(2−t)/4`，当ct≥2−t。

两个区域积分分别为

`∫_1^2 d_(1/6)(t)dt =5/84`，
`∫_1^2 d_(5/6)(t)dt =4/33`。

第一类的分点是3/2与12/7；第二类分点是12/11。每个mod6 prime类的log-weighted密度为1/2，所以单sector

`log I_N = (1/2)(5/84+4/33)N²+o(N²)`
`        = (167/1848)N²+o(N²)`。                                (5)

Plus N2k与minus N2k−2合并给

`log I=(167/231)k²+o(k²)`，

从而真实Norm平方收益为

`(668/231)k²+o(k²)=2.8917748917…k²+o(k²)`。                     (6)

本定理仍只是一项明确可提取的格指数，不声称完整primitive指数等于I。它不解决crossing branch或其它低prime上的整格结构，也不把当前native预算宣称优于旧318.111548族。
