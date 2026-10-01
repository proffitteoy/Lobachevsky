# 互补双 Euler / Hadamard 卷积：保留单一 η 的完整 cusp 判据与新四阶模块

2026-10-01。已通过独立审定，见 [EULER_HADAMARD_CONVOLUTION_REVIEW_ZH.md](EULER_HADAMARD_CONVOLUTION_REVIEW_ZH.md)。本文得到全 M、全有理参数 0<α<1 的精确解析候选；尚未得到更优 CDT 全局模板或完整净量。

## 0. 实质结果

对原函数 B_c(t)=H(t)G_c(t)，H=θ₃(τ)²，t=λ(τ)/16，定义

Y_{α,c}(t)=Σ_{n≥0} [(α)_n(1−α)_n/(n!)²] [tⁿ]B_c ·tⁿ。

这是两个互补 Euler 积分的实际解析 germ。对任何非零有理 primitive 方向 c，严格有：

**Y_{α,c} 在指定 target cusp t=1/16 经有限覆盖后全纯，当且仅当原单一 η_c=0。**

完整余项无 log 的证明使用迭代 Hadamard monodromy 恒等式；不是仅核最高渐近项。η 的完整 log coefficient 在 §3 给出一个收敛 Volterra 积分。目标最小 Puiseux 分母仍为 M，原始整数 Taylor 域仍为 K=Q(ζ_M)，没有自动降到 Q。

齐次 companion 变为不可约 rank4 hypergeometric 模块

Θ⁴−16t(Θ+1/2)²(Θ+α)(Θ+1−α)，

不是 Legendre 的 symmetric cube。原 B 的 convolution 本身还有非零的 transformed forcing，不能把整个 Y 模块 rank 偷换为4。

算术上得到严格反面账本：该整个有理参数族都保留原 good-prime 共同分母率 1/m₀；参数分母所含素数还产生明确的线性有限处成本。α=1/2 的整数 binomial² 规范将 archimedean 坐标缩16，不能把这项纯尺度变换当收益。新模块仍可能有别的真实全局模板，本文未排除它。

## 1. 规范、系数域与实际积分

为简化局部分析，暂置 x=16t、f(x)=B_c(x/16)、h(x)={}_2F_1(1/2,1/2;1;x)。算术部分始终回到原 t，不将 x=16t 的缩放漏计。

定义

k_α(x)={}_2F_1(α,1−α;1;x)，g_α=1/[Γ(α)Γ(1−α)]=sin(πα)/π，
k_n=(α)_n(1−α)_n/(n!)²。

对 0<β<1，

T_βF(x)=g_β∫₀¹u^{β−1}(1−u)^−β F(xu)du，

逐系数 Beta 积分给 [xⁿ]T_βF=(β)_n/n!·[xⁿ]F。于是

Y_{α,c}(x/16)=f⊙k_α=T_αT_{1−α}f。                 (1.1)

两个积分在 |x|<1 绝对收敛，给定唯一的起始 germ；可按原解析路径继续。展开后是

g_α²∫₀¹∫₀¹u^{α−1}(1−u)^−α v^−α(1−v)^{α−1}f(xuv)dudv。

α 有理时 k_n∈Q，故 Y∈K[[t]]；每个 k_n非零，原 B 非零即给 Y 非零。这里没有未知常数归一化，也没有把 analytic connection matrix 当作整投影。

## 2. 完整余项的 monodromy 证明

已审 S 展开给 f=η_c h+C，其中 C 在 x=1 的 M 次 Puiseux 覆盖全纯。令 Σ 是沿 x=1 的正向单圈，Δ=Σ−1，δ=1−x。则

Σ^M C=C， Δh=−2i h(δ)，
Δk_α=−2πi g_α k_α(δ)， Δ²k_α=0。                  (2.1)

引用并实际读取 Ricardo Pérez-Marco, *Local monodromy formula of Hadamard products*, arXiv:2011.10497v1 (2020-11-20), Theorem1.1，PDF p.2，及 §§2–3 的证明。对指定相乘奇点均为1的情形，其完整公式为

(Σ^N−1)(F⊙G)(x)
=−(2πi)^−1∫₁ˣΣ_{j=0}^{N−1}[ΔΣ^jF] (u)[ΔΣ^jG] (x/u)du/u。   (2.2)

本处指定分支均只有有界 Puiseux 或 log，满足该定理的 integrable singularity 条件。核没有其它有限非零奇点，故目标只有这一个乘积奇点贡献；原函数其它返回枝的0/∞行为不被此处局部论证省略成已知全局 stabilizer。

因为 ΔΣ^j k_α=Δk_α，令 F=C、N=M，(2.2) 内有限和 telescope 为 Σ^M C−C=0，得到

(Σ^M−1)(C⊙k_α)=0。                                (2.3)

