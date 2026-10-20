# 线路 8 的相对迹、Gauss 下降与全轨道增长

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-trace-fusion.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


本稿固定仓库提交 c1415b65b05e3f5e670587fd0ad5226419b377ad，继续研究 [加性对数辅助数](../../initial/reading/notes-volume.md)。新增结果分成两类：

1. 相对迹及归一化二次 Gauss 投影有精确的系数公式；后者把整辅助数降到固定基域，完全没有新的有限处分母。
2. 这一整性收益没有自动继承指定嵌入的小量。本稿证明了一个真正的全轨道渐近定理：对每个固定二幂阶数，存在可构造的素数进程，使原整化乘积的二次 Gauss 下降在固定基域的**全部**实嵌入都指数增长。对新加性辅助数，给出 $n=1$ 的同类结论。

第二项使用实际共轭值、有限 Fourier 逼近与正弦网格，既不是粗高度的上界，也没有把假定的单周期关系非法地取 Galois 共轭。它只处理一条可构造的无限素数进程，不排除其他进程或 $n$ 随 $p$ 增长的构造。Milnor 猜想仍未证明。

## 1. 对象与已核验输入

固定偶数 $N\ge4$，$0\ne q\in\mathbb Z^{I_N}$，以及固定的 $n=2^s$。记

$$
M_0=2nN,\quad F_0=\mathbb Q(\eta),\quad \eta=\zeta_{M_0},
\quad F_p=\mathbb Q(\zeta_{M_0p}),\quad L_0=F_0^+,\quad L_p=F_p^+.
$$


$p$ 始终为充分大的奇素数，且 $p\nmid M_0$。在需要整性时取 $p\equiv1\pmod{M_0}$；这比原稿需要的 $p\equiv\pm1\pmod{2n}$ 更强，且仍有无限多个素数。

节点 $t_j=j/(2n)$，本原整数权 $w_j$，$W=\sum_jw_j>0$，$R=\sum_j|w_j|$，以及

$$
\alpha_p(t)=
\prod_{a\in I_N}
\left[
\frac{\prod_{k=0}^{p-1}
 2\sin\!\frac{\pi a(k+t)}{Np}\;
 2\sin\!\frac{\pi a(k+1-t)}{Np}}
 {2\sin\pi t}
\right]^{a q_a}
$$


沿用 [原体积稿 §3–4](../../../volume-transforms-20261013/REPORT_ZH.md)。设

$$
\Gamma_{n-1,p}=\prod_{j=1}^n\alpha_p(t_j)^{w_j},
\qquad Z_{n,p}=\Gamma_{n-1,p}^{\varepsilon_n},
\qquad\varepsilon_n\in\{1,-1\},
$$


其中 $\varepsilon_n$ 按原稿式 (26) 的实际赋值选择，使 $Z_{n,p}$ 为代数整数。它不依赖 $p$。由 [notes-volume.md §7.2](../../initial/reading/notes-volume.md)，二幂本原权满足

$$
w_j\equiv0\pmod4\quad(j<n),\qquad w_n\text{ 为奇数},
$$


而中点 $\alpha_p(1/2)$ 本来全正。因此 $Z_{n,p}$ 在全部实嵌入严格为正。

新加性对象为

$$
B_{n,p}=D_{2n}\sum_{j=1}^n w_jT_{2n}(\alpha_p(t_j)),
\quad
T_k(X)=\sum_{\ell=1}^k\frac{(-1)^{\ell+1}}{\ell}(X-1)^\ell,
\quad D_k=\operatorname{lcm}(1,\ldots,k).
$$


如需 $B_{n,p}$ 的整性，将整个 $q$ 换号使 $\sum aq_a\le0$，则所有节点本身已整，见上述加性稿命题 1。以下涉及迹或投影的代数恒等式本身不需要这个换号。

最后定义整个实周期向量

$$
\Xi_v(q)=\sum_{a\in I_N}q_a\Lambda(\pi av/N),
\qquad (v,N)=1.
$$


[完整 regulator 的已证谱公式](../../../general-regulator-20261007/REPORT_READABLE_ZH.md)，特别是其 §2，给出

$$
q\ne0\quad\Longrightarrow\quad
\text{存在 }v\in(\mathbb Z/N\mathbb Z)^\times
\text{ 使 }\Xi_v(q)\ne0.
\tag{T0}
$$


