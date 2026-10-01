# 从 N=0 启动的实际实 transfer：完整二阶 minor ideal 的大素数 unit 定理

状态：已独立审读通过。依赖已审 BISECTOR_DENSE_FIVE_STATE_TRANSFER_ZH.md、修正后的 BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_ZH.md。这里的实 pair 是实际原 Ξ-period coefficient W 与完整 harmonic-plus-polynomial remainder D，不从 complex rank 偷推 real rank。仍未给全球 scalar-isolation height 或原 all-M norm 结论。

## 1. 改排 contiguous moves，所有 N≥0 都合法

保持前置 companion J、L(α)=(αI−J)/α 及 normalization。把24个 moves 改排为：

(a) 两个 a=N+1 分量各上升1；
(b) 两个 b=−5N 分量各下降5；
(c) 三个 a=−4N 分量各下降4。

所有 moves 的 direct/inverse 规则与前置相同，最后仍乘 binom(5N+5,N+1)²/binom(5N,N)²，并施加 z²G_(N+1)(·)G_N^−1 gauge。记新 explicit matrix 为 T_N^*(z)。

单个 inverse move 现在 α=−4N−s，s=1,…,4，且此时 b 已变成−5N−5，所以 A(α)=α³(α+5N+6)²=α³(N+6−s)²，所有 integer factors 对 N≥0 均非零。direct moves 的 α=N+1或−5N−s也非零。故该矩阵对全部 N≥0、z≠0,1有定义。

N≥1 的 intermediate rational functions 保留原 positive double zeros。N=0 不能这样论证，必须单独检查 certificate S(t)=B(t−1)r(t)：

- 初始 r=1/t，a=(0,0,0,1,1)，所以 B(t−1)=t³(t−1)²，S=t²(t−1)²，S′(1)=0。
- 第一次 positive raise 后 r=(1−t)/t，a中仍有一个1，同时另一个已为2。因此 r 在1的 simple zero与 B(t−1) 中的 factor(t−1)合成 double zero，仍有 S′(1)=0。
- 第二次 positive raise 后 r=(1−t)²/t，已在1有 double zero。随后十个 negative numerator moves与十二个 negative reciprocal moves都不在1有pole，所以一直保留。

对 inverse move 需要用 new-parameter state 的 S；上述最后一条同样覆盖它。故每一步都满足前置 exact Abel-shift boundary。

改排会出现 polynomial intermediate functions：degree从−1升至最多11，再降回−1。加上四阶 moments及 certificate polynomial后，仍只是固定有限 degree，canonical Abel sums在所有 z≠1存在，前置 Abel proof照常成立。这些 intermediate polynomial tails不被删除，也不以无穷级数通常收敛来冒充。

因此 T_N^* 真正传递完整 complex E、Q、B states。其 determinant由相同单步公式直接相乘，仍是

det T_N^*=[(6N+2)_6/((N+1)²(4N+1)_4)]⁴，N≥0。 (Det)

可用于 entries 的 forward support为

S_N^*=(N+1)_5(4N+1)_4(5N+1)_5，

再加 z、z−1；inverse只再加(6N+2)_6。因此每一步在 p>6N+7、p∤M的所有prime ideals上为integral invertible。没有在此声称 small-prime valuations。

## 2. 实 parity 的独立证明，不能只用 complex rank

令 J_±=diag(1,−1,1,−1,1)。证明 rational matrix identity

T_N^*(z^−1)=J_± T_N^*(z)J_±。 (Parity)

先把 N看作 generic实非整数。对任意参数 a,b，前置矩阵 L确为 angular differential equation

C_(a,b)(θ)f=[zθ∏(θ+1−b_j)−∏(θ−a_i)]f=0

的 contiguous jet map，θ=z d/dz。此处只为证明 matrix symmetry使用该方程；完整 E 的 transfer已经由 rational/Abel proof独立证明。用 θz=z(θ+1)可直接检查：上参数a→a+1的 map θ−a 满足 C_new(θ−a)=(θ−a−1)C_old；下参数b→b−1、α=b−1的 map θ−α满足 C_new(θ−α)=(θ−α)C_old。inverse move就是前式的逆。

中心 gauge后的 operator是

L_N=z(θ−2N)³(θ+3N+1)²−(θ+2N)³(θ−3N−1)²。

在 z→z^−1、θ→−θ下，它变为 z^−1 L_N，所以 reflection保持其解空间；五维 jets上reflection由 J_±表示。因此 T_N^*(z)与 J_±T_N^*(z^−1)J_±都是相同两个rank-five differential systems之间的 invertible rational intertwiner。

