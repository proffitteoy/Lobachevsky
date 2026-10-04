# 真正 source 乘法的六分量精确消元：不产生额外 native joint 因子

2026-10-04。范围是新 native α=1/6 族的 regular border Γ_D^+(q)。这份稿件给出一个全阶、无 Gram 逆、无 prime/rank 扫描的 source presentation 定理，**没有**给出 Γ_D 与 D_D 的新共同素理想，也没有改变预算。不能将本文的 source 模块约化误报成 moment 矩阵约化。

## 1. 原 period functional 的适用环

置 X=x^6、Y=y^6、u=xy、t=XY=u^6、R=1+t。令 A_even 是 K[X,Y] 中 a+b 为偶数的单项式 X^aY^b 张成的子环。对原 signed source density 的二重 moment，其唯一 dilogarithmic period 的系数为

χ(f)=CT_X f(X,−1/X)。

对角单项式 X^aY^a 的系数为 (−1)^a；非对角 a,b 同 parity 时，两个一重余式相同，差商中的 period 项消掉。因此 χ 在 A_even 上的确切形式如上，并且

χ(Rf)=0。

Γ_D 是有限 part functional 在 boundary⊕correction 上的 Gram；correction g_j=B(P_j)−P_j=Rq_j。其 E、D 分别为原 source 下 g_j b_i、g_i g_j 的真实代数矩。这个解释保留了完整 B0。

**不可扩张的简写：** 乘 Q_±(u)=1∓√3u+u² 一般离开 A_even。u/Q_± 的二重 moment 可带额外 Li₂/π² 分量；将 χ 原封不动用于该新空间是错误的。下面明确保留 u 的六个 residue 分量。

## 2. 全阶精确 source 模块定理

令 O=Z[1/6,√3]，A=O[X,Y]，并令

B=A[u]/(u^6−XY)。

B 以 1,u,…,u^5 为 A-自由基。若 Q∈O[u] 首一，次数 d≤6，且 Q|(1+u^6)，则乘 Q 的 6×6 A-矩阵 M_Q 满足

M_Q ∼_A diag(I_(6−d), R I_d)。                         (1)

这里 ∼_A 是明确的左右 A-幺模等价，不只是在 fraction field 中同 rank，也不依赖 A 是 PID。

### 显式证明

置 S=(1+u^6)/Q，次数6−d，且首一。在定义域采用基

1,u,…,u^(5−d), S,uS,…,u^(d−1)S；

在值域采用基

Q,uQ,…,u^(5−d)Q, 1,u,…,u^(d−1)。

两个基都由首一、次数0,…,5各一次的多项式组成，至多重排，故相对于单项式基的行列式为±1。乘Q在这些基上直接为 diag(I_(6−d),R I_d)，因为QS=1+u^6=R于B中。

这给出了(1)的显式左右幺模证书。实际上(1)本身在Z[√3][X,Y]上全整成立，完全不需要invert6；只有下面两个source的CRT拼接使用12为unit。

因此还有确切余模等式

coker M_Q ≅ (A/(R))^d。                              (2)

### 对两个真实 sources 的专门化

有

Q_+ Q_- (1+u²)=1+u^6，
Res_u(Q_+,Q_-)=12，
(1/2+√3u/6)Q_+ +(1/2−√3u/6)Q_-=1。                  (3)

故

M_(Q_±) ∼ diag(I_4,R I_2)，
M_(Q_+Q_-) ∼ diag(I_2,R I_4)。                        (4)

(3) 同时给 source 两支的 CRT 直和，所有转换在 p>3 时为 p-unit。这个结果对任意外部次数 D 成立；未取任何 Γ_D determinant。

## 3. contraction 恰是原来的 R

由 (2)，A 的常数 residue 子模块送到自由基的首坐标。所以

(Q)B ∩ A = (R)A                                     (5)

对于 Q=Q_+、Q_-、Q_+Q_- 都成立。换句话说，在保留原 X,Y 六步多项式环的条件下，source 的二次分母不能被一个比 R=1+XY 更小的 t 多项式杀掉。

(4) 并非新的算术公因子：它出现的是多项式 R，而原 correction 已经逐列含 R；余下 source 变换在 p>3 只使用 units。Res=12 也只在固定 primes 2、3 上非unit，不能贡献 p≈D 的正长度 prime 带质量。

