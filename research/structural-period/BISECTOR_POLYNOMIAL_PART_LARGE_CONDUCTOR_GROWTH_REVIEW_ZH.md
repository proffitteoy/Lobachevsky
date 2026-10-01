# 大 conductor 原 Abel 小量的 signed saddle：独立复核

2026-10-01。结论：PASS，针对下列冻结修订及有理证书。

源：`BISECTOR_POLYNOMIAL_PART_LARGE_CONDUCTOR_GROWTH_ZH.md`

源 SHA256：`06726db3f8e3d5414118a080e5a0e6dd1179a61e026274d31202c7651c32773c`

证书：`certify_large_conductor_saddle.py`

证书 SHA256：`f2463e1b1524d3ef06cbd6b587b606a8ea85af19114183c6ab2623796250d69b`

本次读取原 polynomial-part 算术和完整 contour 文稿，独立重算 rescaling、Gamma 振幅、contour 方向及极限 phase。执行并逐项审查 Fraction 证书；没有以浮点 saddle 或数值误差比代替证明。初稿 §7 的 prime exponential sum 叙述经作者补明 log 权重、partial summation 后冻结为上述版本，证书未改。

## 1. 有理 Rouché 证书

Machin 公式的 atan 交错余项、log 的 atanh 正项尾界均为严格有理区间。logpos 的二进制缩放与区间按系数符号相乘也正确。中心 c+iy 处 f 的实虚部公式分别使用 log(|w+1|²/|w|²)/2 与 5π/2−atan(c/y)−atan(y/(c+1))，分支与第一象限一致。

程序给每个实虚部绝对值小于 2·10⁻⁶，故 |f(center)|<4·10⁻⁶。圆盘内 |w|>1/4、|w+1|>1，因此 |f''|≤256+16+1<300；Re f'(center)>26 给 |f'|>26。线性函数 f'(center)(w−center) 与 f 的误差在边界小于 4·10⁻⁶+150r²<26r，故 Rouché 精确给一个零点，且非退化。

证书也核验了统一 concavity 多项式负界、|w₀²/(w₀+1)| 的 0.064–0.066 区间、λ∞ 的实虚部及 C∞² 的区间。所有存在性和符号断言来自有理比较；最后打印浮点数只是展示。

执行结果：两组 certificate PASS，源与脚本哈希匹配。

## 2. 原 Abel contour 与连接段

使用前置 Exact-C：E=−(2πi)⁻¹∫ R K′，它已包含 polynomial Abel tail。变形只在开上、下半平面中进行，不跨过正实轴 poles；因此 main vertical 的实部允许超过 N。固定 n 时水平无穷远边界因 K′ 指数衰减而消失。

连接段取半整数实交点，可使第一段 K′ 统一有界；第二段高度为 nM/20。充分大 M 时两段在 w 平面中均满足 Re w>0、|w|≤√2/20。直接乘积估计中，分母 j≥1 的因子至少 Mj，恰消去 numerator 前的 n!；j=0 的因子提供 nM|w|。因此源稿的

n^(2N−1) M^(2N−n−1)(r₀+τ/M)^(2N)/[(N!)²|w|]

准确，未少一个 n! 或 M 幂。N/n≤τ，固定 M 时路径最小 |w| 有正下界。Stirling 给连接段指数基 B_M→e²/200<0.04，而主 saddle 的对应基趋于大于 0.064；严格 gap 因此对全部充分大 M 保持。连接段没有被忽略。

## 3. 唯一竖线最大点与 tails

独立计算 −Re ψ''(c+iy) 的分子，得到

−Y²−(5c+2)Y+c⁴+3c³+2c²，Y=y²。

证书在 Y=1/400 给整个 c∈[0.049,0.05] 的负上界；其后关于 Y 严格递减。因 d²/dy² Re ψ(c+iy)=−Re ψ''，这正是严格凹性所需符号。

对有限 y 紧区间，ψ_M 的 C² 一致收敛使严格凹性保持。对大 y，τ 留在固定紧区间，积分式的展开余项可一致控制为 O(|w|⁻³)，而 −(2τ−1)/w² 的实部为正且主导。因此可先统一选取大 Y，再选取充分大 M，覆盖整个 y≥1/20。不能仅由紧集收敛断言整条无界竖线凹性；源稿同时给出的 tail 展开补足了这一步。

w_M 是复 saddle，故在其固定实部的竖线上也是实模最大点；严格凹性保证唯一性。远端直接 product bound 配合 exp(−2πny) 给比主 saddle 小的可积指数尾；紧区间去掉 saddle 邻域也有严格 gap。不存在被漏掉的更高 y 最大点。

## 4. 精确振幅、phase 与共轭配对

从原 R 的有限乘积得到源稿 Gamma 式。对 N=τn+δ、δ=−1/M 使用 Γ(nz+a) 的固定 a Stirling 式，n 的净幂为