这是完整函数恒等式，排除了所有较低 log，而非仅最高首项。

### 有界性而非仅有限 monodromy

有限 monodromy 本身仅给有限覆盖亚纯候选，还须排除 poles。双 Euler 积分在接近端点 u=v=1 时，令 s=1−u、r=1−v，权重为 s^−α r^{α−1}，f(xuv)至多 O(1+|log(δ+s+r)|)。合并 s+r=w 后内 Beta 积分给有界常数，余下 ∫₀^ε(1+|log(δ+w)|)dw 在固定 slit sectors 一致有界。其它积分部分在目标邻域全纯。

C 只有非负 Puiseux 次数，估计更强。通过 (2.2) 继续得到的有限个 local branches 同样有界。因此 (2.3) 对应的覆盖 puncture 可由 Riemann removable theorem 填入，C⊙k_α 在 M 次覆盖上全纯。

## 3. 全部 η-log 系数的明确函数

设

ℒ_α(δ)=∫₀^δ h(v)k_α((δ−v)/(1−v)) dv/(1−v)。         (3.1)

这是收敛 Q[[δ]] 函数，ℒ_α(δ)=δ+O(δ²)。对 h⊙k_α 用 (2.2) 的 N=1，代入 (2.1)，改变变量 u=1−v，得到它的 local log coefficient 恰为 (g_α/π)ℒ_α(δ)。因此

Y_{α,c}((1−δ)/16)
=η_c [sin(πα)/π²] ℒ_α(δ)logδ+R_{α,c}(δ^(1/M))，    (3.2)

其中 R_{α,c} 全纯。符号以正向 Δlogδ=2πi 核定；α=1/2 时首项为 +(η_c/π²)δlogδ。

由于 ℒ_α非零，η_c≠0 时任何有限次数单圈仍有非零增量，有限覆盖不能消 log；η_c=0 时 §2 已给完整全纯性，遂得 iff。

### 非零 primitive Puiseux 余项仍在

令 a₀ 是 c_a≠0 的最小正 primitive 上半指标，λ₀=a₀/M∈(0,1/2)。原完整 C 的第一非整数项为

b₀ δ^λ₀，b₀=4i c_{a₀}16^−λ₀≠0。

局部 Hadamard 卷积把它变为

−g_α b₀/(λ₀+1) · δ^(λ₀+1)+更高同类项。             (3.3)

可由 (2.2) 对非整数幂的单圈增量积分直接得到；也可由两个 Euler 的 Beta 系数相乘得到 Γ(−λ−1)/[Γ(α)Γ(1−α)Γ(−λ)]=−g_α/(λ+1)。因此新函数非整数分支并未消失，gcd(a₀,M)=1 给其最小 Puiseux 分母恰为 M。

R 的 analytic 常数及其它 analytic coefficient 可以含新的全局积分 periods；(3.2) 不宣称它们在 K 中。例如 R(0)=Y(1/16) 由 (1.1) 的收敛双积分明确给定，但没有在此作代数评价。需要 η 的仅是 log obstruction，不能因此声称整个连接矩阵已算术下降。

## 4. 为何单 Euler 不够，互补 pair 却保留条件

单 T_β 对局部 w^λ 的非 analytic branch multiplier 为

K_β(λ)=Γ(β−λ−1)/[Γ(β)Γ(−λ)]，指数移位 1−β。

当输入为整数次 w^n logw，K_β(n)=0，微分极限只留下有限 Puiseux 分支；原 η-log 因而被单 Euler 无条件消掉。相反，输入 fractional remainder 的 λ≡β modZ 分支可产生新 log，这些新 log 并不由原 η 控制。

互补 pair 的总移位为1，整数 log 重新成为 δ^(n+1)logδ；其余 finite-monodromy 部分由 §2 整体保留 finite monodromy。这说明选择互补参数是完整 monodromy 的要求，不是任意增加一个 binomial 因子。

## 5. 真正新的四阶 companion 与非零 forcing

齐次 companion 为

H_α(t)=H⊙k_α(t)={}_4F_3(1/2,1/2,α,1−α;1,1,1;16t)，
L_{4,α}=Θ⁴−16t(Θ+1/2)²(Θ+α)(Θ+1−α)。             (5.1)

在 x=16t 规范，local exponents 是

x=0: 0,0,0,0； x=1: 0,1,1,2； x=∞: 1/2,1/2,α,1−α。

参数上方指数 exp(2πi·1/2)、exp(±2πiα) 均不同于下方的1。Heckman 本人的 *Tsinghua Lectures on Hypergeometric Functions*, 2015-12-08，§3.2 Theorems3.8–3.9，pp.63–65，给该 monodromy 的不可约性与 Levelt companion 描述。故 (5.1) 的 rank 确为4，H_α 的最小标量阶亦为4。

