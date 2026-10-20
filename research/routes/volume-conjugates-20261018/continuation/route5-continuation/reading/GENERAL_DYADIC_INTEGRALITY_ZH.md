# 二次幂位移滤波的全采样整化

> 阅读维护：2026-10-20。来源：[逐字节原件](../GENERAL_DYADIC_INTEGRALITY_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


本地推导日期：2026-10-18。基线为 Lobachevsky 项目提交
`c1415b65b05e3f5e670587fd0ad5226419b377ad` 的
`research/routes/volume-transforms-20261013/REPORT_ZH.md`。
根代理与 integer_audit 独立核查。下述定理扩展原构造的合法参数范围；不构成一般 Milnor 猜想的证明。

## 1. 固定对象

固定偶数 $N\ge4$、整数方向 $q=(q_a)_{a\in I_N}$、二次幂
$n=2^s\ge2$，以及任意正整数 $m$。不要求 $m$ 为素数，
不要求 $m\equiv\pm1\pmod{2n}$，也不要求 $m$ 与活跃下标互素。
令

$$
N=2^e u,\quad m=2^v m_o,\quad u,m_o\ \text{为奇数},\quad
M=2nNm,\quad L=\mathbb Q(\zeta_M)^+,
\quad D=u m_o.
$$


沿用原稿的本原整权 $w_r$、节点 $t_r=r/(2n)$，并定义

$$
\begin{aligned}
F_{m,a}(t)&=
\frac{\prod_{k=0}^{m-1}
2\sin\frac{\pi a(k+t)}{Nm},
2\sin\frac{\pi a(k+1-t)}{Nm}}
{2\sin\pi t},\\
\Gamma_{n-1,m}&=\prod_{a\in I_N}\prod_{r=1}^n
F_{m,a}(t_r)^{a q_a w_r}.
\end{aligned}
$$


对每个 $a,r$ 定义带重数的整数计数

$$
C_{a,r}=
\#\{0\le k<m:D\mid a(2nk+r)\}
+\#\{0\le k<m:D\mid a(2nk+2n-r)\}.
$$


当 $r=n$ 时，两组相同，仍分别计数。

## 2. 全有限处定理

令

$$
\boxed{
\beta_{n,m}(q)=
\sum_{a\in I_N}\sum_{r=1}^n
a q_a w_r\,2^{v_2(r)-s}
\bigl(2^{-e-v}C_{a,r}-1\bigr).
}
\tag{1}
$$


对 $L$ 中每个素理想 $\mathfrak P$，采用整数赋值
$v_{\mathfrak P}$ 及绝对分歧指数 $e(\mathfrak P/\ell)$，有

$$
\frac{v_{\mathfrak P}(\Gamma_{n-1,m})}{e(\mathfrak P/2)}
=\beta_{n,m}(q)\quad(\mathfrak P\mid2),
\qquad
v_{\mathfrak P}(\Gamma_{n-1,m})=0\quad(\mathfrak P\nmid2).
\tag{2}
$$


因此取 $\varepsilon\in\{1,-1\}$ 使
$\varepsilon\beta_{n,m}(q)\ge0$，则

$$
Z=\Gamma_{n-1,m}^{\varepsilon}\in\mathcal O_L,
\qquad Z-1\in\mathcal O_L.
\tag{3}
$$


若 $\beta=0$，则 $\Gamma$ 是单位；若 $\beta\ne0$，则
$\Gamma\ne1$ 已由有限赋值无条件保证。

### 证明

设 $\xi=\zeta_M$。每对分子正弦有准确的弦表示

$$
2\sin\frac{\pi a(2nk+r)}M\,
2\sin\frac{\pi a(2nk+2n-r)}M
=-\xi^{-an(2k+1)}
(1-\xi^{a(2nk+r)})(1-\xi^{a(2nk+2n-r)}).
\tag{4}
$$


相位为根单位，不贡献有限赋值。因为 $a$ 是奇数，且
$1\le r\le n$，两个指数的二进赋值都恰为 $v_2(r)$。
对应根的阶的二部分因此恰为
$2^{s+1+e+v-v_2(r)}$，至少为 $4$。
圆分弦 $1-\zeta_h$ 仅在 $h$ 为素数幂时不是单位：
其多项式范数为 $\Phi_h(1)$。这里根阶始终含至少一个四次根因子，
所以非单位只可能来自纯二次幂阶。

根阶为纯二次幂当且仅当其奇部分消失，也就是
$D\mid a(2nk+r)$，或第二条网格的相应条件。
在该情形下，每个二上素理想的标准化赋值均为

$$
\frac1{\varphi(2^{s+1+e+v-v_2(r)})}
=2^{v_2(r)-s-e-v}.
$$


固定分母 $2\sin(\pi r/(2n))$ 的标准化二赋值为
$2^{v_2(r)-s}$，并无其他有限赋值。乘上实际指数
$a q_a w_r$ 后相加，正好得到 (1)—(2)。

每个正弦对为余弦之差，属于 $L$；又因 $Nm$ 偶，
$4n\mid M$，固定分母也属于 $L$。上述计算可先在完整圆分域中进行，
再由扩张赋值的兼容性下降到 $L$。负整数指数已包含在 (1) 中。
这证明 (3)。

## 3. 二次幂分母的简式

若 $N=2^e$，令

$$
T_n=\sum_{r=1}^n w_r2^{v_2(r)-s},\qquad S=\sum_a a q_a.
$$


由于 $D=m_o$，每条同余条件在 $0\le k<m$ 中恰有
$2^v\gcd(a,m)$ 个解。因此

$$
\boxed{
\beta_{n,m}(q)=T_n
\left(2^{1-e}\sum_a a q_a\gcd(a,m)-S\right).
}
\tag{5}
$$


已证明的二进权定理给
$v_2(w_n)=0$ 及
$v_2(w_r)=s+1-v_2(r)$（$r<n$），所以 $T_n$ 是奇整数，
尤其不为零。公式 (5) 还说明 $m$ 的二部分完全不改变这里的有限赋值。

## 4. 与已有小量、非零性及平方根的接合

原稿的增长阶误差与非零性定理本来就对所有 $m\ge1$ 成立。
由本定理，整化不再需要把 $(n,m)$ 限制在原来的素数同余子族。
具体地，对固定 $N,q\ne0$，若
$\Xi_1=0$、$n\ge L_0(N,q)$，则同一个 $Z$ 同时满足
整性、非零性以及

$$
0<|Z-1|\le
\exp\!\left(\frac{32A m R}{3n(4m^2)^n}\right)-1,
\quad A=\sum_a a|q_a|,
\quad R=\sum_r|w_r|.
\tag{6}
$$


二进权的奇偶性也对所有 $m$ 保持成立。非中央权为偶数，中央项是正弦平方乘积，
故 $Z$ 全正。因为 $4Nm\mid M$、$8\mid M$，既有同域平方根

$$
Y=
\left[
\left((\sqrt2)^{-S}\prod_aP_m(\pi a/N)^{a q_a}\right)^{w_n}
\prod_{r<n}\alpha_m(t_r)^{w_r/2}
\right]^{\varepsilon}
$$


仍属于 $L$，并由 $Y^2=Z$ 得 $Y\in\mathcal O_L$。
这一步没有声称 $Y$ 全正。

设 $d=[L:\mathbb Q]=\varphi(M)/2$。由有限处乘积公式以及 $Z$ 全正，

$$
N_{L/\mathbb Q}(Z)=2^{d|\beta|},\qquad d|\beta|\in\mathbb Z_{\ge0}.
\tag{7}
$$


证明目标依旧是同一实际对象 $Z-1$ 的全共轭范数上界。
扩大合法参数范围并不自动使式 (6) 的指定嵌入误差支付全部共轭费用。

## 5. 精确复核的范围

伴随程序 `verify_general_integrality.py` 以整数 gcd 和有理赋值进行两条独立计算：
一条逐弦计算真实根阶，另一条使用 (1) 的整除计数。
它还检查简式 (5)、$d\beta$ 的整数性，以及旧素数子族公式的恢复。
有限检查用于核对实现；一般结论依据第 2 节的逐弦证明。
