# 周期平方阶乘种子与精确差分返回的独立审稿

审稿日期：2026-10-01。结论：**在正文写明的作用域内通过，无需修改冻结正文。** 固定阶闭合适用于平方阶乘种子；实际有理矩阵获得一个精确的种子与尾和接口。纯 Kubert 提升在原域上的完整归一化 pencil 相同。正文没有证明 growing determinant 固定阶闭合、所需核心谱隙或新的负范数预算。

被审正文：`../lobachevsky-periodic-square-seed/PERIODIC_SQUARE_FACTORIAL_SEED_AND_EXACT_SHIFT_REDUCTION_ZH.md`，SHA256 `96cb0f1d3474a89369eb58b64d118983c767257e1d1d4158400edcabe9a9b0e9`，22281 bytes。冻结 `PROVENANCE.json` 的 SHA256 为 `c9e3ed8cd72a0097919c5a5c4c11d8a812b4502e9df07a1b1d516048e6f899c5`。

本审稿独立重推公式及其适用条件；精确程序从 step-M 三角方程重新计算矩，不导入作者程序，也不沿用作者的 Bernoulli 实现。有限 QA 只检验实现和有限参数，不能替代这里的一般证明。没有数值求真实 period，也没有向未知实 period 指派 p-adic 值。

## 1 先说明两个必须保留的范围

原始算术对象是 primitive 上半圆整数方向 q 所给的 K 值奇周期序列 c；原关系只在指定实嵌入取 Ξ=0。代数公式可对任意 K 值奇周期 c 逐系数成立，但这一延伸不会自动延伸 primitive-conductor 的全部整性定理。

特别，M=3、c=(0,1,−1) 时 m₀=1/3。取 r=2 的纯提升后，L=6、c^[2]=(0,0,4,0,−4,0)，其 m₀^[2]=4/3。虽然 L 非 prime power，这个新方向一般不属于新 L 的原 primitive 整数方向类，因此不能套 H̃₆=1 的 clearing。正文第10节采用原账本与明确有理幂的精确运输，没有这样误用。这个反例已纳入独立精确 QA。

另一个范围是 shift 协议。V/Δ_M V 的一维结论涉及有限支持的同一平方节点轨道以及有理反差分；它不是对所有可能的算术、解析或多变量方法作不可能性断言。有限个 boundary points 也不意味着 actual matrix 低秩。正文保留了这些边界。

## 2 周期矩的符号及 central-factorial 连接式

令 F_c(z)=Σ_r c(r)e^{rz}/(1−e^{Mz})。由于 Σ_r c(r)=0，z=0 可去。它在左半平面也是 Σ_{n≥1}c(n)e^{nz}，故 Taylor 系数就是原 μ_e/e!，并给出

    Λ(f(x+M)−f(x))=−Σ_r c(r)f(r).

这个负号与正向 shift 一致。奇性给 F_c(−z)=F_c(z)，故奇矩为零。

对 f_n=x∏_{k=1}^n(x²−M²k²)，对称差是偶多项式。n≥1 时零点及首项决定

    f_n(x+M)−f_n(x−M)=2M(2n+1)B_n^*(x).

x=0 的零至少二重，其余 ±Mk、1≤k<n 用尽次数。n=0 应直接算成 2M；取 B₀^*=1 后数值一致，但不能沿用二重零证明。将正反两次 step-M 公式结合 c(M−r)=−c(r)、f_n 为奇函数，确得

    Λ(B_n^*)=−Σ_r c(r)f_n(r)/(M(2n+1)).

对于导数连接式，在 y=x² 的节点 0,M²,…,M²j² 上作 Newton 插值。节点值为

    f_n′(Mk)=(−1)^{n−k}M^{2n}(n−k)!(n+k)!.

k=0 由原乘积直接给出，不能借用含 1/k² 的式子。k>0 的 Newton 分母确为 (−1)^{j−k}(j−k)!(j+k)!/2；零节点分母是 (−1)^j(j!)²。合并正负 k 后的卷积等于

    Σ_{k=−j}^j (n−k)!(n+k)!/[(j−k)!(j+k)!]
      =(n−j)!² binom(2n+1,2j).

所以正文 (3.1) 的系数、M 次数和全部符号正确。再由 xD_n(−x²)=(−1)^n f_n(x)，得到 ℳ(D_n)=(−1)^nΛ(f_n′)。输入 Hermite 导数的 2e+1 因子没有丢失。

