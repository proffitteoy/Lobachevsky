# 第 8 条组合路线：固定数域的 Sobolev–Jacobi 逼近与整性融合的边界

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-arithmetic.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。源版本：`c1415b65b05e3f5e670587fd0ad5226419b377ad`。

本文得到一个新的、对所有固定 N 有效的辅助族：它始终位于原实圆分域；保留原目标周期；内部为正有理 Gram 矩阵；最终辅助数的完整清分母成本为 O_N(n)；对所有充分大 n，它在每个非零有理方向上非零。真正求逆的矩阵阶数为 deg D+2，与 n 无关。指定关系下的充分强有符号误差估计仍未证明，因此本文没有完成 Milnor 猜想。

已证正文与未证解析任务分开。有限实验只验证公式，没有将测试方向当成零关系。

## 1. 同对象乘法融合：真实整性约消不能免费改善原证书

设 K 为数域，b∈K 非零，d(b) 为其真实分母理想，各嵌入已有合法上界 |σb|≤E_σ。记 Q(b;E)=N d(b)∏_σE_σ。

若 α∈O_K 非零，逐素理想计算给出

$$
d(αb)=d(b)/\gcd(d(b),(α)).
$$


因此仅搬运原各嵌入界、乘以实际 |σα| 后，证书精确满足

$$
Q(αb;|σα|E_σ)
=Q(b;E)\frac{|N_{K/\mathbb Q}α|}{N\gcd(d(b),(α))}
\ge Q(b;E).
$$


等号当且仅当每个素理想处 v(α)≤v(d(b))，即整理想 (α) 整除 d(b)。若 α 为单位，恒取等号。这里没有假设 Q(b;E) 是实际归一化高度；它是明确指定的旧解析上界经精确搬运后的证书。

证明：若 v(b)=−k<0、v(α)=u≥0，新分母指数为 max(k−u,0)，所约去指数 min(k,u)。乘法的实处范数贡献为 u，新旧证书之比的该处指数为 u−min(k,u)≥0；若 v(b)≥0，指数为 u。求和即得。

若 b∈K、α∈O_L，L/K 为有限扩张，原证书先变为 Q(b;E)^[L:K]，再应用同一定理。体积量 Z−1 的整性因此不能通过单纯乘法替 Mellin 商支付分母。分块对角拼接、Kronecker 乘积和整行列式乘子均属于这个范围。非比例行列式、更强的有符号估计或新加性身份不在排除范围。

另有精确加法事实：对 α∈O_K，d(b+α)=d(b)。若 v(b)<0≤v(α)，超度量等式给 v(b+α)=v(b)。所以加体积整量不能消除旧负赋值，但它可能改变实际有符号解析误差。

更一般地，多项加法只可能在最小负赋值至少出现两次时消分母；若某素理想处一个被加数具有严格唯一的最小负赋值，该负赋值完整存活。这是组合不同路线时必须实际核对的局部条件。

## 2. 原体积源与两个不同内积

固定 N≥3，I_N={a:0<a<N/2,(a,N)=1}，K=Q(ζ_N+ζ_N^{-1})，r=[K:Q]。设

$$
\phi_a=2\pi a/N,\qquad s=\sin(2\pi/N),\qquad
c_a=\cos\phi_a,\qquad U_a=\sin\phi_a/s\in K.
$$


对 q∈Z^{I_N}，沿用已核验的 Stieltjes 体积身份

$$
R_q(x)=\frac12\sum_a\frac{q_aU_a}{1-c_ax},\qquad
\xi_q=\int_0^1 R_q(x)w(x)\,dx
=\frac2s\sum_aq_a\Lambda(\pi a/N),
$$


其中 w(x)=arcosh(1/x)/√(1−x²)。取整个 primitive 集合的共同分母

$$
D(x)=\prod_{a\in I_N}(1-c_ax)\in\mathbb Q[x],\qquad
U_q(x)=D(x)R_q(x)\in K[x].
$$


D 属于 Q[x]，因为全部实圆分嵌入恰好置换这些不同的 c_a。D 在 [0,1] 上严格正。记 t=deg D；N=4 的 c_1=0 只给常数因子，允许 t=0，以下公式仍成立。一般不把 t 与 r 混写。

令 a(x)=x(1−x²)，定义

$$
\mathcal T[f]=a f'+(1-2x^2)f,\qquad
\mathcal A[Q]=x^2Q-aQ'.
$$


