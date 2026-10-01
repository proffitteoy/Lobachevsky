# Ordinary-Hilbert bilinear auxiliary 的不可删除 harmonic denominator 层

2026-10-01。已独立审读通过。依赖 BROWN_CYCLOTOMIC_BILINEAR_HILBERT_AUXILIARY_ZH.md 的同一矩阵与exact ideal。此结论决定是否值得继续只优化固定block P_D。

## 1. 真正不可删除的一层

C_(i,j)=Σ_(a=0)^d F_a/(i+j+a+1)，0≤i,j<D，F=Φ_M∈Z[y]，
v_f=(1/(i+1)²)，z_f=C⁻¹v_f∈Q^D。

对每个prime满足

sqrt(2D+d)<p≤D，                                     (1)

所有C entries的denominator小于p²，所以v_p(C_(i,j))≥−1。但是v_f在i=p−1处的valuation恰为−2。如果z_f全部坐标在p处整，则Cz_f全部entries valuation≥−1，与Cz_f=v_f矛盾。因此

min_i v_p((z_f)_i)≤−1。                              (2)

该证明只用实际矩阵方程；不依赖detP_D是否有新prime，不依赖q，不假设generic rank，也不通过一个粗clearing估计猜测下界。

令d_f为rational vector z_f的最小正整数common denominator。(2)给∏_(p in (1))p | d_f。由于1与z_f坐标生成fractional Z-ideal d_f⁻¹Z，实际

𝔍=O_K+sO_K+Σ(z_f)_iO_K

包含d_f⁻¹O_K。于是

−logNorm(𝔍)≥r Σ_(p in (1))logp=rD+o(D)，r=[K:Q]。    (3)

加入s只能增大fractional ideal，使denominator费用更多；不能消掉(3)。全部ramification也已由Norm(pO_K)=p^r正确计入。

## 2. 与真正 exterior-root error的必要比较

前稿exact identity为

|Norm(detA)|covolΓ=|Norm(s)|/Norm(𝔍)。                 (4)

若只知道designated Ξ_q=0，则前稿实际bilinear approximation证明的norm decay是

|Norm(s)|≤Cρ^(−D)，1<ρ<ρ_*，

其它embedding的Ξσ仍未知。primitive roots都在unit circle。对[0,1] Bernstein ellipse，参数满足

ρ+ρ⁻¹=2(|ζ|+|ζ−1|)≤6，

所以ρ_*≤3+2√2，logρ_*<2。                           (5)

由(3)，任何正确的complete ideal-cost upper在D阶系数上至少为r。即使把detP_D的全部成本和前稿safe upper中的第二个LCM都完全消掉，使用现有已证error rate组成的最乐观指数仍至少为

r−logρ_*>0，r≥2。                                   (6)

因此，对所有非平凡cyclotomic degree r≥2，单独优化P_D prime-content不足以令当前显示的norm certificate为负。

## 3. 必须改变的结构与严格范围

要获得linear-in-D norm contradiction，必须证明真正的norm-error指数Λ严格大于实际ideal-cost指数；(3)迫使Λ>r作为必要条件。可以尝试：

* 获得比现有单次exterior polynomial projection更快的同一原period error；
* 改变cross/log functional，使Cz=v_f不再强制(2)的一层；
* 证明更多实际zero embeddings，从而使已知decay指数相加。

目前没有证明后两种条件。特别不能把未知numerical period relation作Galois共轭来人为增加zero embeddings。r=1的原单period非零本来由positivity解决，不能把它作为非平凡Milnor范围的突破。

(3)是actual ideal的真实下界；(6)是“当前已证error +任何合法cost upper”的证书障碍。本文没有证明实际error不可能更快，也没有证明该auxiliary family在更强分析下永远失败。

## 阅读导航

[独立审读与准确范围](BROWN_BILINEAR_UNAVOIDABLE_HARMONIC_LAYER_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。
