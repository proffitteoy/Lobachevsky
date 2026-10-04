# 新 trial-span 的整个 primitive 指数只有次二次规模

2026-10-04。本文控制同一新辅助数的完整整数内部多项式格，不是一个任选换基的系数高度。结论：对已审整数Jacobi族，原内部格在其有理span中的饱和指数 I_k 满足 log I_k=O(klog(k+1))。因此primitive整基的精确index²共同因子只能改善完整norm预算的次二次项；仅扣除此因子不会改变335.6567（或另证moment抵扣后的常数）的二次主系数。此结论不限制新的更紧Hadamard估计，也不限制其它来源的完整Γ/Δ共同因子。

## 1. 整数不变量环与 Jacobi eigenspace

写 v=X−Y、t=XY、A1=X²−Y²。对称、偶总次数的整数多项式环精确为

`Z[X,Y]_(sym,even)=Z[v²,t]`。                         (1)

证明：对称整数多项式为Z[X+Y,XY]；偶总次数保留X+Y的偶次幂，而(X+Y)²=v²+4t。反对称、偶总次数部分精确为 `A1 Z[v²,t]`。这两个断言都没有除2。

定义整数系数微分算子

`L=(1−t−v²)∂vv−2vt∂vt+t(1−t)∂tt−2v∂v+(1−2t)∂t`。

令 N=2K、lambda_N=N(N+1)。整数 Duffy/Jacobi多项式

`P_(K,j)=(1−t)^(2j) T_(2j)(v/(1−t))
           P_(2K−2j)^(4j,0)(2t−1)`，j0…K，