A 是 T 相对于 dx 的形式伴随。另取投影权 ω(x)=(1−x)^{-1/2}。本文没有将 A 称为相对于 ω dx 的伴随；两个内积的区分是构造的关键。

## 3. 将原周期精确移到一个可配对的源函数

定义

$$
h_q(x)=\int_0^x\frac{R_q(t)}{\sqrt{1-t^2}}\,dt,\qquad
P_q(x)=\frac{h_q(x)}{x\sqrt{1-x^2}}.
$$


直接微分得 T[P_q]=R_q。由体积稿的算子身份，或直接积分分部，得到

$$
\xi_q=\int_0^1P_q(x)\,dx,\qquad
\int_0^1P_q\mathcal A[Q]\,dx=\int_0^1R_qQ\,dx
\tag{1}
$$


对任意多项式 Q 成立。

端点必须核对：在 0，h_q(x)=R_q(0)x+O(x²)，故 P_q 有界；在 1，h_q 有有限极限 J_q，P_q=O((1−x)^{-1/2})。第二个分部积分边界为 aP_qQ=h_q√(1−x²)Q，两端都为零。第一个身份的额外边界为 h_q arcosh(1/x)，在 0 为 O(x log(1/x))，在 1 为 O(√(1−x))，也都为零。

虽然通常 P_q 不属于 L²(dx)，但始终

$$
P_q\in L^2(\omega^{-1}dx).
$$


事实上若 |R_q|≤R_*，则 |h_q(x)|≤R_*arcsin x≤πR_*x/2，从而

$$
\int_0^1P_q(x)^2/\omega(x)\,dx\le\pi^2R_*^2/2.
\tag{2}
$$


这修复了直接将 P_q 加到普通正 Gram 边界时的平方不可积问题。

## 4. 固定域的实际辅助数

令 g_j=A[D x^j]，0≤j<n，先记 G_n^Q=span_Q{g_0,…,g_{n−1}}，并令 G_n=span_R{g_0,…,g_{n−1}} 作为实 Hilbert 空间中的有限维闭子空间。代数核需要 K 系数时再作标量扩张。因为 A 将非零多项式次数提升 2，g_j 次数为 j+t+2，故线性独立。定义

$$
H_n=(\int_0^1g_i g_j\omega dx)_{i,j<n},\quad
u_n=(\int_0^1g_j\omega dx)_{j<n},\quad
v_n(q)=(\int_0^1U_q(x)x^jdx)_{j<n}.
$$


H_n 为正定有理矩阵，u_n∈Q^n，v_n(q)∈K^n。原因是

$$
\int_0^1x^k\omega dx
=\frac{2^{2k+1}(k!)^2}{(2k+1)!}\in\mathbb Q,
$$


而 (1) 给 ∫P_qg_jdx=∫U_qx^jdx。

定义真正的代数辅助数

$$
\boxed{\beta_n(q)=v_n(q)^T H_n^{-1}u_n\in K.}
\tag{3}
$$


它无条件属于原 K；没有把 ξ_q−β_n 错当成无条件代数数。设 Π_n 为 L²(ω dx) 到 G_n 的正交投影，则

$$
\xi_q-\beta_n(q)=\int_0^1P_q(x)(1-\Pi_n1)(x)dx,
\tag{4}
$$


所以在假定 ξ_q=0 的指定嵌入，实际 β_n 恰等于式 (4) 的负值。

### 定理 1：全嵌入收敛

对每个 N 和固定 q，β_n(q)→ξ_q。对每个实嵌入 σ，同一代数构造满足 σβ_n(q)→∫σR_q w。

证明：G_n 的并在 L²(ω dx) 稠密。若 F∈L²(ω dx) 正交于所有 A[D H]，则 B=Fω∈L¹。多项式在 C¹ 范数中的逼近、D 在区间非零，允许以任意紧支撑光滑函数测试，得到分布方程 T[B]=0。其在 (0,1) 的全部解为 B=C/[x√(1−x²)]，于是 F=C/[x√(1+x)]。这个函数在 0 附近不属于 L²(ω dx)，除非 C=0。故正交补为零。

于是 ||1−Π_n1||_ω→0。结合 (2)、(4) 的 Cauchy–Schwarz 不等式即得收敛。对 σR_q 原样证明；D、H_n、u_n 都为有理对象，故其投影始终是同一个。没有对指定周期关系本身施加 Galois 自同构。

## 5. 全阶固定维压缩

