# inverse-residue 三段返回排除独立审读

2026-10-01。审读源 EULER_POLARIZED_EXCEPTION_EXCLUSION_ZH.md，SHA256 e5c15e8dc7f93788613bc7c617e122bda6816218117e7a909e7338de0eac3512；状态和链接修订后的源 41199d8d043a34f5835f98483e6fbbefd3a9e984f52cf9ea2437b85e837bfad0 已读回核准。最终源 dff586299c78b480681bea1091269e2ca67ff80d5d720483cf2bf4819b850ea4 仅将审定称呼改为中性表述，数学未变。结论通过，范围严格限正文 (T)。

## 1. 真实函数到有限 forcing 的必要条件

按 Taylor 系数独立核验 L₄(f⊙k)=Θ²((L₂,Θf)⊙k)：k_n/k_(n−1)=(n−1+β)(n−β)/n² 正好使两侧系数相等。该 identity 在继续后仍成立。

终稿补入的缩圈 u=xv 与远端展开保留非负幂，避免只用 monodromy 特征值断言无极点。有限 forcing 经两次 full Euler 后最高 log² 在整数幂处，完整系数可由实际 row 逐项读取。

若返回 Y 可填，Θ²a₂=0 只给 log² 系数 a₂ 为常数，不能直接判零。正文再用 L₄Y 的常数项为0，迫2a₂(0)=0，补齐这个关键缺口。

## 2. 全向量核与精确矩阵递推

完整整数 Puiseux 部分由有限 monodromy 平均 P 给出。Φ 是实际分支函数基，k_n 全不为零；因此 K(ΦV) 恒零当且仅当 V=0。这里没有以四块坐标固定取代实际 period-row kernel。

从正文 D₀、D₁ 独立计算，确得

K(D₁w)=S K(w)+[(X−I)²+sX]a+[(X−I)(S−I)−sI]b。

又 Δ=D₀^M−I 的两步作用为正文所列，Δ³=0。对 e=(v,0,0,0)、Xv=v，有 K(D₁^n e)=sH_n(S)v。代入 Δe 的相应项时，(X−I)²T 与 M(X−I) 精确相消，剩下 s²C；Δ² 项给 s²M²D。因此 (3.1) 对全部整数 m,n,r 成立，包括负幂，不是有限 word 检验。

## 3. 正性只用于原有限群

在有限 monodromy 群的酉内积中，P 是正交投影。逐式核验 (4.1)、XT+(XT)*=M(MP−I)，以及 (S^(-n)−I)H_n 与其 adjoint 之和。它们给 Re⟨v,C⟩=M²||Pu||²/2，整向量二次式与 v 配对后正好是 s²M²r²||Pu||²/2。

故 r≠0 的可填返回迫 PS^n v=v，再由酉范数等号迫 S^n v=v。整个论证没有要求卷积后的 Hermitian form 正定，也不依赖某个 Bernoulli 标量是否恰好为零。

## 4. 回到 canonical target 及范围

forcing 固定后，B^n f−f 落在齐次 Legendre 空间。原 η=0 所给有限 target 轨道，使一个有限几何和算子杀掉该差；该算子在 unipotent Legendre 空间的特征值均为正整数 k，故可逆。于是 B^n f=f，再由精确 target 阶得 M|n。反方向 r=0 或 M|n 都直接回到已证 canonical 固定循环。

因此，当 m+n≡0 modM 时，全部整数 r 的可填解恰为正文列出的已知退化，没有遗漏非零整数例外。该结论不判 m+n 非零余数的三段词、更长交错词或完整 stabilizer；未产生新可胜的曲面，也没有改善分母成本。
