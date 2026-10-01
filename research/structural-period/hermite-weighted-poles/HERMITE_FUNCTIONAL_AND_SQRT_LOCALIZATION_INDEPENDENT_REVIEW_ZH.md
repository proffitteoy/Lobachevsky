# Hermite 平方极点泛函及 √h 正定化的独立审读

2026-10-01。**所列冻结版本在其明确范围内通过，未发现需要改动正文的数学阻塞。** 本审读验证的是同一 Hermite 积分实现、付费 O(√h) 次数的有限 Gram 正定、full-rank period coefficient 及保守 clearing。没有认证有用的正内容增益、全部实嵌入的最终主率或净算术预算；原猜想未证明。

## 1. 冻结绑定与独立复跑

目录 `../lobachevsky-hermite-weighted-poles/`：

- `HERMITE_COMPATIBLE_POLES_AND_PAID_GRAM_POSITIVITY_ZH.md`：14661字节，SHA256 `076fc53d8b2ea61e464196784a8e892f92ff46fb08e39e4b269bcd1ad042e10b`
- `PROVENANCE.json`：4103字节，SHA256 `8637b00cf7c8dbf497f352582e128a350be264315388d8c750f877dbebb0ee10`
- `check_hermite_weighted_poles_exact.py`：8139字节，SHA256 `6c0c947fb67bb25b2497c965ea1655dac1776e60920f9bef45bcc6859aeb8ca7`
- `exact-checks.json`：1823字节，SHA256 `cdd58ef392547658ccb516a951cf916cf339b3479b7aa759a6307f24b73354c9`

先检查原创脚本，只含 Python 标准库及作者自行写的 Q(√3) 运算；再独立运行。144个 full-rank 项、126个导数/clearing 项及4个完整 affine Hankel 项全部通过，解析输出与保存 JSON 完全一致。复跑结果保存为本目录 `independent-author-qa.json`。provenance 所列全部输入/输出的字节数与哈希逐项匹配。

有限 QA 不证明下面的一般积分和正定性；这些由本审读直接核算。没有修改冻结来源，也没有执行第三方项目或远端写入。

## 2. Fourier/Hermite 公式、符号及端点

固定 y>0，令 h(θ)=sinh((π−θ)y)/sinh(πy)。h″=y²h，且 h(0)=1、h(2π)=−1。两次分部积分给

    (k²+y²)∫₀^(2π)h(θ)sin(kθ)dθ=2k。

因此正弦 Fourier 系数确为 `2k/[π(k²+y²)]`；边界贡献不能写成0。对内部 θ_a 使用普通 Fourier 收敛得到正文的 H_q。c 的周期零均值保证第一个条件收敛级数在 y 紧集上局部一致；其 y 导数的绝对一致收敛使逐项微分合法。因此

    w_q(y)=4y²/π Σ_(k≥1) k c(k)/(k²+y²)²

的符号和因子正确。

独立对基本积分求导得到

    ∫₀^∞ y²/[(y²+j²)(y²+k²)²]dy=π/[4k(k+j)²]。

j=0时左端为 `∫(y²+k²)^(-2)dy`，同一公式仍成立。乘以 k c(k) 后，绝对积分求和恰由 `Σ|c(k)|/(k+j)²` 控制。因此 Fubini 给实际 Cauchy 变换，而非形式级数：

    ∫w_q(y)/(y²+j²)dy=Σ_(k≥1)c(k)/(k+j)²。

当且仅当采用正文指定的 j∈MZ_(≥0) 时，可直接用周期性标成原 `Ξ_q−H_j`。一般 j 没有被免费并入同一个 X。

0处 H_q 为偶解析，w_q=O(y²)；故 j=0 pole 的积分也收敛。∞处由最小正 θ_a 指数衰减，所以任意固定 polynomial growth 都可积。整个定义域只有简单平方极点，未擅自要求它对任意乘法封闭。

