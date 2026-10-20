# Cauchy 偶滤波器的奇素数两层退款与最终标量接口

日期：2026-10-18。对象与 `notes-filter-analysis.md`、
`notes-filter-integrality.md`、`notes-general-filter.md` 一致。
本文证明完整求和及逆算子之间的一项全阶约消，不使用新增有限扫描。
结论首先作用于实际多项式逆像；最终外点归一化及普通积分的费用另行保留。

## 1. 对象、记号与完整结论

令 \(m\ge1,M\ge0,d=m+2M\)，

\[
k_j=m+2j,\quad x_j=k_j^2,\quad t_l=(l+\tfrac12)^2,
\]

\[
a_j=(-1)^m\frac{\prod_{l<M}(x_j-t_l)}
 {\prod_{i\ne j}(x_j-x_i)},\qquad
\rho_{m,M}(y)=\sum_{j=0}^{M}a_jT_{k_j}(2y-1).
\tag{1}
\]

设

\[
\mathcal A_e[Q]=yQ-2y(1-y)Q',\qquad
P_{m,M}=\mathcal A_e^{-1}(\rho_{m,M}-1).
\tag{2}
\]

\(\rho(0)=1\)，所以逆像唯一存在，次数至多 \(d-1\)。此处 \(P_{m,M}\)
是尚未满足外点整除的原始逆像；最终与原周期配对的 \(P\) 使用其凸组合的负值。

记

\[
L_u=\operatorname{lcm}(1,\ldots,u),\quad
O_u=\operatorname{odd}(L_u),\quad
e_p(u)=\max\{a\ge0:p^a\le u\}.
\]

取任意公共最高频上界 \(D\ge m+2M\)。当 \(M\ge1\)，定义

\[
\boxed{
B_{D,M}=2^{2M-1}O_{2D-1}
\prod_{\substack{p\text{ 奇素数},\ p\le D\\
 p\le2M\ \text{或}\ p^2\le2D-1}}
p^{e_p(D)}.
}
\tag{3}
\]

当 \(M=0\)，直接取 \(B_{D,0}=O_{2D-1}\)。则对所有最高频不超过 \(D\)、
共享同一个 \(M\) 的滤波器，有

\[
\boxed{B_{D,M}\rho_{m,M},\quad B_{D,M}P_{m,M}
\in\mathbb Z[y].}
\tag{4}
\]

因此式 (3) 可以同时清整一般 \(N\) 外点修复中所有 \(h+1\) 个原始逆像，
不需要把各起点的清整量相乘。

令 \(\psi_o(u)=\log O_u\)，\(\theta(u)=\sum_{p\le u}\log p\)。当 M≥1 时，有完全显式的上界

\[
\boxed{
\log B_{D,M}\le(2M-1)\log2+\psi_o(2D-1)
 +\theta(2M)+\lfloor\sqrt{2D-1}\rfloor\log D.
}
\tag{5}
\]

由素数定理，若 \(M/m\to\varepsilon>0\)、\(D=m+2M+O(1)\)，则

\[
\limsup\frac{\log B_{D,M}}m
\le 2+(6+2\log2)\varepsilon.
\tag{6}
\]

更一般地，\(D=n+\eta_NM+O_N(1)\) 时，式 (6) 的右侧替换为

\[
2+\bigl(2\eta_N+2+2\log2\bigr)\varepsilon,
\qquad M/n\to\varepsilon.
\tag{7}
\]

相较于分别支付 Cauchy 权重与逆算子的证书，这消除了原始逆像费用中
\(2\varepsilon\log(1/\varepsilon)\) 的附加项。式 (6)、(7) 不是最终辅助数
的分母理想上界；后者仍包含外点归一化和最终积分。

## 2. 逆算子本身的一层奇 LCM

对每个 \(1\le k\le D\)，递推直接给

