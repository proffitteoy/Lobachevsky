# 中间素数带的实际 Schur：底线问题精确降到两个单位条件

2026-10-04。研究原N12 integer-Jacobi小内部辅助数，不换密度、不换辅助数。以下是完整的局部精确结论；没有声称尚未证明的单位条件对整个素数带自动成立。

## 1. 真实对象和prime范围

固定混号非零q，w_+、w_->0为两个source的原整数正权，原矩阵

`S=B_q^0−E^T D^−1E`，`b=det S`。

取k≥2及

`12k+7<p<18k−6`，p>3，
`p=12m+e`，e∈{1,5,7,11}，
`n=floor(p/6)`，`r=4k−n`。

p充分大时所有单个moment分母小于2p，D至多double pole，E至多single pole。定义

`j0=k−floor(r/2)`，`ell=j0−1`，
`T={x_j,y_j:j0≤j≤k}`，`U={1,x_j,y_j:1≤j≤ell}`，
`b_T=|T|=2(k−ell)`。

精确索引为：

- e1或5：ell=m−k−1
- e7或11：ell=m−k

于是U是同一原密度下阶数ell的初始边界，和大k无关。不能只把它称作某个未知Schur radical。

## 2. 极点支持及顶部单位

由原finite harmonic与原polynomial moments直接得到：

- pB_q^0的常数及mixed x/y块为0
- pE在U的整条列为0，因此E_U本身p-integral
- pB_q^0仅支持T×T，两同轴块是相同的反三角Hankel

按d=k−j的deficit排序，末反对角为

`−chi w_-/[12(2k−floor(r/2))]`，r偶；
`chi(w_+−w_-)/[12(2k−floor(r/2))]`，r奇，
`chi=(-1)^r`。

故固定prime异常 `p|w_-(w_+−w_-)` 之外，R_T=pB_TT^0 modp为单位。潜在原周期关系排除w_+=w_-：两个N12源之差的被积函数在(0,1)有固定严格符号，故它们的周期不相等。若不使用这一关系范围而直接取相等权重，则r奇时不得应用本单位结论。

## 3. 不能省略的另一个条件：D double-pole单位

以下假设

`A=p²D ∈GL_s(O_(K,mathfrak p))`，对指定mathfrak p|p。             (H_D)

这不是普遍已证性质；独立中带推导已经在真实k3,p47块发现明确失败方向，所以不准将它默认为真。

在(H_D)下，D^−1=p²A^−1。因此

`S_TT=p^−1 Rhat+O(1)`，Rhat modp=R_T；
`S_TU∈O`；
`S_UU=B_UU^0+O(p²)`。                                              (1)

关键最后一式是因为E_U本身整，而不是仅E的某个leading coefficient在D的image中。

消掉S_TT这个真实p^−1单位块后，余下实际矩阵严格为

`S_res=B_(q,ell)^0+O(p)`。                                         (2)

这里 `B_(q,ell)^0` 正是使用同一q和密度、无内部列、只取阶数ell原边界的有限部分Gram。修正O(p)包含全部E以及顶部逆；没有删除一个可能的order0反馈。

于是若再有

`det B_(q,ell)^0 ∈O^×`，                                         (H_B)

便得到实际最终辅助数的精确赋值

`v_mathfrakp(b)=−2(k−ell)`。                                      (3)

证明：det S_TT的赋值为−b_T，而(2)在(H_B)下det为unit。式(3)针对完整scalar determinant，强于只计矩阵negative Smith rank。

若(H_B)失败，(2)的positive Smith可以抵扣顶部极点；不能仍以b_T计最终分母。这个关口在本稿始终保留。

## 4. 第二个坏prime对象有一个固定低阶来源

原B_(q,ell)^0的所有有限harmonic分母只含不超过24ell+6的prime及固定source分母。当前ell<k/2且p>12k+7，所以它在p处自动integral。令N_(q,ell)为其determinant的范数在既定完整小阶clearer后得到的非零整数分子。

在潜在关系xi_q=0下，指定embedding的B_(q,ell)^0是真实正定边界Gram，所以det非零，N_(q,ell)确非零。其它embedding无需假设正定有限部分。

若p不整除N_(q,ell)，(H_B)在p上方的全部places同时成立。重要的是，这个N_(q,ell)只依赖q、ell，不依赖大k；后续若使用跨k平均，可以对同一个小对象累计其全部prime质量，而不能对每个p重新支付一个大k高度。

必须保留两个高度限制。第一，仅有 `log|N_(q,ell)|=O(ell²)` 的prime支持上界，不能直接界下一节加权的坏prime质量，因为丢弃一个坏prime要支付额外的top维数b_T=O(k)。第二，在B0已经非unit时，`S_res=B0+O(p)` 的高lift可能进一步相消，不能把v(det B0)当作真实residual determinant赋值的上界。因此本文没有证明“按k平均已付清二次费用”。

## 5. 一个精确但尚未触发的二次底线门槛

N12中D double residue由选中u residue的A(t)=w_++w_-t生成，在Fp上与sqrt3共轭无关；因此(H_D)可由单一Fp determinant判定。对通过(H_D)、(H_B)和固定权重异常的p，两places合计Norm分母贡献恰为

`2 b_T log p`。

整个中带若无坏prime，PNT给

`2 sum_p b_T logp =18 k²+o(k²)`，

因为 `b_T=4k−p/6+O(1)`，积分为

`2 ∫_(12k)^(18k) (4k−t/6)dt=18k²`。

严格的实际下界只能写成

`logNorm den(b)≥18k²−2Σ_(p在中带但任一单位条件失败)b_T logp+o_q(k²)`。 (4)

其它prime的分母贡献非负，所以没有被不合法地丢成负项。若能实际控制该坏prime质量小于 `(18−C_J)k²`，便能证明这个候选在选定Norm-smallness判据下无法取得所需正预算；目前尚未证明这个质量界。

(4)不是新的已知分母底线常数。它精确指出中带捷径的两个必要支付项：真实D-leading determinant，以及独立于大k的低阶B0对象。仅有截断Cauchy顶部rank不足以推出18。
