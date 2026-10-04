# 低角周期权的闭包与整数滤波：下一可计算 family

2026-10-04。接 GENERAL_CORNER_EFFECTIVE_PAIRING_ZH.md。本文是内部 moment family 的严格变换公式；不把它自动当作原 Schur boundary 的多轮递归，也不声称已给出剩余正 Smith 费用。

## 1. 周期权版本

令 w=(w₀,…,w₁₁) 为固定有理周期权，定义 stripe moment

D_w(f,h)=Σ_(u=0)^2 Q_u w_(a_u mod12)/(a_u b_u)，
a_u=U+U′+A+u，b_u=V+V′+A+u。

stripe 保证 a_u≡b_u mod12。仍取同一个带 p=12m+1、k=m+r、m≥2r+1。在该素理想假定 w₁、w₂ 为单位，令

c=w₂/(4w₁)，并假定 Q(c) 为单位。

leading 两个 spike 分别是 w₁ 与 w₂/4=w₁c。因此中央 moment ring 为 Fp[t]/(t^p−c)，权仍是单位 t^(d+A−1)Q。

用 g=t^p−c。double pole 精确相消；single-pole residue 为 w₂/2−cw₁=w₁c，乘以无权原单 pole。完整 unit response 为

c[J_c(V−C)−J_c(U−D)]/δ，
J_c(a)=e_a（a≥0），c^−1 e_(p+a)（a<0）。

与前稿相同的支持证明表明整个低角属于第二 radical；对按同一 w 定义的 cross functional，下一 p-cross 同样相消。

## 2. 真正 self-pairing 的封闭变换

原始低角 self 在 modp 下的权为

w_(ν+2)−2c w_(ν+1)+c²w_ν。

两个响应的 low-low correction 合计 2w₁c²·1_(ν=1)，high-high correction 合计2w₁c·1_(ν=0)，mixed 项仍全消。因此有效周期权恰为

T(w)_ν=w_(ν+2)−2c w_(ν+1)+c²w_ν
        −2w₁c·1_(ν=0)−2w₁c²·1_(ν=1)。           (1)

所有下标模12。这个十二维有理映射描述的是已支付第一 unit correction 的实际整层，未忽略 Schur 项。

w≡1 时 c1/4，把 g 乘4后，16T(w) 正是此前的ρ=(1,7,9,…,9)。

## 3. 每一步都可整数且 unimodular，但须保实际 cross

将 c=a/b 化最简，g 乘b成为 G=b t^p−a。由于 gcd(a,b)=1，可选整数u,v使 −av−bu=1。对每对 (low,high=t^p low)，基变换

[−a,u;b,v]

属于 GL₂(Z)。因此不必把分母 b 或系数 a 的幂当作 lattice index；它们只影响 basis 的系数高度。a1,b4 的第一步可以用此前 det−1 involution。

整数新权为

w′_ν=b²w_(ν+2)−2ab w_(ν+1)+a²w_ν
      −2ab w₁·1_(ν=0)−2a²w₁·1_(ν=1)。            (2)

monic Q 商里 G 精确等于 bt−a，其 determinant 是 a²−abz+b²；除这个固定数的素因子外它为单位。相应 quotient

b(t^p−t)/Q=b t[(t¹²−1)/Q]Σ_j t^(12j)

在两嵌入的最大系数≤2|b|，仍独立于 p。域和Q均未改变。

以下系数高度估计要求 w_ν 全为整数；本研究从整权1开始，并按(2)递推，确满足该前提。若从任意有理权开始，须先保留其共同分母作整化，以整化后的系数高度计费，不能用原实绝对值代替算术height。

在整权前提下，若 W=max(1,|w_ν|)，则 |a|≤W、|b|≤4W，可粗证 max|w′|≤33W³。这个式子只给 family 参数的明确高度增长，不是全素数 Schur denominator 的预算。

## 4. 第二步显示为何不能偷用原正 Gram 论证

对第一步ρ，c=9/28，可取 G=28t^p−9。比如 partner −low+3high 给整数矩阵

[−9,−1;28,3]，det=1。

式(2) 给第二步权

(81,1953,3249,3249,3249,3249,3249,3249,3249,3249,−3023,5713)。

其第10项已经为负。因此不能说这个 canonical moment family 自动继续是原来的正密度 Gram，也不能把原 CJ 解析估计不经核验地套给它。原始完整 Gram 在整数换基后仍保持其原 positivity，但这里的 canonical modp representative 不是它的特征0 Schur lift。

下一真正问题是：把周期权 (1) 与从原顶部继承的 cross、其它 deep radical 共同追踪，才可能将此有限参数闭包变成全素数高度递归。本文没有用新定义的 weighted cross 替换实际继承 cross；这种替换需要另证。

## 5. 第一ρ的 residue mask 在整个已用素数带内为单位

令 R_ab=ρ_(a+b mod12)，0≤a,b<12。其固定整数 determinant 为

det R=98·2¹¹·(4¹²−1)/5
     =2¹²·3²·7³·13·17·241。                       (3)

证明可在辅助 cyclotomic 域计算：循环矩阵的 Fourier 特征值是λ₀=98，λ_j=−2(4+ζ^(−j))（j1..11），乘反射 permutation 的符号−1后得到 (3)。结论本身是整数恒等式，不需扩大实际辅助数的数域。

因此 p≥37、p≡1mod12、p≠241 时，这个固定 residue mask 总为 p-unit。它可用于保留 residue-channel 变换的整性。但完整 H_(r,A) 是 mask 与带分数位移的 Cauchy moments 共同组成，不能由 (3) 推其 determinant 是 p-unit，不能忽略那些真正的 Gram/Schur 素数。