target monodromy 是非平凡 rank-one unipotent，Jordan 型为 (2,1,1)；非平凡性也由 (3.1) 的 log 已直接看到。Legendre symmetric cube 在该 cusp 的 Jordan 型为 (4)。两者不同，因而新 rank4 companion 不是旧 rank2 的 symmetric cube；有限覆盖的正幂也不改变这两种 unipotent Jordan 型的区别。

对 f(x)=B_c(x/16) 置 R=L₂f，L₂=Θ²−x(Θ+1/2)²。R 是原共同模曲线域中的非零代数 forcing，且 R(0)=0。逐系数使用 k_n/k_{n−1}=(n−1+α)(n−α)/n² 给

L_{4,α}(f⊙k_α)=Θ²(R⊙k_α)≠0。                      (5.2)

所以实际 Y 的 forcing 非零。R⊙k_α 一般不再代数，故不能把 Y 的整个模块假称 rank5 或 rank4。

### 整体阶的明确可计算界

若原 f 已有一个非零算子 L=Σ_{j=0}^s x^jP_j(Θ)，degP_j≤r，则卷积有显式 annihilator

L̃=Σ_{j=0}^s x^j P_j(Θ)(Θ+α)_j(Θ+1−α)_j
                         ·(Θ−(s−j)+1)_(s−j)²。     (5.3)

这是将系数递推乘上共同因子 n(n−1)…(n−s+1) 的平方所得；前 n<s 系数亦自动满足。它非零，阶≤r+2s，系数域仍为原 K。可由原 forcing 的有限代数域消元得到 L，不能以伴随 rank4 替代这个完整输入的实际 rank。

## 6. 奇点与合法模板范围

Hadamard multiplication theorem 与 Euler continuation 给归一化对象的可能 singular coordinates 仍仅为 t=0,1/16,∞；没有新的有限非零位置。原点选择的 germ 为 ordinary Taylor。target 的指定 branch 已由 (3.2) 完全确定：η=0 时最小 ramification M，η≠0 时仍有 log。

新 homogeneous rank4 的 ∞ exponents 见 §5，参数分母会产生新的 ∞ 有限分歧。实际 Y 的其它返回枝与其 Jordan blocks 须从 (5.3) 或完整 Euler local system 再算，本文不声称它们等于原 rank3 模块。有限坐标集合不等于每条返回分支均可填。

在 η_c=0 下，可以安全保留两个 based loops：原点 analytic loop T²，以及指定 target 的 U^J，取 J=2M。故原两 parabolic thin subgroup ⟨T²,U^J⟩ 仍固定此卷积 germ，填这两个已证合法 cusp 得到一个真实 disk 模板，t-map 与旧同 J 模板相同。

这不包括旧 mixed γ、额外 zero cusps 或 dyadic family：convolution 改变它们的返回分支，必须重算，不能复制旧 stabilizer。本文目前没有构造比这两个合法 cusp 更大的新曲面。

## 7. 所有素数的精确系数账本

记 B_c(t)=Σ b_ntⁿ，α=a/b∈(0,1)既约（本节参数分母 b 与系数 b_n 不混淆）。

k_n=∏_{j=0}^{n−1}(a+bj)(b−a+bj)/[b^(2n)(n!)²]。

因此对每个素数 p，

v_p(k_n)=Σ_{j<n}[v_p(a+bj)+v_p(b−a+bj)]
                         −2n v_p(b)−2v_p(n!)。      (7.1)

对 K 的素理想 𝔭，使用 v_𝔭(p)=e_𝔭，卷积系数 exact 满足

v_𝔭([tⁿ]Y)=v_𝔭(b_n)+e_𝔭 v_p(k_n)。                 (7.2)

共同清分母指数就是对 n≤N 取这些数的负部最大值。这是所有 primes/all layers 的确切账本，没有把原 b_n 的上界冒称逐系数 exact。

若 p∤b，则 α、1−α∈Z_p，两项 generalized binomial 各为 p 整，故 v_p(k_n)≥0。若 p|b，则两个分子 progression 均为 p 单位，故

v_p(k_n)=−2n v_p(b)−2v_p(n!)
=−2n[v_p(b)+1/(p−1)]+O_p(log n)。                  (7.3)

这是不能漏掉的线性有限处成本；实际 coefficient 还须加 v_𝔭(b_n)，不凭未知的 b_n cancellation 宣称 exact 总增长。

## 8. 全参数首层 witness：good-prime 分母率不降

令 m₀=min{m≥1:α_c(m)≠0}。已审原 B 的 good-prime 首 p² 分母唯一出现在 n₀=2m₀p；固定整数清方向后，排除固定有限坏素数，且 p²>N/2 时，其共同分母指数为 2·1_{n₀≤N}。

