# 偶化 Chebyshev 辅助族：显式逆算子、moving 算术及端点 Cauchy 滤波器

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-even-arithmetic.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。承接 `notes-even-band.md` 的同一个原周期与算子。本文保存独立复核的算术证明，进一步明确全部新增素数、真实分母理想，以及不引入源 Taylor 系数的端点消去构造。有限数据与全阶定理严格区分。

## 1. 偶化对象及固定整数模型

沿用

$$
R_q(x)=\frac12\sum_a\frac{q_aU_a}{1-c_ax},\quad
y=x^2,\quad E(y)=\prod_{c_a^2\ne0\ {\rm distinct}}(1-c_a^2y).
$$


记 $h=\deg E$。取与 $E$ 相伴、在 $[0,1]$ 为正的 primitive 整系数多项式 $\overline E\in\mathbb Z[y]$，并选择固定整数 $\kappa_N\ge1$，使

$$
R_q(x)=A_q(y)+xB_q(y),\qquad
\kappa_N\overline E A_q,\ \kappa_N\overline E B_q\in\mathcal O_K[y]
\tag{1}
$$


对全部整数 $q$ 同时成立。这里

$$
A_q(y)=\frac12\sum_a\frac{q_aU_a}{1-c_a^2y},\qquad
B_q(y)=\frac12\sum_a\frac{q_aU_ac_a}{1-c_a^2y}.
$$


这些固定数据是有效可算的。例如 $h>0$ 时 $E_0=4^hE$ 为整数多项式：写 $z_a=2c_a$，它是不同非零 $z_a^2$ 对应的 $\prod(4-z_a^2y)$。$E_0A_q,E_0B_q$ 都为代数整数系数。除去 $E_0$ 的整数 content 即得到可取的 $\kappa_N$。$N=4$ 的常数情形单独取 $\kappa_N=2$ 即可。

令

$$
\mathcal A_e[Q]=yQ-2y(1-y)Q',\qquad
t_m(y)=T_m(2y-1)\in\mathbb Z[y].
$$


任何 $r\in\mathbb Q[y]$ 若满足 $r(0)=1$，且 $P=\mathcal A_e^{-1}(1-r)$ 被 $\overline E$ 整除，令 $H=P/\overline E$，则实际代数数为

$$
\beta_r(q)=\int_0^1 \overline E(x^2)R_q(x)H(x^2)\,dx\in K.
\tag{2}
$$


精确误差是 $\xi_q-\beta_r=\langle f_q^e,r\rangle_\tau$，其中
$f_q^e(y)=h_q(\sqrt y)/(2\sqrt y)$、$\tau=[y(1-y)]^{-1/2}$。本节没有改变原周期。

## 2. 全阶显式逆：只有一个 odd LCM

定义 $Q_m\in\mathbb Q[y]$ 为唯一满足

$$
\mathcal A_e[Q_m]=t_m-(-1)^m.
$$


令 $S_j=1+2\sum_{k=1}^jt_k$、$S_0=1$。则

$$
\boxed{Q_m=2\sum_{j=0}^{m-1}\frac{(-1)^{m-1-j}}{2j+1}S_j,\qquad
Q_m+Q_{m+1}=\frac{2S_m}{2m+1}.}
\tag{3}
$$


**独立证明。** $S_j(y)=U_{2j}(\sqrt y)$。Chebyshev 的微分身份
$(1-x^2)U_k'(x)=xU_k(x)-(k+1)T_{k+1}(x)$ 与
$T_{2j}+T_{2j+2}=2xT_{2j+1}$ 给

$$
\mathcal A_e[S_j]=\frac{2j+1}{2}(t_j+t_{j+1}).
$$


从 $Q_0=0$ 出发，(3) 的递推遂给所需的算子身份；次数和零常数项像空间保证唯一性。

记

$$
O_m=\operatorname{lcm}(1,3,\ldots,2m-1),\quad O_0=1.
$$


由 (3)，$O_mQ_m\in\mathbb Z[y]$。没有 $4^m$ 的必需清分母，也没有阶乘费用。并且所有次数 $\le d$ 的 Chebyshev 展开同时只需 $O_d$。

