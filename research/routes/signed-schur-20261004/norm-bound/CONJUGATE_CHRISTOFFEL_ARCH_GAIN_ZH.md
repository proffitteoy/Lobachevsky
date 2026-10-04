# N12 共轭二次 Christoffel 矩阵的真实负二次 arch 范数

2026-10-04。新的完整算术费用输入。此前冻结稿不改。

## 1. 定理与实际用途

对任意固定整数 offset A≥1，令 H_n^[A]=(1/(i+j+A))，S_j=(H_n^[A])^−1 H_n^[A+j]，定义同一实际 n²阶投影矩阵

`K_±=I∓√3 S₁⊗S₁+S₂⊗S₂`。

它们是 N12 每个固定 source 在 K=Q(√3) 的两个实嵌入。**不是**把不同 source 或不同 offset 的矩阵配对。

存在一个与 A 无关的正常数 c_*，使

`log(det K_+ det K_−)=−c_* n²+O_A(n)`，                 (1)

其中

`c_*=−∫₀¹∫₀¹ log(1−x²y²+x⁴y⁴) dω(x)dω(y)`，

`dω(x)=dx/[π√(x(1−x))]`。

特别

`c_*>1079/16384=0.06585693359375`，

并有下面完全有理认证的更锐区间

`0.07257300037825312 < c_* < 0.07257300190657734`，       (2)

最后十进制显示只作便读，精确上下界由 §5 的分数定义。

因此旧逐 embedding 粗估 `det K_σ≤4^(n²)` 所产生的正二次费用可以完整删除，并换成真实负项。原 Λ/δ 列整化、顶部 row clearer、所有有限素理想费用仍须全部保留；这里从未把 det K_+ det K_− 当成已经是整数。

## 2. 同一个正交基中的精确 rank-O(n) 尾项

在 L²([0,1],x^(A−1)dx) 中采用 orthonormal shifted-Jacobi 基。令 J₁ 为 n维压缩的乘 x 算子，P 为最后一个 basis vector 的正交投影，a_n 为三项递推中连接 degree n−1 与 n 的 off-diagonal coefficient。则

`0<J₁<I`，`τ=a_n²≤1/12`，

`S₁∼J₁`，`S₂∼J₁²+τP`，                              (3)

且这些相似同时进行。第二个恒等式只来自乘 x 离开 box 后唯一的 degree n 分量；没有余项近似。

记 J=J₁⊗J₁。于是同一 n²维基下

`K_±∼Q_±(J)+R`，`Q_±(t)=1∓√3t+t²`，

`R=τ(P⊗J₁²+J₁²⊗P)+τ²P⊗P`。                        (4)

R正半定，image包含在两个最后边条带之和，故

`rank R≤2n−1`，`||R||≤2τ+τ²≤25/144`。                  (5)

较粗的 τ≤1/4 可直接由 X∈[0,1] 的方差界得到。更锐的 τ≤1/12 来自下文(9)：令 s=2n+A−1≥2，则 n(n+A−1)≤s²/4，故 τ≤s²/[16(s²−1)]≤1/12。

## 3. 低秩尾项仅支付 O(n)，不能误乘不交换的 K

对 positive definite B≥mI 和 R≥0，

`det(B+R)/det B=det(I+B^−1/2 R B^−1/2)`。

其非平凡 eigenvalues 至多 rankR 个，故比值介于1和 `(1+||R||/m)^(rankR)` 之间。

这里 Q_+(t)≥1/4、Q_−(t)≥1 对0≤t≤1。因此

`0≤log det K_+ +log det K_−`

`  −log det[Q_+(J)Q_−(J)]≤(2n−1)log(10309/5184)`。          (6)

Q_±(J)彼此可交换，而真正 K_±未被假定可交换。因

`Q_+(J)Q_−(J)=I−J²+J⁴`，                            (7)

若 λ₁,…,λ_n 为 J₁ 的 eigenvalues，(6)–(7)给

`log(det K_+det K_−)`

`=Σ_(i,j) log[1−(λ_iλ_j)²+(λ_iλ_j)⁴]+O(n)`。           (8)

(8) 的误差有明确统一上界(6)。由于0≤λ_iλ_j≤1，(7)还≤I，故单凭(6)已严格得到 log normdet≤O(n)。下一节取得负二次主项。

## 4. 不调用未核的强 Szegő 定理：初等 O_A(n) 余项

shifted-Jacobi orthonormal recurrence 的 coefficients 为（个别0/0按连续值）

`b_j=1/2+(A−1)²/[2(2j+A−1)(2j+A+1)]`，

