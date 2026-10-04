# 实际共同 trial block 的 Mellin 分解与高素数公共因子

2026-10-04。对象严格是 `INTEGER_JACOBI_COMMON_INTERIOR_ZH.md` 的同一个完整 block、同一个 `b=Z/(C_k U)`、`U=det(ell_k D)`。不改变 q、内部 span、period、两个 K=Q(sqrt3) 嵌入或真实 dxdy 权。本稿未使用素数扫描、数值 determinant 或 primitive-lattice content。新因子和另一个 lattice/content 因子如果重叠，不能未经核对直接相加。

## 1. 先报新结论

令选中的独立原始列中，plus/minus 列数分别为 d_+,d_-；故 d_+≤k+1、d_-≤k。对于

    18k+6 < p ≤ 24k+5, p 为素数，n_p=floor(p/6), r_p=4k−n_p，

定义

    δ_p=(d_+−r_p−1)_+ + (d_-−max(0,r_p−1))_+,
    F_k(d_+,d_-)=∏ p^{δ_p}。

则在 O_K 中同时有全阶精确整除

    F_k | Z,                 F_k | U。                         (1)

因此仍然保留实际 detD 的全部分子素数，却有

    b=(Z/F_k)/[C_k(U/F_k)]，
    log Norm den(b) ≤ 2 log C_k + 2d log ell_k
                      + log|Norm detD| − 2 log F_k。           (2)

满计数 d_+=k+1,d_-=k 时

    log F_k = 6k²+o(k²)。                                      (3)

即使实际 rank 较低，原上界里的 `2d log ell_k−2 log F_k(d_+,d_-)` 对两个 d 都单调递增，故可统一用满计数上界。原保守全素数预算因此严格改进为

    log Norm den(b) ≤ [300+2 C_J]k²+o_q(k²)。                   (4)

原常数是 312+2 C_J。本次只下降 12，仍远大于 C_J，未得到正预算。

这里的 Dirichlet 算子只证明**多项式高次数 jets 的线性关系**；实际积分始终用 dxdy。没有把实际密度换为 Dirichlet 权。

## 2. 同一个共同密度及所有精确 Mellin 参数

记 u=xy、X=x^6、Y=y^6、t=XY=u^6、R=1+t。q 的两个非零分量异号；将未移位源和移位源的正权记为 w_+,w_-，它们的二次参数记为 z_+,z_-，其中 z_-=-z_+、z_+∈{sqrt3,−sqrt3}。于是

    A(t)=w_++w_-t， B(t)=z_+w_+ + z_-w_-t，
    W_1(u)=R rho_q(u)
          =A(t)(1+u²)²+B(t)u(1+u²)，
    W_2(u)=R² rho_q(u)=(1+t)W_1(u)。                          (5)

若 p_i=g_i/R，则实际矩阵逐项严格为

    E[i,b]=∬ p_i(X,Y) b(X,Y) W_1(u) dxdy，
    D[i,j]=∬ p_i(X,Y) p_j(X,Y) W_2(u) dxdy。                 (6)

写 A_0=A_4=A、A_2=2A、A_1=A_3=B，则 W_1=Σ_(r=0)^4 u^r A_r(t)。特别没有 u^5 residue。

对多项式 F，令 M_F(a)=∫_0^1 t^{a−1}F(t)dt，并令 α_r=(r+1)/6。定义 e_h=X^{2h} (h≥0)，e_h=Y^{−2h} (h<0)，其中 e_0=1。真实物理积分是

    Φ_(r,0)(F)=∬u^r F(t)dxdy =−M_F'(α_r)/36，
    Φ_(r,h)(F)=∬u^r e_h F(t)dxdy
       =[M_F(α_r)−M_F(α_r+2|h|)]/(72|h|), h≠0。             (7)

等价的一般公式为

    ∬ x^a y^b F((xy)^6)dxdy
       =[M_F((b+1)/6)−M_F((a+1)/6)]/[6(a−b)]，a≠b，
       =−M_F'((a+1)/6)/36，a=b。                             (8)

这里的 1/36 来自 dxdy=X^(−5/6)Y^(−5/6)dXdY/36。triangle (a,b) 坐标下对应真实密度是

    (1/18)c^(−5/6)/sqrt((a−b)²+4c) da db，

不是 Dirichlet 权。