## 3. Polynomial moments 的精确兼容

对 `−y^(2e+1)H_q′` 积分分部，两端项均为0，得到

    ∫y^(2e)w_q(y)dy=(2e+1)/sinθ₁ ·∫y^(2e)H_q(y)dy。

H_q=Σ_(k≥1)v(k)e^(−λky)，λ=2π/M，v 是原 ±a 上的有理奇周期序列。e≥1时绝对逐项积分给正文 factorial/Dirichlet-series 公式，正好等于 `(2e+1)(−1)^e μ_(2e)`。

e=0的条件收敛也可以不只援引 Fourier：v 的所有区间部分和有统一界 V。对 N 后的指数尾和作 Abel summation，可得

    |Σ_(k>N)v(k)e^(−λky)|≤C_V e^(−λ(N+1)y)。

其 y 积分是 O(1/N)，故对积分的有限截断直接取极限合法。再使用内部点的 B₁ Fourier 公式，得到相同 e=0 值；没有端点 B₁ 的半值遗漏。

因此正文定义的 ℳ_X 在 X=Ξ_q 时确有同一个真实积分实现。它确实是不同于旧 τ 的 polynomial extension，不能继承旧 τ 的 translation 或 polynomial positivity。式(9)由 t^d/(t+j²) 的有限 polynomial division 得到；d=2的 correction 是 `m₁−j²m₀`，符号正确。

## 4. 有符号权的尾部与紧集界

按原齐次关系允许 q↦−q，令最小活跃 q_(a₀)>0。正文 F_q(u) 的首项为 `a₀q_(a₀)u^(a₀)`；其余项均至少高一次。r 的定义给 `F_q(u)≥b₀u^(a₀)/2`，因此负部分确实局限在固定紧集。

变换 t=y² 后，

    ρ_q(t)≥[λb₀/(4sinθ₁)]e^(−θ₀√t)

在固定足够大 t 之后成立；被删掉的 `(1−u^M)^(-2)` 只会增大这个正下界。单角核严格递减由 x coth x 的单调性得到，故单角权为正；其总质量是 `cot(θ_a/2)/(2sinθ₁)`。三角不等式遂给正文 W_q 的总变差上界。

M=12、q=(1,−2) 的展开独立复算为 H=1/2+(5/12)x²+O(x⁴)，x=πy/6，故 w 的首项为 `−5π²y²/108`。它确有负区间，正文没有把“有限 Gram 定号”误写为“全权非负”。

## 5. √h localization：完整核算

实际输入保留 `a_(N,J)=D_N^6/D_J`；除以 a_(N,J)(0)>0 只用于符号比较，并未更换算术对象。对固定负区间 t≤A，归一化 numerator 给 `f≤exp(6AS)`。

对任意 t≥0，函数 `x↦log(1+t/(Mx)²)` 正且递减，因此

    Σ_(k≥1)log(1+t/(Mk)²)
      ≤∫₀^∞log(1+t/(Mx)²)dx=π√t/M。

在0的对数奇点可积；无穷远可积。于是对全部 N,J 都有 `f≥exp(−π√t/M)`。这个统一性正是把正区间扩到 C_h=B+h 后仍可使用的关键，不能沿用固定 C 的粗指数上界替代。

在 [B,C] 上将 polynomial 展开为 shifted Legendre。对 t∈[0,A]、A<B，外部参数绝对值最大于 t=0，等于 `(B+C)/(C−B)`。Legendre 积分表示给

    |P_j(x)|≤(x+√(x²−1))^j，

归一化平方范数为 `(C−B)/(2j+1)`。Cauchy–Schwarz 与 `Σ_(j<h)(2j+1)=h²` 因而得到正文 (25)，其中

    R_C=(√C+√B)/(√C−√B)。

没有只控制一个试探 polynomial。

取 C_h=B+h，负积分/指定正区间积分比的 log 至多

    log(K₀h)+γ√(B+h)+2(h−1)logR_(B+h)−d log(B/A)。

