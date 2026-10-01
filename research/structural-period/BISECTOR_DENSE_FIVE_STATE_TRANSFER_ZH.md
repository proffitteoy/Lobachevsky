# 完整 dense Fourier states 的显式五维 transfer 与 factorial determinant

状态：已独立审读通过。对象为 BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_ZH.md 的五个完整 auxiliaries；下述矩阵由实际 rational-function / Abel functional 推出，不将 angular hypergeometric system 的 determinant 直接移植过来。所有公式取 N≥4，以避开单个 contiguous move 的小 N singular parameters。

## 1. 实际 functional 与可用的 degree-five reduction

对在 t=1 有 double zero 的有理函数 r，定义

L_z(r)=Abel[−Σ_(k≥1)z^k r′(k)]，|z|=1,z≠1。

本稿出现的 r 都有 finite polynomial part；proper part 的 derivative 是绝对可和的，polynomial part 则用 canonical Abel value。所有中间 rational functions 的 poles 都是非正整数，positive integers 无 pole。

使用参数 a=(a_1,…,a_5), b=(b_1,…,b_4)，满足

r(t+1)/r(t)=A(t)/B(t)，
A(t)=t∏_(j=1)^4(t+1−b_j)，B(t)=∏_(i=1)^5(t+1−a_i)。

令 S(t)=B(t−1)r(t)。则

[zA(t)−B(t−1)]r(t)=zS(t+1)−S(t)。 (Shift)

S′(1)=0，因为 r 保留 t=1 double zero。对每个0<ρ<1先做 Abel shift，精确得到 (ρ^−1−1)Σ_(k≥1)(ρz)^kS′(k)−zS′(1)；该 Abel sum 在ρ↑1有有限极限，故此式趋于0。因此

L_z([zA(t)−B(t−1)]r)=0。 (Reduction)

同一等式也可在适当 positive strip 的 cotangent-derivative contour 上证明：移动一单位时没有 positive pole，t=1 double zero 消掉其 kernel residue；两端 exponential kernel decay 胜过这里的固定 polynomial growth。这里采用上面的 Abel 证明，不把未验证的 contour deformation 作为依赖。

定义 C(t)=zA(t)−B(t−1)=Σ_(j=0)^5 C_jt^j；C_5=z−1。对于实际 moment vector

V(r)=(L_z(r),L_z(tr),…,L_z(t⁴r))^T，

令 J(a,b;z) 的前四行是向上 shift，最后一行为(−C_0,…,−C_4)/(z−1)。则

V((α−t)r)/α = L(α;a,b;z)V(r)，
L(α;a,b;z)=(αI−J(a,b;z))/α。 (Map)

这只使用 t⁵ 的单个 reduction；没有把 J 的高次幂误当作任意高次 t multiplication。

同一 Map 对 coefficient vector

Q(r)=(Σ residue_(t=−k) r(t)(−k)^j z^(−k))_(j=0)^4

成立。证明可取 (Shift)·z^t 的全部 finite residues；高阶 poles 也按完整 residue 处理。因而完整 algebraic remainder vector B=V−Q Li₂(z) 也满足同一 Map，包括 polynomial Abel terms。

## 2. 24个显式 contiguous matrices

初始参数

a=(-4N,-4N,-4N,N+1,N+1)，b=(-5N,-5N,1,1)。

初始 rational function 为 R_N(t)/binom(5N,N)²；这使 residue at0 为1。

按下列顺序左乘 matrices，初始 T=I：

1. 对 a 的前三个分量分别做四次 a_i→a_i−1。先更新 a_i，令 α=a_i(new)，再令 T←L(α;a(new),b;z)^−1 T。这对应 exact rational multiplication r_new=α r_old/(α−t)。
2. 对最后两个 a_i 分别做一次 a_i→a_i+1。令 α=a_i(old)，T←L(α;a(old),b;z)T，然后更新 a_i。这对应 r_new=(α−t)r_old/α。
3. 对前两个 b_j 分别做五次 b_j→b_j−1。令 α=b_j(old)−1，T←L(α;a,b(old);z)T，然后更新 b_j。这也对应 r_new=(α−t)r_old/α。

最后乘 scalar binom(5N+5,N+1)²/binom(5N,N)²，记结果为 T_N^raw(z)。所有 intermediate r 都保留正整数1,…,N的 double zeros：十二个 reciprocal factors 的 pole 全在负整数，两个正 numerator factors 仅增加 t=N+1 的 double zero，其余 numerator factors 全在负整数。沿此顺序 intermediate r 始终 proper，因此所需 Abel polynomial degrees 有统一有限上界。

每个参数更新都保持上述 degree-five ratio A/B，哪怕 A,B有共同因子也使用其 monic degree-five 写法。直接将24个 rational factors相乘，所得 r_new/r_old 是

(4N+1)_4/(N+1)⁴ · (t−N−1)²(t+5N+1)_5²/(t+4N+1)_4³
=R_(N+1)(t)/R_N(t)。

