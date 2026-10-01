# 固定 sign correction：独立复核

2026-10-01。结论：通过，正文无需修改。

被审文件：`BROWN_CYCLOTOMIC_FIXED_SIGN_CORRECTION_ZH.md`。
SHA256：`683959e116e09ff1f97c3151a8c7f73d23e2475535737ab9c33b5afbdbeaf67a`。

依赖的已审 compact integral 与相对 covolume 定理：`BROWN_CYCLOTOMIC_IDEAL_RANK_ONE_AUXILIARY_ZH.md`，最终 SHA256 `2989dc6284a14adb624e675bacd322afda00a969393abfa266d754fcfc1d46f1`。

## 1. Active factors 必須先约去

每个 active 二次因子 dθ(y)=y²−2cosθ·y+1 的系数在 O_K 中；不同 upper-half primitive angles 给互素因子。在 dθ 的任一复根处，Q 只有 wθ Φ/dθ 一项存活，且 wθ=qθνθ≠0，所以它不为零。因此 gcd(Q,Φ)=1 的断言正确。若把 inactive 因子也留在该 Φ 中，则可能产生共同因子；正文准确地区分了 active Φ 与完整 F=Φ_M。

任一实嵌入只置换 primitive conjugate quadratic factors，互异性保持。这些因子在实区间上为 (y−cosθ′)²+sin²θ′>0。故每个 Φσ 在 [0,1] 都有严格正最小值。σ(Q) 非零，且 coprimality 也由嵌入保持。权重中的原 ν 完整保留；其共轭即使改变符号也不损坏此论证。

## 2. Bezout multiplier 与所有嵌入正性

由 coprimality，K[y]/(Φ) 中 Q 可逆，存在唯一 degree<degΦ 的逆代表 U。有限多个实嵌入下，max|Uσ|/minΦσ 均有限，故一个固定正整数 c 可以同时使 Sσ=Uσ+cΦσ>0。

关键恒等式是 R=QS≡QU≡1 modΦ，而新密度的 numerator 是 RQ=Q²S。它在每个嵌入上非负，且除 Qσ 的有限零点之外严格正。端点 −log y 可积，分母 Φσ 无零点；所有乘子均为固定次数。因此每个非零实多项式的平方积分都严格正。这里无需假设原 q 同号，也无需先给 degree 限制，更无需 growing J 或渐近 signed localization。

## 3. 同一原 period 与完整整数 basis

R−1=ΦT，其中 T∈K[y] 为固定多项式。故新总质量严格为 Ξ_q+a_*，a_*=∫(−log y)QT∈K。它不是新 period，也没有增加 logarithmic 常数。

完整 F=Φ_M 属于 Z[y]，且 active Φ 在 K[y] 中整除 F。任意 c+Fp、c′+Fp′ 的乘积乘 R 后，在 active quotient 中恰等于 cc′。因此其积分的原 period coefficient 精确为 cc′，不是受到 Q 或其分母缩放的系数。特别地，整个 Gram 的 period 矩阵仍是 e₀e₀ᵗ。

正文 v_i 与 C_(i,j) 的分子分别为 (F/Φ)Q²S·y^(i−1)、(F²/Φ)Q²S·y^(i+j−2)，都是 K[y] 中真实多项式。不存在只在 formal quotient 上成立、实际积分却有残余极点的问题。basis 1,F,…,Fy^(D−1) 线性独立，且全部为整数多项式。因此所有嵌入、所有 D≥1 的 G′、C 都正定。

分母方面，QT、(F/Φ)Q²S、(F²/Φ)Q²S 的次数和系数均只依赖固定 M,q。可取一个固定正整数 δ 同时使这些系数成为 O_K 整数，并取固定 B 使所有所需 moment 次数加 1 不超过 2D+B。于是

δ·lcm(1,…,2D+B)²·A′ ∈ Mat_(D+1)(O_K)。

该表达覆盖 corner a_*、所有交叉项和 C，以及所有嵌入。δ 并非对变化的 q 一致；本稿只讨论固定 q。若在增长维数中把 δ 用作统一清分母乘子，其总 log-index 可达 O_(M,q)(D)，不能在随后线性误差预算中当作零。正文没有给出这种后续预算，也没有省略 δ 的存在。

## 4. J=0 的真实 Schur error

对任一嵌入，正定二次型的配方恒等式给

Eσ=Ξσ+σ(a_*−vᵗC^−1v)
=min_(deg p≤D−1)∫(1−Fp)² dμ′σ>0。

有限 D 时 1−Fp 不可能为零多项式，因为 F 非常数；所以此处的非零性是精确结论。分母中 active Φ 的选择并没有改变变分约束所用的完整 F。

完整 F 的所有根在 [0,1] 外，故对任意固定 1<ρ<ρ_*，1/F 的 Chebyshev 逼近提供 degree≤D−1 的实多项式 p，使 sup|1−Fp|=O(ρ^−D)。总质量有限，立即给 Eσ≤Cσρ^−2D。有限多个 σ 可统一常数；这里是真正取 J=0，未将 growing shift 隐藏在某个新参数中。

在原 designated Ξ_q=0 的条件下，s=E_id>0，故 det A′=det C·s≠0。其他 σ(s)=Eσ−Ξσ 仍按它们各自的真实积分解释，均有界；因此至少一个 zero embedding 给 |Norm(s)|≤Cρ^−2D。没有把未知关系共轭到其他嵌入。

## 5. 算术范围与核查结果

已审有限模证明对本 A′ 原样适用，采用 covol(O_K^(D+1))=1 的相对归一化。因而正文 (4) 的 exact ideal 恒等式成立，且保留 𝔍′=O_K+sO_K+Σz_iO_K 的全部 prime ideals。固定 sign correction 并不控制求逆所产生的新 prime 分母，也不证明 permanent、Christoffel determinant 或 cofactor 为 unit。

独立精确代数核查另取 M=5、K=Q(√5)，分别使用仅第二角 active 的 q=(0,−2)，以及 Q 在区间内可能变号的原 q=(1,−2)，保留 ν₂=(√5−1)/2。检查了 active Bezout 恒等式及 D=1,2,3 时完整 F basis 的全部交叉产品 reduction；均通过。这些例子用于确认 active/full 两种因子的区别及原权重，普遍结论由以上证明给出。

认证结论：全原固定 q、全部实嵌入、全部 D≥1 的正性与同一 period closure 成立；真正非零指数小 Schur error 可在 J=0 获得。未认证任何 cofactor ideal 的线性高度或最终 period 不等式胜出。