### Gauss 引理在这里实际节省什么

若 $cP\in\mathbb Z[y]$ 且 $\overline E\mid P$，primitive 性和 Gauss 引理给

$$
c(P/\overline E)\in\mathbb Z[y].
\tag{4}
$$


因此，已经清整且已经确知整除的 $P$ 在求商时，不再支付 $\overline E$ 首项系数的次数为 $d$ 的幂。这不同于对任意多项式做余式计算；固定维约束矩阵里出现的外点分母仍必须完整计费。

对任意已求得的 $r$，令 $c_r$ 为同时清整 $r$、$P=\mathcal A_e^{-1}(1-r)$ 系数的最小整数。由 (4)，它同时清整 $H$。若 $d=\deg r$，完整基础 scalar 可取

$$
\boxed{A_r=\kappa_Nc_rL_{2d+1}.}
\tag{5}
$$


固定宽度频带的约束矩阵阶数为 $h+1$。它的条目共同清分母与清整后高度为 $\exp(O_N(d))$，Cramer 公式把全部新素数纳入同一个固定阶整数行列式，故 $\log c_r=O_N(d)$。这个论证不把未清整行列式的实增长率误当成其分子的增长率。

## 3. N=12：二阶行列式及全部大素数来源完全显式

此时 $K=\mathbb Q(\sqrt3)$、$\overline E=4-3y$、$\kappa_N=1$。设

$$
q_m=Q_m(4/3),\qquad D_m=3^{2m+1}-1.
$$


由 $t_j(4/3)=(3^j+3^{-j})/2$ 和 (3)，

$$
q_m=\sum_{j=0}^{m-1}\frac{(-1)^{m-1-j}(3^{j+1}-3^{-j})}{2j+1},
\qquad
q_m+q_{m+1}=\frac{D_m}{(2m+1)3^m}=:\ell_m>0.
\tag{6}
$$


因此

$$
r_m=a_mt_m+b_mt_{m+1},\qquad
a_m=\frac{(-1)^mq_{m+1}}{\ell_m},\quad
b_m=-\frac{(-1)^mq_m}{\ell_m}
\tag{7}
$$


在每个 $m\ge1$ 都合法，$r_m(0)=1$，且
$P_m=-a_mQ_m-b_mQ_{m+1}$ 被 $4-3y$ 整除。$a_m-b_m=(-1)^m$。

代入 (3) 可进一步消掉一次重复 odd LCM：

$$
\boxed{P_m=(-1)^m\left\{\frac{2\cdot3^mq_m}{D_m}S_m-Q_m\right\}.}
\tag{8}
$$


$O_m3^mq_m\in\mathbb Z$ 且 $O_mQ_m\in\mathbb Z[y]$，所以

$$
O_mD_mr_m,\ O_mD_mP_m,\ O_mD_m\frac{P_m}{4-3y}\in\mathbb Z[y].
\tag{9}
$$


最后一项严格使用 (4)。因此对全部整数方向，完整基础清整量可以取

$$
\boxed{A_m^{(12)}=D_mO_mL_{2m}.}
\tag{10}
$$


这里 $H_m=P_m/(4-3y)$ 的次数至多 $m-1$，而
$\overline E(x^2)R_{e_1}(x)=2+\sqrt3x$、
$\overline E(x^2)R_{e_5}(x)=2-\sqrt3x$，所以最高普通积分分母只到 $2m$。所有不来自显示 LCM 的新素数都来自明确的 $D_m$；没有漏掉任何二阶归一化的分子素数。

由 $\log L_u\sim u$，

$$
\limsup_m\frac{\log A_m^{(12)}}m\le2\log3+4.
\tag{11}
$$


这是完整 scalar 上界，尚不是实际分母理想率。

## 4. 偶化后两个 moving 源的完整系数分母

本节独立审核 `notes-even-band.md` 的算术接口。写

$$
f_q^e(y)=\text{在0解析的部分}+\sqrt y\sum_{j\ge0}u_j(q)y^j,
$$