`a_j²=j²(j+A−1)²/[(2j+A−1)²(2j+A−2)(2j+A)]`，j≥1。   (9)

特别对固定 A，b_j−1/2=O_A((j+1)^−2)，a_j−1/4=O_A((j+1)^−2)。令 T_n 是对角1/2、相邻两条对角1/4的 constant tridiagonal matrix。逐条对角求 trace norm，有

`||J₁−T_n||₁≤Σ|b_j−1/2|+2Σ|a_j−1/4|=O_A(1)`。        (10)

两者都是positive contractions，所以

`||J₁⊗J₁−T_n⊗T_n||₁=O_A(n)`。                       (11)

这里用 `||E⊗B||₁=||E||₁||B||₁` 与 ||B||₁≤n。

令 f(t)=log(1−t²+t⁴)。f 在整个实轴有有界导数。对任意有限维 selfadjoint X,Y，有

`|tr f(X)−tr f(Y)|≤Lip(f)||X−Y||₁`。                  (12)

(12) 可自足地证明：将 X−Y 分解为正、负 rank-one 更新；每次 positive 更新由 min–max 使按序 eigenvalues 全部不减，其总增量等于 update 的 trace。对 scalar Lipschitz f 求和，再逐步 telescoping；negative 更新同理。无需错误地声称 operator norm Lipschitz，也不需 X,Y commute。

T_n 的 eigenvalues明确为 `μ_j=(1+cos(jπ/(n+1)))/2`，1≤j≤n。由(11)–(12)，(8)的主双和与

`Σ_(i,j)f(μ_iμ_j)`

相差 O_A(n)。函数 `(θ,φ)↦f(((1+cosθ)/2)((1+cosφ)/2))` 在[0,π]²有界且 Lipschitz，普通二维 Riemann sum因此给

`Σ_(i,j)f(μ_iμ_j)=n²∫∫f(xy)dω(x)dω(y)+O(n)`。          (13)

结合(8)即证(1)。这个论证保留真正有限投影尾项，不把 product symbol 当作原矩阵的精确乘积。

## 5. c_* 的完全有理证书

写 u=t²−t⁴，0≤u≤1/4。则

`−log(1−u)=Σ_(k≥1)u^k/k`。

arcsine moments 为

`m_j=∫x^j dω(x)=binom(2j,j)/4^j`。

由 t=xy，两变量 moment为 m_j²。因而令

`c_K=Σ_(k=1)^K (1/k)Σ_(j=0)^k(−1)^j binom(k,j)m_(2k+2j)²`，

有精确有理界

`c_K<c_*<c_K+4^(−K−1)/[(K+1)(1−1/4)]`。             (14)

严格性来自 u在正测度集合上位于(0,1/4)。K=1给

`c₁=(3/8)²−(35/128)²=1079/16384`。

K=12给精确下界

`c₁₂=78923709471317438007794624615608935442170826340593186755511`

`      /1087507875655742442334550517570728206589733080753393979359232`，

上界为此分数加 `4^(−13)/(13·3/4)`。这给(2)，不依赖数值 quadrature 或大矩阵拟合。

## 6. 与完整 denominator 的合法接口

若之前的实际整化数为

`U_i′=δ_(n,A_i)^(2n)det K_i∈O_K`，

则在 N12 的两个实 embeddings 上，固定 source i 的 A_i 不随 embedding 变化，故

`log|N_(K/Q) U_i′|=4n logδ_(n,A_i)−c_* n²+O_(A_i)(n)`。 (15)

这里 K 的度数为2；4n来自δ^(2n)的两个 embeddings。若沿用旧Λ而非已改进δ，也可将δ换成相应Λ幂，负 arch 项仍照计。多个 sources 的 norm相乘，则(15)求和。

(15)仅改进已有完整清分母的范数上界。它不声称 U_i′ 是最小分母、不证明 q-specific joint ideal 自动相消，也不证明最终预算已过正门槛。顶部 row clearer及边界实际 Schur denominator 仍按独立完整公式支付。

## 7. 核验来源

(9)由已有 shifted Rodrigues 展开及正交 norm导出；亦核对 [DLMF18.9 的 Jacobi recurrence](https://dlmf.nist.gov/18.9) 与 [18.3的标准归一化](https://dlmf.nist.gov/18.3)。本文对(3)–(15)给出了独立有限矩阵证明，不从数值 Szegő 拟合推断渐近。

同目录 checker只核小阶有理投影 identity与(14)的精确分数，不计算原大阶 Schur determinant。
