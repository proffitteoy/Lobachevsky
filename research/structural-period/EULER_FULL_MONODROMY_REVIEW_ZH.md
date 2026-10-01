# 完整双 Euler monodromy 主稿独立审读

2026-10-01。审读 `EULER_FULL_MONODROMY_ZH.md`，SHA256
`ce6b5524f42494dd03d9b372e687cbc16f24ede29735cd0a4ffb86eae172ffea`。

**结论：§§1–10 的数学主链在其显示范围内通过。** 特别 §7 确证明 canonical 原方向、仅假设 η_c=0 时，pure-target m 圈返回后的 zero cusp 可填当且仅当 M|m；证明针对实际函数，并没有把四块向量字面固定当作必要条件。一般 mixed word、完整 period kernel 与更大全局 filled surface 仍未计算。

建议只作一个无实质变化的明确化：§7.2 的平均周期取 forcing origin 周期与返回 Puiseux 分母 M 的共同倍数。这可直接由两者最小公倍数取得；下文按此写出完整交换证明。

## 1. 实际读取的一手来源与使用范围

1. Dettweiler–Reiter, *On the middle convolution*, arXiv:math/0305311：所读完整 PDF/文本，§2.1 pp6–7，§3.1–3.2 pp9–12，Definition6.1、Theorem6.8及其证明 pp18–24。
   https://arxiv.org/abs/math/0305311
2. Pérez-Marco, *Local monodromy formula of Hadamard products*, arXiv:2011.10497v1：所读原文 Theorem1.1、Proposition1.2 及其 integrable-singularity 规范。
   https://arxiv.org/abs/2011.10497
3. NIST DLMF §15.8(ii)，公式15.8.10 的 m=0、a=β、b=1−β 特例，核 zero-balanced 的全部 log connection 系数。
   https://dlmf.nist.gov/15.8.E10

DR Theorem6.8 的不可约性与满秩假设确实存在，但主稿只用 Theorem3.3 的 crossed-homomorphism 协变公式。后者允许一般有限维表示；实际积分行可以有 kernel。因此主稿没有把不可约 middle convolution 的 rank 定理套在可约 forcing 输入上。

齐次短稿的独立审读另见 `EULER_HOMOGENEOUS_CALIBRATION_INDEPENDENT_REVIEW_ZH.md`；其显式商只适用于 Legendre 齐次块，不用于主稿减秩。

## 2. full convolution、Pochhammer 规范与指定 Taylor 向量

DR §2.1 的第 k 个 block row 是 λ(A₁−I),…,λ(A_(k−1)−I),λA_k,(A_(k+1)−I),…；将输入 (zA₀,A₁) 与 λ=z⁻¹ 代入，恰得主稿 B₀、B₁。第二次把输入 (z⁻¹B₀,B₁) 与 λ=z 代入，又恰得 D₀、D₁。没有多余转置或参数逆号。

DR §3 的路径乘法是右侧路径先走。因此 [α_x,α₀]=α_x⁻¹α₀⁻¹α_xα₀ 实际依次走 α₀、α_x、α₀⁻¹、α_x⁻¹。对 origin 不变的 f，integrand 在0与x的两个 scalar monodromy 分别为 z、z⁻¹。把四段缩圈，区间系数为

(z−1)(1−z⁻¹)。

这核准主稿 c_β，亦核准第一块作用 (v,0)^tr 后就是指定的开区间 T_βf，未留下未定连接常数。两端实指数分别 β−1、−β，均可积；只对该指定向量使用开区间，其他列保留闭轮廓是必要的。

第一指定向量被 B₀ 固定，所以第二次同样可缩圈。由于

(z⁻¹−1)(1−z)=(z−1)(1−z⁻¹)，

两次常数确相同。Beta 系数乘积为 (β)_n(1−β)_n/(n!)²，输出是实际 Hadamard Taylor germ。

Theorem3.3 的公式按积分行成立；不需要该行是 fundamental matrix。因此冗余的有限输入行也可逐行使用。ker P 与 ker Q 都按恒等零函数定义，受 monodromy 稳定。实际返回固定条件是 (D_w−I)e∈ker Q；D_we=e 只是充分条件。

## 3. Pérez-Marco 公式、返回的完整函数与 leading log

核 k_β 的 jump 为 −2πi g_β k_β(1−x)，第二次 jump 为0。在 Pérez-Marco Theorem1.1 中有限和遂 telescope 为 δ_mf。原目标分支及其有限次继续仅含可积的有界 Puiseux/log，满足原定理的 Stolz 可积性假设。得到

