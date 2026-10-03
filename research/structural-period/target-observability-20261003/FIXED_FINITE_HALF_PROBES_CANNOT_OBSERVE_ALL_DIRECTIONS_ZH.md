# 固定有限半源探针的精确盲区与原目标的保留缺口

2026-10-03。本命题是公开有限 Fourier 定理及规范化 crosswalk 的直接代数推论，不重新证明其解析输入。来源固定为 Lobachevsky 提交 a6de667a7dd06689197857a694dc3715f52d077e。

## 1. 输入与正确量词

固定有限个与分母 M 无关的匹配路径/鞍点探针，编号j=1,…,J。公开定理及实际 d-intertwiner 给出各探针的规范核

K_j(ξ)=Σ_(n=1)^N κ_(j,n) sin(2πnξ)，

其中取有限最大cutoff N；N与系数可以依赖这份固定路径目录，但不依赖 M、q 或原构造的 admitted d。N及κ没有被算出，也不假定κ代数或非零。

对M≥3，s_M=sin(2π/M)，原奇周期权重

c_q(r)=Σ_(a∈I_M)q_a sin(2πar/M)/s_M。

规范完整核心半源探针为

C_j,M(q)=Σ_(r=1)^(M−1)c_q(r)K_j(r/M)
        =M/(2s_M) Σ_(n=1)^N κ_(j,n)
            Σ_(a∈I_M)q_a(1_(n≡a modM)−1_(n≡−a modM))。

这是公开 crosswalk 的准确归一化；它不是直接的未投影泛函 ell_B(v_a)。

## 2. 固定有限目录的显式有理核

命题：若M是素数且M>2N+2，令r=(M−1)/2。则有理子空间

W_M={q∈Q^r:q_1=…=q_N=0}

满足 dim_Q W_M=r−N，且对每个q∈W_M及每个j都有C_j,M(q)=0。

证明：此时I_M={1,…,r}。若a>N且1≤n≤N，则0<n<a<M/2，所以n不等于a；又a+n<M，所以n也不等于−a modulo M。两项alias指标均为零，直接代入上式即可。此证明不使用κ的数值、代数性、独立性或非零性。

尤其a=N+1、q=e_a是明确的非零整数方向，所有这份固定目录中的半源探针都为零。

另一方面Λ(πa/M)>0：Λ′(θ)=−log(2sinθ)，在(0,π/6)为正、在(π/6,π/2)为负，且Λ(0)=Λ(π/2)=0，故整个(0,π/2)内严格为正。因此该方向的实际单个目标周期非零，而所有固定半源探针均为零。

结论不是“这一路线永远无效”。它准确排除：仅靠一份固定有限、与M无关的半源路径目录，对所有非零有理方向作无条件非消失或单射性断言。

## 3. 为什么条件性非消失也没有免费完成目标

记原实嵌入周期泛函为Ξ_M:Q^r→R。若希望通过半源探针证明

Ξ_M(q)=0且q≠0 ⇒ 存在j使C_j,M(q)≠0，

那么在W_M上C全部恒零，故这项命题已经要求

ker(Ξ_M|W_M)={0}。

也就是须另外证明r−N个高指标原始Lobachevsky值的有理线性无关性。这个维数随素分母M无界增长；半源目录对它们没有提供任何观测。

这是量词/信息缺口，不是对上述条件命题的反例。第2节构造的单坐标例子有Ξ_M(q)>0，不能拿它冒充Ξ_M(q)=0下的反例，也不能否定仍可能存在的M依赖路径或算术论证。

## 4. 与形式周期平移盲性的区别

设完整连接含monodromy不变的完整齐次子模H，E=(I−T16)/2在H上为零，且v_b∈H。则任意仅通过算子ρ(u)Eρ(w)观测的表达式，都满足

ρ(u)Eρ(w)(v_a+t v_b)=ρ(u)Eρ(w)v_a。

因为ρ(w)v_b仍在H中。这是另一种精确盲性：所有此类测量丢失齐次lift方向。它本身不允许随意改变原指定的代数Taylor规范化；实际v_a仍由原系数公式固定。

第2节更具体：对于公开有限Fourier类探针，即使严格使用原指定的实际有理方向，也存在维数无界的显式有理盲区。

## 5. 对下一条可验收引理的要求

要推进原问题，至少须明确完成以下一类新增步骤，而不是继续累加固定维数或单个非零配对：

1. 允许路径/词/可观测Fourier范围随M增长，证明它们对所有原允许q足够，并支付这组M依赖对象的共同整数词、全嵌入与真实分母成本
2. 保留未经过E丢失的直接观测ell_B(v_a)，利用原代数Taylor规范化；同时说明如何由它得到覆盖任意q的严格非消失，而非只算已知单坐标例子
3. 独立处理W_M内原周期的有理关系，再与有限探针结果拼接。对所有M的这项独立性本身仍是原猜想的大子问题

本文没有证明其中任何一项。一般Milnor/Lobachevsky猜想保持未证。

## 来源

- [有限Fourier支持定理](https://github.com/proffitteoy/Lobachevsky/blob/a6de667a7dd06689197857a694dc3715f52d077e/research/structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/FINITE_FOURIER_SUPPORT_OF_ACTUAL_PAIRING.md)，Statement；N独立于M,q
- [规范核心crosswalk](https://github.com/proffitteoy/Lobachevsky/blob/a6de667a7dd06689197857a694dc3715f52d077e/research/structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/SCALAR_LEADING_LOG_AND_CANONICAL_CORE_CROSSWALK.md)，§§2–3，特别是(7)；实际d-intertwiner与准确alias公式
- [完整有源闭合](https://github.com/proffitteoy/Lobachevsky/blob/a6de667a7dd06689197857a694dc3715f52d077e/research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md)，§8；实际germ匹配路径及齐次规范化范围

附带程序仅对有限参数回归离散Fourier恒等式和显式盲区；一般命题的证明是以上alias指标论证，不是有限扫描。