$$
f_q^e(y)=\frac{J_q}{2\sqrt y}+\sqrt{1-y}\sum_{j\ge0}v_j(q)(1-y)^j.
$$


由 (1) 有两个特别适合计费的生成式：

$$
\sum_{j\ge0}u_jy^j
=\frac1{4y}\int_0^y\frac{B_q(z)}{\sqrt{1-z}}dz,
\tag{12}
$$


$$
\sum_{j\ge0}v_jz^j
=-\frac1{2\sqrt{1-z}}\int_0^1
\left\{\frac{A_q(1-zu^2)}{\sqrt{1-zu^2}}+B_q(1-zu^2)\right\}du.
\tag{13}
$$


这同时核对首项 $u_0=R_q'(0)/4$、$v_0=-R_q(1)/2$。

令 $a_i=\overline E(i)\in\mathbb Z_{>0}$、$c_i=\operatorname{lcm}(a_i,4)$。对任意 $M\ge0$，以下量是统一清整前 $M+1$ 项的完整整数：

$$
\boxed{\mathcal U_M=4\kappa_Na_0c_0^ML_{M+1},\qquad
\mathcal V_M=2\kappa_Na_1c_1^ML_{2M+1}.}
\tag{14}
$$


**证明。** 在中心 $i$，(1) 的有理递推使 $A_q,B_q$ 的第 $k$ 项由 $\kappa_Na_i^{k+1}$ 清整。平方根逆的第 $l$ 项由 $4^l$ 清整。在总次数 $j$ 的卷积中，$a_i^{k+1}4^{j-k}$ 整除 $a_ic_i^j$，所以不需要独立相乘两个最大次幂。(12) 再除以 $4(j+1)$；(13) 再除以 $2(2k+1)$。得到 (14)。

所有嵌入的 $|u_j|+|v_j|\le C_N\|q\|_1\rho_N^{-j}$ 由固定有理源在两个复邻域内的 Cauchy 估计给出。于是 $M=O(m)$ 时，清整前后全部多项式系数的对数高度均为 $O_N(m)+\log\max(1,\|q\|_1)$。这里没有隐藏一个固定 $M$ 的常数。

### 一个更小的共同矩 LCM

令 $\mu_k=\int_0^1y^k(1-y)^{-1/2}dy$。有

$$
\mu_k=\frac{2^{2k+1}(k!)^2}{(2k+1)!},\qquad
\operatorname{den}(\mu_k)\mid L_{2k+1}.
\tag{15}
$$


证明：对奇素数 $p$，分母的赋值是
$\sum_{j\ge1}(\lfloor(2k+1)/p^j\rfloor-2\lfloor k/p^j\rfloor)$，每一项只能为 $0$ 或 $1$，所以不超过 $\lfloor\log_p(2k+1)\rfloor$；$2$ 在分子足够多。另一种矩为 $2/(2k+1)$，显然也由同一 LCM 清整。前稿使用的平方 LCM 是合法粗界，(15) 给出了本构造可用的改进。

令 $U_M(y)=\sum_{j\le M}u_jy^j$、$V_M(y)=\sum_{j\le M}v_j(1-y)^j$。若 $c_r$ 如第 2 节，$d=\deg r$，则实际 moving 辅助数

$$
\widetilde\beta_r=\beta_r
+\int_0^1\frac{U_Mr}{\sqrt{1-y}}dy
+\int_0^1\frac{V_Mr}{\sqrt y}dy
$$


由如下完整 scalar 清整：

$$
\boxed{\widetilde A_{r,M}
=c_r\operatorname{lcm}(\mathcal U_M,\mathcal V_M)L_{2(d+M)+1}.}
\tag{16}
$$


两个源 clearer 都包含 $\kappa_N$，所以 (16) 也清整基础项 (2)。两种校正使用同一个新的矩 LCM，不应重复付两次。$r$ 的归一化行列式所有新素数完整包含在 $c_r$ 中。

特别地，$N=12$ 可取

$$
\operatorname{lcm}(\mathcal U_M,\mathcal V_M)
\mid16\cdot4^M L_{2M+1},
$$


从而对 (7) 可取

