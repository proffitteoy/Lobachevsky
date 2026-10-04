# 真正高阶 Smith 尾的全阶整数证书，以及有限例外的无扫描支付接口

2026-10-04。新工作目录；不改既有稿件。这里处理实际原 moment Gram 的任意高 p-adic lift，不把 mod p 非零替代高阶控制。结论分三层：

1. **无条件**给出实际剩余 Smith 质量的精确整数证书及显式有限高度上界，覆盖两个 embedding 和全部 numerator primes；
2. 若未来得到独立于 m 的**完整 coupled terminal** residue determinant，可用本文把所有例外 prime 一次性支付，得到固定 r 的有效统一高度界，无需逐 prime 扫描；
3. 这个高度界仍太粗，不能支付所需全局 O(k²) 预算。单靠 terminal 维数、前两层 residue 和正定性不能改善它。

## 1. 实际对象和已经证明的基线

置 M=12，p=12m+1，k=m+r，r≥1，m≥2r+1，p≠241。L=12k，s=2k+1，n=12k²+2k+1。K=Q(√3)，O_K=Z[√3]。两个 source offset 为 A=1,7；z=√3，两个实 embedding 对应 ±√3。

V={(u,v):0≤u,v≤L，u−v≡0 mod12}。真实矩阵为

D_A(z)[(u,v),(x,y)] = Σ_(a=0)^2 Q_a(z)/[(u+x+A+a)(v+y+A+a)]，
Q=(1,−z,1)。

由已审 arm/central 两层消元，在两个𝔭|p的每一处，p²D_A 有：

- h=1 的个数
  n1(1)=2r[12(m−2r)−1]；
  n1(7)=2r[12(m−2r)−7]+12(m−r−1)
- h≥2 的个数 t1=36r²，t7=36r²+2
- 其余 n−n1−t 个 h=0

记 b_A=n1(A)+2t_A。**这里只把 terminal 的两层必然因子记入 b_A，不声称它们全是 h=2。**

## 2. 一个与 p 无关、局部恰等价于 p²D 的真整数矩阵

对每个 0≤u≤L，定义正整数

c_(A,u)=lcm{u+A,u+A+1,…,u+L+A+2}，
C_A=∏_((u,v)∈V)c_(A,u)c_(A,v)，
B_A(z)=diag_(u,v)(c_(A,u)c_(A,v)) D_A(z)。       (2.1)

每个 entry 的三个 moment 分母分别被两个 c 整除，所以 B_A∈Mat_n(O_K)。这是实际 D 的逐行清分母，没有替换内部格、没有 reference-inverse 或未控 Schur 分母。

在所考察 p 带，L=p+12r−1，且

2L+A+2=2p+24r+A<3p<p²。

每个 c 的区间有 L+3>p 个整数，因此含 p 的倍数；区间内整数皆小于 p²。故对每个 u，**v_p(c_(A,u))=1**。于是 B_A=(p²D_A) 左乘一个局部 diagonal unit，Smith 指数完全相同。

定义

N_A(k)=Norm_(K/Q)(det B_A(√3))
      =C_A² det D_A(√3) det D_A(−√3) ∈Z_(>0)。    (2.2)

非零和正性来自两个核 Q_± 在 [0,1] 上严格正及真实 Gram 正定。N_A 不依赖 p 的选择；它同时保留所有新 numerator primes。

## 3. 高阶 lift 质量的精确等式

定义真正的 reduced integer

J_A(k,p)=N_A(k)/p^(2b_A)。                         (3.1)

已知的两个 embedding 基线保证 J_A 是正整数，不需要先分解 N_A。写每个 terminal 的 g=h−2≥0，则

**v_p J_A = Σ_(𝔭|p) Σ_(terminal j) g_(A,𝔭,j)。**   (3.2)

这是完整 characteristic-zero determinant 的赋值恒等式，故包括任意深的 lift，包含 raw residue 失效后的所有 exceptional primes。不会在 h=3、4 或更深处截断。

令 E_A=v_p J_A。随即有

max_(𝔭,j terminal) h_(A,𝔭,j) ≤2+E_A；             (3.3)
Σ_(𝔭,j)max(h_(A,𝔭,j)−4,0) ≤max(E_A−2,0)。       (3.4)

(3.4) 只用 g_j≥0：若有正贡献，至少一个方向先花两个单位，所以 Σ(g_j−2)_+≤(Σg_j−2)_+。若 E_A≤2，两个 embedding 的所有该 source 四层 excess 均为0。

因此已证的实际 denominator 接口可直接使用

v_𝔭 den(b_q^stripe) ≤2s+Σ_sources max(E_A−2,0)。   (3.5)