(n+1/2)−(2τn+2δ+1)+(2τn+2δ)−(n+1)=−3/2。

剩余振幅恰为源稿 A_M(w)，特别包括 M⁻¹、τ^(−2δ−1)、(Mw−τ)^(2δ+1)/(Mw) 及 [w(w+1)]⁻¹/²。这些 δ 项在本子列上不能省略。

K′ 的主 Fourier mode 为 −iπ(θ₁/sinθ₁)q₁ exp(iθ₁t)，其余 mode 在 main vertical 至少另有 exp(−πn/10) 的 gap。q₁≠0 是这里的真实主频假设。

Exact-C 的 prefactor 与该主 mode 相乘为正实数 θ₁/(2sinθ₁)，上半竖线 dt=i nM dy 再给一个 i。乘以复 Gaussian 的 sqrt(2π/[nψ_M'']) 后，精确得到所列 C_M/n。Re ψ_M''>0 确保沿该竖线的 Gaussian 分支合法。下半路径的反向共轭与 Exact-C prefactor 的共轭符号相抵，贡献正是上半贡献的共轭。

在 saddle 方程上化简 ψ_M，可得

exp ψ_M(w_M)=(w_M−τ/M)^(2τ)/[τ^(2τ)(w_M+1)]，

与 λ_M 完全一致。各幂均在已指定第一象限连续分支上取值。

标准局部 saddle 展开提供加法误差 O(ρ_M^n/n²)；连接段、远尾和高 mode 都指数更小。因此共轭两项接近抵消时，源稿仍只声称 additive 渐近，没有误用 relative 渐近。

## 5. 相位非消去与整数子列 limsup

ψ''(w)=−(w+2)/[w²(w+1)] 给 C∞²=w₀/[4(w₀+2)]。为独立核分支，sqrt(w(w+1)) 的角度在 (0,π/2)，Gaussian sqrt ψ'' 的角度在 (−π/4,π/4)。故 C∞ 的角度在 (−π/4,3π/4)。另一方面 C∞² 的辐角为 arg w₀−arg(w₀+2)∈(0,π/2)，二者共同选定第一象限的平方根，而不是第三象限分支。

有理区间遂给所列 C∞、λ∞ 界，进而 Re(C∞λ∞)<−0.01。由 C_M→C∞、λ_M/M→λ∞，充分大 M 有 Re(C_Mλ_M)≠0。

沿 n=Mk+1，z=(λ_M/ρ_M)^M。若 z²≠1，实部振幅平方的 Cesàro 平均由有限几何和恰趋于 2|C_Mλ_M|²>0；若 z=±1，则刚证的实部非零直接排除恒消去。因而有无限多个 index 保持固定正振幅，而所有 index 有统一上界。结合 additive 误差得到 limsup 恰为 ρ_M。

ρ_M/M→ρ∞∈(0.064,0.066)，故充分大 M 下 ρ_M>1。这里没有声称每个 index 都增长。

## 6. 原 intrinsic prime 子列

直接读取 Bhakta–Loughran–Rydin Myerson–Nakahara, *The elliptic sieve and Brauer groups*, DOI 10.1112/plms.12520，§3.5 Lemma 3.15 及其后 additive-character 过滤：

https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12520

该处所用 sum 有 log p 权重。对固定无理频率，Dirichlet 逼近中满足所列条件的分母趋无穷，lemma 的界给 weighted o(x)。固定 progression 的有限 additive-character 过滤产生的各频率仍无理，所以也为 weighted o(x)。partial summation 才将其转为 unweighted o(x/log x)，再与 progression PNT、Weyl 判据结合。这一关键权重步骤现已明确写入冻结源；不需该文后续的 elliptic-curve 特殊假设。

n=1+ℓ(p−1)/M、p≡1 mod M² 确落在 n≡1 mod M 的同一渐近子列。若 β=ℓ arg λ_M/(2πM) 无理，等分布给无限多 prime 保持共轭振幅远离零；若 β 有理，进一步固定 p≡1 mod lcm(M²,den β) 即使相位因子为 1，而 Re(C_Mλ_M) 非零。删除 intrinsic pole 证明的有限坏 primes 不改变结论。因此这个指定 prime 子列的 limsup 也恰为 ρ_M。

## 7. 审定边界

审定的是 q₁≠0、充分大 M、τ=1+1/M 分支上的原未除 Q 的 Abel E 的真实 signed 渐近及两个指定子列的 limsup。没有给出一个显式最小 M₀；存在性由上述统一极限和严格 gap 得到。

这不排除其他主频方向、其他 τ、进一步稀疏子列或归一化 E/Q 的衰减；不证明最小 denominator、Q numerator 的 content 或任何归一化不可行性。原 polynomial tail 已完整保留。没有新的范数矛盾被宣称。

审查结束时源稿和证书哈希均已再核。