$$
\widetilde A_{m,M}^{(12)}
=16\cdot4^M D_mO_m L_{2M+1}L_{2(m+M)+3}.
\tag{17}
$$


相对于 (10)，当 $M/m\to\varepsilon>0$ 时，(17) 的新增 scalar 对数率不超过

$$
\varepsilon(\log4+4).
\tag{18}
$$


全部嵌入极限和最终同构需使用 `notes-even-band.md` 已证明的同一 moving 源误差界；这里没有靠未局部化 Taylor 多项式在实区间上有界来推极限。

## 5. 真实分母理想：Q(√3) 的完全可执行公式

令 $\beta=A+B\sqrt3$，令 $H$ 为 $A,B$ 的最小共同正分母，写 $a=HA,b=HB\in\mathbb Z$。则 $\gcd(a,b,H)=1$，且

$$
\boxed{N\mathfrak d_K(\beta)
=\frac{H^2}{\gcd(H,a^2-3b^2)}.}
\tag{19}
$$


**证明。** $\mathcal O_K=\mathbb Z[\sqrt3]$。理想 $(H,a+b\sqrt3)$ 作为整数格由
$(H,0),(0,H),(a,b),(3b,a)$ 生成。它的指数是全部二阶子式的最大公因数，即

$$
\gcd(H^2,Ha,Hb,a^2-3b^2)=\gcd(H,a^2-3b^2).
$$


真实分母理想是 $(H)/(H,a+b\sqrt3)$，取范数得到 (19)。不需要分解任何大整数，也不需要将 scalar 分母错误地当成理想范数。

虽然 $D_m$ 的非 $2,3$ 素因子在 $\mathbb Q(\sqrt3)$ 分裂，因为
$(3^{m+1})^2\equiv3\pmod{D_m}$，分裂本身不证明 (19) 有约消。必须检查同一个辅助数的分子是否落入某个分裂素理想。

现有精确检查显示：基础偶带在 $m=16,32$ 的实际 scalar $\log H/m$ 分别为约 $5.587137574,5.729992992$。对 $q=(1,-2)$，真实 $\log N\mathfrak d/m$ 为约 $11.024406693,11.379831316$。$q=e_1$ 的相应值为约 $11.013965812,11.459985984$。这两阶没有 $D_m$ 引发的指数规模理想抵扣；这些数据不是无限阶下界。

## 6. 不加入源 Taylor 系数的 Cauchy 端点滤波器

这里改造 $r$ 自身，使其对前若干半整数项配对为零。取整数 $m\ge1$、$M\ge0$，令

$$
k_j=m+2j\quad(0\le j\le M),\quad x_j=k_j^2,
\quad t_l=(l+1/2)^2\quad(0\le l<M),
$$


$$
\boxed{a_j=(-1)^m
\frac{\prod_{l=0}^{M-1}(x_j-t_l)}{\prod_{i\ne j}(x_j-x_i)},\qquad
\rho_{m,M}(y)=\sum_{j=0}^Ma_jt_{k_j}(y).}
\tag{20}
$$


由于整数平方不会等于半整数平方，公式总是合法。比较无穷远的部分分式

$$
\sum_{j=0}^M\frac{a_j}{z-x_j}
=(-1)^m\frac{\prod_{l<M}(z-t_l)}{\prod_{j\le M}(z-x_j)}
\tag{21}
$$


得 $\sum a_j=(-1)^m$，因此 $\rho_{m,M}(0)=1$；并且对 $l<M$，
$\sum_j a_j/(x_j-t_l)=0$。频率同奇偶还给
$\rho_{m,M}(1-y)=(-1)^m\rho_{m,M}(y)$。

半权矩有显式有理式

$$
\int_0^1\frac{y^h}{\sqrt{1-y}}t_k(y)dy
=\frac{(-1)^{k+h+1}(2h+1)!}
{2^{2h+1}\prod_{l=0}^h(k^2-(l+1/2)^2)}.
\tag{22}
$$


它可由 $y=(1+\cos\theta)/2$ 后的有限三角展开直接积分，或对 $h$ 作递推证明。(21)、(22) 遂给精确消去