所需 primary irreducibility input：G. Heckman, Tsinghua Lectures on Hypergeometric Functions，§3.2 Theorem3.8及其后的 Levelt description，https://www.math.ru.nl/~heckman/tsinghua.pdf 。两个 monodromy spectra不相交时该 hypergeometric monodromy irreducible。这里 numerator parameters是(−4N三次,N+1两次)，denominator parameters是(−5N两次,1三次，含隐含的1)。numerator/denominator resonance的精确集合是 {N:4N∈Z或6N∈Z}（N∈Z已包含其中）。另排除24步公式中α等linear denominator为0的有限参数值；选generic irrational实N同时避开这些集合。因此满足 irreducibility条件；gauge只扭曲一个character，不破坏 irreducibility。

两 intertwiners的商是与monodromy可交换的endomorphism，故由Schur引理为scalar λ。它们在同一普通实 z处都有real entries，所以λ是实数；(Det)不含z，故λ⁵=1，于是λ=1。这证明 generic N的(Parity)。两边都是Q(N,z)中的矩阵，故它是rational identity，并可特殊化到所有N≥0，因为§1的explicit formula在那里无singularity。

这个证明不要求 integer N的hypergeometric module自身 irreducible，事实上那里有polynomial solution；使用generic参数只是为了证明一个rational matrix identity，然后才特殊化。

## 3. 五个真实原-period pairs 的实 closed system

取 z=ζ^a，δ=z−z^−1，S=diag(1,δ^−1,1,δ^−1,1)。由(Parity)，

T_N^R=S T_N^* S^−1∈Mat_5(K)。

它的determinant仍为(Det)。令 complex centered E-state为U，period coefficient state为Q^g，完整代数B-state为B^g。则实际real coefficient/remainder vectors为

W=S Q^g，D=ℓ(S B^g)，ℓ(x)=(x−conj x)/δ，

并且 real auxiliary vector为 W Ξ(θ_a)+D。因为T_N^R在K中，同一个ℓ与它交换，故

W_(N+1)=T_N^R W_N，D_(N+1)=T_N^R D_N。

odd projection使用已修正的正号 ℓ(y/δ)=(y+conj y)/δ²。

若p∤M，则δ为unit；所以S,S^−1不会在这些prime ideals添加分母。以上explicit integrality/invertibility因此从complex transfer合法下降到原实场，而非只凭complex matrix有rank2。

## 4. 完整 Plücker ideal 的 all-N 大素数定理

在N=0有R_0=1/t、gauge=1。直接求值：

Q_0^g=(1,0,0,0,0)^T，
B_0^g=(0,0,−z/(1−z),−2z/(1−z)²,−3z(1+z)/(1−z)³)^T。

因此W_(0,0)=1、W_(0,j)=0(j>0)，而D_(0,2)=−1/V_a，V_a=2−z−z^−1。故 rows0,2的二阶minor恰为−1/V_a。对所有p∤M它是unit，包含p=2,3时也无额外numerator factor；不需要假定含2、3系数的其他初始坐标各自是unit。

固定N≥0与p>6N+1、p∤M。N≥1时，从index0到N−1的每一步都有p>6k+7，故每个T_k^R及其逆在每个𝔭|p都是integral。N=0直接使用初始minor。

Λ²T_k^R同样是integral invertible。于是由所有十个实际二阶minors

Δ_(i,j),N=W_(i),N D_(j),N−W_(j),N D_(i),N，0≤i<j≤4

生成的local ideal在每次transfer中保持不变。初始ideal为unit，最终也为unit：

(Δ_(i,j),N : 0≤i<j≤4) O_(K,𝔭)=O_(K,𝔭)。 (Plücker)

这对每个M≥3、每个primitive a、每个N、每个上述prime ideal成立。完整D的clearing已在前置给出，且这些p远离L_(4N)与固定conductor，因此(Plücker)没有隐去tail denominator。

这是实际完整 remainder 的moving-large-prime transversality，比只证明W coefficient ideal为unit更强。但它不保证某一固定minor在每个prime或每个N都为unit；也不保证全q scalar isolation所需coefficients有足够小的height。

## 5. 复核与未完成项

check_dense_zero_start_transfer.py依赖同目录已审check_dense_five_state_transfer.py，使用Python3+SymPy。它在N=0,…,4精确检查全部Q/B transfer、determinant和z=2与1/2的parity，并在N4核对与原positive-index matrix一致。这些是可复核diagnostics；all-N证明由§1–§4给出。

目前已控制所有大于6N+1的非conductor primes上的完整Plücker ideal。小素数的层数、所有embedding下的entry products、同一原rational q的全域scalar-isolation height和最后norm负量仍未完成。不能把state-unit theorem说成某个cofactor denominator已sharp或原无限定理已证。

## 阅读导航

[独立审读与准确范围](BISECTOR_DENSE_ZERO_START_PLUCKER_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
