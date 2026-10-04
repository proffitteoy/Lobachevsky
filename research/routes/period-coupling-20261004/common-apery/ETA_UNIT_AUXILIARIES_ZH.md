# 同一 genus-1 曲线上的低 type η-unit 辅助函数

2026-10-03。结果：找到了两个明确的代数单位 P4、P6，logarithms 的 type 分别 ≤1/4、≤1/6；不增加原 C/E germ 的 bad-cusp locations 或 character field degree。尚未声称加入它们后 CDT 最终预算为正。

## 1. 单位与 modular character

q=e^{2πiτ}，η_d=η(dτ)。取

P4=η₄⁻¹η₆⁴η₈⁻⁴η₁₂，
P6=η₆⁻⁴η₈⁹η₁₂⁻⁶η₂₄。

两个 exponent vectors 均严格满足 Σe_d=Σde_d=Σe_d/d=0，而不仅是 mod 24。同余条件因此自动满足。对应 ∏d^{e_d} 分别为 3⁵/2⁸ 与 2¹⁴/3⁹，两者 squareclass 都是 3。

按标准 eta-quotient transformation criterion，P4、P6 是 Γ₀(24) 的 weight-zero、χ₁₂-character modular units。它们本身不是 trivial-character functions；平方后才在 X₀(24) 上。但我们的共同 period 场已经加入 R，也具有同一个 χ₁₂ character，因此无需添加新覆盖，更不用取24次幂。平方选项同样保持 q-orders 4、6。

