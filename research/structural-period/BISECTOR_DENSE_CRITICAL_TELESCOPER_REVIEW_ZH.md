# Dense critical telescoper：独立复核

2026-10-01。结论：PASS，针对明确共同实投影后的冻结源。

源：`BISECTOR_DENSE_CRITICAL_TELESCOPER_ZH.md`

源 SHA256：`6d51d0b07a57e37b4e539db28687993f9f4a81d8e0dcb61f00a7c38f541d82c2`

脚本：`check_dense_telescoper_rank.py`

脚本 SHA256：`2651ac08e135de0b4cf1321f3d187e52f28eb6e11d37c5dcd7117030e0e71762`

初稿的 restriction-of-scalars 思路正确，但仅说“取虚部”不足以明确同一个 K-valued output 如何同时给 H、D。作者已补出 normalized projection 与两个常数倍输入；本文绑定修订后的哈希。

## 1. Hypergeometric 身份与文献范围

相邻 a_j 的比值直接为

−(4N−j)³(N+j+1)²/[(j+1)³(5N−j)²]，

配合 a₀=binom(5N,N)²，给源稿有限 _5F4。j≤4N 内 denominator 不为零；不需要定义越过终止点的无限级数。

直接读取 arXiv:2407.15001v1 的 §1.4.2 式(17)、§3.2.2 Proposition 3.10 / Corollary 3.12：

https://arxiv.org/html/2407.15001v1

所列形式参数匹配成立，但两个 α 极负且重复，确实违反该处正权与分离假设。因此不能移用 positive-weight normality、特殊化 Casoratian 或算术结论。下面的证书完全独立于这些失效假设。

## 2. 多项式恒等式与精确 rank witness

独立由 Gamma ratios 重算 r_N(t+1)/r_N(t) 及 r_(N+i)(t)/r_N(t)，与源稿一致。清 denominator 后 F_i 的 degree 为 2i+10i+3(20−4i)=60；56 个 W columns 的 degree 最多 55+5=60。因此矩阵确为 61×62，entries 在 Z[N,z]。

逐项审查并运行脚本：它直接构造 rising polynomials、二项展开 W(t+1)，再在 F_1009 做精确 Gauss elimination；没有浮点 rank 或软件黑箱恒等式。输出 rank=61，free column=61，最后六 coordinates 为 (258,806,894,237,252,1)，且脚本另检查 Mv=0 与两端非零。

这个非零 specialized minor 证明其整数多项式 minor 不恒零，所以 generic rank 恰为 61。signed maximal minors 给明确 kernel vector；除所有 coordinates 的共同 primitive gcd 后仍是整数多项式证书。N-degree≤61·60=3660、z-degree≤56 都是有效粗界。两端 generic 非零由同一次 exact specialization 检出。

令 S_N=r_N(t)(t−N−1)²W(t)/(t+4N+1)_19³。直接计算 shifted term 时 (t−N)² 取消，两个 rising denominator 合为 D(t)；unshifted term补入 (t+4N+20)³。因此 (T) 与 (Tel) 完全等价，没有漏掉 rational prefactor。

## 3. 任意 primitive root 的非平凡特殊化

若固定代数 z≠0,1 后全部 c_i(N,z) 恒零，则对每个正整数 N，Tel 给 zS_N(t+1)=S_N(t)。非零 rational S 在 t→∞ 的 leading coefficient 迫 z=1，矛盾，所以 W(N,z) 也全零。对所有整数 N 成立又迫每个 W coordinate 作为 N 多项式恒零。

于是 z 的最小多项式同时整除全部 primitive coordinates，与已除共同 gcd 矛盾。对 transcendental z，非零整数多项式不可能在 z 处恒消失，亦无问题。

因此每个原 primitive root 都给非平凡特殊化 recurrence。某些 endpoints 可以消失；取实际剩余最高 shift 后，其非零 coefficient 作为 N 多项式只有有限个零点。这里证明的是宽度至多五及 eventual forward recurrence，不是每个 conductor 的最小阶都为五。

## 4. 原 E、Q、T 的边界与同一 recurrence

r_N=O(t⁻¹)，g_N=O(1)，故 S_N=O(t⁻¹)、S_N′=O(t⁻²)。t=1 处 r_N 有 double zero，而 g_N 无 pole，所以 S_N′(1)=0。微分 Tel 后的 z-weighted sum 绝对收敛，边界精确为 −zS_N′(1)=0；无 infinity 或 endpoint forcing term。

