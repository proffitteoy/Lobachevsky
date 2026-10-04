# Native 新族的一段无共振 whole-wedge 因子

2026-10-04。本文认证一个真实二次规模的整数格因子，严格发生在逐列odd scalar content已提取之后。它不覆盖全部N<p<2N，也不声称足以支付native新族全部费用。

## 1. 安全prime带及反射配对

先固定一个sector，N=2K≥4，m_j=N−2j，b_j=4j+1，0≤j≤K，alpha=1/6。取

`(12N+7)/7<p<2N`，p为prime，p>3。                              (1)

对整数j,j'满足

`j+j'=(p−1)/2`，`0≤j'<j≤K`，                                 (2)

有

`m_j+m_(j')=2N−p+1<(p−1)/6`。                                (3)

所以两个mod6 prime类的所有 `(alpha)_l` 在l≤max(m_j,m_j')时都是unit；phi_m=(alpha)_m/m!也为unit。这使以下Euler专门化完全避开canonical/原点参数共振。

## 2. 原始trial的精确modp相关

Legendre的有限超几何式直接给

`P_(2j)(z)=P_(2j')(z) modp`，因为2j+2j'=p−1。

它的同次化版本是

`C_j^L=(1−t)^(2j−2j') C_(j')^L modp`。                       (4)

径向除以phi_m后是

`J_j/phi_(m_j)=F(−m_j,m_j+b_j+alpha;alpha;t)`。

由(2)，模p有 `m_j+b_j=m_(j')`、`m_(j')+b_(j')=m_j`。Euler身份因(3)可逐有限系数合法使用，得到

`(1−t)^(m_(j')−m_j) (J_j/phi_(m_j))=J_(j')/phi_(m_(j')) modp`。 (5)

两边都是次数≤m_(j')的多项式，只需合法截断到该阶；不调用含zero denominator的完整超几何函数。

又 `m_(j')−m_j=2j−2j'`，所以(4)(5)的因子严格抵消：

`P_j^native/phi_(m_j)=P_(j')^native/phi_(m_(j')) modp`。        (6)

Minus把整个身份乘A1即可。真正boundary取余和g=B(P)−P都是整线性映射，故同一个unit比例也给原实际内部列的相关。

## 3. 不与逐列scalar content重复

在本带p>N，所以p不除N；又由N≥4和(1)，

`3<(6N+7)/p<4`，

故p也不除6N+7，lambda=N(N+7/6)为p-unit。

成对的P_j在(X,Y)=(1,0)处等于phi_(m_j)，由(3)为unit，因此P_j本身没有p scalar content。Plus的mixed-coefficient恢复矩阵及minus的axis恢复矩阵都以lambda为对角，在p>3下可逆。因此其correction g_j也没有p scalar content：若g_j所有系数被p除，恢复B再取P=B−g即矛盾。

所以在先除去全部已证scalar content的整数列格中，(6)仍是两个primitive列之间的unit相关。每个互不相交的pair可作unit整列减法，再除一个p，得到一个实际多项式整数格扩张index p。各pair支持不相交，故可以同时提取。

不同p的局部扩张可在同一个饱和整数格中合并；全部prime支撑低于2N≤4k，而原第一F和native反射双层因子支撑高于18k，所以后者不受改变。新的整列仍有原degree，顶部/底部旧clearer继续合法。

因此若I为所有此类pair给出的明确指数，则同一完整Z、U同时含I²，数域Norm的真实抵扣为4logI。没有将一次column scaling平方免费约掉，而是明确构造了新整数列格。

## 4. 全阶二次质量

每个p的不同pair数为

`d_(N,p)=(2N−p)/4+O(1)`。

PNT对安全带(1)给

`Σ_p d_(N,p)logp = ∫_(12N/7)^(2N)(2N−u)/4 du +o(N²)`
`                  =N²/98+o(N²)`。                           (7)

Plus N=2k、minus N=2k−2，合计

`log I=(4/49)k²+o(k²)`。

故这个无共振子band已经严格给出额外Norm收益

`(16/49)k²+o(k²)`。                                         (8)

若将已审odd scalar收益4C_odd也计入，则本文在同一native辅助数上继续减(8)，不与其重叠。当前各项仍不足以胜过旧318.111548族；本定理只说明whole-wedge路线确实有独立于scalar的正二次输入。更宽prime带的共振参数、额外格指数及高lift要另外核。
