# 线路 9：逐节点整性与加法对数滤波

> 阅读维护：2026-10-20。来源：[逐字节原件](../route9_additive_filter_note.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


## 0. 范围与依赖

本文针对任意固定偶数 N≥4、任意非零整数向量 q=(q_a)_{a∈I_N}，在关系假设

$$
\Xi=\sum_{a\in I_N}q_a\Lambda(\pi a/N)=0
$$


下构造实际非零代数整数。它改用加法多项式处理原项目的位移乘积，因而将滤波权的高度费用从 R_n 改为 log R_n；同时不再要求素数 p≡±1 mod 2n。

本文没有证明这些整数的完整范数小于 1。下文将整性、指定嵌入小量、非零下界以及全部共轭的费用分别证明。

基础定义、解析系数及其符号采用[固定提交的体积变换报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/volume-transforms-20261013/REPORT_ZH.md) §§3.2–3.3。全部共轭的 Fourier 估计采用 route9_volume_height_transfer.md §§2–4，并在本文 §5 明确证明适用于同时取节点最大值的加强形式。

## 1. 同一对象与参数

令

$$
n=2^s\ge2,\quad M=2nN,\quad
e_a=aq_a,\quad A=\sum_a|e_a|,\quad S=\sum_a e_a.
$$


所有活跃 a 都与 M 互素。取原项目的整数求积权 w_r，1≤r≤n；置

$$
t_r=\frac r{2n},\qquad
W=\sum_rw_r>0,\qquad R_n=\sum_r|w_r|.
$$


这些权对 t−1/2 的前 n 个偶矩精确。沿用

$$
F_{p,a}(t)=
\frac{\prod_{k=0}^{p-1}
2\sin\frac{\pi a(k+t)}{Np}\,
2\sin\frac{\pi a(k+1-t)}{Np}}
{2\sin\pi t},
\qquad
\alpha_p(t)=\prod_a F_{p,a}(t)^{e_a},
$$


及

$$
\Gamma_{n-1,p}=\prod_r\alpha_p(t_r)^{w_r}.
$$


这些都是指定实嵌入下的正数，属于

$$
L=\mathbb Q(\zeta_{Mp})^+,\qquad
d=[L:\mathbb Q]=\frac{\varphi(M)(p-1)}2.
$$


以下 p 为任意奇素数，满足 p>max I_N 及 p∤M。没有素数同余条件。

## 2. 新的整性引理：折叠位移即可放宽素数条件

令 c_r 为 p^{-1}r mod 2n 在 {1,…,2n−1} 中的代表，令

$$
r'=\min(c_r,2n-c_r)\in\{1,\ldots,n\}.
$$


则

$$
\boxed{\frac{\alpha_p(t_r)}{\alpha_1(t_{r'})}
\in\mathcal O_L^\times.}
\tag{1}
$$


证明如下。将每条弦写成根单位乘 1−ζ_{Mp}^h。两条指数数列为

$$
a(2nk+r),\qquad a(2nk+2n-r),\quad0\le k<p.
$$


每条数列恰有一个指数被 p 整除。去掉 a 后再除以 p，所得整数分别是 c_r 和 2n−c_r：它们均严格介于 0 与 2n 之间，且分别满足 p c≡r 和 p c≡−r mod 2n。故中央两条正弦的乘积准确恢复 m=1、位移 t_{r'} 的分子。

非中央弦的根阶含 p，也含 2。若根阶为素数幂，只能是 p 的幂；这会要求 2nN 整除 a(2nk±r)，从而 2n|r，矛盾。所以所有非中央弦都是单位。原分母与折叠位移分母之比也是单位，因为

$$
v_2(r')=v_2(r)
$$


使两条分母弦有相同的 2 幂根阶。单个正弦可能需要较大圆分域表示，但所有相位都是根单位；其积的单位性下降到实域 L。式 (1) 得证。

写 N=2^e u，u 为奇数、e≥1。对任一节点 v，原项目的基准赋值为

$$
b_v=2^{v_2(v)-s}
\left[
\frac{\mathbf1_{u\mid v}+\mathbf1_{u\mid(2n-v)}}{2^e}-1
\right]\le0.
\tag{2}
$$


全部奇素数处赋值为零；对每个 $\mathfrak P\mid2$，有

$$
v_{\mathfrak P}(\alpha_p(t_r))
=e(\mathfrak P/2)\,S\,b_{r'}.
$$


于是取共同符号

$$
\varepsilon=
\begin{cases}
-\operatorname{sgn}S,&S\ne0,\\
1,&S=0,
\end{cases}
\qquad \xi_r=\alpha_p(t_r)^\varepsilon
$$


便有

$$
\boxed{\xi_r\in\mathcal O_L\quad(1\le r\le n).}
\tag{3}
$$


S=0 时所有 ξ_r 都是单位。这个共同符号与原项目整化 Γ 时使用的 ε_n 不必相同。式 (3) 处理每个节点，因此之后允许 w_r 有负号而保持加法整性。

## 3. 关系假设产生的单节点小量和滤波双边界

原项目给出绝对一致收敛的偶展开

$$
\log\alpha_p(1/2+u)=H_0+\sum_{\ell\ge1}h_\ell u^{2\ell},
\qquad
|h_\ell|\le\frac{4A}{\ell}p^{1-2\ell},
$$


以及准确积分

$$
\int_0^1\log\alpha_p(t)\,dt=-\frac{2Np}{\pi}\Xi.
$$


因此在 Ξ=0 下，

$$
|\log\xi_r|
\le8Ap\sum_{\ell\ge1}\frac1{\ell(4p^2)^\ell}
\le\frac{8A}{3p}.
\tag{4}
$$


这里保留了宽松的系数 8，以便直接使用同一个几何级数上界。

若 p≥16A，则

$$
|\xi_r-1|\le \frac{16A}{3p}=:U\le\frac13.
\tag{5}
$$


原项目的全参数滤波误差为

$$
|\log\Gamma_{n-1,p}|\le
\delta_{n,p}:=\frac{32ApR_n}{3n(4p^2)^n}.
\tag{6}
$$


还需要实际非零下界。令

$$
E_\ell=\sum_rw_r\left(\frac{r-n}{2n}\right)^{2\ell}
-\frac{W}{(2\ell+1)4^\ell}.
$$


原项目证明 E_\ell=0（ℓ<n）、E_\ell<0（ℓ≥n），且存在只依赖 N,q 的可计算整数 L_0，使 h_\ell 在 ℓ≥L_0 时严格同号。

将该证明的首个 2p 项保留下来，可得到显式常数。若 S≠0，置

$$
c_0=|S|,\quad C_0=3.
$$


若 S=0，令 a_* 为最大的活跃下标，置

$$
c_0=|e_{a_*}|,\quad C_0=N/a_*+1.
$$


定义

$$
\kappa_n=\frac{c_0(-E_n)}{n C_0^{2n}}>0.
\tag{7}
$$


当 n≥L_0 时，关系假设给

$$
\boxed{
\kappa_n p^{1-2n}\le|\log\Gamma_{n-1,p}|
\le\delta_{n,p}.}
\tag{8}
$$


确实，S≠0 时分母剩余零点的首个 2p 项均小于 3p，故 T_0(n,p)≥2p(3p)^{-2n}；S=0 时最大活跃 a_* 的首个 2p 项均小于 (N/a_*+1)p。代入原项目的 |h_n| 下界，再使用所有 h_\ell E_\ell 同号，即得式 (8)。这一步没有将 Γ 的非零性直接转移给随后构造的截断多项式。

## 4. 加法对数滤波：完整整性、非零性和指定小量

取

$$
K=2n,\qquad D_K=\operatorname{lcm}(1,\ldots,K),\qquad
\ell_K(x)=\sum_{j=1}^K\frac{(-1)^{j+1}}j(x-1)^j.
$$


定义

$$
\boxed{B_{n,p}=D_K\sum_rw_r\ell_K(\xi_r)\in\mathcal O_L.}
\tag{9}
$$


式 (3) 与 D_K/j∈Z 证明完整整性。

在式 (5) 的范围，实对数的 Taylor 尾满足

$$
|\log\xi_r-\ell_K(\xi_r)|
\le\frac{U^{K+1}}{(K+1)(1-U)}
\le\frac{3U^{K+1}}{2(K+1)}.
$$


故

$$
\left|
\varepsilon\log\Gamma_{n-1,p}
-\frac{B_{n,p}}{D_K}
\right|
\le
\frac{3R_n}{2(2n+1)}
\left(\frac{16A}{3p}\right)^{2n+1}.
\tag{10}
$$


假设

$$
\boxed{
p^2\ge
\frac{3R_n(16A/3)^{2n+1}}{(2n+1)\kappa_n}.}
\tag{11}
$$


式 (10) 的右侧于是至多为式 (8) 下界的一半。得到实际双边界

$$
\boxed{
\frac{D_K\kappa_n}{2}p^{1-2n}
\le |B_{n,p}|
\le
\frac{16D_K A R_n}{n4^n}p^{1-2n}.}
\tag{12}
$$


特别地 B_{n,p}≠0。式 (12) 证明了截断尾不会取消原非零主项。

实际量词为：对每个固定偶数 N≥4、非零整数 q、二次幂 n≥max(2,L_0(N,q))，在 Ξ=0 假设下，所有满足 p>max I_N、p∤2nN、p≥16A 和式 (11) 的奇素数，都给式 (9)、(12) 的非零代数整数。每个固定 n 对应无限多个这样的素数。所有界也允许 n 随 p 变化，只要显示条件同时成立。

## 5. 全部共轭的共同节点估计

定义调和数 H_j=Σ_{k=1}^j1/k，以及

$$
\mathcal H(M,N,p)=3\log M+
\frac{2Np}{p-1}H_{(p-1)/2}
\bigl(H_{p-1}+\log M+\pi+1\bigr).
\tag{13}
$$


则

$$
\boxed{
\frac1d\sum_{\sigma:L\hookrightarrow\mathbb R}
\max_{1\le r\le n}
\bigl|\log|\sigma\alpha_p(t_r)|\bigr|
\le A\,\mathcal H(M,N,p).}
\tag{14}
$$


式 (14) 比逐节点高度上界稍强；不能将“平均之后取最大值”替代为“先取最大值之后平均”。这里给出共同上界的证明。

固定任一基准嵌入，令 η 为非平凡 M 次根，定义

$$
g_\eta(v)=\log|1-\eta\zeta_p^v|,
\quad v\in\mathbb Z/p\mathbb Z.
$$


其未归一化 DFT 满足

$$
|\widehat g_\eta(0)|\le\log M,
$$


以及对 1≤m<p，

$$
|\widehat g_\eta(m)|
\le b_m:=
\frac p2\left(\frac1m+\frac1{p-m}\right)
+\log M+\pi+1.
\tag{15}
$$


这个上界与 η 无关。式 (15) 可由 Abel 对数级数及
Σ_{k≥0}z^k/(k+x) 与 −log(1−z) 的差得到，完整推导见 route9_volume_height_transfer.md §2。

把每条 k=0,…,p−1 的弦数列按 k=s+Nj 分成 N 段。每段长度 J_s 只依赖 s,N,p，与节点 r 无关；Σ_sJ_s=p。CRT 后每段有形如

$$
\sum_{j=0}^{J_s-1} g_{\eta_{a,r,s}}
\bigl(v(aj+b_{a,r,s})\bigr)
$$


的相对共轭对数。DFT 反演及式 (15) 给上界

$$
\frac{J_s}{p}\log M+
\frac1p\sum_{m=1}^{p-1}b_m\,|D_{J_s}(mav)|,
\quad
D_J(z)=\sum_{j=0}^{J-1}\zeta_p^{zj}.
\tag{16}
$$


式 (16) 的整个右侧与 r 无关；节点只改变已被绝对值消去的相位与 η。因 p>a，相对共轭 v 的乘法平均给

$$
\frac1{p-1}\sum_{v=1}^{p-1}|D_{J_s}(mav)|
\le\frac p{p-1}H_{(p-1)/2}.
$$


再用

$$
\frac1p\sum_{m=1}^{p-1}b_m
\le H_{p-1}+\log M+\pi+1,
$$


将 N 段、两条数列和固定分母合并，即得每个 a 的共同平均上界 $\mathcal H$。最后按 |e_a| 求和。由于右侧逐点同时控制所有 r，先取节点最大值再平均合法。这证明式 (14)，没有额外的 n 因子。

取倒数 ξ_r=α_p(t_r)^ε 不改变式 (14) 的绝对对数界。

## 6. 新对象的完整高度与范数预算

多项式 D_K ℓ_K 的系数绝对值之和至多 D_K 2^{K+1}。所以每个实嵌入满足

$$
\log^+|\sigma B_{n,p}|
\le
\log D_K+\log R_n+(K+1)\log2
+K\max_r\log^+|\sigma\xi_r|.
$$


利用整性和式 (14)，得到

$$
\boxed{
h(B_{n,p})\le
H_B:=
\log D_K+\log R_n+(K+1)\log2+
K A\,\mathcal H(M,N,p),\qquad K=2n.}
\tag{17}
$$


R_n 在原乘法 Γ 的高度中作为乘数进入；在式 (17) 中只以 log R_n 进入。这是对同一解析滤波的实际算术改善。仍须保留 M=2nN、d=φ(M)(p−1)/2 及 K=2n。

由于 B 是非零代数整数，式 (12)、(17) 给合法证书

$$
1\le|N_{L/\mathbb Q}B_{n,p}|
\le
\frac{16D_K A R_n}{n4^n}p^{1-2n}
\exp(d H_B).
\tag{18}
$$


指定嵌入以外的因子用 log^+ 控制，因此不另付 2^{d-1} 的平移费用。

式 (18) 的显示右侧仍然大于 1。确实，n 为二次幂且 N 为偶数，故 φ(M)≥2n、d≥n(p−1)。式 (13) 给

$$
d K A\mathcal H(M,N,p)
\ge6Nn^2 A p\ge24n^2p.
$$


与此同时

$$
\log\left(\frac{16D_K A R_n}{n4^n}p^{1-2n}\right)
\ge -(2n-1)\log p-n\log4-\log n,
$$


其绝对负部严格小于 24n²p。故提高消项阶数并使用式 (17) 的单嵌入范数预算，仍不能产生矛盾。这只检验了显示上界；没有声称实际范数或实际高度达到该上界。

## 7. 可在零点额外消失的版本

若还希望 ξ_r 在某些共轭趋于 0 时，加法多项式也趋于 0，可定义

$$
P_K^0(x)=\ell_K(x)+H_K(1-x)^{K+1}.
$$


则

$$
P_K^0(0)=0,\qquad
P_K^0(x)=\bigl[K-(K+1)H_K\bigr]x+O(x^2)
$$


且在 x=1 的前 K 阶 Taylor 系数仍与 log x 相同。置

$$
B_{n,p}^0=D_K\sum_rw_rP_K^0(\xi_r)\in\mathcal O_L.
$$


其截断误差至多

$$
R_n U^{2n+1}
\left(H_{2n}+\frac3{2(2n+1)}\right).
$$


所以在 p≥16A 和

$$
p^2\ge
\frac{2R_n(16A/3)^{2n+1}}{\kappa_n}
\left(H_{2n}+\frac3{2(2n+1)}\right)
$$


下，式 (12) 的同一双边界适用于 B^0。系数长度上界给

$$
h(B^0)\le
\log D_K+\log R_n+(K+1)\log2+\log(1+H_K)
+(K+1)A\mathcal H(M,N,p).
$$


固定 n 时，若沿一个共轭序列全部 ξ_r 都按同一个正速率指数趋于 0，则 B^0 在该序列也指数趋于 0；普通 ℓ_K(0)=−H_K 不具备这个性质。若 n 同时增长，还必须扣除多项式系数与权的增长。这一局部事实不自动控制其他节点或扩张中的全部共轭，所以本文不据此断言新的范数矛盾。

## 8. 此处已经闭合和仍需处理的内容

本文完整证明：

1. 在二次幂节点数下，逐节点整性对所有合适奇素数成立，无需 p≡±1 mod 2n。
2. 用 K=2n 的有理对数截断得到非零代数整数；式 (11) 明确防止尾项取消。
3. 指定小量有双边界，全部有限处分母费用为零，全部共轭高度有统一显示式。
4. 巨大求积权的费用由 R_n 降至 log R_n，没有在共同节点平均中偷偷增加 n。
5. 这一高度改善仍不足以通过单个指定小量闭合式 (18)。

下一份 route9_weighted_trace_note.md 对同一 B 构造实际的低高度圆分整数权，计算相对迹及其基准域主项；它没有把相对迹的某一个加数冒充整个相对迹。

