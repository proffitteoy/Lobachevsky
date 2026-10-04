# 中间 prime 带的真实 double-pole pencil：明确非单位反例与全阶三对角归约

2026-10-04。仅研究同一 integer-Jacobi 内部与同一真实 dxdy moment。记 `a=w_+>0,b=w_->0,N=2k`，`p=6n+epsilon`，`epsilon=1或5`。以下取 `p>12k+6`、`2k<n<3k`；常数宽度端点不在本文中处理。未改变原辅助数、内部格、period、实际 D/E 或两个嵌入。

## 1. 可立即使用的结论

“中带内，只须 p 不除固定权重，p²D 就自动为 unit”的命题为假。

明确反例为 `k=3,p=47,n=7,q=(13,-1)`，即 `a=13,b=1`。在原始 minus 三列 `j=0,1,2` 上，真实 `p²D mod p` 恰为

    [14 28 35]
    [28 20  0]
    [35  0  1]  (mod 47)。

其核向量为 `(5,-7,13)`，左上二阶 minor 为 `13 mod47`。plus 四阶块的 determinant 为 `28 mod47`。因此完整七阶 double-leading 的 nullity **恰为1**，且 `47∤ab`。此处原始列与 canonical 列的换基都是47-unit，所以不是系数 content 或坏选基造成的退化。

这只否定无条件 unit 引理，不否定一个固定 q 的渐近 unit 密度，也不否定潜在的 Frobenius 小阶归约。尤其不能把这个单一例外算成二次分母预算。

全阶正归约为：

1. 在该中带，double-leading 可以**精确去掉所有 boundary corrections**，改成裸 P 的有限 Laurent pencil
2. plus 裸空间有显式 p-unit 的三对角算子偶 commutant 基；minus 由较低阶同一基乘 `X²−Y²`
3. leading pencil 是这些系数矩阵的有限反射 trace 配对，满足下述精确 degree/shift 身份
4. 写 `p=12(k+ell)+e` 后，三对角递推的参数确实只依赖 `ell,e`，但截断阶仍为 `2k`。目前不能把“固定系数递推”误报为“固定阶有理 polynomial”；需要再证一个真正的 Frobenius/Cartier 截断定理

## 2. 从原物理 moments 重核 source 与 double residue

沿用原密度的精确分解

    W1=R rho=A(t)(1+u²)²+B(t)u(1+u²),
    W2=R²rho=(1+t)W1,
    A(t)=a+bt,  R=1+t, t=XY=u⁶。

写 `g_i=Rf_i`，则 `D_ij=∫∫ f_i f_j W2 dxdy`。所有 f 每变量次数至多 `2k−1`。每一物理单项分母至多 `24k+5<2p`。只有 `u^(epsilon−1)` 项会同时给两个分母 p；该项的 t 系数在 epsilon=1 与5时都等于 `(1+t)A(t)`。故

    H_ij := p²D_ij modp
          = [X^nY^n](1+t)(a+bt) f_i f_j modp。       (1)

另外三个 u residue 乘 p² 后均消失。公式在两个数域嵌入相同，并且 H 实际在 F_p 上。plus/minus 交叉块因交换 X,Y 反号而精确为0。

## 3. 中带的裸 P Laurent pencil：全阶消除 B(P)

实际 corrections 始终是

    R f_i=B(P_i)−P_i，

其中 B 是原 sparse boundary 代表。先乘 minus 因子再取 B；不使用错误的 `g^-=A1 g^+`。

在 X,Y 同时无穷远展开

    (a+bt)/(1+t)=b+(a−b) sum_(l>=1)(−1)^(l−1)t^(−l)。

裸 P 每变量次数≤N，而 B(P) 的每项只在一个变量上有次数、另一变量次数为0。因此对 `n>N`，每个含 B 的乘积项在至少一个变量方向始终小于 n。于是**精确有理系数身份**

    H_ij=[X^nY^n] (a+bt)/(1+t) P_iP_j。             (2)

这不是只模 p 成立，也没有忽略不为0的 lower physical moments。令

    C_m(i,j)=[X^mY^m]P_iP_j，
    S_n=sum_(m=n+1)^(2N) (−1)^(m−n−1) C_m。

