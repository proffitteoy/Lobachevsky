# 齐次化 family 全有限位 Γ 预算：独立审定

2026-10-01。结论：通过；原稿保持不变。

源：`BROWN_HOMOGENIZED_FULL_PRIME_BUDGET_ZH.md`。
SHA256：`baf83563591c07f436e67eb12f5ca2e889814d9b0ca074f784e6ff07fc239c8d`。

已读取并核对原对象前置稿及其独立审稿：

- tensor Smith：`c7e81d683c23ca81f4022dbc4c5bee21be49825974f3a67c8a96ff7ccbdc9cf2`
- integral radical lift：`2b8e205487ff01bfb0b91963d6462125a1dac47207d09d7618faa866e7e6f82c`
- formal Jacobi inverse / mixed norm：`87e020e15ac1697236acff2766838016572714d6702b7f7c397d9367202feb10`

另核对直接分母稿的已修正 pole 降阶及端点整除补充。本次只补全同一齐次化 T=2D 空间的全有限位预算；不将局部低秩窗口当成整个Γ。

## 1. 全部大素数的 actual scalar 对齐

共同m=2L(J+D)不随行列索引变化。每个entry的有效pole t在[0,2D]，n=2J+j+l，d=2n−t≥0；p>4(J+D)保证2n<p及d<p。原scalar余项的已审p²顶层可逐项应用，p²界也涵盖最大m+u。

写m=hp+s，0≤s<p。u从0至d最多跨过一次p边界。跨界后低digit为s+u−p≤u−1<d≤2n，故binom(m+u,2n)模p为零。未跨项全部共享c_h(q)。因此可把该同一个c_h提出，再使用完整整数有限差分

Σ_(u=0)^d (−1)^u binom(d,u)binom(m+u,2n)
=(−1)^d binom(m,2n−d)=(−1)^t binom(m,t)。

这得到正文(2)，没有合并两个不同的Frobenius scalar。s=0时同样合法；t=0时可能保留u=2n项，也恰与binom(m,0)=1一致。

h的可能值只有固定有限个。c_h=0是实际代数零条件；非零时排除其固定分母及范数素因子，使其在所有𝔭|p处为单位。ν_p的固定导子例外同样已排除。故χ_h恰记录真正顶层存在与否，不能换成generic χ=1。

## 2. 大素数上的全部 Smith 范围

p>4(J+D)使angular H为p-unit。radial determinant所有根在[−D,D−1]，其各因子绝对值≤m+D；当p²>m+D时，非单位根因子估值恰为1。已审完整radial Smith遂给B̃的ρ_p个0指数与N−ρ_p个1指数。

χ_h=1时p²Ã reduction秩恰ρ_p，stack因此恰有ρ_p个−2指数；其余由p²整性及B行格包含夹在−1、0、1之间。故3ρ_p−N≤g_p≤N+ρ_p。

χ_h=0时p²Ã reduction为零，所有指数≥−1。B的ρ_p个单位限制正指数数量至多N−ρ_p，其余正指数至多1，所以ρ_p−N≤g_p≤N。这里没有遗漏未知的单层，也没有假设第一Schur reduction可逆。

这些逐位结论在充分大p处无分歧；按残余次数加权求和后，每个rational prime贡献因子Σf_𝔭=r。

## 3. 连续秩 profile 与端点积分

q₀=D时，若m modp接近正根a∈[0,D−1]，径向秩为a+1；接近负根−b、1≤b≤D时秩为b；其余为D+1。张量H使各秩乘D+1。因此在p/D→u时，除O(1/D)的单位修正，

ρ_p/N=min(1,dist(μ,uZ))=:R(u)。

u>a₀≥8确保左右长度1的root bands不重叠。χ取floor(μ/u)，除有限partition端点外稳定。可先去掉这些端点的固定小邻域，在余下区间用PNT分部求和，再令邻域长度趋零；实际J/D→κ造成的端点漂移为o(D)，也只影响o(D³)。这给出(6)两个积分。

h=1,…,floor((L−1)/2)的区间为[max(a₀,μ/(h+1)),μ/h]。上端左侧缺口宽1/h、面积1/(2h)。下端若为完整root endpoint，右侧缺口面积1/[2(h+1)]。L偶数的最后下端恰等于a₀，应保留该缺口；L奇数的最后下端处于bulk，距邻root的缩放距离为a₀/2≥4，所以没有部分缺口被漏算。μ≥2h+1确保同一区间两缺口不覆盖。

因此正文A_h公式为精确积分。h=0区间无需列入χ和，因为c₀=0；但它的baseline单层上界仍完整包括在[a₀,2μ]积分长度中。

## 4. 小素数、导子及所有高次 prime powers

J≥D使n≥2J≥2D≥t。实际弦端点整除将高pole quotient中的增长导子分母全部消掉。直接有效pole公式的额外分母1/[r binom(t,r)]由L_t清除，且L_t|L_m；简单pole仅留固定C。故同一原entry由C L_mL_(2m)清分母，m是共同齐次度参数，不是旧展开后的m+u上界。

于是对p≤4(J+D)，使用具体清分母子格给g_p≤N v_p(C L_mL_(2m))。对所有小素数的第一次幂按2Σlogp支付，得2r a₀D³主项。高于第一次的全部prime powers总对数O(sqrt(m)logm)=o(D)，乘N=O(D²)仍为o(D³)。固定C只贡献O(D²)。固定ramified primes及M-bad primes已在此整数清分母中整体覆盖，未借用大素数的residue rank。

p>2m时，除最终不再出现的固定C例外，Ã整；B̃的radial determinant素因子≤m+D≤2m，angular determinant也在此前已界定的小factorial范围。因此B̃为单位，stack同时整且有单位输出，g_p=0。这里没有窗口外隐藏费用。

## 5. 真正全局上、下界与不等式方向

大素数上界积分为(2μ−a₀)+Σχ_hA_h；加小素数2a₀即

r[2μ+a₀+Σχ_hA_h]。

这证明(10)是全部有限位的实际最大可积格上界，而不只是已知负层的质量。

下界方面，已知−2层总贡献为2rΣχ_hA_hD³。其它负层只能提高g；全体正内容由原实际整矩阵B̃的determinant控制。B̃非奇异，且其同一tensor determinant有主项rC_BD³。因此减去这个全局正内容上界得到(11)。它涵盖小素数的可能正内容，也保留χ=0方向；没有把一段窗口的下界当成Γ上界。

与已审Jacobi/norm稿合账时，指定Ξ_q=0、真实signed localization及η_new<1仍是明确前提。其它嵌入只使用各自Ξσ，不能传播未知关系。于是(12)是正确方向的充分预算，仍未由本稿证明可行。

## 6. 独立精确核算

`audit_homogenized_budget_independent.py` / `.txt`记录：

- 417个大素数实例，独立有限域消元计算原radial矩阵秩，并核对各测试entry带任意不同Frobenius scalar的完整有限差分对齐
- 267个精确有理积分，直接分段积分min{1,μ−hu,(h+1)u−μ}，核对A_h，包括奇L截在bulk和偶L截在root的端点

有限核算辅助检错；上面给出了全参数证明及全prime accounting。
