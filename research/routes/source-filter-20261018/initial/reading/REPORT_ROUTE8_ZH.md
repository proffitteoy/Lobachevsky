# 线路 8：体积源、固定域 Schur–Jacobi 与完整范数预算

> 阅读维护：2026-10-20。来源：[逐字节原件](../REPORT_ROUTE8_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。核对基线：proffitteoy/Lobachevsky，提交 c1415b65b05e3f5e670587fd0ad5226419b377ad。

**结论状态：本次工作没有完成一般 Milnor–Lobachevsky 猜想 B 的证明。** 已完成的结果是一组覆盖每个固定 N 的实际代数辅助数及完整证明：原数域不扩大、全嵌入收敛、完整清分母成本为线性指数、对全部非零有理方向统一充分大阶非零。还得到一种保持这些性质的加性端点校正。未完成的是同一辅助数在假定关系下足够强的有符号误差估计。

本文给出线路 8 的主推导和准确结论。详细证明在 notes-arithmetic.md；终点闭式与双类型校正在 notes-endpoint.md；独立圆分加性构造在 notes-volume.md；其全共轭费用在 norm_budget_route8.md；结构核查及补充在 notes-structural.md。没有向远端仓库提交这些文件，也没有宣称文献优先权。

## 1. 选择的实际组合

本次采用的主组合为：从体积路线提取原周期的有理核，用交叉 Schur 配对构造固定数域辅助数，再用 Jacobi 投影的固定余维压缩支付完整分母，最后由完整 regulator 证明辅助数最终非零。

这是真正改变辅助对象的组合。没有给原 Mellin 商乘上一个体积整数后沿用旧预算，也没有把旧 Mellin 的二次解析率移给新的数域和矩阵。

| 性质 | 固定域主构造 β_n | 加性圆分补充构造 B_{n,p} |
|---|---|---|
| 覆盖范围 | 每个固定 N≥3 | 偶 N≥4、二幂节点数、合法素数 |
| 实际环境域 | 固定 K=Q(ζ_N+ζ_N⁻¹) | L=Q(ζ_{2nNp})⁺，次数随 n,p 变 |
| 原关系的作用 | ξ_q=0 时 β_n 等于有符号误差的负值 | Ξ_q=0 时各节点统一接近 1 |
| 完整有限处 | 存在 log a_{N,n}=O_N(n) 的整数清分母 | 各节点以及 B 已为代数整数 |
| 非零性 | 对所有充分大 n、全部 q≠0 统一成立 | 明确阈值和固定阶首项均可证明 |
| 全共轭 | 全部共轭收敛，因而对固定 q 有界 | 当前一般高度界过大 |
| 尚缺 | 足以闭合完整范数的真实误差率 | 保留节点相消的全共轭联合乘积界 |

两列不能互换最优估计。下面先完整说明固定域主构造。

## 2. 将目标周期转成有理核

固定 N≥3，令

$$
I_N=\{a:0<a<N/2,\ (a,N)=1\},\quad
r=\varphi(N)/2,\quad K=\mathbb Q(\zeta_N+\zeta_N^{-1}).
$$


设 q∈Z^{I_N}，并定义

$$
\begin{aligned}
\phi_a&=2\pi a/N,&
s&=\sin(2\pi/N),\\
c_a&=\cos\phi_a,&
U_a&=\sin\phi_a/s\in K,\\
\Xi_q&=\sum_aq_a\Lambda(\pi a/N),&
\xi_q&=2\Xi_q/s.
\end{aligned}
$$


U_a 属于 K，因为它是 cos(2π/N) 的整数 Chebyshev 多项式。设

$$
R_q(x)=\frac12\sum_a\frac{q_aU_a}{1-c_ax},
\qquad
w(x)=\frac{\operatorname{arcosh}(1/x)}{\sqrt{1-x^2}}.
$$


基线体积稿 §§5–6 的精确身份给出

$$
\xi_q=\int_0^1R_q(x)w(x)\,dx.
\tag{1}
$$


取全部 primitive 角度的共同分母

$$
D(x)=\prod_{a\in I_N}(1-c_ax)\in\mathbb Q[x],
\qquad U_q(x)=D(x)R_q(x)\in K[x].
$$


D 有理是因为其根由实圆分嵌入置换；在 [0,1] 上各因子都正，故 D 没有区间零点。记 t=deg D。通常 t=r；N=4 时 c_1=0，t=0，后续构造仍然适用。

定义两个不同用途的算子：

$$
\mathcal T[P]=x(1-x^2)P'+(1-2x^2)P,\qquad
\mathcal A[Q]=x^2Q-x(1-x^2)Q'.
$$


A 是 T 相对于 dx 的形式伴随。随后使用的正投影权不是这个伴随的定义权；不改变 A。

令

$$
h_q(x)=\int_0^x\frac{R_q(t)}{\sqrt{1-t^2}}\,dt,\qquad
P_q(x)=\frac{h_q(x)}{x\sqrt{1-x^2}}.
$$


直接微分和分部积分得到

$$
\mathcal T[P_q]=R_q,\qquad
\xi_q=\int_0^1P_q\,dx,\qquad
\int_0^1P_q\mathcal A[Q]\,dx=\int_0^1R_qQ\,dx.
\tag{2}
$$


这些分部积分没有漏掉端点：P_q 在 0 有界，在 1 为 O((1−x)⁻¹ᐟ²)；边界项 h_q√(1−x²)Q 与 h_q arcosh(1/x) 在两端都趋零。

令

$$
\omega(x)=(1-x)^{-1/2},\qquad f_q=P_q/\omega.
$$


P_q 通常不属于普通 L²(dx)，但 f_q 属于 L²(ω dx)。若 |R_q|≤R_*，则

$$
\|f_q\|_\omega^2
=\int_0^1P_q(x)^2/\omega(x)\,dx
\le \pi^2R_*^2/2.
\tag{3}
$$


## 3. 实际固定域辅助数与全嵌入收敛

取

$$
g_j=\mathcal A[Dx^j]\quad(0\le j<n),\qquad
G_n=\operatorname{span}_{\mathbb R}\{g_0,\ldots,g_{n-1}\}.
$$


由于 A 将非零多项式次数提升 2，这些 g_j 线性独立。定义

$$
\begin{aligned}
(H_n)_{ij}&=\int_0^1g_ig_j\omega\,dx,\\
(u_n)_j&=\int_0^1g_j\omega\,dx,\\
(v_n(q))_j&=\int_0^1U_q(x)x^j\,dx.
\end{aligned}
$$


H_n 正定。所有矩

$$
\int_0^1x^k\omega\,dx=\frac{2^{2k+1}(k!)^2}{(2k+1)!}
$$


均为有理数，所以 H_n、u_n 有理，v_n(q)∈Kⁿ。定义

$$
\boxed{\beta_n(q)=v_n(q)^TH_n^{-1}u_n\in K.}
\tag{4}
$$


令 Π_n 为到 G_n 的 L²(ω dx) 正交投影，r_n=1−Π_n1。由 (2)，

$$
\boxed{\xi_q-\beta_n(q)
=\int_0^1P_q(x)r_n(x)\,dx
=\langle f_q,r_n\rangle_\omega.}
\tag{5}
$$


注意 v_n 的解释是 ∫P_qg_j dx；不是 ∫P_qg_jω dx。这个区别保证辅助数确实为代数数并且 (5) 保留原周期。

### 定理 A：对全部实嵌入收敛

对每个固定 N、q，β_n(q)→ξ_q；对每个实嵌入 σ，也有

$$
\sigma\beta_n(q)\longrightarrow \int_0^1\sigma(R_q)(x)w(x)\,dx.
\tag{6}
$$


证明的关键是 G_n 的并稠密。若 F∈L²(ω dx) 正交于全部 A[DH]，则 B=Fω∈L¹。多项式的 C¹ 逼近及 D≠0 允许测试所有紧支撑光滑函数，从而在 (0,1) 的分布意义下 T[B]=0。这个方程的全部解为

$$
B=\frac C{x\sqrt{1-x^2}},\qquad
F=\frac C{x\sqrt{1+x}}.
$$


除 C=0 外，该 F 在原点不平方可积。所以正交补为零，||r_n||_ω→0。结合 (3)、(5) 证明收敛。

所有嵌入都使用同一有理 D、H_n、u_n，因此对 σR_q 原样论证即可。这里没有对未知周期零关系施加 Galois 自同构。

## 4. 真正的求逆维数固定

有精确算子公式

$$
\mathcal A[x^j]=(j+1)x^{j+2}-jx^j.
$$


定义有理泛函 λ(x²ˡ)=0、λ(x²ˡ⁺¹)=binom(2l,l)/4ˡ。逐项消元证明每个多项式唯一写为

$$
g=g(0)+\lambda(g)x+\mathcal A[P].
\tag{7}
$$


再除以固定 D，写 P=DH+S、deg S<t。取 d=n+t+1，用 C_d 记录 g(0)、λ(g)、余式 S 的 t 个系数。它是从 Q[x]≤d 到 Q^{t+2} 的满秩映射，且

$$
\ker C_d=\operatorname{span}_{\mathbb Q}\{g_0,\ldots,g_{n-1}\}.
$$


设 J_d 是权 ω 的 d 次单项式矩阵，e=(1,0,…,0)^T，并记

$$
\mathcal B_d=C_dJ_d^{-1}C_d^T.
$$


这个正定矩阵的阶数永远是 t+2。投影残差有明确表达式

$$
\boxed{
\mathbf r_n=J_d^{-1}C_d^T\mathcal B_d^{-1}e,\qquad
\|r_n\|_\omega^2=e^T\mathcal B_d^{-1}e.
}
\tag{8}
$$


因为右端满足 C_dr=e=C_d1，并属于 ker C_d 的正交补，恰好是投影残差。

按 (7) 定义 ℓ_q(g)=∫U_qH dx。它在 G_n 上等于 ∫P_qg dx，并且 ℓ_q(1)=0，因此

$$
\boxed{\beta_n(q)
=-\ell_qJ_d^{-1}C_d^T\mathcal B_d^{-1}e.}
\tag{9}
$$


J_d⁻¹ 可由显式 Jacobi 多项式的秩一和生成。这个压缩不是丢掉一个大行列式的分母，而是同一个实际辅助数的准确恒等式。

## 5. 完整线性指数分母定理

### 定理 B

存在可有效确定的常数 A_N>0 及正整数 a_{N,n}，与整数方向 q 无关，使

$$
a_{N,n}\beta_n(q)\in\mathcal O_K,\qquad
\log a_{N,n}\le A_N n,\qquad
\log N\mathfrak d_K(\beta_n(q))\le rA_N n.
\tag{10}
$$


所有新素数均包括在 a_{N,n} 中。

证明如下。记 L_m=lcm(1,…,m)。A 的逆在 (7) 的偶、奇单项式上的系数分别为

$$
\begin{aligned}
[x^{2m}]P_{2l}
&=\frac{4^{l-m}\binom{2m}{m}}{2l\binom{2l}{l}},\\
[x^{2m+1}]P_{2l+1}
&=\frac{\binom{2l}{l}}
{4^{l-m}(2m+1)\binom{2m}{m}},
\qquad 0\le m<l.
\end{aligned}
$$


中央二项式整除 L_{2l}：对每个素数，Legendre 公式的每层 floor 差只能为 0 或 1。所以 4ᵈL²_{2d+1} 同时清整所有所需逆系数及 λ，其对数费用为 O(d)。

除以固定有理多项式 D 只增加固定整数的 O(d) 次幂，并产生至多指数增长的系数。因此 C_d 及 ℓ_q 的共同分母、清整后系数都是 exp(O_N(d))。

令 p_k=P_k^{(-1/2,0)}(2x−1)，c_k 为系数向量。Jacobi 正交性给

$$
J_d^{-1}=\sum_{k=0}^d(2k+1/2)c_kc_k^T.
$$


半整数二项式公式给 4ᵏc_k 为整数向量、||c_k||₁≤8ᵏ。所以 2·16ᵈ 同时清整 J_d⁻¹，清整后条目亦为指数阶。

最后，把固定阶的 B_d 清为整数矩阵 M_d。其条目为 exp(O_N(d))，det M_d 是非零整数，Hadamard 给 |det M_d|≤exp(O_N(d))。Cramer 公式把 det M_d 中的全部新素数完整计入。合并 (9) 的共同分母即得 (10)。

这个证明没有只清显示矩的分母；行列式分子里的所有大素数已经纳入最后一步。

## 6. 对全部有理方向统一最终非零

### 定理 C

存在 n₀(N)，使所有 n≥n₀(N) 时，

$$
q\longmapsto\beta_n(q)
$$


都是 Q^{I_N}→K 的 Q 线性同构。

令 M_n=(σ_bβ_n(e_a))_{b,a∈I_N}。根据定理 A，

$$
M_n\longrightarrow
\left(
\frac{D_{\rm BW}(\zeta_N^{ab})}{\sin(2\pi b/N)}
\right)_{b,a}.
\tag{11}
$$


基线一般 regulator 稿证明完整矩阵 R_N=(D_BW(ζ_N^{ab})) 非退化，包括非本原特征。若 χ 为模 N 的奇特征，由导子 f 的 primitive χ* 诱导，其完整 Fourier 值为

$$
\frac f{iN}\tau(\chi^*)L(2,\overline{\chi^*})
\prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p))\ne0.
$$