本稿只使用这个全向量非零性。它没有给 $\Xi_1(q)$ 非零；所有下述结果仍可以加上假设 $\Xi_1(q)=0$。

## 2. 相对迹的精确下降

置 $z=\zeta_p$，并选择整数 $c_p p\equiv1\pmod{M_0}$、
$d_pM_0\equiv1\pmod p$。于是 $\zeta_{M_0p}=\eta^{c_p}z^{d_p}$。
相对群 $H=\operatorname{Gal}(F_p/F_0)$ 的元素 $\sigma_h$，
$h\in\mathbb F_p^\times$，固定 $\eta$ 并将 $z$ 变成 $z^h$。

**命题 1（相对迹系数式）。** 若
$X=\sum_jb_j\zeta_{M_0p}^{\,j}$，$b_j\in\mathbb Q$，则

$$
\boxed{\operatorname{Tr}_{F_p/F_0}X
=\sum_jb_j\left(
p\,\mathbf1_{p\mid j}\eta^{j/p}-\eta^{c_pj}\right).}
\tag{T1}
$$


若 $X$ 为实数，右侧也正是 $\operatorname{Tr}_{L_p/L_0}X$。
式中第一个项仅在 $p\mid j$ 时出现，此时 $j/p$ 为整数。

**证明。** 对 $p\nmid j$，$\sum_{h=1}^{p-1}z^{d_pjh}=-1$；对 $p\mid j$，和为 $p-1$，且 $\eta^{c_pj}=\eta^{j/p}$。逐项求和即得。由于 $[L_p:L_0]=p-1$，$H$ 限制到实域后正好枚举全部相对嵌入。证毕。

等价地，若在群环 $F_0[z]/(z^p-1)$ 中使用一个实际代表
$X(z)=\sum_{j=0}^{p-1}c_jz^j$，那么

$$
\operatorname{Tr}X=p\,c_0-X(1).
\tag{T2}
$$


这里 $X(1)$ 要对所用群环代表计算。不能把两个只在本原 $p$ 次根处相等的有理表达式，未经检查便在 $z=1$ 处互换。

展开 Taylor 多项式得到

$$
T_k(X)=-H_k+\sum_{\ell=1}^k
\frac{(-1)^{\ell+1}}{\ell}\binom{k}{\ell}X^\ell.
\tag{T3}
$$


因此相对迹只需要有限个实际幂和。例如：

$$
n=1:\quad
B_{1,p}=-\alpha_p(1/2)^2+4\alpha_p(1/2)-3,
$$

$$
\operatorname{Tr}B_{1,p}
=-\operatorname{Tr}\alpha^2+4\operatorname{Tr}\alpha-3(p-1).
\tag{T4}
$$


$n=2$ 的权为 $(4,-1)$，且

$$
12T_4(X)=-25+48X-36X^2+16X^3-3X^4.
\tag{T5}
$$


这些式子不把 $\operatorname{Tr}T_k(\alpha)$ 错当成
$T_k(\operatorname{Tr}\alpha)$。

## 3. 二次 Gauss 投影：固定域且不增加分母

令 $\chi_p$ 为模 $p$ 的二次特征，$\chi_p(0)=0$，以及
$\tau_p=\sum_{h=1}^{p-1}\chi_p(h)z^h$。

**命题 2（归一化 Gauss 下降）。** 对上面的 $X$，

$$
\boxed{\mathcal C_p^{\rm raw}(X)
=\frac1{\tau_p}\sum_{h=1}^{p-1}\chi_p(h)\sigma_h(X)
=\sum_jb_j\eta^{c_pj}\chi_p(d_pj)\in F_0.}
\tag{T6}
$$


若 $X\in\mathcal O_{F_p}$，则
$\mathcal C_p^{\rm raw}(X)\in\mathcal O_{F_0}$。

**证明。** $j\equiv0\pmod p$ 时特征和为零。否则代换 $v=d_pjh$ 得
$\sum_h\chi_p(h)z^{d_pjh}=\chi_p(d_pj)\tau_p$，证明等式。
因为 $\mathcal O_{F_p}=\mathbb Z[\zeta_{M_0p}]$，整 $X$ 有所有 $b_j$ 为整数的幂基表达；右侧是整数系数与根单位的有限和，因而整。这里 $\tau_p$ 已被精确约掉，不能再把 $\sqrt p$ 作为未核实的有限处费用。证毕。

