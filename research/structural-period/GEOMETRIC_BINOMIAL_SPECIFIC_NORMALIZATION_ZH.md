# 高极点的专用 binomial 归一化格：允许新增层而不提高全部 Lcm 次数

对象：[原正幂族专用binomial格](GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_ZH.md)、[大素数profile](GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md)、[真实第二层密度](GEOMETRIC_SECOND_LAYER_DENSITY_ZH.md)。这些属于原 H_L^(2n) 族，不自动套到 primitive W^nS_n。

2026-09-30。独立短稿，已独立审核通过，见 GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_REVIEW_ZH.md；此前反例与已审稿不改。

记 m=Ln，C_n=binom(2n,n)，B_{n,t}=binom(m,t)，b_{n,t}=(-1)^t B_{n,t}C_n/4^n，L₀=1。这里 B_{n,t} 是有理二项式，不是原文带 a 下标的边界积分。

## 1. 实际可证明的全参数格

令

G_{n,t}=gcd(C_n,L·L_t)。

则对于全部 n≥1、0≤t≤2n、全部本原角 a，

**2 L_{2m}² α^t B_{n,t} G_{n,t} · A_{n,t,a}/b_{n,t}∈O_K。** (Special)

同一因子清掉任意整数方向的完整辅助数 a_{n,t}(q)/b_{n,t}。这不是先假设 weight2 格再补经验因子，而是两条已经写明的整数化式的 gcd。

## 2. 两条独立整数化式

第一条：完整未归一化 A 已由

2·4^n L_{2m}² α^t

清分母。理由是简单极点需4^n L²，边界每项只需2·4^n L_t L_{2m}，后者整除2·4^n L²。除以实际 b_{n,t} 后得到

D₁=2 L_{2m}² α^t C_n B_{n,t}。

第二条：已审 simple-pole lemma 给

2L L_{2m}² A_{n,0,a}/b_n∈O_K，b_n=C_n/4^n。

另一方面，F_n/b_n 在 z,w 展开中的系数是 ±binom(2n,j)/C_n。Kummer 进位数最多floor(log_p2n)，所以 C_n|L_{2n}。故其完整弦多项式（在端点除 v^k(1−v)^k 后）由 L_{2n} 清掉全部系数；一次积分再用 L_{2m}，得到

L_{2m}² α_a^k B^{edge}_{n,k,a}/b_n∈O_K。

γ 的共同分母是2L_t。Euler–Stokes 合并后，A_{n,t,a}/b_n 可由

2L L_t L_{2m}² α^t

清分母。再除以 (-1)^t B_{n,t}，得第二条

D₂=2L L_t L_{2m}² α^t B_{n,t}。

对共同部分提出后应用整数 Bezout，D₁、D₂ 的 gcd 恰为 (Special)。顶点 α_a/α 为单位的理由与已审原稿相同。

## 3. 新增层的精确来源

共同 period 系数自身的赋值为

v_p(b_{n,t})=C_p(m,t)+C_p(2n,n)−2n·1_{p=2}，

其中

C_p(N,K)=Σ_{e≥1}[floor(N/p^e)−floor(K/p^e)−floor((N−K)/p^e)]。

它们是明确的 Kummer carry 数。由 (Special)，在 p∤2M、p>t 时，G_{n,t} 是p单位（固定 p|L 已排除），因此

v_𝔭(A/b_{n,t})≥−2floor(log_p2m)−C_p(m,t)。            (LargePrime)

所以在该范围内，任何超过两层 Lcm 的新增保证成本都准确限制在专用 binom(m,t) 的 carries 中；无需把所有素数的 Lcm 指数一律升为3。

p≤t 时需保留

v_p G_{n,t}=min(C_p(2n,n),v_p(L)+floor(log_p t))，

这是专用且逐素数的额外项，不能直接删除。

本稿给的是合法上界。它没有说每个 carry 都成为真实分母；完整 A 仍可能抵消其中一部分。

## 4. 与无限反例、固定 t 和线性 t 的关系

[已审无限反例](GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_ZH.md) n=(p+1)/2、M4 t2 或 M8 t4 中，p>t，两个 carry 各为1，而 raw A 只有p^{-1}。归一化p^{-3}正由 (LargePrime) 的第三层许可；乘专用 B_{n,t} 后回到p^{-2}。没有改变原 raw A 的对象。

固定 t 时，G_{n,t}≤L L_t 为常数，B_{n,t}=O_M(n^t)。因此新增成本仅 O(t log n)，可写为专用 binomial 而非新的指数规模 Lcm。这与反例每阶只出现一个指定移动素数的 O(log n) 完全一致。

若 t/n→κ∈[0,2]，必须支付真实线性成本

log B_{n,t}/n→L·H(κ/L)，
limsup log G_{n,t}/n≤min(log4,κ)。

不能将固定 t 的“多项式成本”沿用到线性 t。

## 5. 归一化预算的一种可核上界

p>m 时 b_{n,t} 为p单位，已证外侧窗口仍只有单p分母，可把 (Special) 中该窗口的 L²降为一次。小素数平方层保留，成本o(n)。于是对归一化完整辅助数，有

limsup (1/n)log N d(a_{n,t}(q)/b_{n,t})
≤[K:Q]{3L+L H(κ/L)+min(log4,κ)}+κlogΦ_M(1)。         (Budget)

这是可选归一化的完整有限处证书，必须与同一个 a/b 的实嵌入估计一起比较。原关系下直接使用 a=-E 仍合法；本稿不要求除以 b，更不宣称此预算已经获胜。
