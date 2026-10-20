# 相对共轭修正单位：全部二次幂滤波阶的素幂标签非平凡定理

> 阅读维护：2026-10-20。来源：[逐字节原件](../route9_correction_primepower_note.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


## 1. 可无条件证明的分类

沿用 `route9_relative_conjugate_note.md` 的符号。固定偶数 N≥4、n=2^s≥4，以及非零整数方向 q=(q_a)_{a∈I_N}。令

$$
M=2nN,\qquad \sigma=P^k\equiv1\pmod M,
$$


其中 P>N 是素数、k≥1。对任意与 2nσA_0 互素且 p≡±1 mod 2n 的整数 p，定义

$$
K_{a,\sigma,p}(t_r)
=\prod_{j=1}^{a(\sigma-1)/N}
\left[2\cos\!\left(\frac{2\pi pNj}{a\sigma}\right)
-2\cos\!\left(\frac{2\pi r}{2n}\right)\right],
$$


$$
\mathcal K_{n,\sigma,p}(q)
=\prod_{a\in I_N}\prod_{r=1}^n
K_{a,\sigma,p}(t_r)^{a q_aw_r},
\qquad t_r=\frac r{2n},
\qquad A_0=\operatorname{lcm}\{a:q_a\ne0\}.
$$


**定理。** 对上述全部参数，

$$
\boxed{\mathcal K_{n,\sigma,p}(q)\ne1.}
\tag{1}
$$


更强地，修正单位的某个本原偶特征对数投影非零，所以它也不等于 −1。此结论不使用假定的体积关系。特别地，每个素数标签 σ≡1 mod M 都满足定理，因为这样的 σ 自动大于 N。

等价地，固定这些 n、N、σ、p 后，单位族

$$
U_a=\prod_{r=1}^n K_{a,\sigma,p}(t_r)^{w_r},
\qquad a\in I_N,
$$


在模去根单位后的乘法群中线性无关。确实，对任何整数关系 ∏_a U_a^{e_a}=±1，取所有 a 的公倍数 B，并令 q_a=Be_a/a∈Z；将关系取 B 次幂便与定理的更强结论矛盾。因此这里得到的是一族显式圆分单位的乘法无关性定理。

这些 U_a 是内部零点留下的修正单位。主体辅助数 Γ 通过包含原周期与解析余项的准确公式联系到它们，并不等于这些单位；上述乘法无关性尚未提供 Γ 的周期极限所需的额外桥接。

证明有三个相互独立的组成部分：二次幂求积权保留一个最高 2 次导子的偶特征；最大活跃下标的奇数导子隔离该下标；素幂导子的本原特征检测长度小于半周期的非零前缀。

## 2. 求积权的一个严格 2-adic 不对称性

取未整化的有理权

$$
v_j=\frac1n\int_0^n
\prod_{\substack{0\le h<n\\h\ne j}}
\frac{x^2-h^2}{j^2-h^2}\,dx,
\qquad 0\le j<n.
$$


存在统一正有理倍数 c，使 w_r=c v_{n-r}。因此所需不对称性可在 v_j 上证明。

对奇数 1≤j<n，Lagrange 分母为正数

$$
D_j=\prod_{\substack{0\le h<n\\h\ne j}}(j^2-h^2)
=\frac{(n-1-j)!(n-1+j)!}{2}.
$$


提出被积多项式的最低 x² 项，得到

$$
v_j=
\frac{2(n-1)!^2n^2}
{3j^2(n-1-j)!(n-1+j)!}\,U_j,
\qquad U_j\in1+4\mathbb Z_2.
\tag{2}
$$


确实，提出常数后所积分的乘积为

$$
x^2\prod_{\substack{1\le h<n\\h\ne j}}
\left(1-\frac{x^2}{h^2}\right).
$$


每次从乘积中再选一个非恒定项，在积分并除去最低积分 n³/3 后，都会引入一个 n²/h²。因为 n=2^s 且 1≤h<n，所有这些比值都属于 4Z_2。积分产生的 2ℓ+3 是奇数，因此不改变此结论。

式 (2) 给出

$$
\frac{v_1}{v_{n-1}}
\equiv
\frac{(n-1)^3}{n}\binom{2n-2}{n-1}\pmod4.
\tag{3}
$$


这里两边均为 2-adic 单位。另一方面，

$$
\frac12\binom{2n}{n}
=\prod_{j=1}^{n-1}\left(1+\frac nj\right)
\equiv3\pmod4.
$$


只有 j=n/2 的因子模 4 等于 3；其余因子均等于 1。利用

$$
\frac1n\binom{2n-2}{n-1}
=\frac{\binom{2n}{n}}{2(2n-1)}\equiv1\pmod4
$$


及 n≥4，式 (3) 成为

$$
\boxed{v_1/v_{n-1}\equiv3\pmod4,\qquad
w_1\ne w_{n-1}.}
\tag{4}
$$


**本原偶特征推论。** 存在导子恰为 2n 的本原偶 Dirichlet 特征 ψ，使

$$
T_\psi=\sum_{\substack{1\le r\le n\\r\equiv1\pmod2}}
w_r\psi(r)\ne0.
\tag{5}
$$


为证明此点，把奇节点权偶延拓到 (Z/2nZ)^*：在 r 与 −r 处赋相同值 w_r。若全部本原偶傅里叶系数为零，则该偶函数的字符展开只含导子整除 n 的特征。因此它由模 n 的函数诱导，必须在核元素 1+n 的作用下不变。对于 1 与 1+n，这要求 w_1=w_{n-1}，与式 (4) 矛盾。

这里 n=2 的排除有实际原因：模 4 没有本原偶特征。定理并未把 n=2 的情况混入此证明。

## 3. 本原偶特征的圆分对数公式

若 χ 是导子 f>1 的本原偶特征，令 ζ_f=e^{2πi/f}，且 b 不被 f 整除，则

$$
\sum_{u\in(\mathbb Z/f\mathbb Z)^*}
\overline{\chi(u)}\log|1-\zeta_f^{bu}|
=-\tau(\overline\chi)L(1,\chi)\chi(b).
\tag{6}
$$


约定非单位 b 上 χ(b)=0。右侧公共系数非零：本原 Gauss 和满足 |τ(χ)|=√f，Dirichlet 定理给非主特征 L(1,χ)≠0。

式 (6) 可直接由 Abel 正则化的

$$
\log|1-e^{2\pi i x}|
=-\sum_{m\ge1}\frac{\cos(2\pi mx)}m
$$


与本原 Gauss 和公式推出；因此它作用于具体的代数单位。没有将单个二重对数数值的关系推广到其共轭。

公开原始讲义核对：Noam Elkies，*Formulas for L(1,χ)*，第 1 页式 (2)，以及 Montgomery–Vaughan，*Primitive Characters and Gauss Sums*，第 9.1 节本原导子的分解。这两项仅用于标准的本原特征、Gauss 和及 L(1) 事实；以下前缀论证独立给出。

- https://people.math.harvard.edu/~elkies/M229.22/l1x.pdf
- https://personal.science.psu.edu/rcv4/568s20/568chapter9.pdf

## 4. 最大下标的导子隔离

先取 p=1，并令 a_* 为最大的活跃下标。任取导子恰为 a_* 的本原特征 λ；a_*=1 时取导子 1 的平凡特征。这里不要求 a_* 是素数或素幂：把任意奇数 a_*>1 分解成互素的奇素幂，每个奇素幂都有本原特征，它们的乘积给出导子恰为 a_* 的本原特征。取第 2 节保证的 ψ，并暂取导子恰为 σ 的本原特征 η，满足

$$
\eta(-1)=\lambda(-1).
$$


则

$$
\chi=\psi\lambda\eta
$$


是导子恰为 f=2na_*σ 的本原偶特征。这三个导子互素，因为 n 是 2 的幂、P>N>a_*。

令 C=Q(ζ_{2nA_0σ})。将 χ 诱导到 C 的 Galois 群，对 log|τ(Kcal)| 取 χ 投影。每个较小活跃 a<a_* 的修正都位于 Q(ζ_{2naσ})。由于 gcd(a_*,2nσ)=1，f 整除 2naσ 当且仅当 a_* 整除 a。正整数 a<a_* 不可能是 a_* 的正倍数，故 f 不整除 2naσ；所以 χ 在固定这个较小域的子群上非平凡。对该子群平均，较小 a 的对数贡献严格为零。

因此总修正的这一投影只剩 a_* q_{a_*} 倍的最大下标贡献。此消去利用的是具体代数数所属圆分域，属于合法的 Galois 作用。

## 5. 最大下标的投影精确分离为两个短和

为简化记号，以下写 a=a_*、h=a(σ−1)/N。对最大下标的一个因子，置

$$
x=\zeta_{a\sigma}^{Nj},\qquad y=\zeta_{2n}^{r}.
$$


则

$$
2\cos\!\left(\frac{2\pi Nj}{a\sigma}\right)
-2\cos\!\left(\frac{2\pi r}{2n}\right)
=\frac{(x-y)(x-y^{-1})}{x}.
$$


其对数绝对值由导子 f 下两个指数

$$
b_\pm=2nNj\pm ra\sigma
$$


对应的 1−根单位给出。式 (6) 的字符值满足

$$
\begin{aligned}
\chi(b_+)+\chi(b_-)
&=2\psi(a\sigma)\lambda(2nN)\eta(2nN)\,
\psi(r)\lambda(j)\eta(j).
\end{aligned}
\tag{7}
$$


等式也覆盖非单位项。若 r 为偶数，则 b_± 非模 2n 单位，ψ 的两边均为零；若 gcd(j,a)>1，则 b_± 非模 a 单位，λ 的两边均为零；若 P|j，则 b_± 非模 σ 单位，η 的两边均为零。相反，r 为奇数且 gcd(j,aP)=1 时，b_± 是模 f 的单位。所有情形中的 b_± 均不被 f 整除，因为模 2n 的剩余类为 ±raσ，1≤r≤n<2n。ψ 偶性保证两种符号相加，没有遗漏负相位。

故最大下标修正的 χ 对数投影，除了非零公共因子及扩域重数外，等于

$$
\boxed{
T_\psi\,
S_\eta,
\qquad
S_\eta=\sum_{j=1}^{h}\lambda(j)\eta(j).
}
\tag{8}
$$


第 2 节已保证 T_ψ≠0。只需找一个合法 η 使 S_η≠0。

## 6. 素幂模数下严格短于半周期的前缀可被本原特征检测

令 ε=λ(−1)∈{1,−1}，在 G_σ=(Z/σZ)^* 上定义

$$
F(x)=
\begin{cases}
\lambda(x),&1\le x\le h,\\
0,&h<x<\sigma,
\end{cases}
\qquad
F_\varepsilon(x)=F(x)+\varepsilon F(-x),
$$


其中 x 使用 1,…,σ−1 中的单位代表。因为

$$
h=\frac{a(\sigma-1)}N<\frac{\sigma-1}2,
$$


正、负两个支集不相交，F_ε(1)=1，并且 F_ε 在开区间 (h,σ−h) 中为零。

对于 η(−1)=ε，F_ε 的 η 傅里叶系数等于 2S_η。反设全部同奇偶性的本原 η 都给 S_η=0。F_ε 的其他奇偶性系数本来就为零，故其全部本原 Fourier 系数均消失。

若 k=1，模 P 的所有非主特征都是本原的。于是 F_ε 只能是常数函数，ε=−1 时该常数还必须为零。但它在 1 处为 1，在中间空白区为零，矛盾。

若 k≥2，模 P^k 的全部非本原特征都由模 P^{k−1} 诱导。因此 F_ε 必须由模 P^{k−1} 的函数诱导，在每个模 P^{k−1} 的单位剩余类上为常数。然而中间空白区长度为

$$
\sigma-2h
=\sigma\left(1-\frac{2a}N\right)+\frac{2a}N
>\frac{2\sigma}N
>\frac\sigma P=P^{k-1}.
$$


所以该开区间内至少存在一个 x≡1 mod P^{k−1}。它是模 P^k 的单位，且 F_ε(x)=0，而 F_ε(1)=1，再次矛盾。

因此总能找到本原 η，奇偶性为 ε，且 S_η≠0。结合式 (5)、(6)、(8) 及 a_*q_{a_*}≠0，总修正具有非零字符对数投影。特别地 Kcal≠±1，完成 p=1 的证明。

一般 p 情形由

$$
\mathcal K_{n,\sigma,p}=\tau_p(\mathcal K_{n,\sigma,1})
$$


立即得到。这里 p≡±1 mod 2n 保证固定节点余弦，且 gcd(p,2nA_0σ)=1 保证 τ_p 合法。

## 7. 能用于联合共轭问题的准确含义与数量

若原假定关系 Xi=0 成立，相对共轭的准确式为

$$
\sigma(\Gamma_{n-1,p})
=\mathcal K_{n,\sigma,p}\,e^{\epsilon_{n,\sigma,p}},
$$


而 `route9_relative_conjugate_note.md` 已给允许 n、σ、p 同时增长的显式 ε 上界。

本定理排除了通过选择 σ 为上述素幂，令内部零点修正**精确消失**的方案。对固定 N,n,σ，有限个修正共轭与 1 均有正距离。因此随后 p→∞ 时，这些固定标签不会提供趋于零的 |σ(Γ)−1|。

在固定 M=2nN 下，σ≤X 的素数相对标签数量为 π(X;M,1)，由算术级数中的素数定理渐近等于 Li(X)/φ(M)。全部相对标签数量为约 X/M。故已排除的素数族无限且有明确计数，但在所有相对标签中其比例趋于零。不可称其为正密度排除，也不可把固定 M 的素数渐近直接用于 n 随 p 增长的场合。

一般复合 σ、底素数不大于 N 的素幂、以及所有移动标签的修正共轭联合乘积，仍须另行控制。定理没有给出随 n、σ 变化统一的 |Kcal−1| 下界，因而不能把“每个代数修正都不等于 1”替代成“足够多移动共轭没有收缩”。

## 8. 状态

本文给出了适用于全部 n=2^s≥4、全部偶 N≥4、全部非零方向 q 的素幂标签非平凡定理。权引理为精确有理及 2-adic 推导；单位投影只使用标准 L(1,χ) 非零性；前缀部分完全由字符正交性证明。它是可独立审查的全参数定理，但未闭合 Milnor 猜想的全共轭整数范数。