则原 leading pencil 精确为

    H_n(a,b)=a S_n+b S_(n−1)。                       (3)

这里 `S_(n−1)=C_n−S_n`；高于真实 degree 的 C_m 自动为0。式(3)直接适用于两个 sector，各自 determinant 是 degree≤sector维数的齐次权重 polynomial。一般符号非零不等于当前 F_p 上为 unit。

## 4. plus 裸空间的 p-unit 三对角 commutant 基

在 `V_N=span{1,X,...,X^N}` 上定义

    L_N=X(1−X²)∂²+(1−2X²)∂+lambda_N X,
    lambda_N=N(N+1)。

其系数矩阵 J_N 只有两条非零副对角：

    (J_N)_(j−1,j)=j²，
    (J_N)_(j+1,j)=lambda_N−j(j+1)=(N−j)(N+j+1)。      (4)

原裸 PDE 是 `(L_(N,X)+L_(N,Y))P=0`。定义

    W=diag(W_i), W_i=binom(N,i)binom(N+i,i),
    S=diag((−1)^i)。

直接比较副对角给

    J_N W=W J_N^T， J_N S=−S J_N。                  (5)

于是系数矩阵

    M_h=J_N^(2h) W S， 0≤h≤k                       (6)

都是对称矩阵，且 `J_N M_h+M_h J_N^T=0`。相应二元多项式就是合法 plus eigenspace 中的裸 trial。

### 4.1 为什么这是合法 p-unit 基

J_N 每步只改变 degree 一个单位，所以 M_h 对应的多项式只含 `|deg_X−deg_Y|≤2h`。其 `X^0Y^(2h)` 系数只有连续下降路径贡献，恰为

    ((2h)!)² W_(2h)=(N+2h)!/(N−2h)!。              (7)

所有因子≤2N=4k<p，故(7)为 p-unit。按 h 递增，`X=0` 后的 even-Y coefficient 矩阵为三角且对角为(7)。原 Jacobi/Chebyshev 列在同一 coefficient map 的三角对角为 `1,2,2³,...`，也全部为 p-unit。因此(6)与原列之间的 determinant 为 p-unit。

另外 J_N 的全部上/下副对角在当前区间非零，所以它是 cyclic tridiagonal。偶 polynomial commutant 的维数正好 k+1；(6)没有漏掉方向，也没有凭有理 span 等价删除 p-local 格指数。

minus 的合法构造为：在 `M=N−2` 处使用(4)–(7)，得到对称系数矩阵 Q_h；嵌入到 `(N+1)×(N+1)` 的零填充矩阵，再令 Z 为乘 X 的截断 lower shift。实际裸 minus 系数矩阵是

    M_h^-=Z² Q_h−Q_h (Z^T)²， 0≤h≤k−1。             (8)

它是反对称矩阵，对应精确多项式 `(X²−Y²)Q_h(X,Y)`。之后仍由原 B 定义 f；(2)已经保证 double层看不见这个 B。换基的 p-unit 性由 underlying plus 系数矩阵同样得到。

## 5. 有限反射 trace 表示与精确 degree/shift 身份

令 `R_m` 为 `(N+1)×(N+1)` 截断反射矩阵

    (R_m)_(i,j)=1_(i+j=m), 0≤i,j≤N。

若 P,Q 的系数矩阵为 M_P,M_Q，则不论 sector 都有

    [X^mY^m]PQ=tr(M_P R_m M_Q^T R_m)。              (9)

同一 sector 若记对称符号 sigma=+1或−1，可写成 `sigma tr(M_P R_m M_Q R_m)`。将(9)代入(3)，便是整个 leading determinant 的显式三对角/反射 pencil；无需真实 Gram inverse，也无需构造含 sqrt3 的 moments。

对 plus 可置 `T_m=W S R_m`。若 `I=diag(0,...,N)`，则有全阶精确反对易 shift 身份

    J_N T_m+T_m J_N
      =(m+1)(m+1−2I) T_(m+1)
         +m(2I−m+1) T_(m−1)。                    (10)

证明：左边只在 anti-diagonals `i+j=m±1` 非零；在前者系数为 `(m−i+1)²−i²=(m+1)(m+1−2i)`，在后者为 `i(i+1)−(m−i−1)(m−i)=m(2i−m+1)`。lambda_N 完全抵消。边界系数因(4)的最高项为0而自动一致。