Gauss 和、绝对收敛 Euler 乘积及所有有限因子都非零。因此 (11) 的极限可逆，故所有充分大 n 的 M_n 都可逆。β_n(q)=0 是 K 内的代数等式，可以合法取全部共轭，于是 M_nq=0 迫使 q=0。

**这没有证明完整 regulator 的第一行在 Q 上单射。** 用到的单射性是实际代数辅助数 β_n 的单射性；未知的 ξ_q=0 从未被当成代数等式共轭。

## 7. 同一个矩阵中的合法加性校正

令 T_q∈K[x] 是任意固定多项式，其系数对 q 线性。对足够大的 n，定义

$$
\widehat\beta_{n,T}(q)
=\beta_n(q)+(C_dT_q)^T\mathcal B_d^{-1}e.
$$


由 (8) 得精确误差身份

$$
\xi_q-\widehat\beta_{n,T}(q)
=\int_0^1(f_q-T_q)r_n\omega\,dx.
\tag{12}
$$


固定 T_q 的修正项趋零；其分母仍在同一个固定阶 Cramer 表达式内。因此定理 A、B、C 对这个固定校正也成立。

特别地，T_q=R_q(0) 给

$$
\widehat\beta_n(q)=\beta_n(q)+R_q(0)e^T\mathcal B_d^{-1}e.
\tag{13}
$$


