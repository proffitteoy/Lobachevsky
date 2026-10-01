# Prime affine Bernoulli neutral kernel：独立复核

2026-10-01。结论：通过。§3 Bernoulli 重标须取 fractional part 的 notation defect 已由作者修正；其余正文未变。

最终被审文件：`EULER_PRIME_AFFINE_BERNOULLI_NEUTRAL_KERNEL_ZH.md`。
SHA256：`978c4fcfdc720a8f8416282d3abed9749aa0563858ffb015dab0a533840acff8`。

初始 hash 为 `c4eecfae1ec87806650b64430b834bed9c33b5a626a407d8c2dfa79846c0db2c`。独立核对：将修正的一句逆向替换后，逐字恢复初始 hash。

## 1. 原 affine lattice 的 −2/p 与 quadratic correction

从已审 F_(a/p,b/p) 的两项 q-expansion 对 a mod p 求和，只保留 Fourier index m=ph，系数 p/(ph)²=1/(ph²)。正项的余类为 −b，负项为 b；对 b 使用 d_(−b)=−d_b 后二者相加为 −2d_b。因此实际 F_d^aff 正是 −(2/p)Σ d_n q^(mn)/m²。

原 E_(a,b) 中每个 quadratic correction 是 −(2π²/3)B₃(b/p)τ²，a 求和给额外 p，所以 C₃=(2π²p/3)B₃[d]。Θ_q²τ²=−1/(2π²)，故 weight-3 常数为 pB₃[d]/3，与 affine lattice 常数相符。不能把纯 q-series 和完整 E lift 混为一谈。

## 2. Mellin 的三条局部行

令 t=−2πiτ。对 F_d^aff 的 Mellin integrand 为 −(2/p)Γ(s)ζ(s+2)L(s,d)t^−s；weight-3 正频 Dirichlet series 则是正文的 −(2/p)ζ(s)L(s−2,d)，两者的位移不同。

L(0,d)=−B₁[d]，故 s=0 residue 给 C₀=(π²/(3p))B₁[d]。s=−2 处 Γ 的 residue 为 1/2，ζ(0)=−1/2，L(−2,d)=−p²B₃[d]/3；将 t²=−4π²τ² 代入，得到 F 的 quadratic coefficient 恰为 C₃。完整 E 减去它后只留下常数、线性行及 cusp 部分。

s=−1 时 L(−1,d)=0，但它与 Γ、ζ 的两个 pole 组合仍可给含 L′(−1,d) 的非零 linear term；正文正确保留。更高 odd negative indices 由 periodic oddness 消掉，even negative indices 由 ζ trivial zeros 消掉。mean(d)=0 也排除了正 s 的 pole。

已阅读 Berndt–Straub §§4–6 的 Eisenstein/Eichler normalization 框架：
https://arxiv.org/pdf/1406.2273

本稿系数仍由上述原 lattice 和 Mellin residues 独立算出，没有直接套用一个可能不同规范的 character formula。收敛 cusp expansion 由实际 holomorphic weight-3 lattice 的 modular transformation 给出，不仅依赖形式 Mellin asymptotics。

## 3. mod4 projection 的实际作用

对 γ=[[1,0],[2p,1]]，直接相乘核对 4γτ=δ(τ−1/2)，δ=[[2,1],[p,(p+1)/2]]。δ 的 denominator 是 γ denominator 的一半，因此 weight-3 变换产生精确 1/8。

δ^−1 在 affine indices 上将 (a,b) 送至 (a/2−b,2b) mod p。a 求全和后只剩 b↦2b，即正文 Dd；这确定了 D 而不是 D^−1。E_d(τ) 与 E_d(2τ) 在 γ 下固定，后者的 conjugated matrix lower entry 是 p。

以 divisor coefficient Σ_(n|k)n²d_n 分奇偶，得到 U₂E_d=E_d+4E_(D^−1d)−4V₂E_(D^−1d)。常数项也满足同一式。half-translation 等式保留常数后依旧正确。因此反不变投影的 16 倍正是 (3.3)。对 Eichler input 二次微分的 scale factors 为 1、4、16，准确给 (3.4) 的 1、−1/2、−2、1 系数。

这不是在未约化的 torsion 自由符号上宣称相等：dyadic dilation 会产生非primitive labels，必须使用实际 distribution relations。共同 level4p 的 2-primary component 对局部中心 −I 为偶，p-primary affine odd array 对局部中心 −I 为奇。mod4 的 Γ(2) image 中 X^p、S^p 中心化；投影后字符为 (+1,−1)。而 (SX)^p 在 mod p 是 −I，在 mod4 是 SX，因此两处的负号相乘得到 +1。于是整个实际 cyclic module 满足 X^p=I、S^p=−I、(SX)^p=I；不是只对某个 seed 的 ambient eigenspace 猜测。

## 4. 两条 Bernoulli row 与维数