所有 p_i 的单项式指数差都为偶数，因而唯一写成 p_i=Σ_h e_h f_(i,h)(t)，f_(i,h)∈Z[t]。设

    κ(h,l)=|h|+|l|−|h+l|， e_h e_l=t^κ(h,l)e_(h+l)。

原边界 b=e_l，l∈{0,±1,…,±k}。实际全矩阵的统一精确公式为

    E[i,e_l]=Σ_(h,r) Φ_(r,h+l)(t^κ(h,l) f_(i,h) A_r)，
    D[i,j]=Σ_(h,l,r) Φ_(r,h+l)(t^κ(h,l) f_(i,h)f_(j,l)(1+t)A_r)。 (9)

这包含全部对角 Mellin 导数；不能把这些 double poles 删除。

## 3. Rodrigues/Beta 公式，包括实际角向权不匹配

J_(m,b)(t)=P_m^(b,0)(2t−1) 的整数系数公式与 Rodrigues 公式为

    J_(m,b)=Σ_(v=0)^m (−1)^(m−v) binom(m,v)binom(m+b+v,v)t^v，
    (1−t)^b J_(m,b)= (−1)^m/m! · d^m/dt^m[t^m(1−t)^(m+b)]。  (10)

对于整数 m,b,c≥0，Re α>0，令 R_(m,b,c)(α)=∫t^(α−1)(1−t)^c J_(m,b)dt。分部积分给出不需要 c=b 的精确公式

    R_(m,b,c)(α)
      =1/m! Σ_(l=0)^m binom(m,l)(−1)^l
         (c−b)_(fall l) (α−1)_(fall m−l)
         Beta(α+l,c+m−l+1)。                                 (11)

边界项均消失：在 t=0 的幂至少 Re α，在 t=1 的合并幂至少 c+1。右侧随后给有理函数恒等式。

只有 c=b 时，(11) 才直接缩成

    R_(m,b,b)(α)=(α−m)_m (m+b)!/[m!(α)_(m+b+1)]。             (12)

角向因子有精确展开（j≥1）

    C_j=Σ_(r=0)^j (−1)^(j−r) 4^r j/(j+r) binom(j+r,2r)
                   (X−Y)^(2r)(1−t)^(2j−2r)。                (13)

实际径向参数 b=4j，而这里 c=2j−2r。故不能不经(11)直接把(12)当成所有真实 E/D 的分母约简。产品矩也完全有限：将第二个 J 按(10)展开，再把每项写成 R_(m,b,c)(α+v)；含 log t 的矩是对 α 求导。

实际 quotient p 的精确有限构造如下。对 f(t)=Σ f_vt^v 定义整数算子

    Δf=(f(t)−f(−1))/(1+t)
       =Σ_(n=0)^(deg f−1) t^n Σ_(v=n+1)^(deg f)(−1)^(v−n−1)f_v。 (14)

将每个实际 trial P_i=Σ_h e_h F_(i,h)(t) 按(10)(13)展开，则其稀疏边界保证 F_(i,h)(−1)=lambda_i beta_(i,h)，所以

    f_(i,h)=−ΔF_(i,h)。                                      (15)

(9)–(15) 是实际 E,D 的无新 period、有限 Rodrigues/Beta 表示。它们本身不计作预算进展；预算下降来自下一节的全阶公共因子。

此外，原稀疏边界下必须保留

    g^-_(k,j)=(X²−Y²)g^+_(k−1,j)
                 +lambda_(k−1,j)(t²−1)A_(j−1)，j≥1，          (16)

A_0=0；j=0 时没有额外项。不能把 R 商中的 t²=1 当成原多项式恒等式。

## 4. Plus 共同特征方程及高次 jet 维数

置 v=X−Y，N=2k。所有 plus P_j 都满足

    L P_j=−N(N+1)P_j，
    L=(1−t−v²)∂_vv+t(1−t)∂_tt−2vt∂_vt
        −2v∂_v+(1−2t)∂_t。                                 (17)

可由(10)和 Chebyshev 方程直接代入验证；它也是 triangle Dirichlet(-1/2,-1/2,0) 的多项式算子。这里只使用多项式恒等式(17)。

按 v,t 的普通总次数写 P=Σ_(d=0)^N H_d。Euler 算子 T=v∂v+t∂t 给

    L=−T(T+1)+L_1+L_0，
    L_1=−t∂_vv+t∂_tt+∂_t， L_0=∂_vv，
    [N(N+1)−d(d+1)]H_d=−L_1H_(d+1)−L_0H_(d+2)。             (18)

