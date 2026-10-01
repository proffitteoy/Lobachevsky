# 原 A_n 整系数 binomial tails 的独立审读

2026-10-01。审读 BISECTOR_BINOMIAL_TAIL_CANCELLATION_ZH.md，SHA256 65409be1cb2e7266256cd64c3d414b3dcfd63d1606225cc9879698016ec7bf8d。**全部所述结论通过，无需数学修订。** 原源未改动，

通过范围包括完整原A的step residue、所有上方素理想的double-layer消去、全prime显示格的合法节约，以及正tails在每个固定非零方向上的真实指数增长。没有审定交错tails的signed渐近或成功性。

## 1. step首层来自完整原A，而非单个Beta因子

设i=n+j≤r=n+d。p>2r保证原primitive P_i的所有系数在p整；完整非径向余项的多项式积分次数加1≤6i+1≤6r+1<p²，故至多一层p。

径向和的上界为m_i=3i+1<2p。若m_i<p，没有外部j=p分母，所有径向项也至多一层p。若m_i≥p，唯一外部p来自j=p；其内部积分的double-layer来源恰为q(v)^(p−1)的v^(p−1)系数。于是完整原A_i的p²首层正是已审式−(−U V)^((p−1)/2)/2乘阈值indicator，和i的其它性质无关。

对原整数方向q，ν_a∈O_K，逐角求和给共同C_p(q)=−ν_pσ_p(B₁(q))/2。排除p|2M及非零B₁(q) norm的固定坏素数后，C_p(q)在每个𝔭|p均为unit，p也不分歧。因此这是整个pO_K上的step，不只是某个选定素理想或复embedding。

k=ceil((p−1)/3)−n恰为首个满足3(n+j)+1≥p的j。故对任何integral c_j，p²Σc_j a_(n+j)的reduction是C_p(q)Σ_(j≥k)c_j=C_p(q)t_(k−1)。正文(Step)的索引与阈值方向正确。

## 2. binomial factorial crossing 的完整范围

约束d≥ceil((n+1)/2)给2r≥3n+1；p>2r因此使k≥1。p≤3r+1又给k≤d。这两条端点约束确保每个窗口prime都落到一个真正定义的tail，没有遗漏k=0或越过d的情形。

对L=3n+3k−2，ceil定义给L<p。又N−L=3(d−k+1)≤3d≤2r<p，最后一步正使用d≤2n。N=3r+1满足p≤N<2p。

所以v_p(N!)=1、v_p(L!)=v_p((N−L)!)=0，得到v_p binom(N,L)=1，不是仅“至少一层”。所有c_j由相邻整数tails相减定义，telescoping给Σc_j=1。

由step首层及unramifiedness，p²u在每个𝔭|p均落入𝔭，故v_𝔭(u)≥−1。这个valuation规范依赖p∤2M；正文的固定坏素数排除已包含它，未将有ramification时的e_𝔭忽略。

## 3. 全局显示清分母的实际节约

基本族的D_r=2T L_(3r+1)L_(6r+1)同时清全部indices i≤r的a_i；固定有理方向已经清成整数，ν_a也整，所以同一个D_r清u。整系数c_j虽可能巨大，却不引入任何新的分母或cofactor numerator primes。

每个选定good p在D_r恰有两层：两个LCM都含p且不含p²，固定2T为unit。局部结果允许在每个𝔭|p同时减一层，因此D_r/∏p仍清u。其它素理想没有更改，继续由原D_r清除。这是已证全局整数清分母，而不是将逐fixed-prime O(log n)估计无证加总。

固定坏素数仅有限个。素数定理给Σ_(2r<p≤3r+1,good)log p=r+o(r)；p²>6r+1对充分大r自动满足。故这套显示principal denominator ideal的log norm节约为h r+o(r)，h=[K:Q]。它不声称actual最小denominator ideal也恰好节约这么多，更不声称剩余范数足够小。

## 4. 正tails的实际signed渐近，而非绝对值upper bound

已审同对象J_i(q)对每个固定非零q有唯一最大λ方向，非零首项Cλ^i/i。整体乘−1即可令C>0；该操作不改变分母结论。λ≥1/16且λ<1。

相邻两项的渐近立即给ΔJ_i=−(1−λ)Cλ^i/i·(1+o(1))。因此存在固定i₀，使所有i≥i₀都同时满足J_i>0、ΔJ_i<0，而不只是某个选取子列。n≥i₀后，任意增长d所用的整个区间[n,n+d]均在这一eventual sign范围内。

独立展开相邻tails，精确得到F=J_n+Σ_(j=0)^(d−1)t_jΔJ_(n+j)。所有t_j为正，所以F≤J_n+t₀ΔJ_n。右侧没有用相反符号项的绝对值替代，故真实函数不会通过其它正tail项发生所需抵消。

当d/n→δ∈[1/2,2]，Stirling给log(t₀)/n→F(δ)=3[(1+δ)log(1+δ)−δlogδ]。F'(δ)=3log((1+δ)/δ)>0，其最小允许值F(1/2)满足

F(1/2)−log16=(1/2)log(3⁹/2¹⁴)>0。

于是t₀|ΔJ_n|的指数至少F(δ)+logλ>0，而J_n/(t₀|ΔJ_n|)→0。故F最终为负，并有正文的liminf log|F|/n下界。这是原实际误差的增长，不是单个系数大或粗upper bound不够小。

算术部分要求B₁(q)≠0以确保原step值为unit；本节signed增长证明本身只需q固定非零及已审distinct rates，故也适用于B₁(q)=0的方向。不能把“全部固定q”误解为q随n变化时的一致渐近，正文未作这种声称。

## 5. 精确边界检查

独立精确检查了n=1..60、全部允许d及窗口prime，共44400组阈值与factorial-crossing情况；每组均有正确step索引和v_p(tail)=1。此检查仅校准边界，主证据是前述全参数不等式。

另由基本稿完整A公式重算n=1,d=1。tails为t₀=binom(7,4)=35，所以u=−34A₁+35A₂。在M=3、4、6单角情况下，分别得到

−21769/21840，−539621/270270，−386563/80080。

原窗口good primes为5、7；逐一验证(D₂/35)u为整数。这是同一实际A数据的交叉检查，并非另造moment序列。

## 6. 未解决的交错版本

给tails附加±符号仍保持每个相关p的整除性，并可重新按相邻tail差构造整数c_j保持Σc_j=1。所以显示格改善仍成立。但positive-tail证明最关键的同号不等式随之失效。

目前没有交错版本的实际signed渐近、最终非零、所有embedding成本或全局norm胜出结论。本审不作外推。正尾family已被严格排除为小量；交错版本仍需另行研究，主猜想未证明。