满足 `(L+lambda_N)P_(K,j)=0`。这是代入Jacobi与Chebyshev二阶方程的直接链式运算；所用标准方程可核对 [DLMF 18.8](https://dlmf.nist.gov/18.8)，本文参数和pullback均已明确。

L的保普通(v,t)总degree部分为−E(E+1)，E=v∂v+t∂t，其余严格降degree。故在Q[v²,t]中，degree≤N、eigenvalue−lambda_N的空间 E_K 由任意even-v最高齐次项唯一决定，维数K+1。上列P的最高项三角且对角非零，构成一组整数基（尚不声称primitive）。

记 E_raw=Σ Z P_(K,j)，E_int=E_K∩Z[v²,t]，J_K=[E_int:E_raw]。

## 2. 两个整数 minor 同时控制整个 eigenlattice 的指数

第一组整数线性函数是Y=0后各X^(2j)系数。此时t0、vX，径向m偶，所以

`P_(K,j)(X,0)=T_(2j)(X)`。

该系数矩阵三角，对角为1、2^(2j−1)，故det为2^(K²)。因此 J_K 只含2。

第二组整数线性函数是X=Y后，在t=X²处取(1−t)^(2j)的Taylor系数。因为

`P_(K,j)(X,X)=(-1)^j (1−t)^(2j)
                     P_(2K−2j)^(4j,0)(2t−1)`，

矩阵三角、对角绝对值

`B_(K,j)=binom(2K+2j,2K−2j)`。

这确是整数线性函数，Taylor系数在整数平移下整，不是未除factorial的导数。因饱和指数整除任意整数线性函数产生的满阶minor，得到

`J_K | 2^(b_K)`，
`b_K=v2 ∏_(j=0)^K B_(K,j)`。                         (2)

用二进制进位计数，任一binomial的v2至多floor(log2(4K+1))。所以

`b_K≤(K+1)floor(log2(4K+1))=O(Klog(K+1))`。           (3)

这一步界定整个primitive eigenlattice的指数，而非仅单列content。

## 3. 对称 correction 的饱和指数

记 R=1+XY。对P∈E_K，将其模R的原边界代表写为

`B(P)=b0+Σ_(j=1)^K b_j (X^(2j)+Y^(2j))`，
`Phi_+(P)=B(P)−P`。

该boundary map在整数多项式上整，故Phi_+(E_int)是整数格。原plus correction格正是Phi_+(E_raw)。

在X,Y坐标下有精确算子身份

`(X+Y)L=D_X+D_Y`，
`D_X=X(1−X²)∂XX+(1−2X²)∂X`，D_Y交换变量。

令整数operator A=(X+Y)(L+lambda_N)。对g=Phi_+(P)，A g=A B(P)。其中

- XY^(2j)项的系数为lambda_N b_j，j≥1
- X项的系数为lambda_N b0+4b1

因此由K+1个整数系数恢复边界的矩阵C_+是三角矩阵，det C_+=lambda_N^(K+1)。K≥1时非零；若g0，则所有b_j0、再P0，所以Phi_+注入，全部K+1个plus corrections独立。

设G_+为其有理像空间中的完整整数格。对任何g∈G_+，上述整数coeff给C_+b∈Z^(K+1)。映射g↦b modZ的kernel恰为Phi_+(E_int)：b整时P=B−g整，反向显然。因而

`[G_+:Phi_+(E_int)] | |det C_+|`。

结合(2)，对称原格的完整饱和指数满足

`I_K^+ | lambda_N^(K+1) 2^(b_K)`，
`log I_K^+=O(Klog(K+1))`。                            (4)

## 4. 原 minus 不是简单乘法，但其完整指数同样可控

原minus polynomial等于A1 P_(K,j)，K=k−1；其correction的原边界代表须先取模R，不能把商环身份当原多项式因子化。本文按实际边界处理。

所有minus corrections均被首一A1整除。除后定义

`Phi_-(P)=B_-(P)−P`，
`B_-(P)∈span_Q{H_j:0≤j≤K}`，
`H_j=(X^(2j+2)−Y^(2j+2))/(X²−Y²)`。

H_j为整数多项式；实际稀疏boundary代表给H_j−H_(j−2)，与这组H_j整幺模等价。取余和除A1均整，因此Phi_-(E_int)仍整。

在(v,t)中，j≥1时

`H_j=v^(2j)+2j v^(2j−2)t+`普通degree≤2j−2的项。    (5)

对(L+lambda_N)B_-，选以下K+1个整数coefficient函数：

- 顶行 v^(N−2)t，其普通degree为N−1
- 其余各行 v^(2j)，j=K−1,…,0

顶行只检测H_K，其系数恰lambda_N：保degree差给 `2N·N`，从−t∂vv v^N给 `−N(N−1)`，和为N(N+1)。其余对角为lambda_N−2j(2j+1)。故

`det C_- = lambda_N ∏_(j=0)^(K−1)
                        [lambda_N−2j(2j+1)] ≠0`。     (6)

于是Phi_-注入，K≥1时全部minus corrections独立。同一边界系数商格论证给

`I_K^- | |det C_-| 2^(b_K)`，
`log I_K^-=O(Klog(K+1))`。                            (7)

K0时原minus correction为0，单独略去。乘回首一A1不改变饱和指数，因为其整数多项式像是primitive：可整除A1的整数多项式，其商仍整。

## 5. 两 sector 的完整整数拼接

k≥2时plus有k+1列、minus有k列，分别对称、反对称，故整个新内部rank恰为s=2k+1。k1的minus为0、rank2，与已核实例一致。

对完整有理span中的任一整数g，2g分解为整数对称部分g+swap(g)与整数反对称部分g−swap(g)。因此完整饱和格相对于两个sector各自饱和格的直和，商是被2杀掉、至多s个生成元的群，指数整除2^s。

综上，对原全部整数correction列形成的完整格L_k及其饱和L_k^sat，

`I_k=[L_k^sat:L_k] | 2^s ·
 [lambda_(2k)^(k+1)2^(b_k)] ·
 [|det C_-(k−1)|2^(b_(k−1))]`。                     (8)

右端的log为O(klog(k+1))。这是实际整数格指数的全素数上界，包括所有odd primes与2-adic sector拼接。

基域扩为O_K后没有遗漏额外饱和方向：整数primitive子格的商为自由Z模，张量O_K后仍无torsion，故其O_K饱和正是上述Z饱和的标量扩张。

## 6. 对同一完整辅助数的精确含义

若把原内部整数列换成primitive整数基，Gram determinant与完整border numerator各除以I_k²；原Schur辅助数不变。K=Q(sqrt3)下，显示完整denominator的Norm因子改善为I_k^4，故log改善至多O(klogk)。

所以仅靠primitive规范化产生的index²因子，不能降低现有二次主常数。一个index1的更好基仍可能让原先松的Hadamard估计变紧，本文并不排除这一点。已另证的Legendre平方content是真实的小共同因子，与本上界完全相容。另一方面，真实D/E moment的额外共同分母、完整顶部与内部的joint gcd不由(8)约束；这仍是可改变二次主项的独立算术入口。

本文没有以任意实条件数控制整数高度，也没有把wholewedge小例推广成无限阶结论。证明直接用两个整数minor、整数PDE与真实boundary代表。

## 7. 闭式证书、检查与独审

记s_2(j)为二进制位和，(2)的指数有精确式

`b_K=Σ_(j=0)^K s_2(j)−K`。

由v2(binomial)的位和公式逐项求和即可得到。另(6)可化为

`det C_-=2K(2K+1)(K!)² binom(4K,2K)`。

若plus也使用与§4相同的最高两层coefficient行，则其恢复det同为此数；因此(8)的plus恢复因子也可替换为它，或取它与lambda_N^(K+1)的gcd。两种上界均为次二次。

`check_subquadratic_index.py`仅复核既有K1/K2：PDE、两个integer minor、eigenlattice实际Smith以及两个恢复矩阵det，全部精确通过（约0.27秒，core3）。结果在 `PRIMITIVE_INDEX_SUBQUADRATIC_CHECKS.json`。全阶独审在 本包核验状态索引。