对一般有限阶特征，相同证明把 $\chi_p(d_pj)$ 换成
$\overline{\chi_p(d_pj)}$；结果位于基域与特征值域的合成域。后文的实际渐近只讨论二次情形。

若 $X$ 为实数，$p\equiv1\pmod4$ 时 (T6) 已在 $L_0$ 中，并由二次 Gauss 和的标准取值等于

$$
\boxed{\mathcal C_p(X)=
\frac1{\sqrt p}\sum_{h=1}^{p-1}\chi_p(h)\sigma_h(X)
\in\mathcal O_{L_0}.}
\tag{T7}
$$


$p\equiv3\pmod4$ 时，$\mathcal C_p^{\rm raw}(X)$ 为纯虚数，乘以
$i\in F_0$ 后才成为 (T7) 的实数。以下统一使用 $p\equiv1\pmod{M_0}$，故没有这个额外相位。

对于基域嵌入 $\rho_u$，
$u\in(\mathbb Z/M_0\mathbb Z)^\times/\{\pm1\}$，选择到 $F_p$ 的延拓固定 $z$。由 CRT 得

$$
\boxed{\rho_u\mathcal C_p(X)
=p^{-1/2}
\sum_{\substack{1\le b<M_0p\\b\equiv u\ (M_0)\$b,p)=1}}
\chi_p(b)\,\sigma_b(X).}
\tag{T8}
$$


每个相对 coset 恰有 $p-1$ 项。式 (T8) 对明确代数数 $X$ 取共轭；不对 $\Xi_1(q)=0$ 作任何共轭运算。

## 4. 增长标签：相对群内部也有体积大峰

原稿的固定标签渐近不能直接证明指定相对 coset 内有大峰。本节构造随 $p$ 增长、但固定基域嵌入的标签。

固定基域标签 $u$。选取奇数 $d\ge3$，使其与 $M_0$ 及所有活跃 $a$ 互素。取整数 $t$，$(t,d)=1$，并置

$$
c=ud-M_0t\ne0,\qquad
b_p=\frac{M_0p+c}{d},\qquad p\equiv t\pmod d.
\tag{T9}
$$


则 $b_p$ 为整数，$b_p\equiv u\pmod{M_0}$；对充分大 $p$，它是模 $M_0p$ 的单位。因此 $\sigma_{b_p}$ 属于指定基域嵌入上方的相对 coset。

**引理 3（固定有理 cusp 渐近）。** 固定上述全部参数。当 $p\to\infty$ 沿 (T9) 的素数时，对每个节点 $t_j$ 都有

$$
\boxed{\log|\sigma_{b_p}\alpha_p(t_j)|
=-\frac{2Np}{\pi cd}\,\Xi_c(q)+O_{N,q,n,c,d}(\log p).}
\tag{T10}
$$


所有节点的指数主项相同，并且

$$
\boxed{\log\sigma_{b_p}Z_{n,p}
=-\frac{2N\varepsilon_nW}{\pi cd}\,\Xi_c(q)\,p
+O_{N,q,n,c,d}(\log p).}
\tag{T11}
$$


**证明。** 记 $f(x)=\log|2\sin\pi x|$，固定活跃 $a$ 和一个位移
$v\in\{t_j,1-t_j\}$。写 $k=d\ell+h$，$0\le h<d$，得到

$$
\frac{ab_p(k+v)}{Np}
=\frac{2na(h+v)}d+2na\ell
+\frac{ac\ell}{Np}+\frac{ac(h+v)}{Ndp}.
\tag{T12}
$$


除去周期整数 $2na\ell$。最后一项是固定常数乘 $1/p$。删去这一小项，因为 $(2na,d)=1$，正弦乘法恒等式给

$$
\sum_{h=0}^{d-1}
f\!\left(\frac{2na(h+v)}d+\frac{ac\ell}{Np}\right)
=f\!\left(2nav+\frac{acd\ell}{Np}\right)
=f\!\left(\frac{acd\ell}{Np}\right).
\tag{T13}
$$


最后一步用到 $2nav=aj$ 或 $a(2n-j)$ 为整数。