f_q 在原点解析，Taylor 系数全为 K 中元素。因而 (12) 可以消去任意固定个数的代数端点项。若校正阶数随 n 增长，必须重新证明收敛、非零性和完整预算；固定阶定理没有自动覆盖这个量词。

### 7.1 终点闭式与另一类合法加性校正

通过 t=sin u 和 tan(u/2) 两次换元，得到

$$
J_q:=h_q(1)=\frac{\pi}{2Ns}\sum_aq_a(N-2a).
$$


令 y=√(1−x)，则在 y=0 附近，

$$
f_q(1-y^2)
=\frac{J_q}{(1-y^2)\sqrt{2-y^2}}
+\sum_{j\ge0}b_j(q)y^{2j+1},
\quad b_j(q)\in K.
$$


前两项准确为 b_0=−R_q(1)、b_1=(R_q′(1)−4R_q(1))/3。全部半整数系数的生成式和反正切分支核对在 notes-endpoint.md。

所以还可用普通多项式矩加入第二类修正：

$$
\widetilde\beta_{n;T,V}
=\beta_n+\int_0^1T_qr_n\omega\,dx+\int_0^1V_qr_n\,dx\in K.
$$


其误差精确为

$$
\xi_q-\widetilde\beta_{n;T,V}
=\int_0^1(f_q-T_q-\sqrt{1-x}V_q)r_n\omega\,dx.
$$


