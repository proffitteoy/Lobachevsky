# 原 source 到实际 B 配对：反射相邻关系、无损共振降阶与规范有限部积分

维护阅读版（2026-10-06）。[冻结原稿](REPORT_ZH.md)、[原包说明](README.md)、[统一接入收据](../b-pairing-evaluation-20261006/INTAKE_REPLAY.json)及[恢复运行布局](../../../history/docs/source-three-intake-2026-10-06.md#replay-layout)分别提供正文、来源与复算证据。原包的相对命令须先在项目外恢复布局。

本稿在保持原驱动、初值、高三矩和标量的条件下消去 $\xi=2/3$ 共振块，给出完整 canonical B 行的确定路径有限部积分。滤后 source 常数 $(1/3,1/2)$ 继续保留。维护者从原 Pearson 更新重建耦合、复算290项精确检查及 $d=2,8$ 配对核；本稿本身没有评价全局运输。

以下保留原提交全部数学正文与原作者的核验叙述；维护者实际重放范围以以上说明和接入收据为准。


日期：2026-10-06。继承版本固定为仓库 `995355a9c74885918bfaeea7ea8a495dbc952b1f` 及上一轮完整 source 返回包。本轮读取了该固定提交的实际 full-source 方程与齐次 adjoint 规范，没有改动远端。

**本轮未证明一般 Milnor–Lobachevsky 猜想，也未证明 N=12 的完整有理线性无关性。** 下述推导未经外部独立审定，不声明文献优先权。本轮没有数值或区间评价最终的完整 B 配对积分。

本轮得到三项结果：

1. 对全部原参数，给出 ξ 与 1−ξ 的精确有理 Euler 关系，包含实际参数导数与原点常数。对原 q 配对后，得到不含未知连接常数的实际合并驱动。
2. 将上一轮 ξ=2/3 的 Gamma/对数共振块，借助有理微分滤波从驱动表示中移除；原高三矩序列、原初值和原目标标量严格保持。滤波后的耦合没有增加 k=−1/3 极点，原 Taylor 前缀分母最多额外乘固定整数6。
3. 对完整目标的实际半部 E v_a(q)，将规范 B 行写成一个确定路径上的有限部积分。所有 moment 积分常数由纯半整数规范确定；1/16 端最多减去 m 个显式类型的反项，B 端积分收敛。该式接到完整标量，并非只作用于 raw source。但积分的非零性、整数换叶词和 CDT 正预算仍未完成。


<a id="input"></a>

## 1. 对象与坐标

全文使用 x=16z、θ=x d/dx。原正实 source 规范为

$$
\mathcal S_{\xi,d}(x)=S_{\xi,d}(x/16)=\sum_{k\ge0}h_{\xi,d}(k)x^k,
\qquad \mathcal T_{\xi,d}=\partial_\xi\mathcal S_{\xi,d}.
$$

h 是上一轮的实际 Gamma 插值；对非负整数 k，直接使用有限乘积也可定义它。取同一组原 stem，不绕原点；在 x=1 的正向局部反射记为 T，E=(I−T)/2。记 J_ξ=E𝒮_ξ、J'_ξ=E𝒯_ξ。它们在 x=1 都是 (1−x)^β 乘全纯函数，β=2d−3/2；参数导数不产生 log(1−x)，因为 β 与 ξ 无关。

原高三矩转移记为 A_d(k)、B_d(k,ξ)=(B_v,B_t)，其第二列乘对局部参数的导数，不对原 c_q(r) 求导。改用 x 后，一步转移的右边整体多一个1/16；以下对 B 的代数变换始终在原 z-系数矩阵上作，最后在微分方程中明确保留1/16。

所有原方向和 d 固定。没有将指定实周期关系送到其他嵌入，也没有将 Gamma 常数假定为代数数。


<a id="reflection"></a>

## 2. 所有原参数的反射相邻关系

定义有理函数

$$
\mathscr R_\xi(s)=
\left(\frac{\xi}{1-\xi}\right)^5
\left(\frac{s+1-\xi}{s+\xi}\right)^6
\frac{s+\xi/2}{s+(1-\xi)/2}.
\tag{2.1}
$$

**命题 1。** 对 0<ξ<1、任意原固定 d，原系数满足

$$
h_{1-\xi,d}(k)=\mathscr R_\xi(k)h_{\xi,d}(k),\qquad k\ge0.
\tag{2.2}
$$

证明可以完全使用有理函数。实际相邻系数比为

$$
\tau_\xi(s)=
\frac{\prod_{i=2}^5(4s+i)}{16(s+1)^{12}}
\left(\frac{s+1}{s+2}\right)^{2d}
\frac{((s+1)^2-\xi^2)^6}
{((2s+1)^2-\xi^2)((2s+2)^2-\xi^2)}.
$$

直接约分给 𝓡_ξ(0)=1 及
𝓡_ξ(s+1)τ_ξ(s)=τ_(1−ξ)(s)𝓡_ξ(s)，故由初值归纳得(2.2)。也可对 Gamma 插值使用一次递推和二倍公式，得到同一个亚纯 s 恒等式。

在原 Taylor 规范中，(2.2) 等价于

$$
\mathcal S_{1-\xi}=\mathscr R_\xi(\theta)\mathcal S_\xi,
\qquad
\mathcal T_{1-\xi}=-\partial_\xi\mathscr R_\xi(\theta)\mathcal S_\xi
-\mathscr R_\xi(\theta)\mathcal T_\xi.
\tag{2.3}
$$

式中 𝓡 的参数导数始终指 ∂ξ。第二式左边是对局部参数 η=1−ξ 的导数；链式法则的负号不可删去。𝓡_ξ(0)=1 且其 ξ 导数为0，所以常数项 (1,0) 被准确送到 (1,0)。矩阵形式的反射再做一次恰为恒等。

### 2.1 返回芽的积分规范

将(2.3)的分母清掉，得到实际微分恒等式，它与解析继续交换。恢复有理 Euler 运算时，使用 x=1 的纯半整数规范。对 (θ+α)^(-j) 定义

$$
\mathcal I_{\alpha,j}f(x)=
\frac{x^{-\alpha}}{(j-1)!}
\int_1^x \bigl(\log(x/t)\bigr)^{j-1}t^{\alpha-1}f(t)\,dt.
\tag{2.4}
$$

对这里的 J 及 J'，积分在1端收敛。其局部解纯半整数；任意两种这样的解相差的 Euler 核在1点全纯、T作用为+1，故差必须为零。将 𝓡 作完整部分分式后应用(2.4)，就得到同一返回芽的(2.3)。在合流参数 ξ=1/3，先合并完整有理函数，再作参数导数，避免分开的部分分式产生伪极点。

(2.4)不能直接用于一个在1端不可积的高阶微分右端。应当先作有理函数的部分分式；其真分式部分作用于原 J，或先积分后微分。高三矩的高阶微分右端将在第4节单独作有限部处理。

### 2.2 接回原 q 的合并驱动

原 c_q(M−r)=−c_q(r)。对 ξ=r/M<1/2，原两条 source 驱动合并为

$$
\widehat B_\xi(s)
= B_d(s,\xi)-B_d(s,1-\xi)
\begin{pmatrix}\mathscr R_\xi(s)&0\\-\mathscr R'_\xi(s)&-\mathscr R_\xi(s)\end{pmatrix}.
\tag{2.5}
$$

即

$$
\begin{aligned}
\widehat B_v&=B_v(\xi)-\mathscr R_\xi B_v(1-\xi)
+\mathscr R'_\xi B_t(1-\xi),\\
\widehat B_t&=B_t(\xi)+\mathscr R_\xi B_t(1-\xi).
\end{aligned}
$$

然后对 r<M/2 乘 c_q(r) 求和；偶 M 的中心权为0。这是原 source 规范的精确合并，没有丢弃 Euler 逆运算或原系数费用。该关系本身不被登记为分母节省，也不声称新增的辅助 Euler 坐标免费。


<a id="resonance-filter"></a>

## 3. ξ=2/3 共振：在保持原目标下消去该块

上一轮得到的实际共振项为

$$
S_{\rm exc}=K_d x^{-1/3},\qquad
T_{\rm exc}=K_d x^{-1/3}(L_d-\tfrac12\log x),
\tag{3.1}
$$

其中 K_d≠0。它说明原 raw source 返回确有这一项；仅此事实不足以说明目标标量也必须保留它。

定义实际有理滤波

$$
\boxed{
\widetilde S=(\theta+\tfrac13)S,\qquad
\widetilde T=(\theta+\tfrac13)T+\tfrac12 S.
}
\tag{3.2}
$$

直接微分证明(3.1)在这两个输出中同时为零。无需知道 K_d、L_d 的数值，也无需减去含超越常数的项。额外的 S/2 正是对参数依赖因子 θ+ξ/2 求导产生的项。

### 3.1 这是原微分方程的商

在实际 source 方程 L_ξ=Q_ξ(θ)−xP_ξ(θ) 中，对 θ+ξ/2 作多项式除法：

$$
Q_\xi(v)=\widetilde Q_\xi(v)(v+\xi/2),\quad
P_\xi(v)=\widetilde P_\xi(v)(v+\xi/2)+r(\xi).
$$

r(ξ)=P_ξ(−ξ/2) 含 (1−3ξ/2)^6。因此在 ξ=2/3 处，r 及其一阶导数均为零，且原算子在 value/第一参数 jet 上具有精确右因子 θ+ξ/2。

于是(3.2)满足

$$
\widetilde L\widetilde S=0,\qquad
\widetilde L\widetilde T=-(\partial_\xi\widetilde L)_{2/3}\widetilde S.
\tag{3.3}
$$

在2≤d≤5的15阶 source 方程中，商方程为14阶；这是方程阶数，不宣称它已经是最小方程。一般固定 d 使用原未约消方程，完全相同的一阶 jet 因子化成立。

滤波在参数 jet 解空间的核为

$$
S=a x^{-1/3},\qquad T=x^{-1/3}(b-\tfrac a2\log x),
$$

共两维。上一轮该 value 返回的 B=原点单值轨道为14维；滤波只去掉其中非零 x^(-1/3) 方向，剩下整数11维和另外两个分数特征方向，故滤波后的 value 轨道恰为13维。该轨道陈述限定2≤d≤5。

### 3.2 核查原高三矩实际耦合

现在核查滤波是否会将成本或信息偷偷放入耦合。原 Pearson source 行来自

$$
(\phi(\xi)+\xi\phi'(\xi),\ \xi\phi(\xi)),
\qquad \phi(u)=u^4(u-(k+1))^6\psi(u).
$$

因此 value 列含 (ξ−k−1)^5，derivative 列含 (ξ−k−1)^6。在实际点 (k,ξ)=(−1/3,2/3) 附近，两个 Geronimus 分母、全部 Christoffel 补矩分母和原规范因子均正则且非零。两个源更新的三角乘积不会降低这两个消失阶。故对所有固定 d≥2，实际耦合满足

$$
B_v(k,2/3)=(k+1/3)^5b_v(k),\qquad
B_t(k,2/3)=(k+1/3)^6b_t(k),
\tag{3.4}
$$

其中 b_v,b_t 在 k=−1/3 正则。这是从原有限更新的全参数因子推导；本包还从独立 Pearson 实现生成了完整 d=2 有理矩阵，并验证每个条目的阶数恰为5、6。

令 a=k+1/3，改变耦合为

$$
\boxed{
\widetilde B=
\left(B_v/a-B_t/(2a^2),\ B_t/a\right).
}
\tag{3.5}
$$

由(3.4)，新耦合在 k=−1/3没有新极点；d=2的三个行分别有恰好4阶、5阶零。完整符号身份为

$$
\widetilde B(k)
\begin{pmatrix}a&0\\1/2&a\end{pmatrix}=B(k,2/3).
\tag{3.6}
$$

故对每个 k≥1，原驱动与新驱动完全相等。原 U_1 保持不变，原 U_k 因递推唯一性逐项保持，再由解析继续唯一性保持全部实际标量分支。

### 3.3 不能忘记常数与标量恢复

原 source 常数是(S(0),T(0))=(1,0)，新常数是(1/3,1/2)。实际截断输入必须使用

$$
\widetilde S-\tfrac13c,\qquad \widetilde T-\tfrac12c.
\tag{3.7}
$$

它们正好是原(S−c,T)经(3.2)得到的输入。c 为原固定源权，未作参数微分。程序逐项核对该常数及原驱动。

对d=2,3,4，原标量恢复直接由已有三矩给出。更高固定d用原 Pearson 恢复高矩；其所有新增 source 行继续含同一 u^4(u−k−1)^6，分母在 k=−1/3 正则。因此这些恢复行也可按(3.5)变换，原标量严格不变。M 的恢复因子全部保留。

这项结论是对完整原规范的无损重写。它不允许在旧耦合中手动删除(3.1)，然后重新任取原点积分常数。原 moment 初值、源常数和逆 Euler 规范必须一同保留。

### 3.4 实际算术收益的准确范围

如果一个整数 D_N 清掉原 S、T 前N项系数，则6D_N清掉新 S、T 前N项：新系数只是(k+1/3)s_k、(k+1/3)t_k+s_k/2。原点前缀分母至多多固定因子6，系数绝对值至多多 O(N) 因子。

(3.5)的有理约分没有增加 k=−1/3 极点，也不引入新的移动参数分母。这说明移除这个共振块不必支付 K_d 所含 Gamma 常数。其余连接系数仍可能含 Gamma/polygamma 常数；本轮未证明它们全部属于原数域。

特别地，3|M时可对原 r=2M/3 通道应用本节。N12的 r=8 也在范围内。该重写不证明最终 B 配对为零或非零，更不证明原周期无关性。


<a id="full-pairing"></a>

## 4. 完整 B 配对的规范有限部积分

这一节处理原目标高三矩扩张，不再只处理 source 商。

### 4.1 原固定算子与完整右端

沿用原

$$
Q_d(k)=k^2(k+1)^{\max(16-2d,0)}(k+2)^{2d+1}(4k+7)(4k+9)/16,
\quad P_d=Q_d A_d,
$$

$$
H=\max(21,2d+5),\qquad m=H-2d-3\ge2.
$$

在 x=16z 中，原 moment 方程为

$$
\left[Q_d(\theta-1)I-\frac{x}{16}P_d(\theta)\right]U
=\frac{x}{16}\mathcal F_q,
\quad
\mathcal F_q=\sum_r D_r(\theta)(S_r-c_r,T_r)^t,
\quad D_r=Q_d B_d(k,r/M).
\tag{4.1}
$$

D_r 的有理 Euler 部分使用原系数规范。作用E后，常数被杀掉；所有逆Euler半部由上一轮的纯半整数积分给出。其余多项式 Euler 部分直接微分。因此已知完整source返回确定了 𝓕_q^-，包含value、derivative、全部inverse-Euler状态；不能仅把J代进一个未指定积分常数的形式逆。

第2节可以合并反射参数，第3节可以在共振通道作无损降阶。两者都不改变(4.1)所对应的原 U。

### 4.2 实际齐次 adjoint 核

记 W=(U,θU,...,θ^(H−1)U)。齐次 companion 为 W'=D_hom(x)W，右端源列仅在最后三维出现：

$$
W'=D_{\rm hom}(x)W+
rac1{16}\iota_{\rm last}
\left(I-\frac{x}{16}A_\infty\right)^{-1}\mathcal F_q(x).
\tag{4.2}
$$

A∞为仓库的实际3×3矩阵。令λ为其最大实特征值，x_B=16/λ，t_B=1−x/x_B。使用仓库已经明确构造的齐次平坦伴随行

$$
\lambda_B(t_B)=t_B^m(a_0+a_1t_B+\cdots),\qquad a_0=b/(-m),\quad a_0e=1.
\tag{4.3}
$$

原 Frobenius 递推确定全部系数；沿相容的固定路径继续该行，无需指定未知周期值。定义

$$
\mathcal K_B(x)=\frac1{16}\lambda_B(x)\iota_{\rm last}
\left(I-\frac{x}{16}A_\infty\right)^{-1}.
\tag{4.4}
$$

齐次核依赖原d和路径，对M、q没有依赖。源数据仍依赖原M、q、d，算术费用没有更换。

### 4.3 积分公式与全部常数

固定从x=1到B点的路径γ：它由原1/16 stem的反向与原B stem组成，绕过另外两个saddle及0。所有源分支与伴随行都沿此同一相对路径匹配。

令 \widehat c_B(q)=\widehat\ell_B(Ev_a(q)) 为仓库规范下的实际完整配对。则

$$
\boxed{
\widehat c_B(q)=
-\frac{2\pi i}{(m-1)!}
\operatorname{FP}\int_\gamma
\mathcal K_B(x)\mathcal F_q^-(x)\,dx.
}
\tag{4.5}
$$

FP是下面完全固定的Hadamard有限部，不含可任取的常数。

证明：由平坦性与(4.2)，

$$
\frac d{dx}(\lambda_BW^-)=\mathcal K_B\mathcal F_q^-.
\tag{4.6}
$$

在x=1，moment算子ordinary。W^-由实际E产生，是纯半整数Laurent芽。λ_B在这里解析，故λ_BW^-也是纯半整数Laurent芽，其常数有限部精确为0。

在B点，完整source和Euler状态ordinary。原满系统的rank-one残数特征值为−m；给定解析source，可逐阶解出解析moment特解：零阶的残数约束可沿e方向解出，正阶矩阵nI−R均可逆。减掉它后得到齐次解。解析特解与λ_B的配对在B点趋0，故lim λ_BW^-等于齐次异常Frobenius列系数。仓库规范 \widehat\ell_B=−2πi λloc/(m−1)! 将这个系数变成(4.5)。没有删去source在B点的影响；它通过积分全部进入。

原scalar恢复对规范monodromy像的系数非零。因此(4.5)为零当且仅当对应完整半部标量的B对数坏系数为零，附带的M、u_B、d恢复因子使用原公式。这里评价的是 \ell_B(Ev_a)，不能直接将它等同于原周期行 \ell_B(v_a)。即使以后证明(4.5)非零，也仍须核对换叶与原反证链的正确方向。

### 4.4 x=1端最多m个反项

原完整闭合稿给多项式forcing次数至多H−4。源及参数导数在1端为(1−x)^β乘解析函数；其逆Euler半部具有更高半整数阶。因此

$$
\mathcal F_q^-(x)=(1-x)^{-m-1/2}A(1-x).
$$

这里 A 在原点全纯。记 t=1−x，\mathcal K_B\mathcal F_q^-=\sum_{j\ge0}a_jt^{j-m-1/2}。只需减去j=0,...,m−1项，余下为O(t^(-1/2))，可以普通积分。相应局部有限部精确为

$$
\begin{aligned}
\operatorname{FP}\int_1^{1-t_0}\mathcal K_B\mathcal F_q^-dx
={}&-\sum_{j=0}^{m-1}\frac{a_jt_0^{j-m+1/2}}{j-m+1/2}\\
&-\int_0^{t_0}\left(\mathcal K_B\mathcal F_q^--
\sum_{j=0}^{m-1}a_jt^{j-m-1/2}\right)dt.
\end{aligned}
\tag{4.7}
$$

所有分母为非零半整数，无对数积分常数。若原方向产生额外相消，实际所需反项可以更少。d=2时至多14项；原固定d≥8时至多2项。不能为了减少反项就替换原d的算术费用。

在使用第3节滤波时，source在1端降低一阶，而耦合的多项式次数同时至少降低一阶，完整forcing保持不变，故上述界继续成立。

### 4.5 B端的精确首项与收敛

写A∞的投影为Π=vw，wv=1，并采用仓库v第一坐标为1的规范。由(4.3)，a0的最后块满足a0,last v=1，所以

$$
\boxed{\mathcal K_B(x)=\frac{w}{16}t_B^{m-1}+O(t_B^m).}
\tag{4.8}
$$

𝓕_q^-在B点解析，故积分在B端普通收敛，截去t_B<δ的尾部为O(δ^m)。w是明确的三次域行：

$$
w=\frac{(g(\lambda),\ 26151808\lambda+320126058496,
\ 17177664\lambda-124453388288)}{\chi'(\lambda)},
$$

$$
g(\lambda)=\lambda^2-383142096\lambda+726017245184.
$$

本轮程序在Q[λ]/(χ)中核对wv=1、左右特征向量关系及(4.8)的规范。输出文件提供实际Q、P各阶系数及w，不把一个未规范的特征向量当成实际连接核。

### 4.6 本轮仍未评价的量

(4.5)给出了保留原source、原moment规范和原saddle规范的实际积分表达。反项数及两端收敛已经证明。但本轮没有继续计算 λ_B 从B到1的全局运输，也没有数值或区间求出(4.5)对原q的值。反项系数a_j同样需要实际homogeneous transport值；它们由方程确定，没有被当成已数值评价的常数。

因此没有给出 \widehat c_B(q) 的符号、非零下界或整数格相容性。形式上得到一个积分表达不等于已经获得CDT解析收益。


<a id="checks"></a>

## 5. 精确计算范围

`checks.py`实际通过290项符号/有理断言，包括：

- 全参数反射的相邻比恒等式、初值和一阶jet反射平方；原前4项的独立有限乘积检查；
- 原source的6阶参数余式、value/derivative商方程；2≤d≤5的15→14阶身份；
- 共振Gamma/对数块被滤波同时杀掉；
- 从原Pearson更新直接生成的完整d=2、ξ=2/3耦合，新旧耦合相等，全部条目的实际消失阶和无新增极点；
- 原k=1,2,3的实际驱动和原常数保持；
- 原齐次算子leading matrix、x=1处ordinary、实际forcing次数；有限部的符号及端点指数。

`export_pairing_kernel.py`另为d=2、8输出了原齐次ODE和三次域端点数据，并精确验算(4.8)。这些数据不包含已经积分完成的全局连接值。

本轮未增加Rodrigues/Mellin辅助阶数，未进行全仓库重放，未重新执行上一轮完整返回的全部数值检查。有限检查不承担全参数与全阶量词；这些来自正文证明。没有把290个代码断言当成独立数学审稿。


<a id="replay"></a>

## 6. 复算

```bash
python checks.py
python export_pairing_kernel.py --d 2
python export_pairing_kernel.py --d 8
```

从原Pearson规则重建两份耦合数据：

```bash
python explore_coupling.py
python derive_filtered.py
python checks.py
```

本包包含前轮原字节输入；验证器不联网。`checks.py`默认写入`.recomputed.json`，不覆盖冻结`checks.json`。代码需要Python、SymPy；继承输入中另有mpmath程序，本轮精确默认验证不调用其数值返回计算。


<a id="sources"></a>

## 7. 来源与证明归属

原继承报告为`input/Lobachevsky_full_source_return_20261006/REPORT_ZH.md`，原字节与哈希保留。实际Pearson实现取自它附带的上一轮程序。

固定仓库提交下，本轮读取：

- `research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md`：实际转移、source常数、inverse-Euler规范、forcing次数和满系统rank-one性质。
- `research/structural-period/global-transport-20261002/lobachevsky-actual-saddle-transport-20261002/ACTUAL_HOMOGENEOUS_SADDLE_TRANSPORT.md`：实际齐次adjoint及其−2πi/(m−1)!规范、Frobenius递推和scalar恢复非零。

外部基础公式：NIST DLMF §5.5（Gamma递推和二倍公式）及§16.8（超几何Euler方程与Frobenius解）。本稿反射相邻关系、共振无损商与有限部连接公式均已在正文推导，不将其归称为这些资料已经证明了本项目的原猜想。