这比原 top-s 界可能更松，优势是 E_A 现在有一个不遗漏高阶的整数证书。若 source 列表重复某个 offset/field element，须按真实 source multiplicity 计数；不能把 conjugate 两处错误认成两份独立 source。

### 3.1 同一个整数可同时支付整个合法 prime 带

固定 k，令 P_k 为本稿假设覆盖的全部 p（每个 p 对应自己的 m=(p−1)/12 和 r=k−m）。已知基线可简化为

b_1(k,r)=r(24k−2)，
b_7(k,r)=r(24k−38)+12k−8。

所以一个**单一的显式整数因子**已经被证明：

G_A(k):=∏_(p∈P_k)p^(2b_A(k,r_p)) 整除 N_A(k)，
J_A^band(k):=N_A(k)/G_A(k) ∈Z_(>0)。              (3.6)

每个 p∈P_k 处，v_p J_A^band=E_A(k,p) 仍是全部 terminal excess-over-2。因而

Σ_(p∈P_k) Σ_(𝔭|p,j)max(h−4,0)log p
 ≤Σ_(p∈P_k)max(v_p J_A^band−2,0)log p
 ≤log J_A^band。                                  (3.7)

不能把单个 prime 的高度 upper 重复相加而浪费同一个 global integer；(3.7) 在整个带上一次计费。它仍只是 O(k³) 的 norm 预算，但较逐 prime 套 O(k³) 后再相加严格更合理。P_k 之外的 primes 在 J_A^band 中仍保留；此处没有把它们宣告免费。

## 4. 不求大 determinant 的显式高度上界

### 4.1 参考 Gram 的小标量 Cauchy 上界

令 H_A[(u,v),(x,y)]=1/[(u+x+A)(v+y+A)]。按共同 residue h=u mod12=v mod12 分组：

h=0 的块有 d0=k+1；h=1,…,11 的块有 dh=k。

同一 residue 块的 Gram 正好是 C_(A,h)⊗C_(A,h)，其中

C_(A,h)[i,j]=1/[12(i+j)+2h+A]，0≤i,j<dh。

其精确 Cauchy determinant 为

Δ_(A,h)=
  ∏_(0≤i<j<dh)[12(j−i)]² /
  ∏_(0≤i,j<dh)[12(i+j)+2h+A] >0。                (4.1)

正定 Fischer determinant inequality 给

det H_A ≤F_A:=∏_(h=0)^11 Δ_(A,h)^(2dh)。         (4.2)

这里不把不同 residue 的 cross 当成0；(4.2) 是不等式，恰保留这个区别。

### 4.2 两个 conjugate 的实际 Q correction

在参考 H_A 正交基中，T=P t|_V，R=P t²|_V−T²≥0，rank R=s，R≤I/4。实际压缩为 K_±=Q_±(T)+R，且

Q_+(t)≥1/4，Q_−(t)≥1，
Q_+(T)Q_−(T)=I−T²+T⁴≤I。

矩阵 determinant lemma/非零特征值界遂给

det K_+ det K_− ≤(5/2)^s。

这正是既有 STRIPE_REFERENCE_LATTICE_AND_ALL_PRIME_EDGE §8 的真实有限秩界。结合 (2.2)、(4.2) 得到完全显式的有理上界

**0<N_A(k) ≤ Bcal_A(k):=C_A² F_A² (5/2)^s。**     (4.3)

右端只用整数 lcm 和十二个标量 Cauchy product，完全不需要计算 n×n determinant，更没有 prime 扫描。

置

U_A(k,p)=floor(log_p[Bcal_A(k)/p^(2b_A)])。        (4.4)

则 E_A≤U_A，hmax≤2+U_A，且 (3.5) 中可将 E_A 换成 U_A。floor 可通过整数比较严格认证，不依赖浮点舍入。因为左端 J_A≥1，(4.3) 保证 bracket≥1。

### 4.3 简单闭式和增长量级

Λ_N=lcm(1,…,N)≤4^(N−1)。一个短证明：Λ_N/Λ_ceil(N/2) 整除 binom(N,floor(N/2))；每个新增 prime power 在 (ceil(N/2),N]，在该 binomial 中出现至少一次。再用 central binomial≤2^(N−1) 归纳即可。

因 V 在 (u,v)↦(L−u,L−v) 下不变，Σ_V(u+v)=nL。故

C_A≤4^[n(3L+2A+2)]。

另由 Hadamard，det H_A≤1（所有 diagonal≤1），所以一个较松但便于代入的版本是

log N_A≤2n(3L+2A+2)log4+s log(5/2)。             (4.5)

于是 hmax=O(k³/log p)，在当前带为 O(k³/log k)。这是真实有效统一界，**但远不足以从 O(r²) terminal 维数推出目标 O(k²) 总 norm 费用。** (4.3) 比 (4.5) 更好，仍没有这种强度。