\[
\mathcal A_e^{-1}(y^k)
=\sum_{j=0}^{k-1}
\frac{2^{k-1-j}(k-1)!/j!}
 {\prod_{r=j+1}^{k}(2r-1)}y^j.
\tag{8}
\]

所有分母都是奇数。对一个奇素数幂 \(p^a\)，分母区间有 \(k-j\) 个数，
其 \(p^a\) 倍数个数不超过 \(\lceil(k-j)/p^a\rceil\)。分子中连续区间
\(j+1,\ldots,k-1\) 的倍数个数至少为 \(\lfloor(k-j-1)/p^a\rfloor\)。
两者之差不超过 (1)。因此每个系数在 \(p\) 处的负赋值至多
\(e_p(2k-1)\)，得到

\[
\boxed{O_{2D-1}\,\mathcal A_e^{-1}
 \bigl(\{g\in\mathbb Z[y]:g(0)=0,\ \deg g\le D\}\bigr)
 \subseteq\mathbb Z[y]_{\le D-1}.}
\tag{9}
\]

尤其当 \(p^2>2D-1\) 时，逆算子对 \(p\)-整系数输入至多引入一层 \(p^{-1}\)。
在 (2) 处它是有限次数自由模之间的可逆整映射，因最高次三角对角元
\(2j+1\) 全为单位。

## 3. 大奇素数处：Cauchy 层与逆算子层不相乘

**局部退款定理。** 若 \(p\) 为奇素数，满足

\[
p>2M,\qquad p^2>2d-1,
\tag{10}
\]

则

\[
p\rho_{m,M}\in\mathbb Z_p[y],\qquad
\boxed{pP_{m,M}\in\mathbb Z_p[y].}
\tag{11}
\]

这里没有预先假定 \(p\) 不除 Cauchy 权重的分母；结论正是覆盖这些素数。

### 3.1 平方节点只能发生不交配对碰撞

因 \(p>2M\)，\(k_i-k_j=2(i-j)\) 在 \(i\ne j\) 时模 \(p\) 非零。
所以 \(x_i\equiv x_j\pmod p\) 只能来自

\[
m+i+j=\ell p,\quad
k_i=\ell p-r,\quad k_j=\ell p+r,\quad r=j-i\in\{1,\ldots,M\}.
\tag{12}
\]

各 \(m+i+j\) 位于长度小于 \(2M<p\) 的区间，所以所有碰撞共享同一个 \(\ell\)。
每个节点至多与另一个节点碰撞，故碰撞对不交。又因 \(m+i+j<d<p^2\)，
平方差 \(x_i-x_j\) 的 \(p\)-赋值恰为 (1)。

于是每个 \(a_j\) 至多有一层 \(p^{-1}\)，且每个碰撞对满足

\[
pa_i\equiv-pa_j\pmod p.
\tag{13}
\]

证明 (13) 时，两项的分子在模 \(p\) 下相等，其余平方差因子也相等；
唯一的碰撞因子方向相反。如果分子也被 \(p\) 整除，两边同时为零，
不会破坏结论。这正是 (10) 只需 \(p>2M\)、不必要求 \(p>4M\) 的原因。

### 3.2 Chebyshev 差的精确剩余类

令 \(z=2y-1\)。整数恒等式及其模 \(p\) 退化为

\[
T_{\ell p+r}(z)-T_{\ell p-r}(z)
=2(z^2-1)U_{\ell p-1}(z)U_{r-1}(z),
\tag{14}
\]

\[
U_{\ell p-1}(z)=U_{p-1}(z)U_{\ell-1}(T_p(z)),\quad
T_p(z)\equiv z^p,\quad
U_{p-1}(z)\equiv(z^2-1)^{(p-1)/2}\pmod p.
\tag{15}
\]

式 (14) 来自正弦乘积公式，因此是多项式恒等式；式 (15) 也可在 Laurent
参数 \(z=(u+u^{-1})/2\) 中由 Frobenius 直接验证。

把 (13)—(15) 代入完整和，得到