规则参考：[eta quotient modularity 与 cusp-order 公式](https://arxiv.org/pdf/1901.10511)。本稿的具体单位、函数域表达、type 与 divisor 计算如下，非只援引文献。

q-expansion:

P4=1+q⁴−4q⁶+6q⁸−4q¹⁰+8q¹²+⋯，
P6=1+4q⁶−9q⁸+20q¹²−36q¹⁴+⋯。

## 2. 在共同代数函数域内的显式表达

延用主稿

r²=(1−x)(1+3x)，s²=(1+x)(1−3x)，r(0)=s(0)=1，
x=q−2q³+3q⁵−4q⁷+⋯。

设

A(x)=27x⁴−18x³−6x²+2x−1，B(x)=A(−x)。

则有严格恒等式

P4=(1−x²)[(1+3x)r+(1−3x)s]/2，

P6=[(1−x)B(x)s−(1+x)A(x)r]/[64x³(1−x²)²]。

第二式在所选 x=0 germ 的表观 x³ 分母完全消除。

完整场 Q(x,r,s)/Q(x) degree=4；上述两式在现有 biquadratic genus-1 field 中，不再添加代数元。deck (r,s)↦(−r,−s) 同时把两个单位变号，与 χ₁₂ 一致。

### 恒等式的有限 exact 证书

`derive_eta_units.py` 使用整数 η-products 及主稿的 exact x(q)，在 q⁰ 至 q⁵⁴ 求出/验证上述表达。

这不仅是数值拟合：两边均为同一紧 genus-1 curve 上的 meromorphic functions，故有限 vanishing-order bound 可以证明恒等式。

- P4 右侧只在 x=∞ 的4个点可能有极，每点阶≤4，总 pole degree≤16。η-side 的极点也都在这4个点，阶不超过该界。差在所选 cusp 的 vanishing order≥55>16，因此差为0。
- P6 右侧只可能在 x=0、±1 有极。x=0 有4个 lifts，每点阶≤3；x=±1 各有2个 lifts，x∓1 的阶为2，所以每点极阶≤4。总界≤28，且 x=∞ 无极。η-side 的极点包含在同一集合中且阶≤对应界。乘 denominator 后差的 vanishing order≥55；在所选 base cusp 分母阶为3，因此原差的阶≥52>28，也必为0。

这里以有理数精确计算 coefficients；没有 PSLQ 或浮点拟合作为证明环节。

## 3. Cusp divisor：没有新 bad locations

按 X₀(24) 的 cusp denominators c=1,2,3,4,6,8,12,24，采用 c=24 表示 ∞。两者 orders 分别为：

c :       1  2   3   4   6   8  12  24
ord P4 :  0  0   2  −1   2  −4   1   0
ord P6 :  0  0  −3   1  −3   8  −3   0

该 character cover 在 cusps 无分歧，所以每个 cusp 的两个 lifts 有同样 orders。

在 x-coordinate，c=1→x=1/3，c=2→x=−1/3，c=3→x=−1，c=6→x=1；c=4,8 是 x=∞ 的不同 lifts，c=12 是 x=0 的非原始 lift，c=24 是原始 x=0 germ。

因此这些单位的零极点只落在原 H 的已坏 cusps 上。特别是：

- 目标 x=1/3 及 character deck 的另一个 lift 都没有单位零极点
- 原 base x=0 germ 的两个单位值都是1，log germs 单值且全纯
- x=0 的非原始 lift 虽有单位零极点，但主 H 本来就有坏 continuation；这里没有制造新的 location

在目标 τ=0 cusp，η 的 S-transformation 给

P4(0)=16/(9√3)，P6(0)=81√3/128。

均正且非零。因此从正实路径选定的 logP4、logP6 在该 curve cusp 全纯；它们的有限值只是明确的 log2、log3 组合，没有附加新的奇点。

## 4. 严格 denominator types

x(q)=q+q²Z[[q]]，所以形式反函数 q(x)∈x+x²Z[[x]]。η-product definitions 给 P4(q)∈1+q⁴Z[[q]]、P6(q)∈1+q⁶Z[[q]]，从而

P4(x)∈1+x⁴Z[[x]]，P6(x)∈1+x⁶Z[[x]]。

展开 log(1+h)=Σ(−1)^{k−1}hᵏ/k，立即得到

d_{⌊n/4⌋}[xⁿ]logP4∈Z，
d_{⌊n/6⌋}[xⁿ]logP6∈Z。

两式是所有素数、所有 n 的界，不是只忽略有限坏素数的 type statement。也无需为代数函数表达中的 2、64 支付指数费用，因为 integrality 已由 η-product + integral inverse coordinate 证明。

更一般，对 (logP4)^i(logP6)^j，令 r=i+j，把含 i 个4、j 个6的 multiset 从小到大排成 a₁,…,a_r，s_h=a₁+⋯+a_h。则有完整证书层

Π_{h=1}^r d_{⌊n/s_h⌋} · [xⁿ](logP4)^i(logP6)^j ∈ Z。

证明：展开每一个 log 后，分母为 k₁⋯k_r，且 Σa_ν k_ν≤n。若至少 h 个 k_ν 被 p^e 整除，则 n≥p^e s_h。所以 v_p(k₁⋯k_r)≤Σ_h⌊log_p(n/s_h)⌋。这正是上式 lcm product 的 p-adic valuation。

这是有效上界；未声称对所有 monomials 都是最小分母。

## 5. 两个 logarithms 独立的直接 monodromy 证据

选 c=3 与 c=4 的 cusp loops。对 (logP4,logP6) 的 translation vectors 分别是

2πi(2,−3)，2πi(−1,1)。

整数矩阵 determinant=−1，所以这两个 loops 产生 rank-2 lattice。它们的 Zariski closure 是 Ga²，从而 logP4、logP6 在 C(x,r,s) 上代数无关；所有不同 monomials 在该代数函数域上线性无关。

这只证明 auxiliary monomials 本身的独立性。把它们与 H、θH 及 forcing species 混乘后的完整 module dimension 仍需另证，不能自动按 monomial 数乘4。

## 6. 可重放

- `derive_eta_units.py`：exact q coefficients、显式 field expression 的 certificate
- `ETA_UNITS_OUTPUT.txt`：该脚本输出
- 主稿 `check_series.py`：共用的 exact series 运算和 x(q) 验算
- `eta_aux.py`：仅用于 cusp values 的辅助数值 regression，不是证明