删项误差和 Riemann 和误差如下控制。在各固定有理零点附近宽度 $C/p$ 的区间，只涉及 $O(1)$ 个 $\ell$；原始正弦的参数是分母 $M_0p$ 的非整数有理数，因此距整数至少 $1/(M_0p)$，每个原始项的绝对值为 $O(\log p)$。删项后的精确零点也只在这些例外块内处理，不对 $f(0)$ 求值。其余块使用

$$
|f'(x)|=|\pi\cot\pi x|
\le C'/\operatorname{dist}(x,\mathbb Z).
$$


按距每个固定零点的网格距离求和，误差至多
$C''\sum_{\ell\le p}\ell^{-1}=O(\log p)$。不足一个完整块的末尾至多 $d-1$ 项，也为 $O(\log p)$。

对 (T13) 剩余的一维和同样分离有限个对数零点：每个普通网格区间用导数积分界，接触零点的区间直接积分 $\log|x-x_0|$。于是

$$
\sum_{k=0}^{p-1}f\!\left(\frac{ab_p(k+v)}{Np}\right)
=\frac pd\int_0^1f\!\left(\frac{acx}N\right)\,dx+O(\log p)
=-\frac{Np}{\pi acd}\Lambda\!\left(\frac{\pi ac}N\right)+O(\log p).
$$


两个位移相加，再乘 $aq_a$ 并对 $a$ 求和。分母正弦在固定基域 coset 中只有固定的非零绝对值，其对数贡献为 $O(1)$。这证明 (T10)。对节点用固定整数权相加、再乘 $\varepsilon_n$，即得 (T11)。证毕。

**推论 4（每个相对 coset 的增长峰与共同进程）。** 对每个 $u$ 可选择
$d_u,c_u$，使 $p\equiv1\pmod{d_u}$ 时有

$$
\log\sigma_{b_{u,p}}Z_{n,p}
=\kappa_up+O(\log p),\qquad\kappa_u>0.
\tag{T14}
$$


**证明。** 由 (T0) 选一个 $\Xi_v(q)\ne0$。利用 CRT 选择
$d_u\equiv u^{-1}v\pmod N$，且 $d_u$ 为与所有活跃 $a$ 互素的奇数，另取 $d_u\ge3$。令

$$
t_u=1+kd_u,\qquad c_u=ud_u-M_0(1+kd_u).
$$


当整数 $k$ 向两侧变化时，$c_u$ 可以任取正号或负号。选择其符号与
$\varepsilon_n\Xi_v(q)$ 相反。因为 $c_u\equiv ud_u\pmod N$，
$\Xi_{c_u}(q)=\Xi_v(q)$；(T11) 的

$$
\kappa_u=-\frac{2N\varepsilon_nW\Xi_v(q)}{\pi c_ud_u}
$$


严格为正。同时 $t_u\equiv1\pmod{d_u}$，全部 coset 的素数条件只需同时取
$p\equiv1\pmod{\operatorname{lcm}_ud_u}$。证毕。

即使加上 $\Xi_1(q)=0$，增长仍发生在指定嵌入上方的真实相对群中；它并非来自把原关系作共轭。

## 5. 全部大峰的统一局部化

一个增长峰未必能支配带符号特征和。本节控制所有指数大峰的标签，从而在一条共同进程上确定它们的二次特征符号。

**引理 5（正弦奇点的统一网格尾界）。** 对整数 $K\ge2$，若
$x_1,\ldots,x_m$ 为非零且互异的 $K$ 等分网格点，设
$f_T(x)=\max(f(x),-T)$，$T>0$，则

$$
0\le\sum_{j=1}^m(f_T(x_j)-f(x_j))
\le\frac K2e^{-T},\qquad
0\le\int_0^1f_T(x)\,dx\le\frac12e^{-T}.
\tag{T15}
$$


**证明。** 令 $\delta=e^{-T}/4$。因
$2|\sin\pi x|\ge4\operatorname{dist}(x,\mathbb Z)$，尾项仅在
$\operatorname{dist}(x,\mathbb Z)<\delta$ 处存在，且至多为
$\log(\delta/\operatorname{dist}(x,\mathbb Z))$。两侧网格合计至多

$$
2\sum_{j=1}^{\lfloor\delta K\rfloor}\log(\delta K/j)\le2\delta K.
$$