所以 T_N^raw 是实际 N→N+1 transfer，不只是同一 differential equation 的形式 contiguous map。

## 3. 实际 reciprocal gauge 与 determinant 方向

令 G_N 为 integer lower-triangular matrix (G_N)_(j,m)=binom(j,m)(2N)^(j−m)，0≤m≤j≤4，det G_N=1，G_N^−1是把2N换成−2N的同一矩阵。

实际 centered gauged state 为

U_N=z^(2N)G_N V(R_N)，

正是 −d/dt[(t+2N)^jR_N] 的完整 Fourier sums 乘 z^(2N)。它的 exact transfer 是

T_N(z)=z²G_(N+1)T_N^raw(z)G_N^−1。 (Transfer)

同一矩阵分别传递完整 period coefficient state 和完整 algebraic B state。

由 companion characteristic polynomial，det L(α)=C(α)/[(z−1)α⁵]。逐 moves 计算：

- 上参数下降时，α=−4N−s，s=1,…,4，每个s重复三次；其 inverse-map determinant 为 (z−1)α⁵/[z A(α)]。这里 A(α)=α³(α+5N+1)²。
- 上参数上升时，α=N+1，每个重复两次；其 determinant 为 z A(α)/[(z−1)α⁵]。
- 下参数下降时，α=−5N−s，s=1,…,5，每个重复两次；其 determinant 为 −∏_i(α−a_i)/[(z−1)α⁵]，a 已更新到最终值。

这些公式给 actual Fourier convention 下的 raw phase z^(−10)，不是 angular A(z) convention 的 z^10。加入 residue-at0 normalization scalar的第五次方后，所有 factors 化简为

det T_N^raw(z)=z^(−10) [(6N+2)_6/((N+1)²(4N+1)_4)]⁴。

(Transfer) 的 z² scalar 对五维 determinant 贡献 z^10，恰抵消。因此

det T_N(z)=[(6N+2)_6/((N+1)²(4N+1)_4)]⁴。 (Det)

这个等式由显示的 factor product 对全部 N≥4 证明，数值/有限域 checks 不是证明的替代。

## 4. Archimedean 产品与有限处支持分别记账

令 W_N=(6N+1)!/[(N!)²(4N)!]。则任意4≤N₀<N，

det(T_(N−1)⋯T_(N₀))=(W_N/W_(N₀))⁴。

Stirling 的 N log N 项严格抵消，log W_N/N→6log6−4log4。它是 exponential product，而非 N log N product。若每个 state 同时除以原 integer content g_N，则 transfer 变为(g_N/g_(N+1))T_N，其 determinant product再乘(g_(N₀)/g_N)⁵。这是完整共同 scalar normalization，不能逐坐标除额外因子。

以下是每个 actual matrix entry 的显式 denominator-support 上界。除 z 的 unit powers与 z−1外，forward T_N 的 denominator primes 都在

S_N=(N−3)(N−2)(N−1)N(N+1) · (4N+1)_4 · (5N+1)_5

的 prime support 内。理由：直接 L 只有 α 和 z−1 分母；逆 upper move 的 adjugate/determinant 只增加 z A(α)，而 A(α)=α³(N+1−s)²；最后 residue normalization只增加 N+1 和 (4N+1)_4。中心化 G_N 及其逆都为 integer matrix。

反向 T_N^−1 除同一支持外，只需再加入 (6N+2)_6，因为其 inverse determinant 的 numerator 已由(Det)完全给出。任一 primitive z=ζ^a 上，若 p>6N+7且p∤M，则 z−1为unit、上述所有 integer factors为unit，故 T_N,T_N^−1均在每个𝔭|p为 integral invertible matrix。实际 primitive normalization 的 g_N,g_(N+1) 也只含≤5N+5的 primes，不改变这个结论。

这证明真实五状态 transfer 的有限-place支持受控。但 determinant 的 archimedean factorial cancellation 不等于每个 matrix entry 的同样增长界，更不等于某个 Plücker minor或原 scalar auxiliary numerator的完整 gcd已计算。

## 5. 可复核实现与剩余任务

check_dense_five_state_transfer.py 按上述24步定义 actual matrices，使用 Python3+SymPy 的精确 rational arithmetic。在 (N,z)=(4,2),(5,−2),(6,3/2) 上独立从全部 residues与 monic polynomial division生成 Q、完整 harmonic-plus-polynomial B，检查 Transfer 和Det。z在这里仅用于代数 identity检查，不是把原 root-of-unity任务换成这些 rational points。

下一步需要利用实际 entries 的 products或 exterior-power transport控制 Plücker content/height，并将其与原同一个 q 的 scalar isolation和最终非零配合。只知道 determinant和prime support还没有给出赢的 all-M norm estimate。本稿不宣称已完成这一最后步骤。

## 阅读导航

[独立审读与准确范围](BISECTOR_DENSE_FIVE_STATE_TRANSFER_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