还有精确截断关系（m≥N）

    R_m=Z^(m−N)R_N,
    rank R_m=2N−m+1。                               (11)

因此中带 n=N+s 的反射只去掉 s 个边缘坐标，但余下反射大小仍为 `N−s+1`。这些是可以继续做 Frobenius 归约的真实 shift 数据；不能把(11)中去掉的小角误当成整个大 trace form 已可单位消去。

## 6. p=12(k+ell)+e 的精确参数降阶与尚缺步骤

记号范围提示：本节的 `ell` 专指 `ell_F=floor(p/12)−k`，用于 Frobenius 参数；它与真实 residual 边界阶 `ell_B` 不总相同：`e=1,5` 时 `ell_B=ell_F−1`，`e=7,11` 时 `ell_B=ell_F`。因此不能把下面的固定 lambda 参数与原小边界 `B^0_(q,ell_B)` 的阶未经换算写成同一个 ell。

写 `e∈{1,5,7,11}`，`p=12(k+ell)+e`，并置

    alpha=2ell+e/6。

在 F_p 内

    N=2k≡−alpha,
    lambda_N≡alpha(alpha−1)。                       (12)

minus underlying 参数相应为

    lambda_(N−2)≡(alpha+2)(alpha+1)。                (13)

所以 J_N 的所有条目可视为**固定有理系数算子**

    j²， alpha(alpha−1)−j(j+1)

的长度 N+1 截断。这保留了 e 的真实 prime residue dependence，而不是只记 p mod6。

然而(12)没有把截断长度降为 O(ell)。其特征多项式仍由

    chi_0(z)=1, chi_1(z)=z,
    chi_(j+1)(z)=z chi_j(z)
       −j²[lambda_N−j(j−1)] chi_(j−1)(z)           (14)

迭代到 `j=N` 得到。偶谱部分的 degree 为 k。当前所有 `0≤j<N` 的链接因子 `(N−j)(N+j+1)` 均是 p-unit，不存在由某个中间链接变零直接裂出 O(ell) 小块的捷径。

式(12)–(14)给出了精确下一问题：是否有一个针对这组变长有限域截断及(3)/(9)的 Frobenius/Cartier identity，使所有非unit部分由只依赖 ell,e 的固定有理 polynomial/presentation 承担。**本文未证明该 identity，也不声称其不可能。** 直接把 lambda 的参数数目变小当成 determinant 的阶数变小是不合法的。

## 7. 反例的完整符号证书

固定 `k=3,n=7`。minus原三列的权重 pencil 为

    [−113400a+169400b,    −700a+5180b,       2480a−2360b]
    [    −700a+5180b,    −6776a+14224b,      1990a+1202b]
    [    2480a−2360b,     1990a+1202b,        −426a−806b]。

其精确 determinant 是

    627200(249860a³+498232a²b+1192995ab²−3625362b³)。   (15)

mod47 后精确为

    21(a−13b)(a²+17ab−3b²)。                         (16)

在 a=13,b=1 处，后二次因子为11，前线性因子为0，故该权重零点是 simple，不是整条 pencil 模47消失。物理重核逐项使用全部五个 u residue，再乘 p²；所得矩阵与(1)、裸式(2)完全相同。

47对应 `e=11,ell=0`。这不排除 ell0 对象恰为某个固定低次数权重 polynomial；只说明不能预设该对象恒为 unit 或常数。

## 8. 核查与界线

`DOUBLE_POLE_check.py` 仅固定 `k3,n7,p47`，在core3约9秒：

- 原plus/minus全部实际 moment的 double residue逐项与(1)比较，sqrt3部分全部消失
- 两sector的裸pencil身份(2)/(3)
- 3阶minus符号determinant、明确核向量和2阶非零minor
- 4阶plus在给定权重处的determinant=28 mod47
- 同一N6 fixture的三对角symmetrizer、commutant、三角p-unit对角及trace身份

结果 `DOUBLE_POLE_CHECKS.json`。没有修改冻结文件。没有大阶或 prime/权重 sweep。本稿不给实际共同分母二次下界；需要上述新截断定理或另一个真实unit证书之后，才可接主稿中的完整 Schur radical 条件。
