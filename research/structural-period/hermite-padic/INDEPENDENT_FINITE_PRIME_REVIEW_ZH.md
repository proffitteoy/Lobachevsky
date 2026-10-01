# Hermite L₂ 有限处续稿独立审读

2026-10-01。结论：以下哈希绑定版本在其明确范围内通过，未发现必须修改正文的数学阻塞。认证对象是 polynomial finite-prime structure、实际 rational family 的保守 clearing 改进与精确 M-scaling；不认证实际 rational determinant 的正内容、净预算或原猜想。

## 1. 冻结版本与实现核验

被审目录 `lobachevsky-hermite-padic`：

- `PADIC_HERMITE_MOMENTS_CONTENT_AND_POLE_BOUNDARY_ZH.md`：18968 字节，SHA256 `45fab2b04e1e7e885c60131fadc49c233202b51a8a11df02205227e772af948e`
- `PROVENANCE.json`：`8ae1af49f1bb655bc1d4d3823c3651b93f1d19e049b1484aa03edea17c991f24`
- `check_hermite_padic_exact.py`：`22c6bbc95fc2e50be4e14fac068f574f9bc5eb780cb5125dc73e410b42a8b697`
- `padic-exact-checks.json`：`def3d3ea6854999a333962a62375f68a18c5945a6e6c9c00389b7225a4a3ff28`

发布前已补入量词澄清：全系数 Gauss 条件是指定充分证书的要求，不是原目标的必要条件；最高系数为单位不否定 F(0) 的正内容。此修订不改变任何定理、估计或 QA；修订前主稿 SHA256 为 `ddd935b1a104ae24d83e7a5bab51afbafb7c91fa65c5a9410ec4868a2ee4ddcc`，保存在 revision record。

全部 10 个 manifest 输入／输出的字节数和 SHA256 匹配。先阅读原创标准库脚本，再独立复跑；解析后的 JSON 与冻结结果完全一致。

复跑检查包括：184 项兼容性、184 项局部 ball 整性、210 项有限矩同余、225 项 square-basis 值、18 项 polynomial Hankel content、36 项 numerator content、80 项 scaling 指数、100 项坏素数统一矩 clearing、18 项 Volkenborn 矩恒等式及 16 项坏素数整数值界；另有 5 个明确的导数损失实例。有限检查只核实现，全参数结论依据下文直接审读。

本目录另有独立补充 QA，对更多 prime-power 与 mixed conductors 直接用 cyclotomic power basis 和 Bernoulli 多项式核对统一 clearing，共通过 460 项 primitive-direction clearing、138 项奇矩恒等式及 120 项 mixed-conductor support ball 检查。没有修改被审稿、作者脚本、冻结来源或远端文件。

## 2. 兼容 measure、矩符号及局部配对整性

假设单位根 z 的 prime-to-p 部分非平凡。分母 1−z^(p^r) 在所选有限处始终为单位。将 a+p^r Z_p 分成 p 个子球，几何和严格给出正文 (2.1) 的兼容性，且 ball weights 一致有界。

由非阿基米德三角不等式，step-function 积分差受其一致范数差控制，因此该分布确实延伸为连续函数上的 bounded measure。不需要、也不能把 x↦z^x 误当作 Z_p 连续 character。

有限生成式中的误差可写成

    [z^N(1−e^(NT))/(1−z^N)]·(1−ze^T)^(-1)， N=p^r。

每个固定正次数的系数均因 N→0 而趋零，z^N/(1−z^N) 一致有界。这即使 z^N 不收敛也成立。故零次矩是 1/(1−z)，正次数矩是 +Li_(−n)(z)；正文符号正确。

对反字母通分后，分子确为

    (z^a−z^(−a))+(z^(N−a)−z^(−N+a))。

每个括号除以 δ=ζ−ζ⁻¹ 都是原整数 Chebyshev 值，分母则只要求在当前 place 为单位。因此 paired measure 的 ball weights 是局部整数，不能推广成全局 ball 整性。正文保留 M=6,p=2,N=2,a=0 的 1/3 例子，正确地区分了这两件事。

若 M 非 prime power，则每个 p 的 prime-to-p conductor 部分均非平凡，包括 p|M。因此 paired measure 对每个 p 可用，全部 μ_n 全局整。若 M=p_0^a，则仅 p_0 被排除。

pure conductor prime 上，所列 Amice rational germ 的 poles 位于 ζ^(±b)−1，模 p_0^(−1/φ(M))<1。不同活跃字母的 poles 不相消，所以该 germ 不能由 bounded measure 的有界 binomial moments 给出。它否定的是这里的原 μ-measure，不与后面的 Volkenborn 表示冲突。

## 3. 一阶导数界与真实损失

对 good/mixed places，令 ρ 为 η 在 t=−x² 下的 pushforward。直接求导给

    d/dx[xF(−x²)] = F(t)+2tF′(t)。