因此顶齐次部分 H_N 唯一决定 P。所有分母只来自 (N−d)(N+d+1)，其素因子≤2N=4k。

赋予 weight(v)=1、weight(t)=2，也就是 X,Y 的普通总次数。L_1、L_0 均不增加这个 weight。由于 P 为 v 的偶多项式，

    H_N=Σ_(h=0)^k a_h v^(2h)t^(N−2h)，

第 h 项的 weight 为 2N−2h。由(18)，weight≥2N−2r 的全部系数只依赖 a_0,…,a_r。故对于 p>4k，约化模 p 后，这些高次 jets 的列空间维数至多 r+1。这个结论来自全阶线性递推，不是有限 rank 实验。

plus quotient 的最高 weight 至多 M_+=4k−2。由 (1+t)p=lambda beta−P 在无穷远的形式除法，高 jet 的第 r 层在 r≤k−1 时看不到边界项（beta weight≤2k）。所以

    rank{plus p 的 weight≥M_+−2r jets} ≤ r+1，0≤r≤k−1。     (19)

minus 的 P^-=(X²−Y²)P^+_(k−1,j)，最高 weight 为4k−2；其 quotient 最高 weight M_-=4k−4。相同论证及较低次数边界项（包括(16)）给

    rank{minus p 的 weight≥M_-−2r jets} ≤ r+1，0≤r≤k−2。    (20)

在两式中 p>4k 已足以使递推分母可逆。

## 5. 真实物理 double-pole residue 的精确秩

p_i 每变量次数≤2k−1，而 W_2 的 u 次数≤16。所以 D 的单项分母≤24k+5。若 p>18k+6，则2p>24k+5，分母最多只出现一次 p。E 的未乘边界变量方向分母≤12k+5<p，故 E 只有 simple poles。

素数 p>3 只有 residue1或5 mod6。写 n=floor(p/6)。在 p²D mod p 中，两分母同时等于 p 的项只能来自 W_2 的 u^0或u^4 residue；它们的 t 多项式同为(1+t)A(t)。故精确有

    p²D[i,j] mod p
       =[X^nY^n] ((1+t)A(t)p_i(X,Y)p_j(X,Y)) mod p。          (21)

所有其他项乘 p² 后均为0 mod p。这个式子保留真实 W_2 与 dxdy，也在两个数域嵌入下同时成立。特别 residue 矩阵实际是有理 F_p 矩阵。

D 在 plus/minus 之间严格为0。对 plus 区，(21) 只看到每个 p_i 中 weight≥2n−4k−2 的部分；按 M_+=4k−2，这恰是 r_+=4k−n 的高 jet。对 minus 区，它只看到 weight≥2n−4k，对应 r_-=4k−n−2。只要 n≥3k+1，(19)(20) 的范围成立。若 r_-<0，该区 residue 全为0。因此

    rank(p²D_+ mod p) ≤ min(d_+,4k−n+1)，
    rank(p²D_- mod p) ≤ min(d_-,max(0,4k−n−1))。             (22)

## 6. 同时作用于整个 block 与内部 determinant

在本素数区间 v_p(ell_k)=2。将原完整 block 的顶部按 c_j 清整，底部按 ell_k 清整，得到原整数矩阵 M，其 determinant 为 Z。

因 E 只有 simple poles，M 的全部底部交叉项 mod p 为0；底部 D 块的 residue 只比(21)多一个非零有理 scalar。因此 M mod p 的秩至多 s+d−δ_p，故

    p^δ_p | det M=Z。

同一 residue 秩计算对 ell_k D 本身给

    p^δ_p | det(ell_k D)=U。

这些整除在 O_K 中成立：p>3 不分歧，且 residue 矩阵为 F_p 上的矩阵；可在 Z_(p) 上提升 row elimination，同时对两个素理想/两个嵌入成立。互异 p 的因子相乘即得(1)。实际 detD 的其它任何素因子均保留。

## 7. 全阶渐近计费及未知实际 rank 的处理

取满计数时，除了常数宽度端点，δ_p=2(floor(p/6)−3k)+1。PNT 的部分求和给

    log F_k
      =∫_(18k)^(24k) 2(x/6−3k)dx +o(k²)
      =6k²+o(k²)。                                          (23)