设 α=r/M，则 f_j(r)=(−1)^jM^{2j+1}α(1−α)_j(1+α)_j。将它代入上述 Newton 展开后，两个阶乘分母分别是 (2(n−j)+1)! 与 (2j+1)!。因此归一化必须是

    a_n=ℳ(D_n)/(M^{2n}(2n+1)!).

正文 (3.4) 的卷积由此逐项成立。特别 n=0 时 a₀=−Σc(r)r/M；M=3 基本方向给 a₀=1/3、a₁=11/162，规范一致。

## 3 生成函数和分歧处的 log 规范

对 B_α 的系数 b_n，直接的比值是

    2(n+1)(2n+3)b_{n+1}=((n+1)²−α²)b_n.

这对应 z(4−z)B″+(6−3z)B′−(1−α²)B=0。其 Gauss 参数为 1−α、1+α、3/2，自变量 z/4；与 [DLMF 15.10.1](https://dlmf.nist.gov/15.10.E1) 一致。b₀=1 决定解析解，α=0 采用可见极限。

在 z=4sin²θ 的局部参数中，B_α=sin(2αθ)/(α sin2θ)、A=2θ/sin2θ。普通生成函数卷积遂给

    C(z)=−2θ·Σ_r c(r)sin(2rθ/M)/sin²(2θ).

这不是 exponential generating function；若把 n! 再放入，会破坏原种子规范。

置 w=e^{2iθ/M}。奇性恰给 N_c(w⁻¹)=−w^(−M)N_c(w)，于是

    C(z(w))=−2M w^M N_c(w) log w /[(w^M−1)²(w^M+1)],
    z=2−w^M−w^(−M).

其中 θ=M log w/(2i)。分母正负号及前面的 2M 均经独立重算。log w 必须取 w=1 处值为0的局部分支。w↦w⁻¹ 下有理因子变号，log 也变号。乘积不变，与 z 的二重分歧相容。

在 u=log w 下，z=2−2cosh(Mu)=−M²u²+O(u⁴)；分子、分母都至少二阶为零，乘积为 u 的偶解析函数。因此它下降为 z 的解析 germ。独立程序在 u 坐标做有理数 Taylor 运算，逐系数验证到 u¹⁴；这与作者使用 w−1 的检查独立。解析解本身已由原卷积给定，不需要在奇点处任意指定一份高阶 ODE 初值。

## 4 至多 4M 维系统可以完全写出

正文的代数域构造成立，而且其所有必要分母可明确控制。令

    T=w^M，Δ=2T+z−2，F=T²+(z−2)T+1.

在 F=0 上，Δ²=z(z−4)，故

    w′=−wΔ/[M z(z−4)].

对 0≤k<2M，设 u_k=w^k、v_k=w^k log w，则

    u_k′=−k w^kΔ/[M z(z−4)],
    v_k′=−k w^kΔ log w/[M z(z−4)]−w^kΔ/[M z(z−4)].

所有 w 次数按 w^{2M}=(2−z)w^M−1 降到 2M 以下。这已经直接给出 K(z) 上的 4M 维一阶系统，不需要额外假设该 2M 次多项式不可约。

同时 (T−1)²=−zT，(T+1)⁻¹=(3−z−T)/(4−z)，所以输出函数可写成

    C(z)=2M N_c(w)(3−z−w^M) log w/[z(4−z)].

右侧 w 次数最高 2M−1，完全位于上述 v_k 的张成空间。独立程序在 Q[z,w]/(F) 中精确验证这些降次关系。

C,C′,…,C^(4M) 因而线性相关，清除有理函数分母得到非零多项式系数 ODE，阶至多 4M。这里的“阶≤4M”是微分阶及状态维数上界；抽取系数得到某个固定阶 P-recursive 关系，不应额外声称它的序列跨度也必定≤4M。正文只作了前一种陈述。最小阶、奇点初值唯一性和实际 determinant 的闭合均未被推出。

## 5 种子的有限处估计

当 p∤M 且 c(r) 在所选 place 整时，α∈Z_p；(1±α)_j/j! 是 Z_p 上的整数值 binomial polynomial，包括 p=2。另一方面

    floor((2j+1)/p^a)−2floor(j/p^a)

总为0或1，且 a>floor(log_p(2j+1)) 后为零。因此 (2j+1)!/(j!)² 的 valuation 介于0与该对数之间。卷积项有两份这种分母，均以 j≤n 估计，得

    v_𝔭(a_n)≥−2floor(log_p(2n+1)).

乘回 M^{2n}(2n+1)! 后得到正文 (5.2)。n=0 时对数为0，也成立。它是安全证书；没有使用不同 j 之间未知的 p-adic 相消。

在 p|M 处，正文返回原 primitive q 的统一 polynomial clearing H̃_M，得到

    v_𝔭(a_n)≥−v_p(H̃_M)−2n v_p(M)−v_p((2n+1)!).

这项输入来自已审 Hermite finite-place 稿，不能仅从“c 为 K 值奇周期序列”推出。一般有理方向还要付其固定清分母。第1节的 L=6 反例说明为何提升后应运输原账本，不能重新误套 conductor 标签。

种子规范随 n 改变；实际 quotient 展开同时出现许多 n，因此不能把 M^{2n}(2n+1)! 全部当作一个共同矩阵行因子。这一点与正文第8节一致。

## 6 实际有理泛函的反差分和 Abel 边界

允许的 R 只有 polynomial 部分及 t=−M²k² 上有限个 simple poles，k≥0。对 k>0，直接求导得

    d[x/(M²k²−x²)]/dx=((x−Mk)⁻²+(x+Mk)⁻²)/2;

k=0 则为 x⁻²。因而 J_R 没有 simple poles，在唯一 MZ 轨道上二阶系数之和恰为 b=Σa_k。

令 e_k=(x−Mk)⁻²，则 Δ_M e_k=e_(k−1)−e_k。正文 g_k 的两段有限和给

    Δ_M g_k=(e_k+e_−k)/2−e₀.

零端点 g₀=0。对 Q 的 monomial x^{2e} 部分，Bernoulli difference 的系数 (2e+1)/M 与 M^{2e} 配合，恰给 d[xQ(−x²)]/dx；无额外的 1/(2e+1) 遗失。故

    J_R=b/x²+Δ_M G_R.

G_R 在所有 r=1,…,M−1 处都有限，因为极点仅在 MZ。

Abel pairing 先排除 n∈MZ。这是合法定义的一部分，不能在极点使用“c(n)=0 所以零乘无穷”。polynomial 部分的 Abel 极限由 F_c 在0解析保证；proper 二阶部分绝对收敛。换指标时

    Σ c(n)G(n+M)e^(−εn)
      =e^(Mε)[Σ c(n)G(n)e^(−εn)−Σ_{r=1}^{M−1}c(r)G(r)e^(−εr)].

减去原和后，第一部分乘 e^(Mε)−1，因已有有限 Abel 极限而趋零；剩下边界的负号。这一步不需要对发散的未正则化 polynomial 和作平移。

在 e_k 上重新换指标，正尾为 Ξ，进入的有限负项由奇性转成 −H_{Mk}；e_−k 直接是同一正尾。两者都给 Ξ−H_{Mk}。polynomial 部分则给原 Hermite 矩。因此

    ℳ_X(R)=bX−Σ_r c(r)G_R(r)

是 K[X] 中逐基底成立的 formal identity；真实 X=Ξ 时与连续积分相同。ℳ₀ 的代数边界表达根本不需要预先假设 Ξ=0；只有把指定实 Gram 直接认作 A 时才使用那条关系。各 σ 仅作用于代数 c，真实 Ξ_σ 仍由各自的绝对收敛级数重定义。

## 7 唯一离散 residue 的准确意义

对 V=K[x]⊕⊕_{k∈Z}Ke_k，polynomial 均有 polynomial 反差分。有限极点系数列的 Δ_M 像总和为零；反过来零和列按累积和逐点构造有限反差分。因此 V/Δ_M V≅K，且 b 是其完整坐标。

允许一般 rational certificate 也不能消掉非零 b，因为每个 shift 轨道、每个 pole order 都有独立的系数总和不变量。rational periodic kernel 只有常数：非恒定 rational periodic 函数有无限平移极点，或者成为非恒定 periodic polynomial，两者都矛盾。这与 [Chen–Singer 第2.2节及 Proposition 2.5](https://arxiv.org/html/1203.4200) 的一般判据一致；本审稿的当前轨道证明并不依赖把该判据作为新结论。

在 actual matrix 上，b_ij=B_ij，B=V_s diag(P(s_k)/E′(s_k))V_s^T 可逆：节点互异、P(s_k)≠0、E′(s_k)≠0。因而不存在非零 deg f<h，使对全部 deg g<h 的 fgP/E 都有零 b。Loewner 基中 off-diagonal 输入为 polynomial；diagonal 的唯一 pole residue 为 P(s_k)E′(s_k)。这一结论正确接回已审 diagonal correction。

边界泛函 R↦−Σc(r)G_R(r) 不保持乘法；其 G_R 随完整 quotient 和所有 poles 改变。故不能把有限 r 求和移入 Schur 逆，不能宣称 rank≤M，也不能省略 A_IO A_OO⁻¹ A_OI 的任何部分。正文没有作这些错误转移。

## 8 接回 actual entry 仍保留增长资料和费用

actual numerator、monic denominator 均为整数多项式，故 polynomial quotient Q_ij∈Z[t]。D_n 是整数 monic triangular basis，由最高项依次消去可得整数 Newton coefficients u_ij,n。因此

    A_ij=Σ_n u_ij,n M^{2n}(2n+1)!a_n−Σ_k ρ_ij,k H_Mk

严格成立。它对 monomial 基及已用 D_iD_j 基均成立，但 residues 仍有 E′(s_k) 分母。

H_{M(k+1)}−H_{Mk}=Σ_r c(r)/(Mk+r)²，其 poles 不同，所以非零 c 给非零有理函数 R_c。写 P_c/D_c 后交叉相乘可得到正文二阶 homogeneous 关系，且无需除以 P_c(k)。其最高递推系数可能在特定 k 为零；这不妨碍恒等式，但不应据此宣称任意一点的少量初值总能无例外前推。

独立 QA 给一个明确端点：M=5、c=(0,4,−27,27,−4) 时 R_c(0)=H₅=0，而 H₁₀≠0。交叉相乘关系仍成立。它是一般奇周期代数接口的例子，没有被冒称为原 primitive rational q 的新零关系。

有理 residues、H 尾和的 lcm 平方分母、原 Vandermonde congruence、所有 embeddings、共同 d、外块与 Schur correction 费用均仍在。整数 Newton coefficients 只说明换基不增分母，没有提供整个行列式的额外正内容或细相消。

## 9 Raw monomial 非闭合与平方种子闭合相容

非零 N_c 的次数小于 M，且 N_c(1)=0；它不可能在所有 M 次单位根上都消失。故 F_c 在某个非零根对应的等差点列上有无穷多个 poles。将 F_c(iz) 施以 1+z∂_z 后，非零 simple pole 的导数产生非零二阶主部，不能消去全部这些奇点。

假如 m_e P-recursive，除以 hypergeometric 序列 (2e)! 后仍 P-recursive；对应普通生成函数 D-finite，再作 z↦z² 代换仍 D-finite。它却等于 (1+z∂_z)F_c(iz)。任何非零 polynomial-coefficient ODE 的解析 germ，只能在最高阶系数有限个零点出现有限平面内的非可去奇点，矛盾。D-finite 与 P-recursive 的标准对应可见 [Stanley 原论文](https://math.mit.edu/~rstan/pubs/pubfiles/45.pdf)。

这个论证针对原 monomial stream 的线性 polynomial-coefficient recurrence。平方种子已通过另一种整数基获得闭合；因此它不能被升级为“任何变基都不闭合”，更不能排除 determinant 的非线性或多参数关系。

## 10 纯 Kubert 提升的完整尺度

固定整数 r≥1，令 c^[r](k)=r²1_(r|k)c(k/r)、L=Mr。绝对收敛级数重排给 Ξ^[r]=Ξ，且精确有限和给 H^[r]_{Lk}=H_{Mk}。在每个原 K embedding 上各自重算级数后等式同样成立，不依赖未知 period 的 Galois 像概念。

F_lift(z)=r²F_c(rz)，故 μ_e^[r]=r^{e+2}μ_e、m_e^[r]=r^{2e+2}m_e。设 e_ij=d+5N−h+i+j，则输入缩放 R_L(r²t)=r^{2e_ij}R_M(t)。polynomial 矩多付 r²；pole 值保持，恰抵消 pole 自身的 r⁻²。两个部分合起来都给

    A^[r]_ij+XB^[r]_ij=r^{2(e_ij+1)}(A_ij+XB_ij).

不是只核对一组 polynomial moments 或首频，完整 K[X] identity 成立。把公共 factor 与行列的 r^{2i}、r^{2j} 相乘，determinant 的指数为

    2h(d+5N−h+1)+4Σ_(i=0)^(h−1)i=2h(d+5N).

因此对整个 pencil 而不仅 X=0，都有同一个 determinant 缩放。以 (Mh)^{−2(e_ij+1)} 归一化后矩阵逐项相同。任何已定义的同节点 Schur 分块也完全相同；若外块奇异，不能取 inverse，但两侧在同处一起奇异。

有限处按 v_𝔭(p)=1 计，非零 determinant 的 valuation 精确增加 2h(d+5N)v_p(r)。零 determinant 单独保留零分支，不写无意义的有限 log。原 K 未变；若人为扩域取 norm，还须支付相应扩域次数，不能把新 conductor 标签直接等同于新的独立 embeddings。

将已知 rational factor 除回去可以精确运输原整辅助数和旧范数账本，因此纯提升没有新的归一化核心相消。若另选更大的 clearing、lcm 或剥离证书，需要逐项比较；本结论既不免费抹掉成本，也不声称所有替代证书必然更坏。

## 11 混合提升仅给已证明的首频结论

对有限固定 b_r∈Q，Σb_r=1，逐项 period 保持成立。由原绝对可微的 Fourier/Green 核，w_lift(y)=r w(y/r)；故混合权是 Σb_r r w(y/r)。设原 embedding 的 leading exponent 为 2πa_σ/M，最大 r_* 的项具有严格最慢 exponent，其系数因 b_{r_*}≠0 和原 leading coefficient 非零而不为零。较小 r 无法抵消这一项。

R=lcm{r:b_r≠0}，按共同实际周期 L=MR 记，首频确为 a_σ R/r_*。R/r_* 是正整数。R>r_* 时首频至少2，原 high-frequency 的相对 Gram 支配分析可逐实嵌入应用；它使用实际衰减、固定非零 period 的单独阈值、共同付费正定化及 d 的费用，不需要把新方向错误归类为 primitive L 方向。

首频≥2 的结论只排除该既有证书路径所需的核心相消收益，并不无条件排除换一个算术证书。零 period 分支仍使用共同正定性处理，不能套含 1/|Ξ_σ| 的估计。若 R=r_*，原首频1的分支可继续存在，且混合确实改变矩阵；不能把纯提升的完整不变性转移到这里。

有限固定 scalar lifts、h-dependent filters、vector-valued corrections 与改变节点族是不同范围。正文只证明所写两种提升的结论，没有声称已处理后几类。

## 12 独立 QA 和可复核回执

`check_periodic_seed_independent.py` 仅使用标准库整数、有理数和 polynomial 运算。从 step-M 三角方程计算矩，避免复用作者的 Bernoulli 例程；在 u=log w 坐标核对 ramified 生成函数，并在 Q[z,w] 上验证 4M 系统的明确降次关系。

检查覆盖 M=3,…,11 的奇余类基、central-factorial 零端点和节点导数、good p 含2、二阶 rational antidifference、任意有限 orbit 系数、actual monomial 与平方基 quotient、完整 pencil 的 X=0、1、−2/3，纯提升 r=2、3、各有限处尺度及显式奇异分支。另检验 H 尾和的二阶递推及最高系数为零的样本、混合首频整数规则和非 primitive clearing 反例。

独立精确 QA 共 17,386 项通过，逐类次数见 `independent-exact-checks.json`；作者原 4,111 项 QA 的独立重跑逐字节一致，原样存为 `author-qa-rerun.json`。`verify_input_integrity.py` 核验正文、本轮 manifest、前轮 phase-front manifest 与其独立审稿 manifest，共 120 项声明、104 个唯一绑定文件通过；结果见 `input-integrity-checks.json`。`AUDIT_PROVENANCE.json` 绑定所有核验输入、本审稿、独立脚本和结果；`SHA256SUMS` 为本目录提供逐文件校验。构建回执时再次运行两个检查并逐字节比较结果。

冻结输入未修改，未远端写入。原目录为文件树，审稿不把父任务提供的远端 commit 号冒称为本机 git HEAD。本稿确证一个可供后续工作的精确输入接口；真正尚缺的是 growing quotient 与 residues 的联合闭合或足以支付现有 h² 预算的实际细相消估计。
