# 密集零点族的平方情形预算障碍与半周期导数变化

阅读维护说明（2026-10-18）：本页完整保留[REPORT_ZH.md](REPORT_ZH.md)的正文、公式、论证及原有复核陈述，只规范公式分隔符和空行。原稿字节与指纹不变。本批按用户要求只整理已有本地结果，没有复跑计算程序，也未新增独立数学审稿；范围、版本差异和证据入口见[本地成果整理记录](../../../history/docs/local-research-organization-2026-10-18.md)。

---

2026-10-15。本稿是本地数学推导；没有完成主猜想。沿用 [密集零点 Hankel 族](../dense-zero-hankel-20261013/REPORT_ZH.md) 的固定方向、系数域及记号，不修改旧构造、MAIN 或 BLOCKER。本稿的第一部分严格排除一个**证书方案**的全部平方参数；第二部分给出保持原周期的具体新泛函，尚没有它的净负预算。

## 1. 平方族的现有证书不可能靠调参获胜

固定偶数 $M\ge4$、正整数 $A,B,C$，满足 $B+C\le A$，令 $a=An,b=Bn,d=Cn$，并取旧族的 $s=2$。令 $\beta_p(n)$ 为旧稿 (4.3) 的完整 mixed-minor 下界，$\beta_p^{\rm coarse}$ 为 (4.4)。在满足旧稿局部假设时取两者的最大值，否则用粗界，记所得下界为 $\widehat\beta_p$。定义此特定证书的每嵌入有限处费用

$$
E_n=-\sum_{p\le Ma}\widehat\beta_p\log p.
$$

**定理 1。** 对全部上述参数，有

$$
\liminf_{n\to\infty}\frac{E_n}{n^2}\ \ge\ (M-2)AC.
\tag{1.1}
$$

这里是**已知下界所产生的整数化费用的下界**，不是实际分母理想费用的下界；新的更强局部信息可能降低实际费用。

**证明。** 对 $p\nmid M$ 且 $p^2>Ma+b$，先按 $p$ 的位置给出优化问题的明确可行分配。由于 $d\le a$，也有 $p^2>d$。

1. 若 $p\le a$，写 $d=hp+v$、$0\le v<p$。给 $v$ 个剩余类分配 $m_\rho=h+1$，其余分配 $h$。这是合法的：所有 $p$ 个类均出现；令 $k=\lfloor a/p\rfloor\ge1$，各类 rank cap 至少 $2k$，而 $h+1\le k+1\le2k$。平方族有 $0\le\kappa_\rho\le4$，故

$$
   \sum_\rho[m_\rho^2+(\kappa_\rho-3)m_\rho]
   \le ph^2+(2h+1)v+d.
$$

   同时 $2\sum_{i<d}v_p(i!)=ph(h-1)+2hv$，相减得 $\beta_p\le2d$。

2. 若 $a<p\le Ma/2$，所有极点指标 $0\le j\le a$ 属于不同类，$p>a\ge b,d$，故 $\kappa_j\in\{0,2\}$。任取 $d$ 个类，各给 $m_j=1$；每类费用 $\kappa_j-2\le0$，factorial 无贡献，所以 $\beta_p\le0$。

3. 若 $Ma/2<p\le Ma$，仍有 $\kappa_j\in\{0,2\}$。不为零的类只能对应某个正整数 $h$ 满足 $Mj<hp\le Mj+b$。因为 $p>Ma/2$、$b\le a$、$M\ge4$，这样的倍数只有 $p,2p$。每个倍数排除至多 $\lfloor b/M\rfloor+1$ 个 $j$，所以零赋值类至少有

$$
   a+1-2(\lfloor b/M\rfloor+1)
   \ge a-b\ge d.
$$

   第一个不等式用到 $b-2\lfloor b/M\rfloor\ge1$。给其中 $d$ 个类各分配 1，得到 $\beta_p\le-2d$。反向由 $m^2+(\kappa-3)m\ge-2m$ 得 $\beta_p\ge-2d$，所以

$$
   \beta_p=-2d\qquad(Ma/2<p\le Ma).
   \tag{1.2}
$$

大素数粗界是 $-2d$，取最大值不破坏以上三种界。固定坏素数与 $p\le\sqrt{Ma+b}$ 使用粗界，其费用非负；它们不会削弱下界。删掉有限坏素数只产生 $o(n^2)$ 差别。写 $\vartheta(x)=\sum_{p\le x}\log p$，以上给出

$$
E_n\ge 2d[\vartheta(Ma)-\vartheta(Ma/2)]-2d\vartheta(a)+o(n^2).
$$

由素数定理 $\vartheta(x)=x+o(x)$ 得 (1.1)。这是固定参数下的渐近定理，无须对素数积分作浮点近似。证毕。

**定理 2。** 同时使用旧稿主嵌入的仿射 majorant／sech 证书 (6.3)、其余嵌入证书 (6.1)，无论实际首 Fourier 频率是多少、怎样选择合法的 $c_1,\lambda$，该平方族完整证书的二次系数严格为正。因此这些证书不能在任何合法平方参数或非零子列上给出整数范数趋零。

**证明。** 置

$$
f(t)=(1+t)\log(1+t)-t\log t\quad(t>0).
$$

直接将旧稿相位 (6.2) 在竖线实端点代入，得到与 $s$ 无关的恒等式

$$
g(B)=-2A f\!\left(\frac{B}{MA}\right).
\tag{1.3}
$$

