# 单 Euler phase-1 协议预算：独立审读

2026-10-01。审读 EULER_SINGLE_EULER_PHASE_ONE_BUDGET_BOUND_ZH.md。
SHA256：f4a3d7eaeba7fd1109a47c65cfdb73ceae8bbb367f872f642673b6f7e44d7390。

**结论：在正文明确限定的已证子群、单位 finite discs 和既有 good-prime 证书协议内，通过。** 无需数学修订；未修改被审源，以下特别固定同一个物理变量 t=λ/16，排除 arch/finite 尺度混用。

## 1. off-b kernel valuation 确为双边 O(log n)

β=a/b∈(0,1) 既约，故 b≥2。固定 p∤b，等差数列 a+bj 在 mod p^k 上每 p^k 项恰一次被整除。因此 n 项中的计数与 floor(n/p^k) 相差至多1。分子所有因子均为正且不超过 a+b(n−1)，所以 k>log_p(a+b(n−1)) 后分子计数与 factorial 计数都为0。

按全部 k 求和，v_p(u_n) 的绝对值至多一个 O_(a,b,p)(log(n+1)) 量。另一方面 −a/b∈Z_p，u_n=(−1)^n binom(−a/b,n) 给非负性。因此正文0≤v_p(u_n)≤O(log n)正确，n=0 可单独处理。

对任意系数列，增加一个 o(n) valuation 序列严格保持 liminf valuation/n，包括系数为零时的 extended-value 理解。每个上方素理想的 normalized valuation 亦然。互补核是两个这种误差之和，所以 p∤b 的原半径对单核与双核均完全不变。

这条论证包括 p|M，但不计算那些原半径的数值，更不声称它们必为1。

## 2. 实际子群的 root 使用 L，而非强行使用 M

已审单 Euler 构造给 G=⟨A,B^L,(BA)^N⟩，L=lcm(M,b)、N=lcm(2M,b)。其 folded core 的纯 A-cycle 只有 base loop，纯 B-cycle 只有宽 L 的原圈。因此全部有限宽 origin cusps 都在同一个 root phase 1 轨道，target 宽 L。

所有生成元的 B-winding 为 L 的倍数，所以选 base 值1的

w=(1−16t)^(1/L)

在 G 曲面上下降。填入指定 origin/target cusps 后，w 在 origin 取1，在 target 的局部零阶为1；不填 infinity，故内部没有因此新增的极点。

令 ψ=(1−w)/16，则

t=[1−(1−16ψ)^L]/16，|t′(0)|=L|ψ′(0)|。

ψ 若取 (1−ζ_L^j)/16、j≠0，就会产生另一个非1 root phase 的内部 t=0 点，与全部 origin cusp 的已审列表矛盾。所以这些是真正的全局省点，不是从单一路径坏分支猜测出的省点。

L≥4：若 L≤3，因 M≥3 奇且 M|L，只能 M=L=3、b|3，从而 b|2M，与假设冲突。故即使 M=3，也可在这里使用 L 的 N≥4 two-puncture 统一界，不会触犯前置 M=3 的数值例外。

## 3. arch 上界的坐标与系数16

两省点在同一物理 t 坐标对应的 ψ 平面位置是 y_±=(1−e^(±2πi/L))/16。已审 two-puncture Schwarz–Pick 估计按此位置给

L|ψ′(0)|≤L tan(π/L)K(1/2)²/(2π)
≤2K(1/2)²/π≤25π/32<e。

第一步的 |y_+−y_-|=sin(2π/L)/8 已含物理尺度1/16；最后的 derivative 正是 R=|dt/dζ|(0)，其中 ζ 为单位圆盘参数。它不是 dλ/dζ，也不是 ψ 自身的 derivative。

exact bad-prime supplement 的系数、radius 同样属于 B_c(t)、Z_β(t)，t=λ/16。故比较 log R 与 log C_single 不存在隐藏的16。若另改 λ=16t，所有 finite radii 和 arch derivative 必须同步变化，product formula 才保持总预算；正文没有在两种坐标间择优混用。

## 4. gcd(b,M) 与 local-degree 权重

gcd(b,M)=1 保证每个 p|b 均属于 exact-radius supplement 的 p∤M 范围。因此原 B 半径恰1，单 Euler 半径恰 p^−κ_p，其中 κ_p=v_p(b)+1/(p−1)。

对每个 p 上方全部 places，该 normalized 半径一致。标准 local-degree 权重之和为1，所以这些地方的总 logarithmic penalty 恰为

Σ_(p|b)κ_p log p=log b+Σ_(p|b)log p/(p−1)=log C_single(b)。

没有漏乘数域次数，也没有只算一个选定 p-adic embedding。若不满足 gcd(b,M)=1，原半径1的前置结论不涵盖交集 primes，本文的精确成本推断便不能直接沿用；正文已明确排除这种范围扩张。

## 5. 严格负上界及 finite-disc 协议

β 既约且0<β<1给 b≥2。b=2 时 C_single=4；b=3 时为3√3>4；b≥4 时 C_single>b≥4。所以统一有 log C_single≥log4>1。

结合上一节的同变量 R<e，得到

logR−logC_single<1−log4<0。

实际上 b=2 不满足当前非共振条件，但将它保留在较宽的统一下界中仍然完全合法，只使估计不够尖锐。

本比较仅登记 p|b 的精确 fixed-place penalty，并在 p∤b 使用原单位 discs。d_n² 下界保证原函数至少在这些单位 open discs 内收敛，off-b 引理又保证乘核不缩小其半径。因此该有限处选择合法。

若 p|M 原半径实际大于1，正文明确不把它当作当前已证协议的收入。这种保守选择支持“本协议无正预算”，但不能推成“所有可能 enlarged finite discs 均无正预算”。正文最后的例外列表正确保留了这一点。

原 moving-good-prime witness 在单核下仍是 unit，维持已审首层障碍。其全部复杂 denominator profile 并未由逐 fixed-place O(log n) 计算得到。此处 fixed-place penalty 本身已超过 arch 上界，因而无论既有非负 moving-prime/energy 扣项具体多少，都不能改变负号；不需要偷换成完整成本恰为1/m₀。

## 6. 最终范围

结论严格限于已证 phase-1 subgroup、仅填已核有限 cusps、infinity 不填、单位 finite discs 和既有证书的直接预算。它不排除新稳定环带来非1 origin 相位、不同 neutral 输入、另证 p|M bonus，或额外辅助行与精确 CDT 组合。

β=1/4 的同变量比较 logR−log8<0、β=1/3 且3∤M 的比较 logR−(3/2)log3<0均正确。实际 bad-prime 成本变小这一前稿结论仍成立，只是在本协议中不足以克服已证 arch 上界。