令 λ 为 Q[x] 上的线性泛函：λ(x^{2l})=0，λ(x^{2l+1})=binom(2l,l)/4^l。由

$$
\mathcal A[x^j]=(j+1)x^{j+2}-jx^j
$$


可知 λ∘A=0。最高次消元还给每个多项式的唯一分解

$$
g=g(0)+\lambda(g)x+\mathcal A[P].
\tag{5}
$$


对 P 再作有理多项式除法 P=D H+S，deg S<t。取 d=n+t+1。定义 C_d:Q[x]_{≤d}→Q^{t+2}，输出 g(0)、λ(g)、S 的 t 个系数。由 (5)，

$$
\ker C_d=G_n^{\mathbb Q},\qquad \operatorname{rank}C_d=t+2.
$$


满射性可用 1、x、A[x^j]（0≤j<t）直接验证。

以单项式基记 J_d=(∫x^{i+j}ω dx)_{0≤i,j≤d}，e=(1,0,…,0)^T，设

$$
B_d=C_dJ_d^{-1}C_d^T.
$$


B_d 是正定的 (t+2)×(t+2) 有理矩阵。投影残差 r_n=1−Π_n1 的单项式系数向量为

$$
\boxed{\mathbf r_n=J_d^{-1}C_d^TB_d^{-1}e,\qquad
\|r_n\|_\omega^2=e^TB_d^{-1}e.}
\tag{6}
$$


证明：右端满足 C_d r=e=C_d1，并位于 ker C_d 的正交补；这两个条件唯一刻画投影残差。

为了完全代数地计算 β，按 (5) 及 P=DH+S 定义

$$
\ell_q(g)=\int_0^1U_q H\,dx\in K.
$$


该泛函在 G_n 上等于 ∫P_q g dx，并且 ℓ_q(1)=0。因此

$$
\boxed{\beta_n(q)=-\ell_qJ_d^{-1}C_d^TB_d^{-1}e.}
\tag{7}
$$


实际求逆只需要固定阶 B_d。J_d^{-1} 可直接用显式 Jacobi 正交多项式的秩一和生成，不需要计算不断增大的有理逆矩阵。

## 6. 定理 2：完整 scalar 分母为线性指数成本

对每个固定 N，存在可有效确定的 C_N>0 及正整数 a_{N,n}，使所有 q∈Z^{I_N} 同时满足

$$
a_{N,n}\beta_n(q)\in\mathcal O_K,\qquad
\log a_{N,n}\le C_N n,
\qquad
\log N\mathfrak d_K(\beta_n(q))\le r C_N n.
\tag{8}
$$


这里 a_{N,n} 是完整整数清分母量，包含 B_d 行列式分子带来的全部新素数；不是只计显示矩的 LCM。

证明分四步。

第一步，A 逆的完整清分母只为指数阶。对 l≥1，(5) 中偶次单项式 x^{2l} 对应的 P 系数为

$$
[x^{2m}]P=\frac{4^{l-m}\binom{2m}{m}}{2l\binom{2l}{l}}
\quad(0\le m<l),
$$


奇次 x^{2l+1} 对应

$$
[x^{2m+1}]P=
\frac{\binom{2l}{l}}{4^{l-m}(2m+1)\binom{2m}{m}}
\quad(0\le m<l).
$$


均可代入 A 的两项递推逐项验证。令 L_m=lcm(1,…,m)。对每个素数 p，v_p binom(2l,l) 是 floor 差的和，每层为 0 或 1，因此 binom(2l,l) 整除 L_{2l}。所以 4^d L_{2d+1}² 同时清整 d 次以内的全部 A 逆系数和 λ。上述系数绝对值≤1。初等 Chebyshev 估计 log L_m=O(m) 给这一步的对数费用 O(d)。

第二步，D 是固定有理多项式。逐项除以 D 只额外产生固定整数的 O(d) 次幂，所有商与余式系数至多指数增长。因此 C_d 和从 g 到 H 的矩阵均有共同整数分母 exp(O_N(d))，且清整后所有条目绝对值为 exp(O_N(d))。

第三步，令 p_k(x)=P_k^{(-1/2,0)}(2x−1)，c_k 为其系数向量，则

$$
\int_0^1p_k^2\omega dx=(2k+1/2)^{-1},\qquad
J_d^{-1}=\sum_{k=0}^d(2k+1/2)c_kc_k^T.
$$