D 按 residue class 重标，故必须写 B_j[Dd]=Σd_b B_j({2b/p})。初稿缺少 fractional part 时该显示等式对 ordinary Bernoulli polynomials 不成立；现已显式修正。

对 0<a<p/2，先算 B₁(2a/p)−2B₁(a/p)=1/2、B₃(2a/p)−8B₃(a/p)=−3(a/p)(1−2a/p)，再配对 p−a。得到

B₁[Dd]−2B₁[d]=Σ_a d_a，
B₃[Dd]−8B₃[d]=−(6/p²)Σ_a a(p−2a)d_a。

代回 lift，origin τ² coefficient 为 −(4π²/p)Σa(p−2a)d_a；target constant 为 (π²/(6p))Σd_a。origin 全纯首先需要消掉 τ²/log² 项；在这个合法空间中，再要求 target independently zero period。因此两行不能互换，也不能只消 target row 而保留非法 origin logarithm。

p≥5 时两行在 a=1,2 上的第二行值分别为 p−2、2p−8，相等需 p=6，故 rank 2。维数恰为 (p−5)/2；p=3 为单列、零 kernel，p=5 也无非零解。p=7 的 (3,−2,−1) 同时满足两行。

origin 条件使完整 Φ_d 严格等于 (4.2) 的纯有理 q-series，未向 Taylor coefficients 减去 π²。q=e^(2πiτ) 与原 lambda-coordinate 的关系以及 H 的 origin expansion 都有有理系数，故 HΦ_d 的 Taylor 字段为 Q，包含于任何原 selected field。

## 5. Infinity cancellation 与完整局部范围

三种尺度的 linear coefficient 组合为 C₁(Dd)−2(C₁(Dd)/2+2C₁(d))+4C₁(d)=0，作为函数构造的恒等式成立，不要求未知 L′ values 自行为零。两条 Bernoulli 条件又去掉 constant 与 quadratic rows。

纯 q-series period1 使整数 cusp −1 与 0 的展开相同。在 infinity theta 规范下 H 带 Q^(1/2) 因子，消掉上述 polynomial cusp rows 后 HΦ_d=o(Q^(1/2))，不存在 half-mode 或对应 logarithmic mode。

S^p=−I 排除任何 S-fixed forcing channel，故无 target simple-pole 例外。其他 cusp 的 holomorphic lattice Fourier expansion 给 origin 非负 Puiseux、至多 log²，以及已审 even criterion 所需的 infinity forcing 增长界。这些是实际局部性质，不是从有限 jets 任意满射推断。

(SX)^p 固定 forcing 后，原 scalar p 次 infinity return 差落在 Legendre 二维齐次核。其 half/log-half 模式已被上述严格衰减排除，所以该差确为零。此处只认证旧式 cyclic return；没有构造新的 mixed Euler fixed word，也没有推出更好的 root phase 或 capacity。

## 6. 非零实际像、原 η 与剩余任务

若 (4.2) 恒为零，所有 odd q-index coefficients 都来自 F_(Dd)^aff。对 odd indices 的 Lambert convolution 作 Möbius inversion，逐次给 (Dd)_n=0 对所有 odd n。p 奇使每个 residue class 都有 odd representative，故 d=0。这证明 parameter 到实际函数的映射注入，维数不只是形式 coefficient count。

所有新增 target constants 是独立已知的 π² row，现已由 rational condition 消掉。允许向原输入加入这些函数时，无须额外未知 η_d=0，也没有对原 η_c 作 character projection。两个 rational rows 可以混合 p-characters，不能拆成每个 character 各自的 period vanishing。

固定系数分母与原 Lambert m² 分母应区分：本文没有证明新的 moving-prime rate、bad-prime radii 或全部成本。共同 forcing level 为4p，未添加额外 odd conductor 或 character/Gauss field。成功修复 mixed word 仍须计算整个 F1–F5 像，不能由当前维数计数替代。

## 7. 独立精确检查

脚本：独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足）。
SHA256：`1b70c54c1197c6da49ac047f0afa615af069c5019273b94a5c7c52939dad06dd`。

检查 p=3,5,7,11,13 共17个 odd basis directions 的完整 level4p torsion vector。先通过准确的 2-primary distribution 约化到实际 primitive odd quotient，再验证 X^p、S^p、(SX)^p 三种作用；全部通过。另对所有 odd primes<50 精确检查 periodic Bernoulli 配对和 kernel dimensions，并验证 p=7 明确方向。该检查保留 dyadic distribution，不以自由符号上的失败或成功替代实际 forcing 身份。

最终认证：修正 periodic Bernoulli notation 后，原规范、两条合法性行、实际 mod4 投影、维数、rational Taylor coefficients、非零性与 infinity linear cancellation 均通过。没有新 mixed fixed loop 或正 CDT certificate 被认证。
