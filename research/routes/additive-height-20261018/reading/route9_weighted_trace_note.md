# 线路 9：低高度圆分整数权的相对迹与精确基准域主项

> 阅读维护：2026-10-20。来源：[逐字节原件](../route9_weighted_trace_note.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


## 0. 对象与量词

本文使用 route9_additive_filter_note.md 的非零代数整数 B=B_{n,p}（也允许 B^0），并保留全部参数：

$$
n=2^s\ge2,\quad N\ge4,\quad N\equiv0\pmod2,
\quad M=2nN,\quad p\nmid M.
$$


其中 p 为奇素数。

为了精确写出系数，先区分完整圆分域与实子域：

$$
K=\mathbb Q(\zeta_M),\quad E=\mathbb Q(\zeta_{Mp}),
\qquad K^+=\mathbb Q(\zeta_M)^+,\quad L=\mathbb Q(\zeta_{Mp})^+.
$$


有

$$
[E:K]=[L:K^+]=p-1,\qquad
d_0=[K^+:\mathbb Q]=\varphi(M)/2.
$$


下文所有迹恒等式对任意 B∈O_L 无条件成立；只有 B 的指定小量和非零双边界使用原关系 Ξ=0。加法滤波的非零性不会自动传递到相对迹。

## 1. 低高度的实际整数权

固定标准根

$$
a=\zeta_M,\qquad\theta=\zeta_{Mp},\qquad\theta^p=a.
$$


令

$$
U_p=\frac{1-\theta^p}{1-\theta}
=1+\theta+\cdots+\theta^{p-1},
\qquad
W_p=U_p\overline{U_p}\in\mathcal O_L.
\tag{1}
$$


全部实共轭的 W_p 均严格为正。用因式商计算高度，而不是用 p 个系数的长度计算，有

$$
h(U_p)\le h(1-a)+h(1-\theta)\le2\log2,
$$


从而

$$
\boxed{h(W_p^\ell)\le4\ell\log2\qquad(\ell\ge1).}
\tag{2}
$$


这对全部 M,p,ℓ 同时成立。W_p 是真实代数整数，式 (2) 已包括有限处。

定义实际加权相对迹

$$
\boxed{T_\ell(B)=\operatorname{Tr}_{L/K^+}(W_p^\ell B)
\in\mathcal O_{K^+}.}
\tag{3}
$$


它的环境次数确实从 d_0(p−1) 降至 d_0，但式 (3) 尚未给出小量或非零结论。

## 2. 权的峰值、其余固定标签与归一化

相对共轭可用 b mod Mp 表示，其中 b≡1 mod M、p∤b。在实域中选定固定 a 的复提升，避免重复计入 ±b。准确地，

$$
\sigma_b(W_p)=
\frac{|1-a|^2}{|1-\theta^b|^2}
=
\frac{\sin^2(\pi/M)}{\sin^2(\pi b/(Mp))}.
\tag{4}
$$


对任意固定非零带符号整数 b≡1 mod M，p 足够大时合法；记

$$
\omega_M=\left(\frac{M\sin(\pi/M)}\pi\right)^2>0.
$$


则

$$
\frac{\sigma_b(W_p)}{p^2}
\longrightarrow\frac{\omega_M}{b^2}.
\tag{5}
$$


因此指定标签 b=1 的权是约 p²，但 b=1−M、1+M 等每个固定标签的权同样是约 p²；它们与指定权之比趋于 b^{-2}，没有额外的 p 衰减。

在加法滤波的关系假设、非零阈值成立时，

$$
\frac{D_{2n}\kappa_n}{2}p^{1-2n}
\le|B_{n,p}|
\le C_{n,q}p^{1-2n},
\qquad
C_{n,q}=\frac{16D_{2n} A R_n}{n4^n}.
$$


由 |U_p|≤p，

$$
|W_p^\ell B_{n,p}|
\le C_{n,q}p^{2\ell+1-2n}.
\tag{6}
$$


对固定 n,ℓ，双边界和式 (5) 表明指定加数的阶数准确为 p^{2ℓ+1−2n}。所以若不归一化，指定加数随 p 趋零要求 ℓ≤n−1。

更关键的是：若沿某个素数子列，有 $\sigma_b(B_{n,p})\to\beta_b\ne0$，则这一固定标签对 p^{-2ℓ}T_ℓ 的贡献趋于

$$
(\omega_M/b^2)^\ell\beta_b.
\tag{7}
$$


式 (7) 是单个加数的极限，不是在没有一致控制时交换整个迹和极限。原项目的内部零点修正允许出现这样的非零极限，因此相对峰值集中本身不能忽略这些加数。route9_relative_conjugate_note.md 给出了同一 Γ 对象的带符号修正及其域；这里没有把修正中心当作自动等于 1。

## 3. 唯一整代表：系数环与遗漏的根

令 c 是 p^{-1} mod M 的任意整数代表，定义

$$
\eta=a^c.
$$


η 是本原 M 次根，是 K 内唯一满足 η^p=a 的元素。令

$$
\rho=\theta/\eta,
$$


则 ρ 是本原 p 次根。θ 在 K 上的最小多项式为

$$
Q_p(X)=\frac{X^p-a}{X-\eta}
=X^{p-1}+\eta X^{p-2}+\cdots+\eta^{p-1}.
\tag{8}
$$


由于 O_E=Z[θ]=O_K[θ]，每个 B∈O_E 都有唯一表示

$$
\boxed{
B=f(\theta),\qquad f(X)=\sum_{j=0}^{p-2}f_jX^j
\in\mathcal O_K[X].}
\tag{9}
$$


证明只需用式 (8) 的首一多项式约减任意整数多项式；次数 p−1 保证唯一性。

即使 B 是实数，f 的系数也不必在 K^+ 内。因此后文的复基准域主项必须与其共轭一起处理，才能保持实基准域和整性。

X^p=a 有全部 p 个根。E/K 的 p−1 个共轭对应除了 η 以外的所有根；η 正是计算相对迹时必须减去的那个根。对实 B，复相对迹 Tr_{E/K}B 与实相对迹 Tr_{L/K^+}B 相等。

## 4. 一阶权的精确迹公式

定义 Laurent 多项式

$$
V_p(X)=
\left(\sum_{j=0}^{p-1}X^j\right)
\left(\sum_{k=0}^{p-1}X^{-k}\right)
=
\sum_{h=-(p-1)}^{p-1}(p-|h|)X^h.
\tag{10}
$$


在 θ 处 V_p(θ)=W_p。对 X^p=a 的全部 p 个根求和时，

$$
\sum_{x^p=a}x^m=
\begin{cases}
p\,a^{m/p},&p\mid m,\\
0,&p\nmid m.
\end{cases}
\tag{11}
$$


对 0≤j≤p−2，式 (10) 中只有 h=−j 和 h=p−j 可能给 p 的倍数指数，后者在 j=0 时系数为零。故

$$
\sum_{x^p=a}V_p(x)x^j
=p(p-j+ja).
$$


将 f 的系数求和，再去掉遗漏根 η，得到

$$
\boxed{
T_1(B)=p^2f(1)+p(a-1)f'(1)-W_\eta f(\eta),}
\tag{12}
$$


其中

$$
W_\eta=V_p(\eta)
=\frac{(1-a)(1-a^{-1})}{(1-\eta)(1-\eta^{-1})}
\in\mathcal O_{K^+}^{\times}.
\tag{13}
$$


W_η 为单位，因为 (1−η^p)/(1−η) 及其倒数都是几何和：p 与 M 互素，所以可选正整数 t 使 pt≡1 mod M，并用 η=(η^p)^t 表示倒数。式 (13) 还给 h(W_η)≤4log2。

特别地，B=1 时

$$
\boxed{\operatorname{Tr}_{L/K^+}W_p=p^2-W_\eta.}
\tag{14}
$$


若 p≡±1 mod M，则 η=a^{±1}、W_η=1，式 (14) 退化为 p²−1。本文的构造与其余公式不要求这个同余。

式 (12) 是准确代数恒等式，不是渐近展开。因此指定项的小量无法取代整个迹；同时，“减去基准域主项”可以具体实施，所得剩余正是 −W_η f(η)。

## 5. 任意权阶的完整基准域主项

对整数 ℓ≥1，定义有限的系数抽取

$$
\mathcal P_{\ell,p}(f)
=
p\sum_{k=-\ell}^{\ell+1}
a^k[X^{kp}]\bigl(V_p(X)^\ell f(X)\bigr)
\in p\,\mathcal O_K.
\tag{15}
$$


范围外的系数为零。式 (11) 直接给

$$
\boxed{
T_\ell(B)=\mathcal P_{\ell,p}(f)-W_\eta^\ell f(\eta).}
\tag{16}
$$


这完整计算了 p 个根的贡献与遗漏根，没有剩余未算的有限处。

也可把主项写成局部导数及显式高次系数。令

$$
c_M=(1-a)(1-a^{-1}).
$$


则

$$
\begin{aligned}
\mathcal P_{\ell,p}(f)
={}&-\frac{(-c_M)^\ell p}{(2\ell-1)!}
\left[
\frac{d^{2\ell-1}}{dX^{2\ell-1}}
\frac{X^{p+\ell-1}f(X)}{X^p-a}
\right]_{X=1}\\
&+(-c_M)^\ell p
\sum_{j=\ell}^{p-2}
\binom{j+\ell-1}{2\ell-1}f_j.
\end{aligned}
\tag{17}
$$


证明是对

$$
\frac{(-c_M)^\ell p X^{p+\ell-1}f(X)}
{(X-1)^{2\ell}(X^p-a)}\,dX
$$


求全部留数。第二行来自无穷远点，通常不为零；不能只保留 X=1 的导数项。由于 deg f≤p−2，无穷远 Laurent 展开中 X^{-p} 及更高幂不会贡献 X^{-1}，从而得到显示的有限和。式 (15) 则直接保证式 (17) 中看似有分母的表达式实际属于 p O_K。

ℓ=1 时，式 (17) 化简为式 (12) 的前两项。

## 6. 减去主项后，实际剩下的是一个 Fourier 模式

式 (9) 给

$$
\rho f(\theta)=\sum_{j=0}^{p-2}f_j\eta^j\rho^{j+1}.
$$


因为 1≤j+1≤p−1，每一项的相对迹均使用 Tr ρ^{j+1}=−1。因此

$$
\boxed{
f(\eta)=-\operatorname{Tr}_{E/K}(\rho B).}
\tag{18}
$$


所以式 (16) 减去全部主项之后，准确剩余为

$$
T_\ell(B)-\mathcal P_{\ell,p}(f)
=
W_\eta^\ell\operatorname{Tr}_{E/K}(\rho B).
\tag{19}
$$


式 (19) 仍涉及所有 p−1 个相对共轭，权都是模长为 1 的 p 次根。它没有保留峰值集中性质。

为了留在实基准域且保持整性，应使用

$$
\boxed{
C_\ell(B)=2T_\ell(B)
-\mathcal P_{\ell,p}(f)
-\overline{\mathcal P_{\ell,p}(f)}
=
W_\eta^\ell
\operatorname{Tr}_{L/K^+}\bigl((\rho+\rho^{-1})B\bigr)
\in\mathcal O_{K^+}.}
\tag{20}
$$


式 (20) 没有除以 2，故没有新增的 2 处分母。它把全部相对共轭以模长至多 2 的权重新求和。

非零性确实可能在这一步丢失。对任何 p≥5，取

$$
B^\circ=\rho^2+\rho^{-2}-2\in\mathcal O_L,\qquad B^\circ\ne0.
$$


则

$$
(\rho+\rho^{-1})B^\circ
=\rho^3+\rho^{-3}-\rho-\rho^{-1},
$$


四项的相对迹抵消，故

$$
\boxed{C_\ell(B^\circ)=0\qquad(\ell\ge1).}
\tag{21}
$$


式 (21) 是完整的无条件消去例子。它不声称加法滤波的 B 一定在这个核里；它表明必须另外证明所选 B 的修正迹非零，不能继承 B 的非零性。

原加权迹同样有非平凡整核。例如令 X=ρ+ρ^{-1}，对 p≥5 有 X∉K^+。取

$$
B_*=
T_\ell(X)-T_\ell(1)\,X.
$$


由于 W_p 的全部相对实共轭为正，T_ℓ(1)>0，因此 B_*≠0；但 T_ℓ(B_*)=0。这说明原迹也没有自动的非零传递。

## 7. 系数接口的完整高度费用

设 B 为加法滤波对象，使用其已证明的界

$$
h(B)\le H_B.
$$


根单位的模长为 1，有限处绝对值也为 1。式 (18) 因而给

$$
\boxed{
h(f(\eta))\le\log(p-1)+(p-1)H_B.}
\tag{22}
$$


这是对实际 f(η) 的上界；无需另加关于整代表系数高度的未经证明假设。

式 (2) 和一般有限和高度不等式给

$$
\boxed{
h(T_\ell(B))
\le
\log(p-1)+(p-1)(H_B+4\ell\log2).}
\tag{23}
$$


对复修正余项，式 (19)、(22) 给

$$
h(T_\ell-\mathcal P_{\ell,p})
\le4\ell\log2+\log(p-1)+(p-1)H_B.
$$


对实修正式 (20)，每个无穷处的 Fourier 权模长至多 2，有限处均为整数。直接在全部嵌入上估计和，得到

$$
\boxed{
h(C_\ell(B))
\le4\ell\log2+\log(2(p-1))+(p-1)H_B.}
\tag{24}
$$


式 (24) 比先给每个 Fourier 权分别付高度再累加更好，但仍保留 (p−1)H_B。基准域次数 d_0 与该项相乘，仍为

$$
d_0(p-1)H_B=[L:\mathbb Q]H_B.
$$


因此在没有新的实际共轭取消定理时，仅降低迹值的环境次数，并没有消除原完整高度预算中的 p 因子。

## 8. 除以 p^{2ℓ} 的真实有限处费用

若令

$$
Y_\ell=T_\ell(B)/p^{2\ell}
$$


以恢复指定加数在式 (6) 中的 p^{1−2n} 小量，就必须计算分母。假设 T_ℓ(B)≠0。因为 p∤M，p 在 K^+ 中不分歧；令 v_\mathfrak P 的均匀化元赋值为 1，则

$$
\boxed{
\log N_{K^+/\mathbb Q}\mathfrak d(Y_\ell)
=
\sum_{\mathfrak P\mid p}
f_\mathfrak P
\max(0,2\ell-v_\mathfrak P(T_\ell))
\log p.}
\tag{25}
$$


这在 0 与 2ℓ d_0 log p 之间。不能无证明地假设分子约掉这些费用。

式 (15) 提供准确同余

$$
\boxed{
T_\ell(B)\equiv-W_\eta^\ell f(\eta)
\pmod{p\mathcal O_K}.}
\tag{26}
$$


所以只要 f(η) 在某个 p 上方的素理想处为单位，该处 T_ℓ 也为单位，归一化就实际支付完整的 2ℓ 赋值费用。B=1、ℓ=1 时，式 (14) 使 T_1=p²−W_η 在全部 p 上方的素理想处为单位，因此费用准确为 2d_0 log p。

式 (25) 计算的是全部有限处分母理想范数，而不是把有理公分母当作实际分母。

## 9. 对原目标的准确含义

本文无条件完成了：

1. 一个实际的正圆分整数权，完整高度至多 4ℓlog2，且不要求 p≡1 mod M。
2. 同一加法 B 的真实相对迹，及保留 p,M,ℓ 的精确权值。
3. 任意权阶的完整基准域主项；一阶有 p²f(1)+p(a−1)f′(1) 的短公式。
4. 精确减去主项后，所得对象是第一圆分 Fourier 模式的迹。
5. 该接口的真实系数环、根阶、实域整修正、完整高度与归一化有限处费用。
6. 显式非零整数被修正迹完全消去的例子，故新的非零性不能省略。

对原关系假设，现有证明只给 B=f(θ) 的指定小量。它没有给式 (18) 的 f(η) 小量，也没有给式 (20) 非零。因此这里尚未得到 K^+ 中同时非零、整且所有共轭范数可收缩的新辅助数。这是这次加权迹计算的具体未闭合处，不是将一个形式上的“降域”当成已经完成的证明。