末项不等式来自递减函数的积分界
$\sum_{j\le y}\log(y/j)\le y$。积分版本为
$2\int_0^\delta\log(\delta/x)\,dx=2\delta$。
再用 $\int_0^1f=0$ 即得 (T15)。证毕。

**引理 6（固定阶统一有理标签局部化）。** 固定 $N,q,n$ 和上述 $Z$。
对任意 $\epsilon>0$，存在整数 $K_*,C_*\ge1$ 及 $p_0$，使对任意
$p>p_0$ 和任意模 $M_0p$ 单位 $b$，若

$$
|\log\sigma_bZ_{n,p}|>\epsilon p,
$$


则存在整数 $d,r,c$，满足

$$
1\le d\le K_*,\qquad0<|c|\le C_*,
\qquad db=Nrp+c.
\tag{T16}
$$


常数与 $p,b$ 无关。相同结论适用于 $n=1$ 的
$|\log\sigma_b\alpha_p(1/2)|$。

**证明。** 固定活跃 $a$ 及位移 $v$，采样点

$$
\frac{ab(k+v)}{Np}\pmod1,\qquad0\le k<p,
$$


是 $M_0p$ 网格上的非零互异点。这里 $(ab,M_0p)=1$；不同 $k$ 的相等会要求
$Np\mid k-\ell$，不可能。因此 (T15) 给截断误差至多
$(M_0/2)p e^{-T}$，一致于全部 $b$。

$f_T$ 是连续周期函数。给定 $\delta>0$，取有限实三角多项式
$P(x)=\sum_{|m|\le M}c_me^{2\pi imx}$ 满足
$\|P-f_T\|_\infty<\delta$。其常数项绝对值至多
$e^{-T}/2+\delta$。有限几何和给

$$
\left|\sum_{k=0}^{p-1}e^{2\pi imab(k+v)/(Np)}\right|
\le\min\left\{p,\frac1{2\|mab/(Np)\|}\right\}.
\tag{T17}
$$


这里的逼近可以取 Fejér 平均；$f_T$ 的 Lipschitz 常数至多
$2\pi e^T$，所以给定 $\delta$ 后可有效选取 $M$。因而以下常数不是
依赖紧致性、却无法找到的隐藏选择。

先取 $T$ 充分大，再取 $\delta$ 充分小，最后取常数 $H$ 充分大。
若所有 $1\le j\le M\max\{a:q_a\ne0\}$ 都有
$\|jb/(Np)\|\ge H/p$，则 (T15)–(T17) 使每个正弦对数和的绝对值任意小于给定常数乘 $p$。对有限个 $a$、节点、位移用其固定权相加，仍可使绝对值小于 $\epsilon p/2$。分母正弦的对数只取有限个固定基域共轭值，贡献为 $O_{N,q,n}(1)$，由 $p_0$ 吸收。

所以超过 $\epsilon p$ 时，必有某个 $1\le d\le K_*$ 及整数 $r$ 使
$|db-Nrp|<NH$。置 $c=db-Nrp$；这是有界整数，且不能为零：否则
$p\mid db$，而 $p>K_*$、$(b,p)=1$。取 $C_*=\lceil NH\rceil$ 即得。
此处不必把 $r/d$ 约分，也不必假定 $d$ 与 $N$ 互素。证毕。

## 6. 一个共同素数进程上的完整 Gauss 范数增长

**定理 7（原整化乘积的固定阶全共轭增长）。** 对每个固定偶数
$N\ge4$、$q\ne0$、$n=2^s$，存在整数 $Q\ge1$，使对所有充分大的素数
$p\equiv1\pmod Q$，

$$
G_{n,p}:=\mathcal C_p(Z_{n,p}-1)\in\mathcal O_{L_0},
\qquad\rho_u(G_{n,p})>0
$$


对全部实嵌入同时成立，且存在常数 $\kappa_u>0$ 使

$$
\liminf_{\substack{p\to\infty\\p\equiv1\ (Q)}}
\frac{\log\rho_u(G_{n,p})}{p}\ge\kappa_u.
\tag{T18}
$$


因而

$$
\liminf_{\substack{p\to\infty\\p\equiv1\ (Q)}}
\frac{\log|N_{L_0/\mathbb Q}G_{n,p}|}{p}
\ge\sum_u\kappa_u>0.
\tag{T19}
$$