固定次数的 V_q=Σ_{j=0}^M b_j(q)(1−x)^j 消去前 M+1 个终点半整数项；再取 T_q 为校正后源在 0 的有限 Taylor 多项式，可以同时处理两端。所有定理 A、B、C 对每个固定校正继续成立，完整分母常数允许依赖所选固定校正。

最简单的新增终点修正是 −R_q(1)∫r_n dx。由于
R_q(1)=(2s)⁻¹Σq_a cot(πa/N)≠0，对每个非零有理方向，它确实消去一个非零平方根项。这里使用的是已知余切无关性，不能将其结论移给原体积值。

未知关系 ξ_q=0 目前没有推出 Σq_a(N−2a)=0。因此 J_q 的闭式只提供准确边界数据。以上仍然是固定阶消项定理，尚未证明随 n 增长的修正能产生获胜指数率。

## 8. 整数范数目前停在哪一条数学不等式

固定 q≠0，并假设原关系 ξ_q=0。由定理 C，β_n(q) 在所有充分大 n 都非零。真实分母理想满足

$$
1\le
N\mathfrak d_K(\beta_n(q))
\prod_{\sigma:K\hookrightarrow\mathbb R}|\sigma\beta_n(q)|.
\tag{14}
$$


定理 A 已使其余共轭对固定 q 一致有界。令 C_N=rA_N，则一个充分收尾条件是：存在 ε>0 和同一无限子列使