$$
\boxed{\int_0^1\rho_{m,M}(y)y^{h-1/2}dy
=\int_0^1\rho_{m,M}(y)(1-y)^{h-1/2}dy=0
\quad(0\le h<M).}
\tag{23}
$$


若 $m>M+1/2$，第一项存活矩还完全可算：

$$
\boxed{\int_0^1\rho_{m,M}(y)y^{M-1/2}dy
=\frac{(-1)^{m+M+1}(2M+1)!}
{2^{2M+1}\prod_{j=0}^M((m+2j)^2-(M+1/2)^2)}.}
\tag{24}
$$


另一端纯幂矩 $\int\rho_{m,M}(1-y)^{M-1/2}dy$ 为 (24) 的 $(-1)^m$ 倍，其符号为 $(-1)^{M+1}$。必须与多项式半权矩区分：$J_M=\int\rho_{m,M}y^M/\sqrt{1-y}\,dy$ 恒等于上述显示正量的负值。因为前 $M$ 个矩为零，展开 $(1-y)^M$ 才能推出 (24)，其中不能漏掉 $(-1)^M$。这是实际带符号配对，不能用系数绝对值和替换后再声称保留同样的消去。

### 6.1 无高阶行列式、无阶乘清分母的完整系数证书

对所有 $j$，下列整数共同清整 (20)：

$$
\boxed{C_{m,M}=64^M(2M+1)\binom{m+2M}{2M+1}.}
\tag{25}
$$


$M=0$ 时也可直接取 $C_{m,0}=1$。证明的关键是不能把分母中的每个阶乘独立计费。

事实上，分子为 $(2M)!\binom{m+2j+M-1/2}{2M}$，分母可按平方差展开，于是

$$
a_j=(-1)^{m+M-j}
\frac{(m+2j)\binom{2M}{M}\binom Mj
\binom{m+2j+M-1/2}{2M}}
{4^M(m+j+M)\binom{m+j+M-1}{M}}.
$$


令 $D_0=\binom{m+2M}{2M+1}$、
$d_j=(m+j+M)\binom{m+j+M-1}{M}$。直接约阶乘得

$$
\frac{D_0}{d_j}
=\frac{\binom{m+j-1}{j}\binom{m+2M}{M-j}}
{(2M+1)\binom{2M}{M}\binom Mj}.
$$


这恰好取消 $a_j$ 分子中的两个整数二项式。半整数二项式由 $4^{2M}$ 清整，另有显示的 $4^M$，从而得到 (25)。

若 $M/m\to\varepsilon>0$，(25) 的系数算术率完全可计算；当 $\varepsilon\downarrow0$，

$$
\frac{\log C_{m,M}}m
=2\varepsilon\log(1/\varepsilon)+O(\varepsilon)+o(1).
\tag{26}
$$


这里没有从 $L_{m+2M}$ 额外引入一个不随 $\varepsilon$ 消失的基线费用。系数的一个简单全阶上界是

$$
\sum_j|a_j|
\le \frac1{M!}\left\{\frac{(m+3M+1/2)^2}{2m}\right\}^{M}
\quad(M\ge1),
\tag{27}
$$


由乘积式逐项下界平方差分母得到。因 $T_k(2y-1)$ 的系数绝对值和至多 $6^k$，(25)、(27) 同时给滤波器所有清整后单项式系数的 $\exp(O(m+M))$ 高度。

### 6.2 加回固定 D 约束：同一个实际对象的完整清整接口

每个 $\rho$ 已满足归一化和 (23)。任选 $h+1$ 个不同起点，令
$\rho^{(u)}=\rho_{m_u,M}$，并由 (3) 精确计算
$P^{(u)}=\mathcal A_e^{-1}(\rho^{(u)}-1)$。建立 $(h+1)\times(h+1)$ 有理矩阵：第一行为 $1$，其余行为 $P^{(u)}$ 模 $\overline E$ 的余式系数。若它可逆，解

$$
\sum_u\lambda_u=1,\qquad
\overline E\mid\sum_u\lambda_uP^{(u)}.
\tag{28}
$$