相同进程上，相对迹
$\operatorname{Tr}_{L_p/L_0}(Z_{n,p}-1)$ 也在每个实嵌入正向指数增长。

**证明。** 对每个 $u$，取推论 4 的 $\kappa_u,d_u$，以及
$0<\epsilon<\min_u\kappa_u$。用引理 6 得 $K_*,C_*$。置
$J=\max(K_*,C_*,2)$，并取

$$
Q=8M_0\left(\prod_ud_u\right)\operatorname{lcm}(1,\ldots,J).
\tag{T20}
$$


这不是最小模数，但合法且完全有限。对 $p\equiv1\pmod Q$，二次互反律与
$p\equiv1\pmod8$ 保证每个满足
$1\le d\le K_*$、$0<|c|\le C_*$ 的整数 $cd$ 都是模 $p$ 二次剩余。
(T16) 给 $db\equiv c\pmod p$，故

$$
|\log\sigma_bZ|>\epsilon p
\quad\Longrightarrow\quad\chi_p(b)=\chi_p(cd)=1.
\tag{T21}
$$


因此 $\chi_p(b)=-1$ 的全部项都满足 $0<\sigma_bZ\le e^{\epsilon p}$。
每个基域 coset 中，(T14) 提供一项
$\sigma_{b_{u,p}}Z=\exp(\kappa_up+O(\log p))$；充分大时其特征必为 $+1$。

因为 $\sum_{b\equiv u}\chi_p(b)=0$，常数 $-1$ 从 (T8) 中消失。
全部 $\chi_p(b)=+1$ 的 $Z$ 项为正，负号项至多有 $p-1$ 个。因此

$$
\sqrt p\,\rho_u(G_{n,p})
\ge\exp(\kappa_up+O(\log p))-(p-1)e^{\epsilon p}>0
$$


最终成立。这证明 (T18)，对有限个基域嵌入相乘即得 (T19)。

相对迹只需 $Z$ 的全正性：
$\rho_u\operatorname{Tr}(Z-1)\ge\sigma_{b_{u,p}}Z-(p-1)$，
所以有同一指数增长。整性来自命题 2 和原 $Z$ 的整性。Dirichlet 素数定理保证这个进程的素数无限。证毕。

**定理 8（加性 Taylor 族的 $n=1$ 情形）。** 取 $n=1$，
$\sum aq_a\le0$，记 $\alpha=\alpha_p(1/2)$、
$B_{1,p}=1-(\alpha-2)^2$。存在整数 $Q$，使对全部充分大的素数
$p\equiv1\pmod Q$，

$$
C_{1,p}:=\mathcal C_p(B_{1,p})
\in\mathcal O_{\mathbb Q(\zeta_{2N})^+}
$$


在全部实嵌入均为负，且存在正数 $\kappa_u$ 满足

$$
\liminf\frac{\log|\rho_uC_{1,p}|}{p}\ge2\kappa_u,\qquad
\liminf\frac{\log|NC_{1,p}|}{p}\ge2\sum_u\kappa_u>0.
\tag{T22}
$$


这些下极限均沿 $p\equiv1\pmod Q$。同一进程上
$\operatorname{Tr}B_{1,p}$ 在全部实嵌入亦负向指数增长。

**证明。** 取 $\varepsilon_n=1,W=1$，对 $\alpha$ 用推论 4 得增长率
$\kappa_u>0$；用引理 6 局部化 $\log\alpha$，如定理 7 选择 $Q$。
对任意正数 $x$，

$$
B(x)=1-(x-2)^2\le1,\qquad -B(x)\le x^2+3.
$$


增长峰的 $\alpha=\exp(\kappa_up+O(\log p))$，故其
$B=-\exp(2\kappa_up+O(\log p))$。全部 $\chi_p(b)=-1$ 的项有
$\alpha_b\le e^{\epsilon p}$，所以
$-B(\alpha_b)\le e^{2\epsilon p}+3$；其余 $+1$ 项的 $B$ 至多为 1。因而

$$
\sqrt p\,\rho_uC_{1,p}
\le-\exp(2\kappa_up+O(\log p))
+(p-1)(e^{2\epsilon p}+4)<0,
$$


因为 $\epsilon<\min_u\kappa_u$。这给出 (T22)。迹的上界更直接：
$\rho_u\operatorname{Tr}B\le(p-1)-(\alpha_{b_{u,p}}-2)^2$。证毕。

