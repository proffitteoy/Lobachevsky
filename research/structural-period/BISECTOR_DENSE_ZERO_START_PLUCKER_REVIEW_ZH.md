# 从零启动的实际实 transfer 与 Plücker ideal 独立复核

结论：PASS，源与脚本均无需修改。2026-10-01。

源 BISECTOR_DENSE_ZERO_START_PLUCKER_ZH.md SHA256：825e258ca0c808ed79573b6697702896a08bf8e2106ee09b6b53f93b9c250af1。
脚本 check_dense_zero_start_transfer.py SHA256：0be7649a1aad6d6a3415f6f678731cda918b37bd3c86e3a5e768a63be87ec6d7。
脚本依赖 check_dense_five_state_transfer.py SHA256：ebb6f8eed5029b92457850a72a531b8a3a6adc7e9965660a4615dc3fd79f8a65。

## 1. N=0 的实际边界与改排

新的顺序先上升两个正 a，再下降两个 b，最后下降三个负 a。每个 direct move 的 α 非零；inverse move 的新参数 A(α)=α³(N+6−s)²，s=1,…,4，因此所有 N≥0 无消失分母。

N=0 初态 r=1/t 时，certificate S=t²(t−1)²；第一次 positive move 后 r 在1有 simple zero，而 B(t−1) 仍有另一个 (t−1)。二者均保证 S′(1)=0。第二次 move 后 r 自身在1有 double zero，后续 positive-integer 无 pole 的因子保持它；inverse 使用新参数 state 也满足此条件。这逐步核对了实际 Abel-shift 的全部边界，不是把 N≥1 的零点论证形式套到0。

改排的中间 polynomial part 可能非零，最大 rational degree 为11。其所有有限阶 polynomial derivatives 的 Abel 值在 z≠1 存在，proper derivative 绝对收敛。因此前置 Abel shift 中 (ρ^−1−1) 乘有限 Abel 极限确实趋零。完整 E/Q/B 的恒等式保留 polynomial tails，无需另行作未经证明的无穷 contour 移动。canonical Abel continuation 与原完整 auxiliary 一致。

独立重新构造改排的24个 rational factors 与单步 determinants，以符号 N,z,t 验证：乘 normalization 后的 rational-function ratio 正好为 R_(N+1)/R_N；乘 normalization 的五次方及 actual gauge z^10 后的 determinant 正好为原文 factorial ratio 的四次幂。两个一般符号商都严格化为1。

## 2. SAME 矩阵的 angular intertwiners

令 f 的 jet 为 (f,θf,…,θ⁴f)。在 C_(a,b)(θ)f=0 上，J 将此 jet 变成前五阶 θ derivatives，故 (αI−J)/α 正是 (α−θ)f/α 的 jet，而非仅某个类比的 angular contiguous matrix。这里每次只用一次最高阶 reduction。

用 θz=z(θ+1) 独立核对两种 operator identities：上 a→a+1 的右乘 θ−a 与左乘 θ−a−1；下 b→b−1 的左右乘 θ−(b−1)。两者与前置实际 moments 的 direct/inverse 参数时点完全相同。中心 gauge 后 z²G_(N+1)Traw G_N^−1 确实在对应 centered differential systems 间 intertwine。

原文 L_N 在 z→z^−1、θ→−θ 下变为 z^−1L_N。反射 jets 的符号矩阵为 J_±，因此 reflected transfer 也是 SAME 两个系统间的 rational intertwiner。

## 3. Primary irreducibility 与 Schur 的合法用法

已直接读取 G. Heckman, Tsinghua Lectures on Hypergeometric Functions，§3.2 Theorem 3.8、其前 monodromy spectra 说明与后 Levelt description：
https://www.math.ru.nl/~heckman/tsinghua.pdf

该处的 rank-one monodromy criterion 允许重复的单侧 eigenvalues；所需条件是两组 spectra 无交。本文的 angular equation 是标准 generalized hypergeometric equation 经 z↦1/z 的形式。跨组参数差为 N、−4N−1、6N+1（含重复），故 resonance 集恰为 4N∈Z 或 6N∈Z。任取避开有限 algebraic move singularities 的 generic irrational real N，原及 shifted 系统均不可约。中心 gauge 扭曲 character 不改变不可约性。

两 invertible rational intertwiners 的商是 horizontal endomorphism。在一点由 Schur 为 scalar，水平性使此 scalar 在整个普通域恒定。因为可在实普通点比较两实矩阵，该 scalar 为实数。两者 determinant 相同且非零，故 λ⁵=1，实数迫 λ=1。因而 parity 对稠密 generic real N 成立，再由 Q(N,z) rational identity 特殊化到所有 N≥0。没有假定整数 N 的模块不可约，也没有仅凭某一个 polynomial solution 推出矩阵相等。

## 4. 真正的实系统与起始 minor

parity identity 与 conjugate(δ)=−δ 给 Sbar=J_±S，从而 S T_N^* S^−1 被共轭固定，entries 在原实 K 中。W=S Q^g 及 D=ℓ(S B^g) 因此服从同一个 K-linear transfer。odd coordinate 使用正号 ℓ(y/δ)=(y+conjugate(y))/δ²；保留原 Ξ period 与全部 B，没有从 complex rank 偷推 real rank。

N=0 的五个 r_j=t^(j−1) 直接给 Q^g=(1,0,0,0,0)，B^g=(0,0,−Li_0,−2Li_1neg,−3Li_2neg)，恰为原文列。对第三坐标应用 ℓ 得 D_2=−1/(2−z−z^−1)，故 minor(0,2)=−1/V。初始其它 coordinates 在每个非conductor prime 也 integral；此 minor 是 unit，因此整个初始十项 minor ideal 正好为 unit，而非仅含一个单位但另有负 valuation。p=2、3（若不除 M）不产生额外 numerator 因子。

## 5. 每个理想处的精确大素数范围

直接 moves、inverse upper A(α)、normalization 与整数 G 给出 S_N^* 的 forward support；adjugate 与 exact determinant 给出 inverse 额外 (6N+2)_6。p∤M 时 z−1、δ 均为 unit，所以实 conjugation S 不增加此处的分母。对固定 N≥1 和 p>6N+1，所有 k=0,…,N−1 均满足 p>6k+7，故每步实 transfer 及其逆 integral。

外幂 Λ²T 同样 integral invertible，因此由全部十个实际 W_iD_j−W_jD_i 生成的 local ideal 在每一步保持。结合初始 unit ideal，得到每个 primitive angle、每个 N 和每个上述 prime ideal 的所写 Plücker unit 定理。N=0 的结论由起始计算直接覆盖。完整 D 的 harmonic、polynomial 及固定 conductor 分母均已计入，所述大素数远离它们。

## 6. 运行验证与边界

已运行冻结脚本：N=0,…,4 的全部 Q/B transfer、determinant、z=2 与1/2 的 parity 检查均 PASS；N=4 与既审 positive-index transfer 一致。另作的一般符号乘积核对支持上述全 N 因子证明，有限检查不替代 Schur/parity 或 ideal 证明。

批准实际实 pair 的全 N、大素数、每个理想处的完整二阶 minor ideal 为 unit。结论不指定一个固定 minor 同时处处为 unit；未给小素数 valuation、entry/Plücker 高度、原 q 的 scalar-isolation 高度或最终 all-M norm 胜出，也没有完整 cofactor denominator 的 sharp 结论。