$$
|\xi_q-\beta_{n_j}(q)|
\le\exp(-(C_N+\varepsilon)n_j).
\tag{15}
$$


(15) 目前没有证明。校正族需要的是同一形式、作用于其自身的误差和清分母量。

现成 Cauchy–Schwarz 给 |ξ_q−β_n(q)|≤||f_q||_ω||r_n||_ω。因为所有 g_j(0)=0，r_n(0)=1，而 Jacobi 端点评价核恰为

$$
K_d(0,0)=(d+1)(d+1/2),
$$


所以严格有

$$
\|r_n\|_\omega^2\ge\frac1{(d+1)(d+1/2)}.
\tag{16}
$$


因此原样使用这个 Cauchy–Schwarz 右端，不能提供 (15)。这不是实际有符号误差的下界，也不排除 (12) 中的强相消或真实分母的额外节省。

所以本次已经完成一般辅助定理，但没有完成一般猜想。以“β_n≠0 且 β_n→0”作为矛盾会漏掉增长分母；以完整 regulator 可逆推出指定周期非零会漏掉单嵌入问题。

## 9. 圆分体积路线的另一个真实组合成果

对偶 N≥4，n=2ˢ，沿用基线位移节点 a_r=α_p(r/(2n)) 和整数求积权 w_r。整体换号使 S=Σa q_a≤0；对基线允许的奇素数 p，各节点本身已经同时整化。

令 k=2n、D_k=lcm(1,…,k)，

$$
T_k(X)=\sum_{j=1}^k(-1)^{j+1}(X-1)^j/j,\qquad
B_{n,p}=D_k\sum_rw_rT_k(a_r).
\tag{17}
$$


全部 B_{n,p} 为 L=Q(ζ_{2nNp})⁺ 中代数整数。原求积权在这里成为加法系数，避免了直接把巨大整数权当成单位指数。

记 A=Σa|q_a|、R=Σ|w_r|。关系 Ξ_q=0 给出与 n 无关的节点估计

$$
|\log a_r|\le 4A/(3p),\qquad |a_r-1|\le2A/p\quad(p\ge4A).
$$


于是

$$
|B_{n,p}|\le D_kR
\left[
\frac{32Ap}{3n(4p^2)^n}
+\frac{2(2A)^{2n+1}}{(2n+1)p^{2n+1}}
\right]=:U_{n,p}.
\tag{18}
$$


notes-volume.md 给出允许 n 增长的显式非零阈值，并独立证明固定阶首项

$$
B_{n,p}=D_kc_nE_np^{1-2n}+O_{N,q,n}(p^{-2n-1}),
$$


其中 E_n<0，

$$
c_n=\frac{(\pi/N)^{2n-1}}{n(2n-1)!}
\sum_a a^{2n}q_a\cot^{(2n-2)}(\pi a/N)\ne0.
$$


其非零性共轭的是余切导数的实际代数表达式；没有共轭原体积关系。

环境次数准确为 d=nφ(N)(p−1)。设 H=A(p log4+log2)、H_k=Σ_{j=1}^k1/j、C=D_kRH_k2ᵏ。完整高度核算给