于是 $r=\sum\lambda_u\rho^{(u)}$ 仍保留 (23)，且
$P=-\sum\lambda_uP^{(u)}$ 满足第 1 节的原周期接口。

清整过程必须包括三件事：(25) 的全部系数分母、(3) 的 odd LCM，以及 (28) 的**实际固定阶整数行列式**。令 $c_r$ 为这些有理计算后同时清整 $r,P$ 的确切公共分母，或者使用 Cramer 公式给出的完整倍数，则 (4)、(5) 立即给原域 scalar 证书。$\log c_r=O_N(m+M)$，包含 (28) 的全部新素数；没有把第一项存活矩的显式分母偷换为完整辅助数分母。

现有精确数据使用 $N=12$、起点 $m,m+2$：$(m,M)=(16,4),(32,8)$ 的最终次数分别为 $26,50$；实际 scalar $\log H/m$ 分别约 $9.031315372,9.557450632$，方向 $(1,-2)$ 的真实理想率分别约 $17.866662356,19.114901264$。这些值只归属于这个实际混合对象。

结构稿另外研究起点 $m,m+1$ 的异奇偶混合；每个单独滤波器都满足两端 (23)，所以混合不会破坏消项。若已证明两项外点逆像异号，则两混合权重在 $(0,1)$。这与已有数据是不同对象，本文不挪用前述实测率。无论选择哪两个起点，(28) 的完整固定阶清整接口均适用。

## 7. Catalan 双层素数消去可迁移的准确范围

已独立阅读 `external-catalan/foundations.tex`、`odd-primes.tex`。其中的两层方法先分析原矩阵列在乘 $p^2$ 后的剩余类，再用保留列的 $p$ 倍消去中央列的 $p$ 层；全部列变换及其逆都在局部整数环中，最后经 Cauchy–Binet 转移到整数滤波后的行列式。这个局部模技术可以用于一个新矩阵的显示小素数，但不能自动消除求逆带来的新分母。

对原 Gram 族或固定带族，最终辅助数具有形式 $w_q^TB^{-1}e$。在一个不整除显示清分母的素理想处，若 $v(\det B)=1$，则模该素理想 $B$ 的核为一维；对对称 $B$，有 $\operatorname{adj}(B)=cuu^T$ 模该素理想，$c\ne0$。于是这一新负赋值消失，当且仅当

$$
(w_q^Tu)(u^Te)=0
\tag{29}
$$


在剩余域成立。只有提出并证明 (29) 或更高层的对应约消，才能删除相应行列式素数。基变换、SVD 或只保留同对象绝对值上界的归一化不能改变实际 $w_q^TB^{-1}e$ 的分母。

对非对称的固定带约束矩阵，分别取右核向量 $u$、左核向量 $v$，则 $\operatorname{adj}(B)=cuv^T$，相应判据是 $(w_q^Tu)(v^Te)=0$。不能把对称 Gram 的同一个核向量直接用于非对称频带矩阵。

本轮实际进展是把不可见的原 Gram 新素数先降到较小固定带矩阵，并在 $N=12$ 的基础偶带中进一步明确为 $3^{2m+1}-1$。端点滤波器则用显式有理 Cauchy 权重替代随 $M$ 增长的泛用逆矩阵。两者都给可核对的算术对象；仍须对同一个最终辅助数证明足够强的完整 signed 源误差，或证明其真实分母有足够的实际抵扣。

## 8. 精确实现与复核范围

`audit_route8_even_band.py` / `route8_even_band_results.json` 核对 (3)、(6)—(10)、Gauss 商、两种半权矩、(19)，只使用 $m=16,32$。

`audit_route8_endpoint_filter.py` / `route8_endpoint_filter_results.json` 核对 (20)—(25)、全部前 $M$ 个两端矩消去、实际二阶 D 约束以及清整后的原域辅助数，只使用 $(16,4),(32,8)$。

另外 `audit_route8_band.py` 保存前一个 Jacobi 固定带的相应两阶检查，不能将其次数或费率与本文件的偶化族混用。所有程序使用 Python 标准库有理数；没有测试任何假设为零的周期方向，也没有把有限实验当作无限阶范数矛盾。