这严格排除了如下特定捷径：先把 Qi 的次数 2 视为当前六步 native 格上的低阶 Christoffel 修改，再直接从该 formal 消元给 Γ_D 与 D_D 加一个新的标量 p 因子。真正 moment gcd 仍可能存在；(1)–(5) 不排除它。

## 4. 尝试的第二接口及其未闭合之处

对 native

P_(D,j)=(1−t)^(2j) Legendre_(2j)(z) J_(D−2j)^(4j+1,α−1)(2t−1)，
z=(X−Y)/(1−t)，

任意径向权 F(t) 都满足精确的 cross-mass 对角身份

∫∫(X+Y) F(t) P_(D,i)P_(D,j) dxdy=0，i≠j。             (6)

因为 (X+Y)dxdy=t^(α−1)(1−t)dt dz/36，角向是原 Legendre 权。边界 β_i 的角次数至多 2i，所以还严格有

∫∫(X+Y) F(t) β_iP_(D,j) dxdy=0，i<j。                 (7)

(6)(7) 是真正 identity，未把 ρ/(X+Y) 假充 Jacobi 权。然而 Γ_D 的实际 pairing 没有 (X+Y)；插入它改变了矩阵。单独拆出的 ∫(X+Y)ρ P_iP_j 等项一般含 weight-one periods，不能逐项当成 K 元素。

此外，直接把整个目标密度改成(X+Y)ρ会把原even-total函数变成odd-total：此时没有对角的−log moment，原weight-two ξ_q channel变成onefold/Tate channel（或因对称性消掉）。所以即使得到严格角对角，也尚未构成观测原ξ_q关系的辅助数。整体乘(X+Y)²虽回到even-total并保留ξ_qχ((X+Y)²f)，相对native权却留下sqrt((X−Y)²+4XY)，并不是一个固定多项式Christoffel权。

若只把 (X+Y)g_j 加到**内部**，由于 g_j 含 R，全部新增 E/D 仍代数，原边界及原 period 保留。这是一个合法的新辅助数构造，但内部维数增加，必须重新计完整 denominator；它不是当前 Γ_D 的免费 congruence，更不是已经发现的共同因子。本文未证明这项新构造有可用预算。

## 5. 一个针对偶D/惯性place的固定反例

已知p61 fixture对应D=3（奇数）且split。为排除尚未覆盖的“偶D或惯性place自动退化”捷径，只另取一个有明确目的的固定fixture：

k=2，r=1，p=43，N=4，D=2，source q=(1,−2)。

这里3在F43中是非平方，故在唯一place的F43[√3]工作。取z=√3。实际lower-degree边界为(1,X²+Y²)，实际G、E、B逐项由原moments和原finitepart构造。得到

G=[[30+36z,6+42z],[6+42z,3+10z]]，
G^−1=[[24+6z,24+2z],[24+2z,39+3z]]。

完整boundary Schur而非G单独为

S=B−E^T G^−1 E
 =[[35+3z,2+25z],[2+25z,20z]]，
S^−1=[[9+10z,20+13z],[20+13z,21+39z]]。

所有逆都在F43[z]/(z²−3)中逐entry验证。并且验证完整矩阵身份

Γ = [I,E^TG^−1;0,I] diag(S,G) [I,0;G^−1E,I]。

原唯一active boundary S_2=X^4+Y^4的真实pole residue为 R_active=p B0(S_2²)=9，逆24；原high H0=27，逆8。因此完整regular plus下一层为unit，既有gamma_plus过清除层仍须只算一次。这个fixture不能提供额外plus层。

这只反驳对应的普遍自动退化说法，绝不推出所有偶D或一个正密度prime带都无共同因子。

## 6. 检验和最终状态

`check_source_module.py` 在 core3 只检查固定符号 Q_+、Q_-、Q_+Q_- 的除法、Bezout 和六分量 relation；约0.22秒。没有 prime、rank、determinant 或 Gram 扫描。该检验仅回归全阶证明的 normalization。

`check_even_regular_border.py` 在core3约0.33秒完成上述一个固定fixture，最大逆为2×2；没有prime/rank/determinant扫描。

本次没有证出所要求的 Γ_D/D_D 正密度共同理想或新的完整 denominator 上界。既有 p61 fixture 的 unit regular border 结论未变；现有原族 upper 318.111548 与 native displayed-clearer 下限 306.5663706143592 均不变。后者仍不是最小 denominator 下界。Milnor N12 原猜想仍未解决。