$$
\prod_{\sigma\ne{\rm id}}|\sigma B|
\le C^{d-1}\exp(kdnH).
\tag{19}
$$


虽然权质量 R 的成本已从 R 降为 log R，(18)、(19) 得到的显示证书

$$
\mathcal Q_{n,p}=U_{n,p}C^{d-1}\exp(kdnH)
$$


可以严格证明对所有允许参数均大于 1。证明见 norm_budget_route8.md，涵盖环境域次数、全部节点高度和每个实共轭。

这是对该上界的限制。若继续本辅助族，所需真实目标是

$$
U_{n,p}\prod_{\sigma\ne{\rm id}}
\left|D_k\sum_rw_rT_k(\sigma a_r)\right|<1,
$$


保留同一个共轭内不同节点之间的有符号消去。当前没有证明该式。

## 10. 为什么没有采用最直观的乘法拼接

若 b∈K 非零、α∈O_K 非零，则逐有限素理想有精确公式

$$
\mathfrak d(\alpha b)=
\mathfrak d(b)/\gcd(\mathfrak d(b),(\alpha)).
$$


若只是将旧各嵌入界 E_σ 乘实际 |σα|，新的完整证书与旧证书之比恰为

$$
\frac{|N\alpha|}
{N\gcd(\mathfrak d(b),(\alpha))}\ge1.
$$


单位给等号；扩域先把旧证书提升到扩张次数，再适用同一结论。对整量相加，则 d(b+α)=d(b)。因此这类拼接不能自动用体积整性换来原 Mellin 商的净算术收益。

(12) 与 (17) 是实际加法身份，所以没有落入这个简单乘法限制；但它们仍需要自己的全预算证明。

## 11. 已完成核验的范围

所有一般结论由上述证明及详细附录承担；有限实验核对实现。

- audit_route8_sobolev.py：纯 Python 标准库 Fraction。N=8、10、12，n=1,…,4 精确对拍原 Gram 与固定维压缩。之后至 n=128 使用同一压缩公式；结果均通过约束、残差等式、Jacobi 范数及端点核检查。
- root_sobolev_review.json：主代理独立重跑 n≤4 的结果。
- verify_route8.py：六组精确求积权、二十四组参数下三百零八个节点与可能有限素数处赋值、两个实际圆分环的整性和实性实例、一个准确实域整数范数、九组非区间首项诊断。
- N=4、n=2、p=3、q=(−1)、k=4 的实际圆分辅助数，其绝对实环境范数为 498520023198091014240661307137。这个方向的原周期非零，不能把该例当成假定关系下的范数实验。
- 高精度 Decimal 和普通浮点诊断没有被当成严格区间证书。任何被测试的整数方向都没有被冒充为未知的零关系。

可重放命令：

    python audit_route8_sobolev.py --max-n 4 --output replay_sobolev.json
    python verify_route8.py --output replay_cyclotomic.json

扩大到 n=128 会增加精确有理运算时间，但不改变一般证明的逻辑。

## 12. 来源、范围与最终数学状态

源提交：

https://github.com/proffitteoy/Lobachevsky/commit/c1415b65b05e3f5e670587fd0ad5226419b377ad

关键原始输入：

- research/routes/volume-transforms-20261013/REPORT_ZH.md，原体积身份、位移求积、尾项符号及有限处单位关系。
- research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md，全部诱导奇特征谱及完整 regulator 非退化。
- research/structural-period/ACTIVE_PROOF_MAP_ZH.md 与 docs/research-main-direction-action.md，当前证明状态。
- proof/MAIN.md，正式主线的原量词与整数范数判据。

本轮推导没有借用未落实的 Source continuation word，也没有把对某一特殊 L 值的算术 holonomy 结果外推为全部 N。

**已证终点：** 对一般固定 N 的新代数辅助族，完整 O_N(n) 清分母、全嵌入收敛、统一最终非零，以及保持这些性质的固定加性校正。

**尚未证明：** 假定原关系成立时，误差与完整分母之间足以产生 (14) 矛盾的定量不等式。因此目标维数等式仍未由本报告证明。

