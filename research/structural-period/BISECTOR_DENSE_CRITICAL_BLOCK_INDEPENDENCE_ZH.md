# 临界 dense-pole 族的全导数非零 state minor

状态：已独立审读通过；依赖 BISECTOR_DENSE_CRITICAL_TELESCOPER_ZH.md 的同一实际对象递推，以及 BISECTOR_DENSE_POLE_SCALAR_FILTER_ZH.md 的 residue 计算。本稿只证明实际 H_N,D_N 的 tail 独立与有界 state block rank2；不把该结论替换成 full-A denominator 或 winning norm bound。

沿用临界 L=4N、未除 content 的 H_N(X)、完整 gauged harmonic D_N(X)。固定 M≥3、原 primitive a，X_a=ζ^a+ζ^(−a)，V_a=2−X_a；所有 N 上 H_N(X_a)>0。

## 1. 无限 moving-prime 分母强制 tail 不成比例

取所有充分大的 p≡−1 mod lcm(4,2M)，Dirichlet 定理保证无限多个。令 N=(p+1)/4，则 L=p+1 且 L≡0 mod2M，所以 gauge ζ^(2aN)=1。

因为 p>2N，且模 p 有

A_N(z)≡(N+1)²(1−z)(1−z^p)，

在每个 𝔭|p 上 ζ^p=ζ^−1，故

H_N(X_a)=Q_N(ζ^a)≡(N+1)²V_a mod𝔭。

排除 p=5 及固定 conductor primes 后此项为 unit。前置完整 harmonic residue 只有 k=p、j=p或p+1；j=p 的 sine 为0，j=p+1 的 sine quotient 为−1。因此

p² D_N(X_a)≡(N+1)² mod𝔭，
p² D_N(X_a)/H_N(X_a)≡V_a^−1 mod𝔭。

这些 primes 在 K 中完全分裂且无 ramification，于是每个 𝔭|p 都有

v_𝔭(D_N(X_a)/H_N(X_a))=−2。 (Pole)

这直接证明不存在 b∈K 及 N₀，使 D_N(X_a)=b H_N(X_a) 对所有 N≥N₀ 成立：否则固定 b 的 denominator ideal 会含有无限多个 rational primes，与代数数的有限分母性质矛盾。不使用 Ξ(θ_a) 的任何 irrationality 或 transcendence。

同理，对任一原非零 rational q，先清 q 的固定 rational denominator 后，原方向的 period-one 完整余项

F_N(q)=Σ_a q_aν_a D_N(X_a)/H_N(X_a)

在上述子列的 p² residue 为 S₀(q)=Σq_aν_a/V_a≠0。故 F_N(q) 也不可能最终恒为一个固定代数数。这一全 q 推论使用已审 primitive cotangent independence；并不自动把不同 a 的系统压缩成一个10维 state。

## 2. 每个充分晚的固定长度 block 都有非零二阶 minor

由前置 telescoper 的 restriction-of-scalars 构造，对这个固定 primitive a，H_N(X_a) 与 D_N(X_a) 满足同一个非平凡 scalar recurrence，coefficients 在 K(N)，宽度 d≤10。去掉恒为0的两端项并平移 index；非零首尾 coefficient 的零点和 poles 只造成有限多个 N。因此从某 N₁ 起，recurrence 可向前唯一传播。

该 common recurrence 不可能宽度0，否则非零 H 会最终为0。若在任一 N≥N₁，矩阵

[ H_N  H_(N+1) … H_(N+d−1) ]
[ D_N  D_(N+1) … D_(N+d−1) ]

秩≤1，则因 H_N>0，存在 b=D_N/H_N∈K 使前 d 项差 D−bH 全部为0。共同 recurrence 向前传播后差在整个 tail 都为0，违反(Pole)。所以每一个这样的 block 都秩恰为2；特别 d≥2。

等价地，每个充分大 N，都存在 0≤i<j<d≤10，使

H_(N+i)(X_a) D_(N+j)(X_a)−H_(N+j)(X_a) D_(N+i)(X_a)≠0。

它是实际完整 harmonic remainder 的 statement，包含所有原 M 和全部 primitive angles，不是只对抽象解空间或数值样本成立。由于 M 固定、angles 有限，可取统一 N₁(M)。

## 3. 精确边界

该结果保证至少一个二阶 state minor 非零，但未指定固定的一对 i,j 在全部 N 上都非零，也没有给这些 minors 的有用 primitive content 或 ideal height 界。递推 coefficients 的 polynomial-in-N 高度，不能直接视为迭代 Casoratian 的小分母：连乘可能累积更大的成本。原全 q scalar auxiliary 的 denominator 仍是全部 H_N(X_a) 与完整 numerator 之间的实际 ideal quotient；本稿未解决这一 gcd。

## 阅读导航

[独立审读与准确范围](BISECTOR_DENSE_CRITICAL_BLOCK_INDEPENDENCE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。