因此新 polynomial functional 确为一阶 derivative functional，且在 t^e 上给 (2e+1)(−1)^e μ_(2e)。

若 F(Z_p)⊂O_(K,𝔭)，其有限 Newton coefficients Δ^kF(0) 都整。binomial 导数恒等式中的 1/j 至多损失 floor(log_p d)，再乘 2t，得到

    v_𝔭 L̃(F) ≥ −max(0,floor(log_p d)−v_p(2))。

d=0 时按零损失处理；p=2 的一个 2 因子确实应保留。这里不假设这份 2-adic 界最优。

正偶矩中有非零 μ_(2k)，且可以取 1≤k≤t=#supp(q)：若 μ_2,…,μ_(2t) 同时为零，则 s=cosh z−1 变量中的第 1,…,t 系数全零；它们是不同 d_b=1−cos θ_b 的可逆 Vandermonde 系统，迫 q=0。

选择允许 measure 且 μ_(2k) 为单位的 odd prime/place，令 F_r=t^(k−1)binom(t,p^r)。导数公式中只有 j=p^r 一项在乘 p^r 后可模 p 留下，其余项全部在 p 中。于是

    p^rL̃(F_r) ≡ 2(−1)^(p^r−1)(−1)^k μ_(2k) mod p，
    v_𝔭 L̃(F_r)=−r。

这证明真实无界性，不是有限样例的外推。若还要把它逐项称为 degree bound 的等号，取 p>k 即可，此时 deg F_r=p^r+k−1 的对数阶正好为 r；排除这有限个 p 不影响正文的无界性结论。

## 4. Volkenborn normalization、p=2 与 c(0)=0

当 M=p^a，c(x) 可按 p-power 余类定义成 locally constant 函数。分拆 Volkenborn 有限和，恰产生 1/M：

    I_V[f(x)c(x)] = M^(-1)Σ_(b=0)^(M−1)c(b)I_V[f(b+Mx)]。

因此 μ_n=−I_V[x^(n+1)c(x)]/(n+1)，及

    L̃(F)=−I_V[xc(x)F(−x²)]

的符号、M 次幂和 factor (2e+1) 均一致。此处真正使用 c(0)=0：原 Bernoulli 定义以 h=M 代表余类 0，而 Volkenborn 分拆以 b=0 代表它；对当前奇周期 c，两项都为零，不出现 B_1 的端点差。不能据此未经修订把公式扩给任意 c(0)≠0 的周期权。

整数幂和被 p^(r−1) 整除的归纳有效：零阶展开给 p 倍上一层，高阶项至少含 p^(r−1)。除以 p^r 并取固定次数的 Faulhaber 极限，得到 pB_j∈Z_p。它覆盖 j=0、j=1 及 p=2；没有遗漏 B_1=−1/2。

在 M m_e 的 Bernoulli 展开中，j=0 项整，j≥1 的 M^jB_j 有估值至少 aj−1≥0。故 conductor prime 上 M m_e 整；其它 primes 由 paired measure 保证。于是

    H̃_M=M（M 为 prime power），否则 H̃_M=1，
    H̃_M m_e∈O_K，所有 e≥0。

这个统一 clearing 结论成立，但不声称 M 是最小因子。例如 M=4 的部分矩可能只需要 2，正文没有作最优性断言。

Volkenborn 的 binomial 矩 (-1)^j/(j+1) 由有限和直接得出。内层 (b+Mx)F(−(b+Mx)²) 在 x∈Z_p 上仍整数值、次数≤2d+1，所以坏素数界 −a−floor(log_p(2d+2)) 正确。整数系数 F 应优先使用统一 clearing 的 −a。两种界均不把整个 Int(Z_p) functional 误当 bounded measure。

## 5. 三组 polynomial content：范围准确

### 5.1 Falling factorial

F_i=i!binom(t,i) 是 monic 整数 unimodular 换基。product rule 给 entry 下界

    v_i+v_j−max(d_i,d_j)， d_i=max(0,ell_i−v_p(2))。

沿任意 determinant permutation 求和，再用 max(d_i,d_j)≤d_i+d_j，得正文 (6.2)。相应 i!/[L_i/gcd(L_i,2)] 确是整数，估值为 v_i−d_i。对非prime-power M 可同时在全部 p 使用；pure conductor prime 的 (6.4) 则来自 degree≤i+j 的整数值 product 与 (5.5)，并可与 −ah 取较强者。

### 5.2 Square-node basis

p∤M 时 z=x/M∈Z_p，精确有

    D_i(−x²)=M^(2i)(i!)²binom(i−z,i)binom(i+z,i)。

两个 binomial 因子分别求导只损失 ell_i，不必使用 degree 2i 的粗损失。把外部 (i!)²、(j!)² 提出后，entry 至少有 2v_i+2v_j−max(ell_i,ell_j)，故 determinant 得 4Σv_i−2Σell_i。