\[
p\rho_{m,M}(y)\equiv
y^{a}(1-y)^a F(y^p)L(y)\pmod p,
\quad a=(p+1)/2,
\tag{16}
\]

其中 \(F(Y)=U_{\ell-1}(2Y-1)\)，常数因子已吸收入 \(L\)，而
\(\deg L\le r_*-1\le M-1\)，\(r_*\) 是最大碰撞距离。没有碰撞时右端直接取零。

### 3.3 剩余类落在逆算子的模像中

写 \(b=(p-1)/2\)。因为 \(F(y^p)'=0\) 在特征 \(p\) 中成立，直接微分得

\[
\mathcal A_e\bigl[y^a(1-y)^bF(y^p)S(y)\bigr]
\equiv-y^a(1-y)^{b+1}F(y^p)\bigl(S+2yS'\bigr)\pmod p.
\tag{17}
\]

在次数至多 \(M-1\) 的多项式上，映射 \(S\mapsto S+2yS'\) 的对角元
\(1,3,\ldots,2M-1\) 都在模 \(p\) 下可逆。故可唯一选择
\(S\) 使 \(S+2yS'=-L\)。式 (17) 遂给出 (16) 的多项式预像。

这个预像的次数没有越界：其次数至多

\[
p+p(\ell-1)+(r_*-1)=\ell p+r_*-1\le d-1.
\tag{18}
\]

选择该模预像的 \(p\)-整系数提升 \(V\)。由 \(\rho(0)=1\)，

\[
W=\frac{p(\rho-1)-\mathcal A_e V}{p}
\in\{g\in\mathbb Z_p[y]:g(0)=0,\ \deg g\le d\}.
\]

于是

\[
P_{m,M}=\frac Vp+\mathcal A_e^{-1}W.
\tag{19}
\]

由 (9)、(10)，右侧两项都在 \(p^{-1}\mathbb Z_p[y]\) 中，证明 (11)。
这是一项发生在同一个实际 \(P_{m,M}\) 中的两层约消，不是将不同辅助对象的费用相减。

## 4. 合并全部有限处；没有隐藏小素数或新素数

`notes-filter-integrality.md` 已证明

\[
2^{2M-1}O_d\rho_{m,M}\in\mathbb Z[y]\quad(M\ge1),
\tag{20}
\]

并证明实际二进制最小分母指数位于
\(2M-s_2(M)\) 与 \(2M-1\) 之间。式 (9) 在 (2) 处不增加成本。

对一个奇素数，(9)、(20) 的普适负赋值上界是
\(e_p(D)+e_p(2D-1)\)。若 \(p>2M\) 且 \(p^2>2D-1\)，局部定理将它改进为
\(e_p(2D-1)=1\)。若 \(p>2D-1\)，两个原始步骤都在 \(p\) 处整。
逐素数合并，恰得 (3)、(4)。

为证明 (5)，把 (3) 的额外奇素数乘积拆成两部分。对
\(p>\sqrt{2D-1}\)，有 \(e_p(D)=1\)，这些额外素数必须满足 \(p\le2M\)，
贡献至多 \(\theta(2M)\)。其余每个素数贡献
\(e_p(D)\log p\le\log D\)，总数至多 \(\lfloor\sqrt{2D-1}\rfloor\)。
这给出 (5)，并证明所有小素数的额外对数成本是
\(O(M)+O(\sqrt D\log D)\)，不是把固定 \(M\) 的常数外推。

## 5. 固定外点修复的完整标量：保留实际行列式

设 \(\bar E\in\mathbb Z[y]\) 为固定 primitive 多项式，次数 \(h\ge1\)，
首项系数为 \(e_h\ne0\)。取 \(h+1\) 个原始逆像 \(P_u\)，最高频均不超过 \(D\)，
令

\[
V_u=B_{D,M}P_u\in\mathbb Z[y].
\]

例如 \(T=|e_h|^D\) 就共同清整所有 \(V_u\) 模 \(\bar E\) 的有理余式。
建立整数矩阵 \(C\)：第一行全为 \(1\)，其余 \(h\) 行是
\(T\operatorname{rem}_{\bar E}V_u\) 的系数。若 \(\delta=\det C\ne0\)，
令 \(\lambda=C^{-1}(1,0,\ldots,0)^T\)。于是

\[
\sum_u\lambda_u=1,\quad
P=-\sum_u\lambda_uP_u,\quad \bar E\mid P,
\]

且

\[
\boxed{B_{D,M}|\delta|\,P\in\mathbb Z[y],\qquad
B_{D,M}|\delta|\,P/\bar E\in\mathbb Z[y].}
\tag{21}
\]

第二个结论使用 primitive 多项式的 Gauss 引理，不再支付一次长除法的首项系数幂。

一般 \(N\) 的正凸可逆性由 `notes-general-filter.md` 中已证明的带宽选择提供。
式 (21) 则将该结构结果连接到同一个实际整数标量，不丢弃 \(\delta\) 的任何新素数。

设 \(R_q(x)=[C_q(x^2)+xD_q(x^2)]/\bar E(x^2)\)，固定整数 \(\kappa_N\)
使 \(\kappa_N C_q,\kappa_ND_q\in\mathcal O_K[y]\) 对全部整 \(q\) 成立。
令 \(s_N\) 为这两个分子的次数公共上界。则

\[
\boxed{
\kappa_N B_{D,M}|\delta|L_{2(D+s_N+1)}\,
\beta(q)\in\mathcal O_K,
\quad
\beta(q)=\int_0^1 R_q(x)P(x^2)\,dx.
}
\tag{22}
\]

显示的 LCM 是一个方便的共同上界；使用实际乘积次数可立即缩小。
在所有嵌入中，Chebyshev 系数、固定次数余式、Cramer 余子式以及 (22) 的
清整后系数均具有 \(\exp(O_N(D+M))\) 高度。这里 \(N\) 固定，\(M/D\) 有界；
可直接用已证明的滤波器 \(\ell^1\) 界、\(\|T_k(2y-1)\|_1<6^k\)
及式 (3)、(5) 算出常数。这个高度结论包含实际整数行列式，未将其替换为
一个只有旧素数的 LCM。

## 6. N=12 的最终二阶公式：可取最大公因子而不能跳过它

现在 \(\bar E=4-3y\)、\(s=4/3\)，取起点 \(m,m+1\)，共享 \(M\)。
设 \(D=m+2M+1\)、\(n=D-1\)，\(P_i=P_{m+i,M}\)、\(v_i=P_i(s)\)，

\[
\Delta=v_1-v_0,
\qquad
P=\frac{v_0P_1-v_1P_0}{\Delta}.
\tag{23}
\]

对于 \(m>M+1/2\)，全根定理给两 \(v_i\) 异号，因此 \(\Delta\ne0\)，
并且 (23) 对应正凸权重。定义

\[
B=B_{D,M},\quad V_i=BP_i\in\mathbb Z[y],\quad
z_i=3^nV_i(4/3)\in\mathbb Z,
\]

\[
g=\gcd(z_0,z_1)>0,\quad z_i^*=z_i/g,\quad
\Delta^*=z_1^*-z_0^*,\quad
W=z_0^*V_1-z_1^*V_0\in\mathbb Z[y].
\]

则严格地

\[
P=\frac{W}{B\Delta^*},\qquad
\bar E\mid W\text{ 在 }\mathbb Z[y]\text{ 中}.
\tag{24}
\]

令 \(c(W)\) 为 \(W\) 所有整数系数的非负最大公因子。实际多项式的最小
正整数清分母为

\[
\boxed{
H_P=\frac{B|\Delta^*|}
 {\gcd(B|\Delta^*|,c(W))}.
}
\tag{25}
\]

因 \(4-3y\) primitive，\(P/(4-3y)\) 的最小整数系数清分母也恰为 \(H_P\)。
这同时保留并精确定位了跨行列式的 content 约消。

写 \(H=P/(4-3y)\)，最终实际代数数为

\[
\boxed{
\beta(q_1,q_5)=2(q_1+q_5)\int_0^1H(x^2)dx
+\sqrt3(q_1-q_5)\int_0^1xH(x^2)dx.
}
\tag{26}
\]

因为 \(\deg H\le n-1\)，\(H_PL_{2n}\) 同时清整 (26) 的两个有理系数。
此后的真实 scalar 分母仍可能约小，且真实分母理想应使用

\[
N\mathfrak d((a+b\sqrt3)/H_0)
=\frac{H_0^2}{\gcd(H_0,a^2-3b^2)},
\quad\gcd(a,b,H_0)=1.
\tag{27}
\]

式 (25)—(27) 是同一个最终对象的完整接口；不能以单个 \(\rho\) 或 \(P_i\)
的清整量代替它。

## 7. 外点新素数能否继续退款：准确的剩余同余

以下给出一个必要且充分的一层判据，说明还需要证明哪一项新的算术恒等式。
它不声称不存在更多约消。

在 \(N=12\) 的记号下，做有理多项式除法

\[
P_i=(4-3y)H_i+v_i.
\]

定义两个已经代数化的行

\[
\gamma_i(q)=\int_0^1
[2(q_1+q_5)+\sqrt3(q_1-q_5)x]H_i(x^2)\,dx.
\]

原始 \(\int R_qP_i\) 还含对数边界，不能称为代数数；但行列式使两个边界
精确相消，因此

\[
\boxed{\beta(q)=\frac{v_0\gamma_1(q)-v_1\gamma_0(q)}{v_1-v_0}.}
\tag{28}
\]

取有理素数 \(p>2n\)、\(p\nmid3B\)，并假设

\[
v_p(v_1-v_0)=1,\qquad v_p(v_0)=0.
\tag{29}
\]

这些范围保证 \(P_i,v_i,H_i,\gamma_i\) 在 \(p\) 处整，所有普通积分的显示
分母也为单位。对任意 \(\mathfrak p\mid p\)，式 (28) 的该层分母被消去，
当且仅当

\[
\boxed{\gamma_1(q)-\gamma_0(q)\equiv0\pmod{\mathfrak p}.}
\tag{30}
\]

证明只需将分子模 \(\mathfrak p\) 化为
\(v_0(\gamma_1-\gamma_0)\)，并使用 \(v_0\) 为单位。

更具体地，设

\[
J_0=\int_0^1(H_1-H_0)(x^2)dx,\qquad
J_1=\int_0^1x(H_1-H_0)(x^2)dx.
\]

则 (30) 正是

\[
2(q_1+q_5)J_0+\sqrt3(q_1-q_5)J_1\equiv0\pmod{\mathfrak p}.
\tag{31}
\]

对所有整数方向同时成立的方向无关退款，要求 \(J_0\equiv J_1\equiv0\pmod p\)。
对一个固定 \(q\)，若

\[
4(q_1+q_5)^2J_0^2-3(q_1-q_5)^2J_1^2\not\equiv0\pmod p,
\tag{32}
\]

则 (31) 在 \(p\) 上方每个素理想处都失败，该 \(p\) 没有分母理想退款。
当 \(p\) 分裂时，一边成立而另一边不成立仍是可能的；必须由 (27) 或
等价的局部判据计算，不能由“素数分裂”本身推出退款。

现有半权矩消去针对的是 \(\rho\) 的端点配对。
要删除外点归一化的新素数，须进一步将它变成 (31) 或更高 \(p\)-层的
实际同余。本文没有证明该步骤。已经证明的全阶正向结果是 (11)：
在原始逆像中，几乎所有奇素数的 Cauchy 层与逆算子层确实只支付一次；
完整标量 (22) 和精确二阶公式 (25)—(32) 保留了后续全部费用。