任何 $g(B+iy)\le c_1+\lambda|y|$ 的全局 majorant 都必须满足 $c_1\ge g(B)$。实际 Fourier 首频 $1\le a_*<M/2$ 给 $\omega=2\pi a_*/M<\pi$；$0\le\lambda<\omega$ 时 $\gamma=\omega-\lambda<\pi$，所以

$$
Cc_1+C^2\log\frac{\pi}{2\gamma}
\ge -2AC f(1/M)-C^2\log2
\ge -AC[2f(1/M)+\log2].
\tag{1.4}
$$

这里使用 $B\le A$、$C\le A$ 及 $f'(t)=\log(1+1/t)>0$，没有把实际频率替换成首频 1。其余每个嵌入的旧稿 (6.1) 证书系数非负：$\mathcal K\ge0$，而 $MA/(4C)\ge1$。

令 $r=[K:\mathbb Q]\ge1$。由定理 1，完整证书系数至少为

$$
AC\{r(M-2)-2f(1/M)-\log2\}
\ge AC\delta_M,
\qquad
\delta_M=M-2-2f(1/M)-\log2>0.
\tag{1.5}
$$

最后的严格正性可以不用浮点数：$\delta_M$ 随 $M\ge4$ 增加，且

$$
2\delta_4=4-\log(3125/64)>0.
$$

例如 $e^4>\sum_{k=0}^7 4^k/k!>3125/64$，后一式为有理数严格不等式。证毕。

这个结果比固定参数、$M\to\infty$ 的旧限制强：它覆盖任意固定 $M\ge4$ 的全部合法 $(A,B,C)$ 平方族、真实首频及全数域费用。即使仿射 majorant 及有限乘积余项将来全部认证，现有常数接口仍不能转负。定理没有给实际 $J_n$ 的下界，没有排除更强真实局部内容、另一种实处估计、非平方 $s$ 或另一族；尤其不能把它写成主猜想的否定结论。

## 2. 半周期导数族：消去一次周期的合法变化

原周期序列满足 $U(k+L)=-U(k)$，其中 $L=M/2$。直接把双极点格从 $M$ 改成 $L$ 会引入加权一次周期 $\sum_j(-1)^j e_j$，普通留数和为零不能消去它。下面以整体导数避免该问题。

令 $a,b,s$ 为正整数，定义

$$
f_n(t)=(-1)^{sb}\frac{L^a a!}{(b!)^s}
\frac{\prod_{i=1}^b(t-i)^s}{\prod_{j=0}^a(t+Lj)}.
\tag{2.1}
$$

取 $\deg P\le a-sb$，使 $f_nP$ 为真分式。其简单极点留数为

$$
c_jP(-Lj),\qquad
c_j=(-1)^jw_j,\quad
w_j=\binom aj\binom{Lj+b}{b}^{s}\in\mathbb Z_{>0}.
\tag{2.2}
$$

定义

$$
\widetilde{\mathcal L}_n(P)=\sum_{k\ge1}U(k)(f_nP)'(k).
$$

**命题 3。** 此和绝对收敛，且保持同一原周期：

$$
\boxed{
\widetilde{\mathcal L}_n(P)
=-\xi_q\sum_{j=0}^a w_jP(-Lj)
 +\sum_{j=0}^a w_jH_2(Lj;q)P(-Lj).}
\tag{2.3}
$$

**证明。** $f_nP=\sum_jc_jP(-Lj)/(t+Lj)$，整体求导后只有双极点，并且为 $O(t^{-2})$。由反周期恒等式

$$
\sum_{k\ge1}\frac{U(k)}{(k+Lj)^2}
=(-1)^j[\xi_q-H_2(Lj;q)],
$$

逐项代入即得 (2.3)。这里不是对 $f_n$ 单独求导后再乘 $P$；后者会留下 $P'$ 引起的一次周期。完整导数构造没有 $H_1$、对数周期或新增二阶周期。若 $s\ge2$，$1,\ldots,b$ 仍是 $(f_nP)'$ 的零点。证毕。

对于 $d\times d$ Hankel 矩阵，取 $P=t^{i+j}$，要求

$$
sb+2d\le a+2.
\tag{2.4}
$$

其代数矩为 $\widetilde F_n(P)=\sum_jw_jH_2(Lj;q)P(-Lj)$。在 falling-binomial 基中，$\operatorname{lcm}(1,\ldots,La)^2\widetilde F_n(p_ip_j)$ 为代数整数。此为原域、全部素数的粗整性；未宣称足以获胜。

该改变把极点步长减半，也把同样 $a,b$ 下的高矩容量减半。渐近令 $a=An,b=Bn,d=Cn$，须 $A\ge sB+2C$，不能保留旧 $sB+2C\le2A$ 的参数约束。比如 $M=12,s=2,(A,B,C)=(4,1,1)$ 的有限尾支持为 $La=24n$；这只是值得继续计算的候选，不能据此宣称相对所有旧参数有净收益。新族还需自己的同一非零无限子列、所有局部子式费用、实际 Fourier 轮廓估计和全部其它嵌入成本。

## 3. 核验范围与下一项真正有用的输入

[check.py](check.py) 用整数最优化精确核对定理 1 的三个局部区间，并以有理数核对 $\delta_4>0$ 的证书；用符号恒等式核对半周期族的留数、整体导数和缺少一次极点。结果记录在 [result.json](result.json)。有限检查只排查公式与实现错误；定理 1–2 的全参数结论来自正文证明。

应停止对旧平方族现有证书做参数扫描。下一项可改变结论的工作是：证明旧族更强的实际局部内容或不同实处估计，或对 (2.1) 的新对象建立完整的净预算。只有同一非零无限子列上完整整数范数证书趋零，才接近主猜想收尾；本稿没有这一结论。