半整数二项式公式表明 4^k c_k 为整数向量，且 ||c_k||_1≤8^k。故 2·16^d 同时清整 J_d^{-1}，并且清整后条目为 exp(O(d))。ℓ_q 另外只需固定数域清分母量以及 L_{d+O_N(1)}；其分母与 q 无关，分子对 q 线性。

第四步，将 B_d 清为整数矩阵 M_d；其阶数 t+2 固定，条目 exp(O_N(d))。M_d 正定，所以 det M_d 是非零整数；Hadamard 给 |det M_d|≤exp(O_N(d))。Cramer 公式将所有大素数一次完整纳入 det M_d。将 (7) 中剩余共同整数分母合并，即得到 a_{N,n}≤exp(O_N(d))=exp(O_N(n))。最后 d_K(β_n) 整除 (a_{N,n})，给 (8)。证毕。

这项定理没有将原 Mellin 的 7.437563… 二次率移给新 β_n。新族的费用与误差均独立计算。

## 7. 定理 3：对所有非零有理方向的充分大阶非零性

存在 n_0(N)，使所有 n≥n_0(N) 上，Q 线性映射 q↦β_n(q) 从 Q^{I_N} 到 K 为同构。特别地，所有非零 q 都给 β_n(q)≠0；这在任何假定 ξ_q=0 下仍成立。

证明：以 b∈I_N 标记实嵌入 σ_b，令 M_n=(σ_bβ_n(e_a))_{b,a}。定理 1 给逐项极限

$$
M_n\longrightarrow
\left(\frac{D_{BW}(\zeta_N^{ab})}{\sin(2\pi b/N)}\right)_{b,a}
=\operatorname{diag}(1/\sin(2\pi b/N))R_N.
\tag{9}
$$


这里 D_BW 是 Bloch–Wigner 函数，避免与共同多项式 D 混淆。完整 regulator R_N 的奇特征谱非零。具体地，若奇特征 χ 由导子 f 的 primitive χ* 诱导，其 Fourier 值为

$$
\frac{f}{iN}\tau(\chi^*)L(2,\overline{\chi^*})
\prod_{p\mid N,\,p\nmid f}(1-p\chi^*(p))\ne0.
$$


Gauss 和、绝对收敛 Euler 乘积和各显示有限因子均非零。这是源稿 general-regulator 的全 N 定理，覆盖 imprimitive 特征。故 (9) 的极限可逆，连续性给充分大 n 的 M_n 可逆。若 β_n(q)=0 作为 K 中代数数，则其全部实嵌入为零，M_nq=0，故 q=0。

这一步没有从完整 regulator 的可逆性推断其第一行在 Q 上单射；它仅证明实际 K 值辅助映射 β_n 的单射性，使用的是 β_n=0 的合法全部代数共轭。

n_0 也可有效认证：式 (2)、(6) 给每列误差上界，||r_n||_ω 随 n 单调下降趋零；把矩阵误差与已有 regulator 最小奇异值下界 π²√3/(10N) 比较，一次严格过门槛后全部后续 n 仍可逆。

## 8. 剩余的唯一收尾任务及现有估计的精确范围

现在新族同时具有：原周期身份、固定数域、全嵌入有界性、充分大阶非零性、完整线性指数分母上界。若在每个固定假定关系 ξ_q=0 下，能对同一子列证明

$$
N\mathfrak d_K(\beta_{n_j}(q))\,
|\beta_{n_j}(q)|\prod_{\sigma\ne\mathrm{id}}|\sigma\beta_{n_j}(q)|<1,
\tag{10}
$$


即得到整数范数矛盾。使用 (8) 的充分条件，是指定误差有严格超过完整分母指数率的指数衰减；目前没有证明这个有符号估计。

现成 Cauchy–Schwarz 证书为 |ξ_q−β_n(q)|≤||P_q||_{ω^{-1}}||r_n||_ω。因为所有 g_j(0)=0，r_n(0)=1，deg r_n≤d。Jacobi 评价核满足

$$
K_d(0,0)=\sum_{k=0}^d(2k+1/2)=(d+1)(d+1/2),
$$


因此严格有

$$
\|r_n\|_\omega\ge\frac1{\sqrt{(d+1)(d+1/2)}}.
\tag{11}
$$


这只说明原样使用上述 Cauchy–Schwarz 右端，不能获得指数小的上界。它没有给实际有符号积分 (4) 的下界，也没有排除解析相消、不同外推、新边界函数或进一步 Rodrigues 滤波。

## 9. 可重放的有限核验

