# 同一导子位移滤波的相对共轭：内部零点的准确修正与增长阶误差

> 阅读维护：2026-10-20。来源：[逐字节原件](../route9_relative_conjugate_note.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


## 1. 假设与结论

沿用[固定提交的体积变换报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/volume-transforms-20261013/REPORT_ZH.md) §3.2、§4.4–4.5。固定偶数 N≥4、非零整数方向 q、n≥2，且每个活跃 a∈I_N 与 n 互素。令

$$
M=2nN,\quad R_n=\sum_{r=1}^n|w_r|,\quad W=\sum_{r=1}^nw_r,\quad A=\sum_a a|q_a|,\quad t_r=\frac r{2n}.
$$


取 p>max I_N 的奇素数，p∤M，p≡±1 mod 2n。再取

$$
\sigma\equiv1\pmod M,\qquad 1\le\sigma<p,\qquad d_{\mathrm{eff}}=\frac p\sigma>1.
$$


则 ζ_{Mp}↦ζ_{Mp}^σ 是合法的相对实共轭，固定基准域 Q(ζ_M)^+。对每个活跃 a，写

$$
\alpha_a=\frac aN<\frac12,\qquad
\rho_a=\frac{a\sigma}{N}=h_a+\alpha_a,
\qquad h_a=\frac{a(\sigma-1)}N\in2n\mathbb Z_{\ge0}.
$$


定义内部零点的完整修正因子

$$
K_{a,\sigma,p}(t)=
\prod_{j=1}^{h_a}
\left[2\cos\!\left(\frac{2\pi pNj}{a\sigma}\right)-2\cos(2\pi t)\right],
\qquad
\mathcal K_{n,\sigma,p}(q)=
\prod_{a,r}K_{a,\sigma,p}(t_r)^{a q_aw_r}.
\tag{1}
$$


空乘积取 1。所有取样点上的因子均非零，符号保留在式 (1) 内。

**定理。** 记 Xi=Σ_a q_aΛ(πa/N)。有准确分解

$$
\boxed{
\sigma(\Gamma_{n-1,p})
=\mathcal K_{n,\sigma,p}(q)
\exp\!\left(-\frac{2NpW}{\pi\sigma}\Xi+\epsilon_{n,\sigma,p}\right),
}
\tag{2}
$$


其中 ε 为实数，并满足统一的增长阶界

$$
\boxed{
|\epsilon_{n,\sigma,p}|
\le
\frac{8A dR_n}{n(2n-1)(4d_{\mathrm{eff}}^2)^n(1-1/(4d_{\mathrm{eff}}^2))}
\le
\frac{32A dR_n}{3n(2n-1)(4d_{\mathrm{eff}}^2)^n}.
}
\tag{3}
$$


因此确实存在 (σ/p)^{2n} 级的解析余项，但共轭逼近的中心为显式代数单位 K，而非自动等于 1。

## 2. Galois 作用与位移相位

设 Θ_a=πaσ/N。由于 σ≡1 mod M，归一化分母 2sin(πt_r) 被固定。将每对正弦先写成余弦差，再共轭，得到

$$
\sigma(F_{p,a}(t_r))=
\frac{\prod_{k=0}^{p-1}2\sin\!\left(\frac{\Theta_a(k+t_r)}p\right)
2\sin\!\left(\frac{\Theta_a(k+1-t_r)}p\right)}{2\sin(\pi t_r)}.
\tag{4}
$$


这里没有把单个正弦的根单位相位默认为固定；式 (4) 是对实代数余弦差的直接 Galois 作用。分母属于 Q(ζ_M)^+，因为 N 为偶数，所以 4n|M。

右侧对实 t∈(0,1) 定义一个亚纯函数 F^σ_a(t)。它未必处处为正。因此后续只有 log|F^σ_a| 能直接积分，最终的实符号必须保留。

Θ_a 内部的正弦零点位于 x_j=j/ρ_a，1≤j≤h_a。令 v_j=px_j=pNj/(aσ)。对单个内部根，Gamma 反射公式给出

$$
\prod_{k=0}^{p-1}\left(\frac{k+t}{p}-x_j\right)
=\frac{\Gamma(p(1-x_j)+t)\Gamma(px_j+1-t)}{\pi p^p}
\sin\pi(t-v_j).
$$


乘上位移 1−t 的对应式后，全部 Gamma 因子为正；唯一带符号的部分是

$$
4\sin\pi(t-v_j)\sin\pi(t+v_j)
=2\cos(2\pi v_j)-2\cos(2\pi t).
\tag{5}
$$


这正是式 (1) 中的因子。t=1/2 时，式 (5) 等于 4cos²(πv_j)>0，恢复旧中点公式中的内部根常数。一般位移下式 (5) 可以为负，不能改写成无符号的平方。

## 3. 除去内部相位后，最近奇点远离插值区间

固定 a，置 u=t−1/2。考虑

$$
\mathcal R_a(u)=\frac{F^\sigma_a(1/2+u)}{K_{a,\sigma,p}(1/2+u)}.
$$


将分子中关于 ±u 的正弦零点配对，并逐个取消分母及 K 中对应的零点。以下清单按重数保留，允许清单之间进一步约消。

原点 x=0 对应的前 p 对半整数根已经被分母 cos(πu) 消去，剩余正极点为

$$
p+\frac12+k,\qquad k\ge0.
\tag{6}
$$


每个内部根 j 的分子只包含 k=0,…,p−1，而式 (5) 的余弦积包含全部整数 k，因此除去 K 后增加两列正极点：

$$
\frac{pj}{\rho_a}+\frac12+k,
\qquad
p-\frac{pj}{\rho_a}+\frac12+k,
\qquad k\ge0,\quad1\le j\le h_a.
\tag{7}
$$


区间外的正弦根留下两组正零点：

$$
\frac{p\ell}{\rho_a}+k+\frac12\quad(\ell\ge1,\ 0\le k<p),
\qquad
p\left(\frac{h_a+1+\ell}{\rho_a}-1\right)+k+\frac12
\quad(\ell\ge0,\ 0\le k<p).
\tag{8}
$$


由 ρ_a=α_aσ、h_a=α_a(σ−1)，式 (7) 最靠近端点的一项为

$$
p-\frac{ph_a}{\rho_a}+\frac12=\frac p\sigma+\frac12=d_{\mathrm{eff}}+\frac12.
$$


式 (6)、(8) 的所有项也至少为 d_{\mathrm{eff}}+1/2。因此 R_a 在 |u|<d_{\mathrm{eff}}+1/2 内全纯且无零点。u=0 时分子 F^σ_a 为正弦平方之积，K 的每项也为正，故 R_a(0)>0。于是可以选择偶全纯对数

$$
\log\mathcal R_a(u)=c_{a,0}+\sum_{\ell\ge1}c_{a,\ell}u^{2\ell},
$$


该对数在实区间 |u|≤1/2 为实数。这也证明 F^σ_a/K 的实符号恒为正，式 (2) 因而保留了全部符号。

## 4. 尾系数的统一界

偶正弦的配对无限乘积，或者先对数求导再用余切部分分式，给出

$$
c_{a,\ell}=
\frac1\ell\left(\sum_{z\in P_a}z^{-2\ell}-\sum_{z\in Z_a}z^{-2\ell}\right),
\tag{9}
$$


其中 P_a、Z_a 分别为式 (6)–(8) 的极点、零点清单。对每个固定 p、σ，这两个和在 ℓ≥1 时均绝对收敛。

这里只需对 ℓ≥n≥2 给统一界。记 s=2ℓ−1≥3。凸函数的中点估计给

$$
\sum_{k\ge0}(x+k+1/2)^{-2\ell}
\le\int_x^\infty y^{-2\ell}dy=\frac{x^{-s}}s.
\tag{10}
$$


对式 (7) 的两端分别从 j=1 与 j=h_a 倒排，利用 α_a<1/2，有

$$
\sum_{z\in P_a}z^{-2\ell}
\le\frac{d_{\mathrm{eff}}^{-s}}s\left(2+2\alpha_a^s\zeta(s)\right).
\tag{11}
$$


具体地，第一端给 α_a^sΣ_{j≥1}j^{-s}；第二端给 Σ_{k≥0}(1+k/α_a)^{−s}≤1+α_a^sζ(s)；式 (6) 再给至多 1。对式 (8) 同样先把有限 k 和延长为 k≥0，得到

$$
\sum_{z\in Z_a}z^{-2\ell}
\le\frac{d_{\mathrm{eff}}^{-s}}s\left(1+2\alpha_a^s\zeta(s)\right).
\tag{12}
$$


第二组的首项使用 (α_a/(1−α_a))^s<1，其余项由 α_a^sζ(s) 控制。

因为 ζ(s)≤ζ(3)<5/4、α_a^s<1/8，式 (11)、(12) 的总系数小于 4。故

$$
|c_{a,\ell}|\le\frac{4d_{\mathrm{eff}}^{1-2\ell}}{\ell(2\ell-1)}
\quad(\ell\ge2).
\tag{13}
$$


乘以 a q_a 并求和后，H(u)=Σ_a a q_a log R_a(u) 的系数 h_ℓ 满足

$$
|h_\ell|\le\frac{4A d_{\mathrm{eff}}^{1-2\ell}}{\ell(2\ell-1)}.
\tag{14}
$$


这个估计允许 n、σ、p 同时变化；没有将固定阶的 Euler–Maclaurin 余项用于增长阶。

## 5. 平均主项、矩消去与式 (2)–(3)

对任意实相位 v，有 ∫_0^1 log|2sinπ(t−v)|dt=0。因此每一个式 (5) 因子的 log 绝对值平均均为零。另一方面，逐采样区间换元给

$$
\int_0^1\log|F^\sigma_a(t)|dt
=2p\int_0^1\log|2\sin(\pi\rho_a x)|dx
=-\frac{2Np}{\pi a\sigma}\Lambda(\pi a/N).
\tag{15}
$$


最后一步使用 Λ 的 π 周期及 ρ_a=h_a+a/N。故 H 的平均为 −2Np Xi/(πσ)。

现有权 w_r 对 u 的前 n 个偶矩精确。对 ℓ≥n，取样平均与 W 倍积分平均之差满足

$$
\left|\sum_r w_r u_r^{2\ell}-\frac{W}{(2\ell+1)4^\ell}\right|
\le 2R_n4^{-\ell}.
$$


代入式 (14)，得

$$
|\epsilon_{n,\sigma,p}|
\le8A dR_n\sum_{\ell\ge n}
\frac{(4d_{\mathrm{eff}}^2)^{-\ell}}{\ell(2\ell-1)}.
$$


用几何级数求和即为式 (3)，再与全部内部相位因子相乘即为式 (2)。

## 6. 修正因子的算术位置与固定标签分类

每个 K_{a,σ,p}(t_r) 属于 Q(ζ_{lcm(2n,aσ)})^+。它一般不在原来的 L_{n,p} 中，不能把该修正因子当作原相对范数的域内元素直接约去。

它确实是代数单位。令 x=e^{2πi pNj/(aσ)}、y=e^{2πir/(2n)}，则

$$
2\cos(2\pi pNj/(a\sigma))-2\cos(2\pi t_r)
=\frac{(x-y)(x-y^{-1})}{x}.
\tag{16}
$$


x≠1：因为 gcd(pN,aσ)=1 且 0<j≤h_a<aσ。y≠1，且 x、y 的非平凡根阶互素，因为 gcd(aσ,2n)=1。于是 x/y 和 xy 的根阶包含至少两个不同素因子；相应的 1−根单位为圆分单位。因此式 (16) 非零且为单位，K 及总修正 Kcal 也为单位。

令 A_0=lcm{a:q_a≠0}。所有总修正都落在固定 n、σ 的域 C_{n,σ}=Q(ζ_{2nσA_0})^+ 中。由于 p≡±1 mod 2n，τ_p 对 2cos(2πt_r) 的作用不变，所以

$$
\mathcal K_{n,\sigma,p}(q)
=\tau_p\bigl(\mathcal K_{n,\sigma,1}(q)\bigr).
\tag{17}
$$


因此固定 n、σ 后，有严格的二分：若 Kcal_{n,σ,1}=1，则所有合法 p 的该相对共轭在 Xi=0 下都给式 (3) 的小量；若 Kcal_{n,σ,1}≠1，则其有限个共轭都不等于 1，所以随着 p→∞，这些共轭的 |σ(Γ)−1| 有正下界。

对整化对象 Z=Γ^{ε_n}，准确式为

$$
\sigma(Z)-1
=\mathcal K_{n,\sigma,p}^{\varepsilon_n}
\exp\!\left(\varepsilon_n\epsilon_{n,\sigma,p}\right)-1
\quad(\Xi=0),
$$


并且

$$
|\sigma(Z)-\mathcal K_{n,\sigma,p}^{\varepsilon_n}|
\le |\mathcal K_{n,\sigma,p}|^{\varepsilon_n}(e^{\delta_{n,\sigma,p}}-1).
$$


式 (3) 的收缩可以用于联合范数预算，但必须同时核算式 (1) 的修正。对随 p,n 变化的 σ，固定域中的有限共轭间隙不再提供统一下界；本定理没有排除这些增长标签的集体收缩。

## 7. 状态

本文完整处理了相对共轭 σ≡1 mod 2nN、1≤σ<p 中的位移相位、内部正弦零点、实符号、增长阶解析误差与修正单位的域。它没有证明修正单位在足够多标签上等于或接近 1，也没有闭合全共轭整数范数。