Y_m−Y=g_β∫₁ˣδ_mf(u)k_β(1−x/u)du/u，

方向及正号与主稿相同。这是所选 corridor 的实际函数等式，故也校准 Q(D₁^m−I)e，而不要求该系数向量为零。

对 a_k(logu)^k，kernel 首项 −logx+logu 的积分为

−a_k(logx)^(k+2)/[(k+1)(k+2)]。

将 [x,1] 分成 [x,2x]、[2x,ε₀]、[ε₀,1]，近下端与 kernel 误差仅 O(|logx|^k)，远端至多 O(|logx|)。带正 u 次数的余项也是至多 O(|logx|)。因此正文 (4.2) 有正确首系数，低阶项无法消去最高 log。

若旧差只含正次 Puiseux/log，则 ∫₀¹δ_mf/u 绝对收敛，反向积分给正号 g_β²I_m logx。只杀该单项仍不足以保证可填。

## 4. 所有 log 系数与有限部分规范

DLMF15.8.10 在本参数下给

k_β(1−z)=g_βΣ_(n≥0)k_n z^n[d_n−logz]。

对局部单项 c_λu^λ 分别积分：

- λ≠n 时，下限 logx 相互抵消，留下 x^λ 的无 log 项；上限贡献由有限部分矩 J_n 编码
- λ=n 时，精确留下 x^n c_n[−(logx)²/2+d_n logx]

因而主稿 (5.1) 的两个完整系数函数及全部符号正确。J_n 的常数由上限1及固定 corridor 决定，不能任加 regularization 常数。

取局部 Puiseux 收敛圆内的固定 cutoff。λ 在 (1/L)Z≥0 中，非共振差至少1/L；kernel 的 k_n=O(1/n)、d_n=O(1/n)，局部及远端展开均在更小圆盘正常收敛。λ=n 的共振已经单独抽出，不存在遗漏的无限小分母。无 log 余项只含非负分数次幂，故在有限覆盖上全纯。

于是可填等价于 c_n=0 且 J_n=0 对全部 n≥0；不能以有限旧 jet 替代。由于 k_n≠0，完整 log² 系数消失尤其迫使旧差的整个整数指数投影为0。

主稿 §9 的反例也逐项核准：所列四个 Beta 项在 n=0、1、2 的归一化值之和为0；n≥3 时分母 Gamma 有 pole 而分子无 pole，四项各为0。该函数首项 −u^(1/3)/3 非零，确说明一般 FP 矩核可能非平凡。这不与后面的特定 forcing 交集定理冲突。

## 5. torsion forcing 的输入矩阵与全部常数

直接展开 q 级数在 τ→0 的 Mellin 首两项。b=0 时 q^m/(1−q^m) 的常数项为 −1/2，得到 C_(a,0)=−η_a。0<b<1 时两项的常数合为

(b−1/2)Σ_(m≥1)[e(ma)+e(−ma)]/m²
 =2π²(b−1/2)B₂(a)。

1/τ 项由奇三次 Fourier 和给 −(2π²/3)B₃(a)/τ。二次 correction 不改变这两项。p=0 及二阶 torsion 的零函数情况与所列定义也相容。

二阶 τ 导数是同一 torsion weight3 lattice form，故 weight−1 slash 差为一次多项式。S 的线性系数由 C_p 决定；S²=−I 与 E_(−p)=−E_p 再固定常数 −C_(pS)。T 直接改变 q 分数幂中的 character 为 a−b，二次 correction 给正文 (6.2)。

独立按 S T^l S⁻¹ 三次 slash 复算得到

A_l=−lC_p+C_(pS)−l²D_a−C_r，
B_l=C_p+2lD_a−C_(pU_l)，

与 (6.3) 完全一致。普通 T² correction 为 −(8π²/3)B₃(b)(τ+1)；2-old 的 τ 参数先变4，给 −(32π²/3)B₃(b)(τ+1)。U₂ 的 old 参数 2τ 受 U₁ 作用，故其线性 correction 必为 2A₁。所有显示 factor 2、4、8、32 均核准。

H 在所用自由 lifts T²、U₂ 上的 theta character 平凡，齐次2×2块方向正确。有限输入行允许冗余；对其全部真实恒等关系取 kernel，而不删取未知部分。常数域明确含 η_a/π²，未称为数域；实际指定向量 c、−2c 给 canonical f，且被 A₀ 固定。

## 6. pure-target 返回的旧 log 多项式

E_(pU2m)(τ) 的 quadratic correction 为 −D_(2ma/M)τ²，−2E_(pUm)(2τ) 给 +8D_(ma/M)τ²，核准 Q₂。

