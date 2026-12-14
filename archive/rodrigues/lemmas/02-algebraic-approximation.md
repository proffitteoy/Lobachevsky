# 引理 2：完整有限和给出的代数逼近

本引理固定 [MAIN](../MAIN.md) 的代数对象；衰减和非零首项由[引理 3](03-rodrigues-family.md)证明。来源：[Rodrigues 报告式 (1)—(5)、(19)—(20)](../../../experiments/results/2026-09-26-rodrigues/REPORT_ZH.md)。

## 系数域与级数

固定偶数 $M\ge4$，置 $h=M/2$、$r=\varphi(M)/2$、$\zeta=e^{2\pi i/M}$、$K=\mathbb Q(\zeta+\zeta^{-1})$。定义

$$
u_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}},\qquad
U_q(k)=\sum_{a\in I_M}q_au_{ak}.
$$

由 $u_0=0,u_1=1$ 和 $u_{k+1}=(\zeta+\zeta^{-1})u_k-u_{k-1}$，可知 $u_k\in\mathcal O_K$。Fourier 展开给出

$$
\xi_q=\sum_{a\in I_M}q_a\frac{2\Lambda(\pi a/M)}{\sin(2\pi/M)}
=\sum_{k\ge1}\frac{U_q(k)}{k^2}.
$$

所有 $a\in I_M$ 为奇数，故 $U_q(k+h)=-U_q(k)$。系数周期且有界，级数绝对收敛。Fourier 归一化亦见[恒等式笔记](../../../notes/identities.md)。

令 $s_j(q)=\sum_{k=1}^{hj+r}U_q(k)/k^2$ 及 $C_q(t)=\sum_{v=1}^hU_q(r+v)t^{r+v-1}$。用 $k^{-2}=\int_0^1t^{k-1}(-\log t)\,dt$ 和反周期性求整个尾项，得到

$$
\xi_q-s_j(q)=(-1)^j\int_0^1
\frac{C_q(t)t^{hj}(-\log t)}{1+t^h}\,dt.
$$

## 有限代数构造

对整数 $n,L\ge0$，令

$$
a_{j;n,L}=\binom nj\binom{n+L+j}{n},\quad
A_{n,L}=\sum_{j=0}^na_{j;n,L},\quad
B_{n,L}(q)=\sum_{j=0}^na_{j;n,L}s_{L+j}(q),\quad
b_{n,L}(q)=B_{n,L}(q)/A_{n,L}.
$$

权重和 $A_{n,L}$ 都是正整数，$b_{n,L}(q)\in K$。主线固定 $n=3m,L=m$，简记为 $A_m,B_m,b_m$。若

$$
\mathscr L_m=\operatorname{lcm}(1,\ldots,4hm+r),\qquad
D_m=A_m\mathscr L_m^2,
$$

则 $D_mb_m(q)=\mathscr L_m^2B_m(q)\in\mathcal O_K$。$D_m$ 是可用的共同整数分母，未声称它是最简分母或其 $r$ 次幂等于真实分母理想范数。

## 全嵌入的界

任意实嵌入 $\sigma$ 由 $\zeta\mapsto\zeta^b$ 诱导。因为 $|\sin(2\pi b/M)|\ge\sin(2\pi/M)\ge4/M$，

$$
|\sigma U_q(k)|\le\frac M4\|q\|_1.
$$

定义 $\xi_\sigma(q)=\sum_{k\ge1}\sigma(U_q(k))/k^2$，便有 $|\xi_\sigma(q)|\le M\|q\|_1/2$。这是在每个嵌入上重新定义的明确收敛级数，没有对未知周期施加未经定义的 Galois 作用。[引理 3](03-rodrigues-family.md)给出的同一个有理证书将控制这些级数与 $\sigma b_m(q)$ 的差。
