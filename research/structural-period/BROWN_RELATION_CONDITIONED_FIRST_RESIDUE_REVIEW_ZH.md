# 原关系条件下首个非零residue：独立审定

2026-10-01。结论：通过；冻结原稿不需修改。

源：`BROWN_RELATION_CONDITIONED_FIRST_RESIDUE_ZH.md`。
SHA256：`05122a1c5ea76916e0ad84d2cbda22a4a6c9a541f5073578b016860864a8231f`。

## 1. 实际triangle normalization与完全单调性

在归一simplex中R=ρ²q(v)，q(v)=1−αv(1−v)，面积元为ρ dρ dv。径向积分为−log(1−q)/(2q)，恰给正文(1)的1/2与被积函数。再用∫₀¹ds/(1−s+sa)=−log a/(1−a)，得到双重积分表示。这里不是另一个未归一化period；原q的ν权重仍完整保留。

任意α紧子区间内，j阶微分给正文(2)。可对s积分估计其绝对值：j≥1时，v端点附近的v^j与∫dy/(y+c v)^(j+1)=O(v^−j)相消；j=0只产生可积log。v=1端同理，因此逐次微分合法且局部一致。被积式在内部严格为正，故(−1)^jI^(j)>0对每阶成立，包括I>0。

## 2. residue moments确为全部次数三角基

μ_j=[2(j+1)]^−1∫(1−αv(1−v))^j dv。最高项由Beta积分给

[α^j]μ_j=(−1)^j(j!)²/[2(j+1)(2j+1)!]
         =(−1)^j(j!)²/(2j+2)!。

这也与原simplex变量X=2cosθ=2−α的已审leading coefficient一致，符号和阶乘没有规范差异。

c_H−c_(H−1)=Σw_iμ_(H−1)(α_i)。因此c₁,…,c_t同时为零，等价于前t个μ-moments为零；由非零leading coefficients的三角换基，进一步等价于全部α^j moments、0≤j≤t−1为零。这里只使用原代数等式，没有把模某个素数的消失提升成特征0消失。

## 3. 支持k与严格非零divided difference

k个不同上半原角给k个不同α_i，且w_i=q_iν_i在支撑上为非零实数。若前k−1个c消失，w属于(k−1)×k Vandermonde矩阵的一维kernel，故

w_i=C/∏_(j≠i)(α_i−α_j)，C≠0。

于是Σw_iI(α_i)=C I[α₁,…,α_k]。实divided-difference中值定理给I^(k−1)(ξ)/(k−1)!，而完全单调性保证其非零。因此原Ξ_q不可能为零。k=1时直接由I>0处理，不需要空条件外的假设。

取逆否命题：若同一个原非零q确满足Ξ_q=0，则k≥2且至少一个c₁,…,c_(k−1)非零，故first nonzero H≤k−1≤r−1。这是条件性的支持敏感约束；没有证明存在这样的关系，也没有证明所有可能q的period独立。

## 4. cyclotomic参数与χ范围

L奇数时M=L或2L，r=φ(L)/2≤(L−1)/2；L偶数时M=2L，r=φ(L)≤L/2。因此统一有r−1≤floor((L−1)/2)。在真正非零relation方向上，前一节非零c_H落在旧full-prime partition的实际χ索引范围中，故至少一个χ_h=1。

r=1的M=3,4,6没有非零relation方向，相关条件命题是空的；不能据此给空χ集合强加非零元素。其它参数下非零c_H排除固定有限范数素数后确给相应旧高prime区间的单位scalar。

这个结论不能推广为p>4D新区间的Γ_a或η_p总非零，也不对第一Schur层、Cartier deformation或rank给出新判定。若q不满足原Ξ_q=0，同样不能使用H≤k−1这一加强界。