程序：`audit_route8_sobolev.py`，仅 Python 标准库；结果：`route8_sobolev_results.json`。当前 N=8、10、12，q=(1,−2)，逐阶至 n=32。n=1,…,4 同时构造原 n 阶 H_n 和压缩矩阵 B_d，精确验证辅助数一致、C_d r=e、残差范数一致、Jacobi 正交范数、余维泛函和 (11)。其余阶直接用固定 4 维压缩构造，所有结果为 Fraction 精确值。

例如 N=12、n=1 得

$$
\beta_1=-\frac{80223}{84208}
+\frac{240669}{336832}\sqrt3,\qquad
\|r_1\|_\omega^2=\frac{74259}{184205}.
$$


三个最终 n=32 的普通浮点诊断依次为 −0.0927335812803、−1.09779042853、0.301590675975。它们保留各自真实非零 ξ 主项，不能当成关系下的小量。浮点数不承担区间证书。

## 10. 来源与本轮推导范围

- 原体积源、T 算子、普通正 Gram 满秩边界：`research/routes/volume-transforms-20261013/REPORT_ZH.md` §§5–6。
- 全 N regulator 非退化及完整诱导特征谱：`research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md` §§1–2。
- 原同系数对归一化边界：`research/structural-period/normalization-invariant-20261003/SAME_RODRIGUES_PAIR_NORMALIZATION_INVARIANT_ZH.md`。
- 原 Mellin 同对象 Schur 及其完整费用：`research/structural-period/bezout-mellin-schur-20261003/SCHUR_QUOTIENT_CERTIFICATE_ZH.md`；没有搬用其衰减常数。

本轮新组合推导是 P_q 源、两个不同内积的交叉 Schur、固定余维投影压缩、完整 O_N(n) 清分母上界，以及利用完整 regulator 对本族证明统一充分大阶非零性。没有声明文献优先权，也未将这些结果标成猜想证明。

## 附录 A. 可以合法继续的加性端点校正

记 f_q=P_q/ω。它在 0 有解析展开，全部 Taylor 系数属于 K：若 R_q=ΣR_jx^j、P_q=Σp_jx^j，则 T[P_q]=R_q 给

$$
p_j=\frac{R_j+jp_{j-2}}{j+1},\qquad p_{-1}=p_{-2}=0,
$$


再乘 √(1−x) 的有理 Taylor 级数即可得到 f_q 的系数。

对任意固定多项式 T_q∈K[x]，假定其系数对 q 线性，定义

$$
\widehat\beta_{n,T}(q)=\beta_n(q)
+\int_0^1T_q(x)r_n(x)\omega(x)dx
=\beta_n(q)+(C_dT_q)^TB_d^{-1}e
$$


（n 足够大以包含 deg T_q）。那么

$$
\xi_q-\widehat\beta_{n,T}(q)
=\int_0^1(f_q-T_q)r_n\omega dx.
\tag{A1}
$$


这是同一个固定维矩阵内的真实加性误差校正。固定 T_q 的修正项趋零，所有嵌入仍趋向原 regulator；所以完整线性指数分母、充分大阶非零性和全嵌入有界性都保持成立。它不需要把不同阶数分母相乘，也没有将原周期移成别的周期。

最简单的选择 T_q=R_q(0)，利用 ∫r_nω=||r_n||²，得到

$$
\widehat\beta_n(q)=\beta_n(q)+R_q(0)e^TB_d^{-1}e,
\qquad
\xi_q-\widehat\beta_n(q)=\int_0^1(P_q-R_q(0)\omega)r_n dx.
\tag{A2}
$$


若让 Taylor 阶数随 n 增长，需要另证该移动修正族的收敛、非零性和全部误差；本文没有把固定阶结论自动外推。现阶段 (A1)–(A2) 是精确身份及同费用构造，尚不是强有符号衰减定理。

### 已完成的端点诊断及其范围

同一 Fraction 程序另以 n≤128 运行，完整结果保存在 `route8_sobolev_results_n128.json`，小阶直接/压缩对拍继续全部通过。N=12、q=(1,−2) 的真实周期由普通数值积分得到 ξ≈0.3011249507115135；在 n=128，ξ−β_n≈−3.0194765×10^{-5}，(ξ−β_n)/||r_n||²≈−0.4993714，而 R_q(0)=−1/2。N=8、10 的相同比值也接近各自 R_q(0)。这些数值支持优先研究 (A2) 的端点消项，但它们不是区间证书，也没有证明任何全阶首项渐近或获胜指数率。
