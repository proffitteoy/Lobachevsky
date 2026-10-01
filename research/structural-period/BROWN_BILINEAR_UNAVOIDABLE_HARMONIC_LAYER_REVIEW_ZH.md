# 不可删除 harmonic denominator 层：独立复核

2026-10-01。结论：通过，正文无需修改；

被审文件：`BROWN_BILINEAR_UNAVOIDABLE_HARMONIC_LAYER_ZH.md`。
SHA256：`351bba881a9836684a42374d82084b36064e6cea58e4fab2ea5ecc293082ec1e`。

同一 actual bilinear 矩阵的已审来源：`BROWN_CYCLOTOMIC_BILINEAR_HILBERT_AUXILIARY_ZH.md`，SHA256 `5361dfbd673defd0b0f5a49f6cfe6393d8efc0dc36db7c76704d35c68070a884`。

## 1. 实际矩阵方程确实强迫一层

C_(i,j)=Σ_(a=0)^d F_a/(i+j+a+1)，F_a∈Z，0≤i,j<D。每个正分母至多 2D+d−1，而正文假设 p²>2D+d，故每项在 p 处 valuation≥−1，求和后的 entry 亦如此；任何项间取消只会提高 valuation，不损坏结论。

p≤D 保证 row i=p−1 实际存在，其 v_f entry 恰为 p^−2。若全部 z_f coordinates p-integral，Cz_f 该 row 的每个乘积及其和 valuation 均≥−1，不可能等于 p^−2。因此至少一个 actual rational coordinate 的 valuation≤−1。这个结论不要求其他 rows 的 generic rank，不使用 detP_D 是否可约，不依赖 q，也不排除某些 conductor primes。

C 对所有 D 正定且有理，故 z_f=C^−1v_f 确实为定义良好的有理向量。该 denominator 结论本身不需要 eventual nonzero 的 D₀；仅在随后使用完整 A 的 exact identity 时取 D≥D₀ 即可。

## 2. 从全部 moving primes 到实际 fractional ideal

设 d_f 为 z_f 的最小正整数 common denominator。每个指定 p 都整除 d_f。更严格地，将各坐标写成 b_i/d_f，最小性等价于 gcd(d_f,b₁,…,b_D)=1；整数 Bezout 给

Z+Σ(z_f)_i Z=d_f^−1Z。

扩张至 O_K 后等式仍成立。所以实际 𝔍=O_K+sO_K+Σ(z_f)_iO_K 包含 d_f^−1O_K。fractional ideal 的 inclusion 与 norm 反向，得到

Norm𝔍≤d_f^−r，故 −logNorm𝔍≥r logd_f
≥r[θ(D)−θ(√(2D+d))]。

d=φ(M) 固定，由 PNT 最后方括号为 D+o(D)，准确得到 (3)。这是对每个 D 的整个显式 prime 区间作统一论证后求和，没有把 fixed-prime 渐近偷换成全局一致估计。

同一 rational denominator p 在每个 𝔭|p 的 valuation 至少为 −e_𝔭。全部 residue-degree 权重之和 Σe_𝔭f_𝔭=r，等价于 Norm(pO_K)=p^r。故 ramification 不削弱 r 因子。加入 s 只会增大 𝔍，令其 norm 更小，不能用 cancellation 消掉已经包含的 d_f^−1O_K。

## 3. 与真实 bilinear error 的比较

前稿已审 exact identity 使用相对 covolume，且保留非对称矩阵的正确首行 z_f。若仅 designated Ξ_q=0，则 s=−a_D(q) 在该嵌入为非零小量；其他 embeddings 的 σ(s) 与各自实际 Ξσ 比较而保持有界。已证结果仅给 |Norm(s)|≤Cρ^−D。这里不能把 Gram 的平方误差 ρ^−2D 代入，也不能人为增加 zero embeddings。

对 [0,1] 的 Bernstein ellipse，通过一点 ζ 的参数满足 (ρ+ρ^−1)/2=|ζ|+|ζ−1|。每个 primitive root |ζ|=1，所以该和≤3。因而首次遇根的参数满足 ρ_*≤3+2√2，且 log(3+2√2)<2。

任何真正覆盖全部 ideal cost 的线性 upper 都必须至少允许系数 r，因为实际 cost 已由 §2 下界为 rD+o(D)。使用现有单个关系嵌入的误差指数，即使把可选的所有其他算术费用都设为零，显示的充分指数仍至少为 r−logρ_*，在 r≥2 时严格正。选择 ρ<ρ_* 只使当前比较更差。

这里下界约束的是可用于该充分证书的 cost upper，不是实际 norm product 的下界。用 |Norm(s)| 的 upper 不能反推出其 actual decay 不会更快；正文保持了这个区别。

## 4. 范围、端点与后续所需结果

非平凡 real cyclotomic degree r≥2 的范围准确。r=1 对应 M=3,4,6，其单个 normalized period 为正，任意非零 rational q 的 period 已非零；正文不把该情形包装成新进展。

原稿所说 Λ>r 是获得严格负 linear-in-D coefficient 的必要条件。它不排除在 Λ=r 时由更细 sublinear 项发生的其他现象，也不排除未来证明实际 error 具有更快指数或更多真正 zero embeddings。

结论：一层 rD+o(D) 的 actual ideal denominator cost 已证明，且它与未知 cofactor primes 无关。单独优化 P_D prime-content 无法使“现有单次 exterior-error estimate + 合法完整 cost upper”这一证书胜出。未证明 actual error 的下界，未证明此辅助 family 永远失败，更未由未知 numerical relation 推出 Galois 共轭关系。