独立展开 A_(2m)−4A_m 与 B_(2m)−2B_m 后，l²D_a 与 lD_a 项分别抵消，剩下的 Q₁、Q₀ 正如正文。Q₁ 中所有第二参数 −a/M 非零，故除 C_(a/M,0)=−η_a 外均为 π²有理数；Q₀ 的第二参数为0的条件仅为 M|m 或 M|2m，因为 a primitive。

因此此 pure-target 家族确只用原 η_c 这一条假设。对一般 mixed word，有限输入中其它 η_a 仍须保留。

τ=(logx−log16)/(πi)+ordinary Taylor、H(0)=1。依次排除 Q₂、Q₁、Q₀ 的非零，分别需要新 log⁴、log³、log² 障碍。这一步确保应用完整 (5.1) 前，旧返回差已经是有限覆盖全纯 germ，未在带 log 的输入上误用 Puiseux-only 公式。

## 7. 有限 forcing 正交投影的完整证明

设 h=L₂f。原已审同对象 Picard–Fuchs 给 h 为非零代数函数。其全部分支集合有限，故在分支 C 线性包 W 上的 monodromy 是有限群表示。平均任一正定 Hermitian 内积可使全部群元酉化。由于 f 在0全纯且 L₂有理，h 的 origin monodromy 固定 h。

为严密统一两个空间，取 L 为以下两者的共同倍数：W 上 origin monodromy 的有限阶，以及 §6 返回差 δ_mf 的 Puiseux 分母 M。则同一局部绕圈平均

P=(1/L)Σ_(j=0)^(L−1)Σ₀^j

在 δ_mf 上恰为整数指数投影，在 W 上恰为 ρ₀ 固定子空间的正交投影。L₂ 的有理单值系数保证它与每个 Σ₀^j 交换，因此也与这同一平均交换。这不是把作用在不同空间上的矩阵裸交换。

新返回可填，由 §4 得 Pδ_mf=0；于是

Pρ₁^m h=h。

ρ₁^m 酉，故 ||ρ₁^m h||=||h||=||Pρ₁^m h||。正交分解的 Pythagoras 恒等式迫 (I−P)ρ₁^m h=0，再得 ρ₁^m h=h。因此 L₂δ_mf=0。

Legendre 在0只有 H 一个无 log 全纯解方向，另一个解有非零 log；已知 δ_mf 在有限覆盖全纯，故 δ_mf=aH。其整数投影仍为自身，却已为0，迫 a=0。

至此严格得到“新卷积返回可填 ⇒ 原返回函数相等”，完全没有从一般 FP 矩全零推任意函数为零，也没有使用未知 period 独立性或 Galois 共轭。

原 canonical 非零 primitive 方向的已审 target 展开含非零最小 primitive 指数 a₀/M；η_c=0 时其精确 monodromy 阶为 M。故 f_m=f 当且仅当 M|m。反向若 f_m=f，(4.1) 整个 integrand 为0，Y_m=Y。定理 (7.1) 通过。

这里即使 D₁^M e−e≠0，也只说明它属于实际 ker Q；证明从未要求四块坐标字面固定。此 pure-target 家族的 origin 展开无负次幂，因此正幂 monodromy 固定与有限覆盖可填在该族中等价。

## 8. 算术、尺度与可发布范围

主稿 §8 只重用同一指定 Taylor 函数的已审系数账本。k_n 的整数积估值、参数分母素数的线性费用、good-prime unit witness 与 t↦16t 的dyadic/archimedean同步成本相容。period 矩阵的常数域扩张不改变实际 Taylor 系数 k_n∈Q 的事实，也没有自动给原 K 的下降。

可发布：完整可约 finite 输入、两次 full convolution 的实际积分行与 Taylor 向量、包含真实 kernel 的 word 判据、全部高阶 log 条件、canonical pure-target 返回族的 iff 判定。

仍不可发布成更强结论：任意 mixed word 的 stabilizer 或填点集合、原 forcing 的 rank4化、对所有新模板的容量上界、CDT独立行数等于4N₀、或完整 adelic inequality 已闭合。正文均保留这些边界。

## 9. 最终补桥读回与冻结

最终正文 SHA256：`14332ae6b83acb824aafcda36894bdafe069bffbef26b50d23e73f653581c559`。与初审快照作逐行 diff，只有首段状态/链接及 §7.2 的共同平均周期、同一解析继续与 L₂ 交换的明确化。补句正是本 review §7 已独立证明的内容；其它公式与范围逐字不变。最终读回通过，正文与审稿冻结。