若 p>2bm₀ 且 p∤b，(7.1) 在 n=2m₀p 中每条 progression 恰含 2m₀ 个 p 倍数，所有正分子均小于 p²，故没有 p² 倍数。分母 (n!)² 也恰含 4m₀ 个 p。因此

v_p(k_{2m₀p})=0。                                   (8.1)

原首 p² coefficient 在卷积后仍 exact p²。上界由 k_n 的 p 整性，故除有限坏 primes 后共同分母率仍为

log D_good(Y;N)=N/m₀+o(N)。                          (8.2)

这里 lower bound 用 p>√(N/2) 的首层与素数定理，small primes 对旧 LCM 证书只贡献 o(N)。不存在通过此互补参数族降低原 good-prime 首层的机制。

α=1/2 时整数版本

Z_c(t)=Σ binom(2n,n)² b_ntⁿ=Y_{1/2,c}(16t)

还有特别直观的 Lucas witness：p>4m₀ 时

binom(4m₀p,2m₀p)²≡binom(4m₀,2m₀)²≠0 modp。

因此整数版的完整共同分母增长率也恰为 1/m₀，而非仅一个粗上界。

## 9. 归一化增长与尺度不能互相隐藏

Gamma ratio 给 k_n=g_α/n·(1+O_α(1/n))，故 normalized Hadamard 的普通 Taylor radius 与原 B 相同。原非零 primitive Puiseux 系数和 (3.3) 显示，即使 η=0，ordinary radius 仍为1/16；有限覆盖正则性不等于扩大普通 Taylor 圆盘。

α=1/2 时，normalized k_n=binom(2n,n)²/16^n：逐系数

v₂(normalized coefficient)=v₂(integer-version coefficient)−4n。

整数版半径与 target 坐标同时缩16：target 为1/256，且任一 normalized t-template φ 对应整数版 φ/16。这是同一对象的规范转换。

对一般 a/b，可取整数 scale

C_b=b²∏_{p|b}p^ceil(2/(p−1))，

使 C_b^n k_n 为整数；(7.3) 直接验证。这个 scale 在有些 b 上不是最佳，不能将它的额外 p-adic 整除当免费收益；所有 coefficient valuations 与 archimedean 缩放都由 (7.1) 精确运输。

若仅采用 §6 已证的旧两个 cusp 模板，则 normalized derivative R_J 仍是旧值，没有因 convolution 自动增加。对 α=1/2 整数版只有 R_J/16；既有该 thin 模板上界 R_J≤25π/32<e 给 R_J/16<1。沿用此前已认证的 unit finite-place disks 和 LCM 证书，不能由这一选择得到正净量。normalized 规范不能躲开相应的2处成本。

这不是一切新模板或所有更强 p-adic overconvergence 的 no-go。完整 CDT energy 要对新的实际模板及所有系数嵌入另算；本稿没有继承旧 dyadic filled diagram，也没有假定其它 η_σ 随原关系消失。

## 10. 文献核验与下一具体任务

1. Pérez-Marco, arXiv:2011.10497v1，2020-11-20。已读 Theorem1.1 及 §§2–3，原PDF的相应theorem页面已核读。它提供本文完整余项的关键公式，而非渐近近似。
2. Dettweiler–Reiter, *On the middle convolution*, arXiv:math/0305311v1，首次2003-05-22；下载 PDF 标题页另显示2018-10-30，不能把这个排版日期冒作 arXiv 修订版本。已读 Theorem1.2 的 rank/irreducibility 条件及 §6.1 Euler transform，Lemma6.2、Remark6.3。本文实际输入含扩张、且使用区间 Euler integral，故不直接把其 irreducible middle-convolution theorem 套上；(1.1)、(5.2)、(5.3) 自行核定。
3. Heckman, *Tsinghua Lectures on Hypergeometric Functions*, 2015-12-08，作者原稿 pp.54–65，Theorems3.1、3.8、3.9 给齐次 rank4 的性质。本文未声称已读到被403拒绝的1989正式原刊全文。
4. CDT ICM正式稿，2026，Remark5.3后 pp.372–373，确将 Lai–Sprang–Zudilin 的 ζ₂(5) 方法称为不同的 Calabi–Yau 几何来源，并明确不直接涉及实 ζ(5)。相关原文 arXiv:2505.05005v2，2026-05-26，本文实际核了其引言 recurrence (1.1) 与末节 p.17 的 Calabi–Yau 谨慎表述；不把本稿 rank4 候选认同为该论文的特定对象。

下一真正缺口是：计算这个卷积后的完整 monodromy / scalar stabilizer，找比已知两 cusp 更多且只需原 η 的合法返回枝，并据新群构造真实模板。若没有新容量或其它算术来源，(8.2) 已说明单靠乘 hypergeometric 系数不会改善旧 good-prime 预算。