## 5. 未来完整固定 terminal determinant 的“例外支付”定理

这是一个可立即接入另一条研究线的条件定理，不能把条件写成当前已证。

假设对某个固定 r，已经从全部精确 Schur cross 中推得：存在可计算非零整数 E_r，且对于所有合法 p∤E_r，两个 source、两个 embedding 的**整个** terminal 在除掉 p² 后都是 unit。E_r 必须包括 residue determinant 的 norm numerator、必要分母和构造中真实不可逆的系数；raw central 子块 determinant 不满足“整个 terminal”这一条件。

则 p∤E_r 时全部 terminal h=2，没有四层 excess。所有其它 admissible p 都满足 p≤|E_r|。因 k=(p−1)/12+r，置

K_r=floor((|E_r|−1)/12)+r，
n_r=12K_r²+2K_r+1，s_r=2K_r+1。

如果没有 admissible p|E_r，结论直接是 h=2。否则 (4.5)、p≥37、log_p4<1 给出一个无需枚举例外的有效统一界，例如

**hmax ≤ H(r,E_r):=2+2n_r(36K_r+16)+s_r。**       (5.1)

对 A7 取 2A+2=16 覆盖 A1。这个界故意粗，任何例外 p 的任意深 lift 都已包括；不能再说“我们只有 mod p determinant，所以异常素数的高度完全未知”。也可对 E_r 的已知因子使用 (4.3) 精化，无需重新计算完整 Smith。

重要量词：固定 r 的有限 E_r **不会自动给随 k 增长的全带尖锐预算**。当 r 也增长时，E_r 的大小、例外 primes 的分布和 (5.1) 的总成本仍须控制。此定理修补的是 all-order/exceptional-prime 的逻辑缺口，不宣布渐近胜利。

## 6. 为什么 terminal 维数和两层数据本身不能给固定高度

这个逻辑障碍有一个精确局部模型。固定 n0,n1,t≥1、p 和任意 H≥2，取

A_H=diag(I_n0,p I_n1,p² I_(t−1),p^H/(1+p^H))。

它是对称正定的有理矩阵，所有 entries 的实绝对值≤p²，分母1+p^H是 p-unit。其前两层消元维数对所有 H 相同，terminal 数恒为 t。取一个 boundary，其 cross 仅在最后一坐标为 p²，top=2p⁴。所有第一/第二 image 结论和 p² boundary divisibility 成立，而最后一个真实 Smith 指数恰为 H。完整 bordered matrix 仍正定，因为实际 scaled Schur 为

S_H=2p⁴−p⁴(1+p^H)/p^H=p⁴−p^(4−H)>0。

当 H>4 时，v_p(S_H)=4−H，故真实四层 excess 也可任意大，并非只是不可见的内部 torsion。所有 entries 的实大小仍有独立 H 的界。

这不是给实际 moment family 构造反例，也不证明该 family 的 h 无界。它严格说明：前两层 residue、有限 terminal 维数、正定性、entry 的实大小和 boundary 消失，联合起来仍无法控制高阶 h；缺失的恰是 characteristic-zero numerator/denominator height 或一个真正的更深算术结构。(2.2)–(4.3) 为原 moment family 提供了这样一个完整、但尚不够尖锐的 height 输入。

## 7. 一个轻量精确核验

脚本 check_height_certificate.py 只取一个既定非 basecase：r1,m3,p37,k4，两种 offset。仅运行 core3，只计算 lcm、整数 divisibility、Cauchy scalar products 和精确 integer power comparison；不计算201阶 determinant、不扫描 primes。

核验了：

- n=201、Σ(u+v)=nL
- 所有逐行 c 的 p-valuation 恰为1，每个 moment denominator 确实被清掉
- A1: n1=22,t=36,b=94；A7: n1=22,t=38,b=98
- (4.4) 给出的 hmax 上界分别14722、15839，floor 已以整数比较认证

这些极宽的数字应当被如实看作“异常高阶都能有限支付”的证明，而不是观察到真实 Smith 有那么高，或有限计算支持任何低高度猜想。结果保存在 FIXED_HEIGHT_CERTIFICATE_CHECK.json。

## 8. 本轮真正得到的下一步接口

当前无条件结论是 (3.2) 的真实 all-order lift certificate 和 (4.3) 的有效高度界。要获得目标预算，下一算术对象可明确选为：

- 减少 N_A(k) 中对实际 boundary 不可见的 numerator torsion；或
- 证明完整 coupled terminal residue 的固定 r determinant 并控制 E_r 的成长；或
- 直接改进 J_A 的 height，而不是再重复第一/第二 residue-rank 消元。

本文没有假定任何这样的改进已完成。
