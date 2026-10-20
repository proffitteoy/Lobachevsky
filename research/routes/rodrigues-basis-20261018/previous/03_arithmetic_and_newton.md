# Rodrigues 线路：同一辅助数的两层算术预算与 Newton 完整高度限制

日期：2026-10-18。核对基准提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad`。

本文是关于原 Rodrigues 完整辅助数的可审查研究说明。以下结论没有完成 Milnor 猜想的证明，也没有排除原辅助数的无限稀疏获胜子列。第 3 节限制的是一项具体的上界方法：把指定素数带中的约消全部收费给 Newton 外插值的完整整数分子。

## 1. 一般 M 的精确两层预算

固定偶数 $M\ge10$，$h=M/2$、$r=\varphi(M)/2$、$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$，固定非零整数方向 $q$。沿用原完整 Rodrigues 和 $A_m>0$、$B_m=A_mb_m$，以及 $T_m=4hm+r$。令 $t=\min\{k\ge1:U_q(k)\ne0\}$，原首带为 $T_m/(t+1)<p\le T_m/t$。

剔除只依赖固定 $M,q$ 的有限坏素数。对充分大 $m$，这些坏素数全部离开首带。故以下等式可在整个首带使用，而不留下随 $m$ 增长的遗漏项。

### 1.1 完整求和的局部式

原完整整数尾和在本文的记号中精确为

$$
F_{m,p}=\sum_{j=j_0(m,p)}^{3m}a_{j,m},\qquad
j_0(m,p)=\max\left(0,\left\lceil\frac{tp-r}{h}\right\rceil-m\right).
$$

交换原完整有限和后，只有满足 $h(m+j)+r\ge tp$ 的权重进入该项，故得到上述截止。首带中 $kp\le T_m$ 仅允许 $1\le k\le t$；$k<t$ 的代数系数为零。对充分大 $m$，$p^2>T_m$ 且 $p>t$，因而首带只有 $tp$ 一个非零分母源，得到

$$
B_m=\frac{\gamma_p F_{m,p}}{p^2}+G_{m,p},\qquad
\gamma_p\in(\mathcal O_K\otimes\mathbb Z_p)^\times,\quad
G_{m,p}\in\mathcal O_K\otimes\mathbb Z_p.
$$

这里 $\gamma_p=u_p\sigma_p(U_q(t))/t^2$，它在所有 $p$ 分支上都是单位。$p\nmid M$，故各分支均不分歧。记 $\alpha_p=v_p(A_m)$，$\beta_{\mathfrak p}=v_{\mathfrak p}(p^2B_m)$，则真实分母指数恒等于

$$
d_{\mathfrak p}(b_m)=(2+\alpha_p-\beta_{\mathfrak p})_+.
$$

如果 $v_pF_{m,p}<2$，两个局部加数赋值不同，故 $\beta_{\mathfrak p}=v_pF_{m,p}$；此时每一分支精确给出 $2+\alpha_p-v_pF_{m,p}$。如果 $p^2\mid F_{m,p}$，只可得 $\beta_{\mathfrak p}\ge2$；更高约消必须读取完整 $p^2B_m$，不能把 $v_pF_{m,p}$ 原样当成其赋值。

定义

$$
S_m=\sum_p\log p,\quad S_{1,m}=\sum_{p\mid F_{m,p}}\log p,\quad
S_{2,m}=\sum_{p^2\mid F_{m,p}}\log p,
$$

三个和都仅取原首带。则 $B_m$ 在此带的完整真实分母成本，精确等于 $r(2S_m-S_{1,m}-S_{2,m})$。

### 1.2 与原归一化共同理想合并

把 $(B_m)$ 写成互素整理想之商 $\mathfrak a_m\mathfrak d_m^{-1}$，令
$C_m=N(\mathfrak a_m+A_m\mathcal O_K)$。这里 $B_m\ne0$；本轮每阶同构定理已对所有 $m\ge1$ 保证这一点，原关系假设下的充分大阶非零性也已存在于主证明。

逐素理想恒等式为

$$
H_{\rm fin}(b_m)=H_{\rm fin}(B_m)+r\log A_m-\log C_m.
$$

记 $H_{{\rm out},m}$ 为首带外 $B_m$ 的全部有限处分母成本。它非负，并包括所有其他移动素数、小素数、分歧素数。于是得到同一完整对象的精确恒等式

$$
\boxed{H_{\rm fin}(b_m)=r(2S_m-S_{1,m}-S_{2,m})+H_{{\rm out},m}
+r\log A_m-\log C_m.}
$$

归一化共同理想在首带的局部因子只能出现在 $p^2\mid F_{m,p}$ 的素数上。具体而言，若该条件成立，则其对数贡献为
$\sum_{\mathfrak p\mid p}f_{\mathfrak p}\min(\alpha_p,\beta_{\mathfrak p}-2)\log p$；若不成立，则其贡献严格为零。

特别，置 $A_{{\rm unc},m}=\sum_{p^2\nmid F_{m,p}}v_p(A_m)\log p$，有

$$
H_{\rm fin}(b_m)\ge r(2S_m-S_{1,m}-S_{2,m})+rA_{{\rm unc},m}.
$$

这说明只有发生至少两层尾和约消的首带素数，才有资格吸收该处归一化的正赋值；只发生一层约消不够。

### 1.3 所有可能获胜子列的必要门槛

令 $c_*=\log4096$、$\tau=4h/[t(t+1)]$、$C=2r\tau$。素数定理给 $S_m=\tau m+o(m)$。同一个原正证书给 $\log\mathcal N_m=H_{\rm fin}(b_m)-c_*m+O_{M,q}(\log m)$。

所以沿任何无界且 $\mathcal N_m<1$ 的子列，必有

$$
\liminf\frac{S_{1,m}}{S_m}\ge 1-\frac{c_*}{C},\qquad
\liminf\frac{S_{2,m}}{S_m}\ge\max\left(0,1-\frac{2c_*}{C}\right).
$$

证明是：$S_{1,m}+S_{2,m}\ge2S_m-c_*m/r+O(\log m)$，同时 $0\le S_{2,m}\le S_{1,m}\le S_m$。若保留归一化未约消量，则逐阶更强地有
$S_{1,m}+S_{2,m}\ge2S_m+A_{{\rm unc},m}-c_*m/r+O(\log m)$。

更精确的全局版本把 $A_{{\rm unc},m}$ 替换为 $(H_{{\rm out},m}+r\log A_m-\log C_m)/r$。这些必要条件没有提供约消质量的上界或其存在性。

## 2. 首活跃指标的额外结构

### 2.1 t 一定整除 M

对任意正整数 $k$ 令 $d=\gcd(k,M)$。约化映射 $(\mathbb Z/M)^\times\to(\mathbb Z/(M/d))^\times$ 满射：先取所需的模 $M/d$ 剩余类，再通过中国剩余定理避开只出现在 $M$ 中的额外素因子。因此可取 $b$ 与 $M$ 互素，满足 $bd\equiv k\pmod M$。圆分整数恒等式给 $U_q(k)=u_b\sigma_b(U_q(d))$，其中 $u_b$ 为单位。因此 $U_q(k)$ 的零性只依赖 $\gcd(k,M)$。取最小非零指标即知 $t\mid M$。

### 2.2 平方自由 M 下所有非零方向都有 t=1

若 $M$ 平方自由，则 $\{\zeta_M^a:(a,M)=1\}$ 为 $\mathbb Q$ 基。可用 CRT 张量证明：对每个素数 $p$，$\zeta_p,\ldots,\zeta_p^{p-1}$ 构成 $\mathbb Q(\zeta_p)$ 的基；不同素数圆分域的合成次数由 $\varphi$ 的乘法性等于各次数之积，其张量积于是给出上述基（CRT 指数中的单位只重新排列局部基）。

因此 $U_q(1)=0$ 蕴含 $\sum_{a\in I_M}q_a(\zeta_M^a-\zeta_M^{-a})=0$，基的独立性立即给 $q=0$。对于任意非零 $q$ 必有 $t=1$，首带系数于是为 $C=4rh=M\varphi(M)$。

### 2.3 低导子归纳的实际边界

若 $U_q(1)=0$，则所有与 $M$ 互素的傅里叶系数消失。对原未归一化周期 $L_q(M)=\sum_aq_a\Lambda(\pi a/M)$，绝对收敛与容斥给精确恒等式

$$
L_q(M)=\sum_{\substack{d\mid\operatorname{rad}(M)\\d>1}}
\frac{(-1)^{\omega(d)+1}}{d^2}\sum_aq_a\Lambda(\pi da/M).
$$

这里将每个右侧角度按奇性和周期性折回，得到若干真因子导子的有理组合。对于只有一个素因子的导子，这变成单一下降；一般 $M$ 会出现 $M/p$、$M/q$ 等不可比较的真因子导子，其最小公倍数仍可能等于 $M$。分别知道每个真因子的猜想，并不足以排除这些不同周期空间之间的新关系。因此此结构没有自动把一般所有可能关系归约成 $t=1$。

## 3. 新定理：Newton 完整分子高度收费对所有 M 及所有首活跃方向都过宽

本节始终固定原偶数 $M\ge10$、非零方向 $q$ 及其实际首活跃指标 $t$，并使用第 2.1 节已证的 $t\mid M$。先固定任意 $\eta>0$，再允许整数 $J,L$ 随 $m$ 改变，但始终要求 $L\ge\eta m$、$J\ge0$、$J+L\le\lfloor m/(t+1)\rfloor$。结论包括原整个首带、较窄上端子带及平移子带；它限制完整分子高度收费，不限制真实选择性素因子部分。

### 3.1 参数、实际初值和可平移子带

置 $D=4h=2M$、$d=D/t=2M/t$。由于 $t\mid M$，$d$ 为偶整数。合法剩余类由 $u\in(\mathbb Z/d)^\times$ 给出
$\omega=(r-tu)\bmod D$、$0\le\omega<D$、$c=(\omega-r)/D$、$\delta=\lfloor\omega/h\rfloor\in\{0,1,2,3\}$。实际移动素数 $p$ 的类是 $u=p\bmod d$。

因为 $\omega-r\equiv-tu\pmod D$ 且 $\gcd(u,d)=1$，$\gcd(\omega-r,D)=t$，所以 $c$ 的约分分母恰为 $d$。映射 $u\mapsto\omega$ 单射，因为 $tu_1\equiv tu_2\pmod D$ 等价于 $u_1\equiv u_2\pmod d$。单位群从模 $D$ 到模 $d$ 的约化满射保证每个这样的类都是原合法类。因此类数精确为 $\varphi(d)$。

沿用原实际有理种子

$$
R_\ell(c)=\delta!\sum_{j=0}^{4\ell+\delta}
\frac{(7c-\delta+1)_{3\ell+j}\,H_{\ell-j}(3c-\delta)}
{(4\ell+\delta-j)!\,(4c-\delta+1)_j},
$$

其中 $H_k(x)=x(x-1)\cdots(x-k+1)$ 对 $k\ge0$，$H_k(x)=1/(x+1)_{-k}$ 对 $k<0$。原稿已证明所有合法值有定义。

对满足本节固定量词的整数 $J,L$，选子带

$$
\mathcal B_m(J,L)=\left\{p:\frac{D(m-J-L)+r}{t}<p\le\frac{D(m-J)+r}{t}\right\}.
$$

它的宽度恰为 $dL$。由 $J+L\le m/(t+1)$，下端至少为 $Dm/(t+1)+r/t>T_m/(t+1)$；上端不大于 $T_m/t$，故该子带严格位于原首带内。属于固定 $\omega$ 类的 $p$ 对应实际种子指标
$\ell=m-c-p/d=m-(tp+\omega-r)/D$；因为 $\ell$ 为整数且 $0\le\omega<D$，上述精确端点保证 $J\le\ell\le J+L$。

令 $P_{J,L}$ 为在节点 $J,J+1,\ldots,J+L$ 上取值 $R_J(c),\ldots,R_{J+L}(c)$ 的插值多项式，并置

$$
P=P_{J,L}(m-c)=\sum_{k=0}^L\binom{m-c-J}{k}\Delta^kR_J(c),\qquad H=\operatorname{num}(P).
$$

原完整前缀 $0,\ldots,\lfloor m/(t+1)\rfloor$ 的局部整性保证新插值节点仍全部在当前移动 $p$ 处为整，且 $p>L$。因此原两层 Taylor 论证原样适用：$p\mid F_{m,p}$ 蕴含 $p\mid H$，安全的两层整除仍是 $\prod_{p\in\mathcal B_\omega}p^{\min(v_pF,2)}\mid H^2$。无需改变原 $b_m$。

### 3.2 固定素数处的精确赋值

令 $\pi\mid d$ 且 $\pi\notin\{2,3,7\}$，记 $e=v_\pi(d)\ge1$。由于 $c$ 的约分分母恰为 $d$，所有形如 $7c+z,3c+z,4c+z$ 的因子（$z\in\mathbb Z$）赋值均为 $-e$。

原种子中第 $j$ 项的赋值精确为

$$
v_\pi(\delta!)-(4\ell-j)e-v_\pi((4\ell+\delta-j)!).
$$

对于 $j>0$，它与第 $0$ 项的赋值差等于
$je+v_\pi((4\ell+\delta)!/(4\ell+\delta-j)!)>0$。因此第 $0$ 项为唯一最低赋值项，不可能相消，得到

$$
v_\pi R_\ell(c)=-4\ell e-v_\pi((4\ell+\delta)!)+v_\pi(\delta!).
$$

该值随 $\ell$ 严格下降。差分 $\Delta^kR_J=\sum_{i=0}^k(-1)^{k-i}\binom{k}{i}R_{J+i}$ 因而也只有最后一项达到最低赋值，赋值与 $R_{J+k}$ 相同。

又 $m-c-J$ 在 $\pi$ 处的赋值为 $-e$，故
$v_\pi\binom{m-c-J}{k}=-ke-v_\pi(k!)$。外插求和中的赋值再次随 $k$ 严格下降，最后一项唯一最低。因此对所有这些整数参数，精确有

$$
\boxed{v_\pi P=-(4J+5L)e-v_\pi(L!)-v_\pi((4(J+L)+\delta)!)+v_\pi(\delta!).}
$$

特别 $\pi\ge5$、$\delta\le3$ 使最后一项为零，故

$$
\log\operatorname{den}(P)\ge5L\sum_{\substack{\pi\mid d\\\pi\notin\{2,3,7\}}}\log\pi.
$$

这里求和每个不同素数只计一次，故它是精确赋值式的较弱下界；没有把指数 $e$ 错当成 1。

### 3.3 移动 J 的实大小下界及量词

原实际种子的已审解析定理给 $d_n=\Delta^nR_0(c)\sim K_c431^n/\sqrt n$，其中 $K_c\ne0$。将所有量同乘 $\operatorname{sign}(K_c)$ 后，可设存在固定 $n_0$ 使 $d_n>0$ 对所有 $n\ge n_0$。

使用精确恒等式

$$
\Delta^kR_J=\sum_{i=0}^J\binom Ji d_{k+i}.
$$

当 $k\ge n_0$ 时，右端全部为正。当 $k<n_0$ 时，可能的负项仅涉及固定的 $i<n_0-k$，其总绝对值为 $O_c((J+1)^{n_0})$；最后一项 $d_{J+k}$ 至少为固定正数乘 $431^{J+k}/\sqrt{J+k}$。因此存在仅依赖类的 $J_0$，使对所有 $J\ge J_0$ 和所有 $k\ge0$，$\Delta^kR_J>0$。这里对所有 $k$ 的一致性来自只需另查有限个 $k<n_0$。

对本节固定的 $\eta>0$，考虑所有 $L\ge\eta m$ 且 $J+L\le\lfloor m/(t+1)\rfloor$ 的整数参数。若 $J\ge J_0$，外插全部项同号，并且当 $L\ge n_0$ 时 $\Delta^LR_J\ge d_L$。所以 $|P|\ge\binom{m-c-J}{L}|d_L|$。

若 $0\le J<J_0$，这些 $J$ 只有有限个。外插的可能负项仅来自 $k<n_0$，其绝对值总和为 $O_c(m^{n_0})$。末项为正且至少为 $\binom{m-c-J}{L}|d_L|$，后者因 $L\ge\eta m$ 指数增长。因此在共同的最终阈值之后，一致地有

$$
|P|\ge\tfrac12\binom{m-c-J}{L}|d_L|.
$$

因为 $J+L\le m/(t+1)$，有 $m-J\ge(t+1)L+tJ\ge2L$；固定 $c$ 只引起 $O_c(\log m)$ 的对数差。对整数 $m-J$，$\binom{m-J}{L}\ge\binom{2L}{L}\ge4^L/(2L+1)$。结合 $\log|d_L|=L\log431+O_c(\log m)$，得到对上述全部移动 $J,L$ 一致的下界

$$
\boxed{\log|P|\ge L\log1724-O_{M,q,\eta}(\log m).}
$$

有限多个合法类允许取共同阈值。特别所有这些外插值在充分大阶非零。若 $L=o(m)$，该单子带整个分母基线为 $o(m)$，本身无法支付原证书的 $m\log4096$ 衰减门槛；需要考虑能提供线性基线的子带时，可沿其子列取某个固定 $\eta>0$。

### 3.4 每个类的素数质量

对固定 $M,q$，模数 $d$ 固定。算术级数素数定理（K. Kedlaya 的作者讲义，第 4.4 节定理 4.12，https://kskedlaya.org/ant/chap-primes-in-ap.html）给每个合法类 $u\pmod d$
$\vartheta(x;d,u)=x/\varphi(d)+o_{M,q}(x)$。两个端点均在 $[Dm/(t+1)+O_{M,q}(1),Dm/t+O_{M,q}(1)]$，且 $L\ge\eta m$，故对允许随 $m$ 改变的 $J,L$ 一致地有

$$
S_{m,\omega}=\sum_{p\in\mathcal B_m(J,L),\,p\equiv u\pmod d}\log p
=\frac{dL}{\varphi(d)}+o_{M,q}(m).
$$

这个使用的是固定模数的素数定理，不要求随 $m$ 增长模数的均匀估计。

### 3.5 自包含的 Euler 乘积下界

置 $a=\log1724$，$\mathcal P=\{\pi:\pi\mid d,\pi\notin\{2,3,7\}\}$。由于 $d$ 为偶数，

$$
\frac{\varphi(d)}d\ge\frac27\prod_{\pi\in\mathcal P}(1-1/\pi).
$$

常数 $2/7=(1-1/2)(1-1/3)(1-1/7)$；若 3 或 7 未出现，其实际因子是 1，故不等式方向正确。

把 $\mathcal P$ 按递增顺序加入。假定已加入所有小于新素数 $p\ge5$ 的元素，置 $A=a+5\sum_{q<p,\,q\in\mathcal P}\log q$。这些元素至多为整数 $5,\ldots,p-1$，所以 $A\le a+5(p-5)\log p<5(p-1)\log p$；最后一步只用 $1724<p^{20}$。故

$$
(1-1/p)(A+5\log p)-A=\frac{5(p-1)\log p-A}{p}>0.
$$

逐次归纳得到

$$
\boxed{\frac{\varphi(d)}d\left(a+5\sum_{\pi\in\mathcal P}\log\pi\right)
\ge\frac27a\approx2.1292578432>1.}
$$

### 3.6 精确方法限制

写 $P=H/V$ 为互素整数比，$V>0$。由于 $H\ne0$，$\log|H|=\log|P|+\log V$。前述两种下界共同给

$$
\log|H|\ge L\left(\log1724+5\sum_{\pi\in\mathcal P}\log\pi\right)-O_{M,q,\eta}(\log m).
$$

因此对每个合法类，沿任意上述参数序列，

$$
\liminf\frac{\log|H|}{S_{m,\omega}}
\ge\frac{\varphi(d)}d\left(\log1724+5\sum_{\pi\in\mathcal P}\log\pi\right)
\ge\frac27\log1724>1.
$$

原两层整除给出的完整分子高度费用是 $2r\log|H|$；而这个类的整个首带缺陷已有平凡上界 $2rS_{m,\omega}$。前者在所有充分大阶反而至少是后者的一个严格大于 1 的固定倍数，统一渐近比率下界约为 2.129。对任意非空的类集合相加仍然如此。

所以，仅把同一 Newton 共同整数的完整分子高度估得更准，或缩窄、平移这种原首带子区间，均不能让这种费用上界优于首带的平凡缺陷上界。必须控制指定带内的选择性 radical / gcd，或额外证明某类根本不发生异常。

此结论没有说 $H$ 在指定带内含许多素因子。它只说明 $H$ 的完整高度过大，不能据此给出足够小的选择性素因子上界。实际 $S_{1,m},S_{2,m}$ 可以很小；本定理也没有排除它们在某个稀疏子列上很大。

### 3.7 N=12 的清楚数值

在 $M=12,t=1$ 的特例中，$h=6,r=2,D=d=24$，合法类共 8 个。取 $J=0,L=\lfloor m/2\rfloor$，对应子带与原整个首带至多相差固定长度的端点区间。第 3.3 节本轮证明的实大小下界给出每类 $\liminf\log|P|/m\ge\tfrac12\log1724\approx3.7262012256$。这里仅使用下界，不把本轮结论表述成精确极限。

于是原所有类的完整分子平方收费率至少为 $2r\cdot8\cdot\tfrac12\log1724\approx119.2384392$；整个首带缺陷的平凡率只有 48。每类的对应率分别至少为 14.9048049 与 6。这里是严格渐近比较，数值只展示确切表达式，不由有限扫描推断。

## 4. 独立精确算术核对

随本轮研究说明提供可复核脚本 `newton_valuation_verify.py` 及其输出 `newton_valuation_results.json`。脚本使用 Python 标准库 Fraction 直接计算原有限种子、有限差分和 Newton 求和；覆盖原 8 个 $t=1$ 配置，以及 $(M,t,\pi)=(20,2,5),(20,4,5),(30,3,5),(50,5,5),(70,7,5)$ 这 5 个一般 $t$ 配置的全部合法参数类，逐一核对 $c$ 的约分分母恰为 $d=D/t$。移位外插采用 $m=(t+1)(J+L)+1$，因而满足本说明所需的节点范围。

最终通过 1368 项种子赋值、912 项移位差分赋值和 684 项 Newton 外插赋值精确断言。有限核验只检查公式与实际有限和的一致性，不承担全阶赋值或渐近结论的证明；这些结论分别来自第 3.2 节唯一最低赋值项论证及第 3.3—3.6 节的完整证明。

## 5. 使用的仓库原证明

- `research/structural-period/third-prime-band-20261003/FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md`：原首带、完整尾和与分母基线。
- `research/structural-period/actual-seed-height-20261003/ACTUAL_INITIAL_SEED_AND_SPARSE_OBSTRUCTION_ZH.md`：实际 $R_{\ell,\delta}$ 与两层 Taylor 归约。
- `research/structural-period/diagonal-prime-coupling-20261003/DIAGONAL_PRIME_INTERPOLATION_COUPLING_ZH.md`：整个前缀的移动素数局部整性与共同整数。
- `research/structural-period/seed-newton-nonvanishing-20261003/ACTUAL_SEED_SIGN_AND_NEWTON_NONVANISHING_ZH.md`：原实际差分 $d_n\sim K431^n/\sqrt n$，$K\ne0$，最终同号。
- `research/routes/rodrigues-arithmetic.md`：完整分子与归一化共同理想恒等式。
- Kiran S. Kedlaya，*Notes on analytic number theory*，第 4.4 节定理 4.12：https://kskedlaya.org/ant/chap-primes-in-ap.html 。仅使用固定模数的算术级数素数定理，误差无须任何有效速率。

新增部分：一般两层/归一化的精确联合账；固定分母素数的精确赋值；对所有 $M$ 及原实际首活跃方向、全部允许的窄带及平移带的完整高度收费障碍。所有结论的对象均是同一原 Rodrigues 完整和。

来源依赖边界：$431$ 差分渐近及其非零主连接沿用上述原实际种子定理；本轮未重新运行其 32 阶微分算子的符号证书。第 3 节的新算术赋值、移动 $J,L$ 的统一推导和 Euler 乘积限制已作独立交叉审查。