这些是实际同一对象的全共轭下界。它们即使加上 $\Xi_1(q)=0$ 也成立，因为证明只使用合法的全 regulator 非零性与实际正弦乘积。它们没有断言每个素数进程都增长，更没有排除选择 $n,p$ 同时增长后的新机制。

## 7. 固定有限个特征不能形式地继承非零性

固定域下降还有一个独立问题：原数非零，不保证某个预先选定的二次或有限阶投影非零。

取奇素数 $\ell$、$p\equiv1\pmod{2\ell}$，令
$H_\ell\subset\mathbb F_p^\times$ 为指数 $\ell$ 的子群，并置

$$
X=\ell\sum_{h\in H_\ell}\zeta_p^h+1.
$$


$X$ 为非零实代数整数。实性来自 $-1\in H_\ell$；若 $X=0$，则代数整数
$\sum_{h\in H_\ell}\zeta_p^h=-1/\ell$，矛盾。
同时 $\operatorname{Tr}_{\mathbb Q(\zeta_p)/\mathbb Q}X=0$。
对任意其阶不整除 $\ell$ 的非平凡特征 $\chi$，

$$
\sum_{g\in\mathbb F_p^\times}\chi(g)\sigma_g(X)
=\ell\tau_\chi\sum_{h\in H_\ell}\overline{\chi(h)}=0.
$$


所以有限个有界阶特征可以全部漏掉某个真实非零整元。此例没有被假装成
$B_{n,p}$ 或 $Z_{n,p}-1$；它说明这些对象的投影若要继承非零性，必须证明对象专属的额外引理。

## 8. 精确计算与本轮边界

[verify_trace_fusion.py](../verify_trace_fusion.py) 使用
[verify_route8.py](../../initial/verify_route8.py) 的纯标准库有理多项式圆分环。
它逐项构造实际 $\alpha,B,Z$，用完整相对 Galois 和核对 (T1)、(T6)，再核验下降结果的整系数与实性。有限示例的 $q$ 都是已知非零周期方向；它们没有被用作假定零关系的实验替身。

[trace_fusion_results.json](../trace_fusion_results.json) 记录的运行结果为
PASS：9 组参数、每组 $B$ 与 $Z-1$ 两个实际对象的完整 Galois 和检查；
另有 $n=1,2,4$、$p=97,193,577$ 的 9 组 80 位 cusp 诊断。后者只核对
公式尺度，既不认证渐近阈值，也不替代引理 3 的证明。

精确例子 $N=4,n=1,q=(-1)$，用 $\sqrt2=\eta-\eta^3$ 表示：

| $p$ | $\operatorname{Tr}B_{1,p}$ | 实二次 Gauss 下降 $\mathcal C_p(B_{1,p})$ |
| --- | --- | --- |
| 3 | $-514-352\sqrt2$ | $-288-208\sqrt2$ |
| 5 | $-59108-41648\sqrt2$ | $-26272-18640\sqrt2$ |
| 7 | $-6273798-4436096\sqrt2$ | $-2371200-1676736\sqrt2$ |
| 11 | $-70304031242-49712436832\sqrt2$ | $-21197448096-14988865296\sqrt2$ |

这些小素数未被声称属于定理 7–8 的巨大共同进程；其他基域共轭在小素数时可以异号。

剩余正向问题已更具体：

- 对 $n\ge2$ 的新加性 $B$，混合符号权允许真正的 cusp 主项抵消；本稿没有证明其二次投影的大峰必然非零，也没有证明它们能完全消失。
- 在定理 7–8 未处理的素数进程，特征符号可能使不同峰抵消。要成为证明路线，必须控制相同代数数的实际相消与所有基域共轭，并证明投影非零。
- 若让 $n$ 增长，本文的 $K_*,C_*,Q$ 与 cusp 常数依赖 $n$；固定阶结论不能直接移植成增长阶障碍或增长阶成功。
- 一般有限阶 Gauss 下降的整性是严格的正向代数桥梁；其解析小量和非零性仍需对象专属的新定理，不能由整性或原指定嵌入误差推出。

本稿产出了一个可执行的固定域下降机制，以及一个排除其“自动小量”解释的全共轭渐近定理；没有把它登记为 Milnor 猜想的完整证明。