对 Q，必须乘 z^t 并取所有有限 poles 的 residue 总和。t→t+1 是完整 pole set 的双射，外部 z 与指数相移严格抵消。S 可以有高阶 poles；源稿的论证取完整 exponential-weighted residue，确实包含 Log z 引起的 derivative 项。左侧 simple residues给 Σ_j a_j z⁻j/K_N，所以 Q 的 negative-power convention 正确。

E=Q Li₂(z)−T 且 Li₂(z) 与 N 无关，故 T 继承同一 homogeneous recurrence。乘 factorial ratios 时，用 K_N/K_(N+i)=(N+1)_i⁴/(4N+1)_(4i) 并乘共同 (4N+1)_20，恰得所列整数 C_i。额外 N-degree为 20，故 3680 bound 成立。

此 coefficient bound 本身并不控制长期迭代 Casoratian 的 denominator，源稿也没有作此推断。

## 5. 所有 N 的实 gauge 与共同 K recurrence

reciprocity 在 L=4N 给 A_N=z^(2N)H_N(X)、Q_N=z^(−2N)H_N(X)。乘 z^(2N) 后 period coefficient 精确为实正的 H_N(X)，故 imaginary part没有 π²/cosine contamination。

完整 tail 的指数为 m=2N−j+k，范围恰是 −2N+1≤m≤2N。使用 signed Chebyshev U_[m] 得 deg D_N≤2N−1，且 L_(4N)²D_N∈Z[X]。这包括全部 j、k，没有删掉另一半 Fourier 支。除 H_N(X_a) 并用原 ν_a 求和，period 部分恰为原 Ξ_q，对每个 N 成立。

gauged recurrence 的系数 C_i(N,z)z^(−2i) 一般不是实数，因此不能简单对 complex recurrence“取虚部”后当成同阶实 recurrence。

修订稿现在使用 Q(ζ)/K 的 restriction of scalars 及同一 normalized K-linear projection

ℓ(x)=(x−conj x)/(ζ^a−ζ^(−a))。

令 δ=ζ^a−ζ^(−a)。H_N(X_a)=ℓ(δQ_N^g/2)，D_N(X_a)=ℓ(−T_N^g)。两项的输入只是原 complex solutions 的 N-independent 常数倍，仍服从同一 complex system；它们又使用同一个 output functional。因此维数至多十的 K(N) state 中，连续十一条 output rows 必线性相关，给二者共同的宽度≤10 scalar recurrence。

清 rational-function denominators 后，非零 leading coefficient只有有限整数 zeros，故得到 eventual forward recurrence。这里不要求 backward invertibility、order two 或已证特定 Casoratian 非零。

## 6. Critical content rate

前置全 prime content 定理在 r=4 的条件，令 y=1/x 后，确化为 {4y}+2{y}≥2。一个周期内恰是 [2/3,3/4) 与 [5/6,1)，其余区间不满足。积分逐区间得到所列 reciprocal series。

用标准 digamma 值重算，两组差为

2[ψ(3/4)−ψ(2/3)+ψ(1)−ψ(5/6)]
=π−4π/√3−2log2+6log3。

小 primes 和 x→0 的尾部已经由前置统一估计控制，不能仅凭有限 prime 扫描得到此常数。再用 Stirling 得 (4N)!/(N!)⁴ 的 log rate 为 log256，故 primitive H_N(2) 的 rate 与源稿一致。

H_N(X_a)/g_N≥H_N(2)/g_N 给的是 scalar resultant 的增长下界。实际 normalized remainder denominator 还要除去与完整 D_N 的 gcd，本文没有把二者混为一谈。

## 7. 审定范围

审定明确 polynomial telescoping certificate、精确 rank witness、每个 primitive root 的非平凡特殊化、E/Q/完整 T 的同一 homogeneous recurrence、所有 N 的实 gauge、共同 K recurrence 及 content rate。

尚未证明任何指定解的 specialized Casoratian 非零、minor-height 控制、full-remainder gcd 定理或获胜 norm balance。没有 order-two 声称。源与脚本哈希在审查结束时核对；未作 GitHub 修改。
