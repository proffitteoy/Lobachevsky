# 实际 M=8、p=41 的 A₁ 余秩一证书：独立审读

2026-10-01。结论：候选数值已用独立原弦计算严格验证。原参数 M=8、L=4、D=3、J=6、p=41、q=(1,1) 满足本轮全部算术前提；B 的 mod41 秩为 2，实际第一剩余层 A₁ 的 14×14 矩阵秩恰为 13。这个实际反例否定无额外条件的“所有原方向、所有此类窗口 A₁ 都为单位”命题，不否定主猜想。

## 1. 证书指纹与独立性

作者证书 `BROWN_ACTUAL_A1_CORANK_CERTIFICATE.json`：
`5b448f45d56bd6c1b11e129420ebd9b0fef17af21b723b51d4fb810a4be42b7d`

独立复算程序 `BROWN_INDEPENDENT_M8_P41_A1_CERTIFICATE.py`：
`19a16024758ea7325ac58069a4f2107862735769cb8fff787b0effba18d38d87`

该程序以原 v 弦多项式直接提取 [v^40]，不使用作者保存矩阵、中心 Cartier coefficient 或 Cauchy 解作为输入；由已经逐符号审读的 scalar Pearson 完整有限和重建每个实际 pA residue。生成后再与作者 JSON 的全部 196 个矩阵条目及 kernel 逐项比较，完全一致。没有浮点运算。

底层计算所用公式原见未整体审定的 Pearson／carry 前稿（未整体审定，原文件仅作来源指纹） SHA-256 `9a02380743b46a0748427bad95ebd35d08c9380a43a19c69b9cb9807d9164229` 和已修正 `BROWN_ANOMALOUS_PEARSON_CAUCHY_ZH.md` SHA-256 `8cf62d512343f5f9ee0d8df19417c8ba154f563b1b6bedbf0725e79783762241`。详细同对象来源及 anomaly 证明见 `BROWN_ANOMALOUS_CENTERED_INDEPENDENT_REVIEW_ZH.md`。本例实际需要的全部前置命题现由独立补充 `BROWN_VERIFIED_PEARSON_A1_PREREQUISITES_ZH.md` 完整证明（SHA-256 `ce6b779ea2337dc33eb9ec40ff1be6f51583608f89ed4bdf56a6cd13b46afb43`），不依赖将整个未审前稿重新标为已审。

## 2. 原 family 和所有前提

L=M/gcd(M,2)=4，a=2。本原上半圆角恰为 π/4、3π/4，两者 νθ=1。不是 L=4、θ=π/2 的非本原 toy。

J=6≥(L−1)D/2=9/2；窗口为

36=2a(J+D)<41≤2aJ+2(a+1)D=42。

t_max=4(J+D)=36<41，原 m_max=4·18+6=78，41²>2m_max+2=158。41∤2M。D+1=4 被 a=2 整除，饱和匹配前提成立。

c₁=(q₁ν₁+q₂ν₂)/2=1；41≡1 mod8，所以 ν_p=1、Frobenius 固定 K。因此 γ_p=−1，是单位。故 B 的 reduction kernel 正是 C=p²A 的 reduction kernel，允许把其饱和 radical 压缩识别为完整实际 A₁。

## 3. B 的 kernel 无任何数值猜测

c=p−2aJ=17，原权 w=i+2j 最大为9。仅 (3,3) 的权为9，唯一权8是 (2,3)。所有 w≤7 的行对全部原 grid 满足 w+w′<17，因此 B mod41 的这14行严格为零。

余下两坐标按 (2,3),(3,3) 排列的 B 主块为

[[0,17],[17,14]] mod41，det=39≠0。

所以 rankB=2，radical 恰为上述14个坐标向量，整数坐标基自动饱和。顺序采用 j 外层、i 内层：

(0,0),(1,0),(2,0),(3,0),(0,1),(1,1),(2,1),(3,1),
(0,2),(1,2),(2,2),(3,2),(0,3),(1,3)。

这不是把一个任意14维子空间当作全部 radical。

## 4. 原弦完整边界与 edge 一起计算

41 上 √2 的两个像为17和24。各角取 α=2∓√2、ρ=3±2√2，并直接构造

Rθ(v)=1−αv(1−v)，Pθ(R)=4(R−ρ)²。

完整 forcing 是两角的 [v^40]Rθ(v)^hPθ(Rθ(v))^n 之和，权均为1。每次所用 R-degree≤40，所以 v-degree≤80，积分唯一 p 分母恰来自 v^40。程序使用整数模41卷积直接求这个系数，未依赖中心平移恒等式。

对 h*=41−2n、r=h*−h、t=2n，程序求

u_r=−binom(t,n)(−1)^(r−1)(r−1)!(t−r)!/t!
 +½Σ_(s=1)^r (−1)^(r−s)(r−1)!(t−r)!/[(s−1)!(t−s+1)!]·F_s。

第一行就是 γ_p=−1 的真实 p²A 边界项，不能删去。所有 factorial 分母参数在 0,…,t<41 内。第二行含两个 actual primitive chords 的全部边界 correction。因此输出是原 A 的真实 pA residue，而非 B derivative、forcing rank 或另一个 Gram。

单位补块 Schur 的交叉修正含 p²，除 p 后模 p 消失；所列14×14 U 主块确为 actual A₁。

## 5. 秩13的有限域精确证据

作者 JSON 列出整个矩阵。按上述顺序，非零向量

z=(34,8,16,38,35,16,25,6,16,19,23,18,25,1)ᵗ

满足 A₁z=0 mod41。删去第0行、第0列所得13×13 principal minor 的 determinant 为13 mod41。

独立程序分别直接验证全部14个 kernel 方程并通过模41消元求该 minor。故 rank≤13 与 rank≥13 同时成立，严格得 rankA₁=13；不是从近零 determinant 或浮点阈值判断。

## 6. 可推出与不可推出的范围

这个反例推翻一个具体的无条件普适 unit 充分命题。它不是全参数 rank profile 定理；没有确定剩余一维下一 Schur 的 λ=0 或正 λ，因此不自动推出 full stack 有正 Smith 内容。

还须区分方向量词：q=(1,1) 是合法原算术方向，而且其原实 period 组合为正，不能满足未知关系 Ξ_q=0。故本例不能单独反驳明确把 Ξ_q=0 作为前提的条件命题。

若仅为排除“正 q 特殊”的混淆，可取混合符号整数方向 q=(14,−27)。它模41为14(1,1)，故 A₁同样乘14、秩仍为13，γ_p=27为单位；但这仍不证明该 mixed 方向满足任何实 period 关系，也没有核定其任意额外 signed-dominance shift 条件。上述精确反例的正式范围仍以已写明的算术前提为限。