独立化简

    logR_(B+h)=2asinh√(B/h)，
    2(h−1)logR_(B+h)≤4√(Bh)。

再用 `log h≤√h`、`√(B+h)≤√B+√h`。若记 `c=log(2K₀)+γ√B`，正文 (27) 给出的 d 使剩余上界为

    c−log2−max(c,0)√h≤−log2。

这对 h=1 也成立，没有只证明充分大 h。正区间积分对任何非零 polynomial 都严格为正，故剩余正贡献至少一半，整块 h×h Gram 严格正定。结论对全部 N≥0 一致；K_(M,q) 可以很大但不依赖 h、N。

其它 transported embeddings 可以分别定尾部符号、取常数的有限最大值，从而获得各自定号；不需要、也不能假定它们的 Ξ_σ 同时为0。

## 6. Full-rank X coefficient 与原单关系

取消 D_N 后仍有 h=J−N 个简单极点 `s_k=−(Mk)²`，并且 `s_k^dD_N(s_k)^5≠0`。Vandermonde 因子化给

    B=V diag(s_k^dD_N(s_k)^5/E′(s_k))V^T。

利用

    Π_k E′(s_k)=(-1)^(h(h−1)/2)(det V)²，

得到正文 (20) 的准确符号及非零值。B_ij 是整数 monic-denominator Laurent expansion 的 t⁻¹ 系数，因此其整数性不需要各个 residue 分别为整数。

故 `det(A+XB)` 在 X 中 degree恰 h。于指定 Ξ_q=0 下，正定性给 det A>0且 A∈Mat_h(K)，所以该同一辅助 determinant 是非零代数数。这没有共轭未知原零关系。相较前一族，满秩的负节点 period matrix 的确不属于固定秩一端点 atom；正文没有把这种差别直接升格成预算胜利。

## 7. 次数、clearing及额外次数费用

真实最大 polynomial quotient degree 为 `d+h+5N−2`；若为负则 quotient 空，取0只是安全 certificate。monic integer division 保证全部 quotient coefficients 为整数。

独立分解 D_J′ 得

    D_J′(s_k)=(-1)^(k−1)M^(2J−2)(J−k)!(J+k)!/(2k²)。

它确为整数，且

    Δ_J/D_J′(s_k)=(-1)^(k−1)·2k²·binom(2J,J−k)

是整数，故 Δ_J 清所有 residues。乘旧 polynomial certificate 与 `L_(MJ)²` 后，正文 (23) 对全部 entries、全部 formal X-coefficients及全部 prime powers 成立。常数矩、零次 polynomial quotient、conductor primes和 determinant 的 h 次成本均未遗漏。

当 N=O(h)、d=O(√h) 时，给出的朴素 determinant clearing 是 O(h²log h)。增加 d 不改变 J 或 harmonic cutoff，额外 clearing 为 O(hd)。对明确的 pole numerator 与 factorial moment majorants，增加 d 的每行 log 成本为 O(d log h)，总计 O(h^(3/2)log h)=o(h²)。这只是这些已声明 majorants 的比较，**不是**实际 optimal determinant capacity 或净预算的定理；正文对此限定正确。

## 8. 后续 p-adic 工作不在本认证内

本审读通过并不意味着已证明 bounded p-adic measure 对完整 rational family 的作用。后续若从 polynomial moments 构造 measure/distribution，必须另查：`t=−x²` 下分母 `t+(Mk)²` 在 x=±Mk∈Z_p 产生 poles，不能把连续/整数值 polynomial 的积分界直接套给该有理函数。

需要真实的 principal-part/period correction、coefficient-wise 局部界与全部正负内容；不能只用 polynomial Hankel 的正内容代替。当前通过对象是 Hermite 实积分与 finite Gram interface，原 conjecture 和有效 content gain 仍未证明。