若删去一条独立列，2d log ell_k 下降2 log ell_k，而2 log F_k 至多下降2Σ_(18k+6<p≤24k+5)log p。后者≤2 log D_(24k+7)，前者=4 log D_(24k+7)。所以整个表达式对 d_+,d_- 递增，允许无条件以上述满计数代替；不需要声称实际 d 总是2k+1。

沿用原稿另外两项 2log C_k=120k²+o(k²)、log|Norm detD|≤2C_J k²+o_q(k²)，底部费用从192降至180，得到(4)。这项改进尚不能解决原算术预算。

## 8. 对 primitive saturation 的稳定性：应重证秩，不能盲乘重叠因子

上述高素数因子并不依赖原始 g 列的系数 content。它可以在**同一有理内部空间的任意整多项式基**上重新证明，因此能在先 primitive 化后使用，而不把同一个 p 因子重复扣除。

### 8.1 Plus 的整系数内蕴约束

任意位于 plus 有理 span 的整多项式 g，都是 X↔Y 对称、总次数偶的多项式，故 g∈Z[v²,t]。解释：整对称多项式环是 Z[X+Y,XY]；总次数偶使 X+Y 只出现偶次，再用 (X+Y)²=v²+4t，不引入分母。该 g 的普通(v,t)次数≤N=2k，并满足

    wt[(L+N(N+1))g] ≤ 2k。                                  (24)

原因是每个原始 g=lambda beta−P 中 P 满足(17)，beta 的 weight≤2k，而 L 不增加 weight。这个条件是有理 span 的线性条件；对整 g，(24) 的所有高weight系数是**精确为零的整数**，所以除去任何原始 content 后仍可模 p 使用。

将(18)替换为同一个带低weight右端的递推。当研究 weight>2k 的 jets 时，右端没有贡献，且递推中所有操作不增weight。因此(19)原封不动成立于 saturation 的 plus 整列空间中。

### 8.2 Minus 的内蕴约束

任意位于 minus 有理 span 的整多项式 g 都是反对称、总次数偶，因此被 A_1=X²−Y² 整除，且 q=g/A_1∈Z[X,Y] 为对称、总次数偶多项式。整除可先在 Q[X,Y] 看出，再因 A_1 对 X 首一用整数多项式除法。

置 N'=2k−2。由(16)，每个原始 q 与一个 degree-N' 的 plus eigenpoly 之差的 weight≤2k−2。注意额外项

    (t²−1)A_(j−1)/A_1

的 weight≤4+(2j−4)=2j≤2k−2，j=1 时为0。因此整个有理 span 的整 q 都满足

    deg_(v,t) q≤N'， wt[(L+N'(N'+1))q]≤2k−2。                (25)

同一非增weight递推给(20)，没有删除低阶稀疏边界修正。

### 8.3 p 局部重做完整 block

任意整内部基中的 g 仍被 R 整除，p_i=g_i/R 仍整。对 p>18k+6，投影 (1±swap)/2 在环境整多项式模上是 p-local 整的。对于 saturated 格 Λ=V∩Z[X,Y]，swap 保持 Λ，故这些投影给 Λ_(p) 的直和分解；取 sector 基的换基 determinant 是 p-adic unit，不会丢掉 p 格指数。

事实上，对未必 swap-stable 的任意整格也不必强行换基：在环境模中逐列投影，plus/minus 投影系数矩阵的模 p 秩分别至多其有理维数 d_+,d_-（所有更大的 minors 已在 Q 中恒为0），且各自仍满足(24)(25)的 jet 界。混合区双极点严格为0，因此总 residue 秩仍至多(22)两项之和。对该实际整基重做(21)以及完整 block 的底部 E 检查，同样得到 δ_p 公因子。

这提供了与独立 primitive/content 改进结合的正确顺序：先在实际整基上去 primitive content，建立该基的清整完整 block，然后对该 block 重新应用(24)(25)(21)。本稿没有断言旧 Z 中的 F 和另一个旧 content 因子无条件互素，也没有把二者的估计直接相加。

## 9. 小型实现回归

`check_mellin_high_jets.py` 在 core3 运行：k=1,2,3 的9个特征多项式恒等式、5个任意权 Rodrigues/Beta 有理恒等式、实际 k1 的50个 E/D residue Mellin 恒等式及稀疏 minus 修正全部通过。结果在 `MELLIN_HIGH_JETS_EXACT_CHECKS.json`。没有素数循环，没有计算 determinant；全阶结论只来自上述证明。