这也覆盖 p=2 且 2∤M 的情形，但不是最优的 2-adic 断言。p|M 时 z 未必整，不能直接使用此式的整数值性质；正文明确保留这一限制。

### 5.3 Numerator D_N⁶

除以 M^(12N)(N!)^12 后，t=−x² 给 (−x²)^dΠ_N(x/M)^6。对 x·该式求导，一项的系数为整数 2d+1，另一项的系数为 6，故损失至多 max(0,ell_N−v_p(6))。正文 (6.8) 的 12v_p(N!) 和 p=2,3 时的 6 因子都正确，且界确实不依赖 d。

以上三项严格针对 polynomial inputs。det H_h 允许为零；正文没有从 divisibility 获得不存在的非零性。

## 6. Rational pole 边界与可去延拓的范围

实际输入在 t=−x² 后仍有 x=±Mk∈Z_p 的 poles；它本身不是 Z_p 上连续、整数值的 polynomial。故第 3、5 节的 estimate 不能未经另证直接套用。

正文保留“可能有独立局部延拓”的 caveat 很重要。除其举出的 pure-conductor c(x)=0 on MZ_p 情形外，还有 mixed-conductor 的明确例子：M=6、p=3、q=1，r≥1 时 ζ^(3^r)=−1，故

    η(a+3^rZ_3)=(ζ^a−ζ^(−a))/(2δ)=c(a)/2。

若 a 为 3 的倍数，则该值为零；所以 η 在 3Z_3 上恒为零，而全部 pole 位置 ±6k 都在其中。这里某些 singular values 确可在 measure support 之外局部重定义。

这只是正文 caveat 的补充实例，不要求更改其结论。若借局部延拓解释指定 pole values，应独立核对它与 X−H_(Mk) 的 assignment 及 p-adic 常数规范。若选择沿用全系数 Gauss 充分证书，则还需每个 X coefficient 的界；这不是原零关系目标的必要条件。直接估计 F(0) 或 specialized A 及其实际分母／内容仍是一条允许的路线。不能令一个新 p-adic 常数因真实 Ξ_q=0 而自动为零。

N=d=0 的 rational family，其最高 X^h coefficient 为±1；M=3,p=2,h=3 时它为−1，而 polynomial Hankel content 含 4。此反检精确排除了“把全部 polynomial content 不加条件搬给全部 rational coefficients”的推论。它没有排除 F(0) 自身的正内容，也没有排除经 d=O(√h) 选择后某个更窄 family 的其它正内容；例如 p+X^h 的最高系数为单位，而常数赋值为 1。

## 7. 实际 clearing 改进合法；尺度因子精确

实际 polynomial quotient 属于 Z[t]，所以统一 H̃_M 可合法用于这部分。其它部分逐项保留：Δ_J=M^(2J−2)(2J)! 清 rational residues，L_(MJ)² 清 finite harmonic sums，X coefficient 已有独立的整数 Laurent 证明。

因此 C_new=H̃_M Δ_J L_(MJ)² 确实给完整 coefficient-wise clearing。它去掉了原 polynomial factor 的 degree 依赖；没有消掉 Δ_J 的 factorial 费用，也没有借此移植正内容。

尺度定义 ℳ̂_X(F)=M^(-2)ℳ_X(F(t/M²)) 给 monomial 矩 M^(-2e−2)m_e，pole coefficient 则恢复为 X−H_(Mk)。物理密度为 M^(-1)w_q(Mz)dz。

逐 entry 的 M 指数是 2d+2i+2j+12N−2J+2。求 determinant 并用 J=N+h，严格得到

    h(2d+12N−2J+2)+2h(h−1)=2h(d+5N)。

所以 det G=M^(2h(d+5N))det Ĝ 正确；pole normalization 的 M^(-2) 没有漏掉。scaled tail 的 conductor 因子与 scaled moment denominators 必须一起记账。

## 8. 审读结论与不需修订的限定说明

冻结稿无必需数学修订。建议读者保留以下限定，正文目前均未越界：

1. paired ball weights 的结论是局部整性，不是未经通分的全局 divisibility
2. 新 Hermite polynomial functional 一般有真实的一阶整数值损失；monomial clearing 不等于 bounded measure
3. H̃_M 是有效统一因子，不是最小 denominator 结论
4. square-node／numerator positive content 尚未进入真实 rational determinant
5. rational poles 可能局部可去；所用 extension 的 assignment 应另核，全 coefficients 的界仅在采用该 Gauss 充分证书时需要，直接 F(0) 路线并未被排除
6. M-scaling 和全部实嵌入必须同步付费

本审读不改变任何未完成结论：实际 rational family 的有效正内容、归一化后全地方净预算及一般 Lobachevsky 猜想仍未证明。
