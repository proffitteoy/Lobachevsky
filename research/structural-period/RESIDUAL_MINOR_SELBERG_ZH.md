# 残余余子式的真实积分、Legendre 消去与 Selberg 主项

相关：[残余 minor 的 Selberg 主项](RESIDUAL_MINOR_SELBERG_ZH.md)、[独立审定](RESIDUAL_MINOR_SELBERG_REVIEW_ZH.md)。

日期：2026-09-30。状态：§§2–9 已经独立逐式审读，参见 [RESIDUAL_MINOR_SELBERG_REVIEW_ZH.md](RESIDUAL_MINOR_SELBERG_REVIEW_ZH.md)。不证明 Catalan 无理性或一般 Milnor 猜想。

## 0. 结论先行

对 **真实** Catalan 尾和
\[
T_m=\int_0^1\frac{x^{2m}(-\log x)}{1+x^2}\,dx,
\quad u_m=\frac{T_m}{2m+1},
\quad \Pi_i=\prod_{h=1}^B(2(i+h)+1)^2,
\]
令
\[
R_{a,j}=\sum_{i=0}^{2B+a}(-1)^i\binom{2B+a}{i}\Pi_i u_{i+j}.
\]
本报告证明：若整数 $B\ge20$、$1\le S\le B/20$，可以**预先固定**行集
\[
A_0=\{0,1,\ldots,S-1\},\qquad m_{B,S}=\det[R_{a,j}]_{a\in A_0,1\le j\le S},
\]
而得到
\[
\boxed{m_{B,S}=(-1)^{S(S-1)/2}\mathcal M_{B,S}\det(I+U_{B,S})},
\tag{0.1}
\]
其中 $\mathcal M_{B,S}$ 是下列完全显式的正数：
\[
c_{B,j}=2^{2B-3}(j-1)!^2(B-j)!^2,
\]
\[
\boxed{\mathcal M_{B,S}=\left(\prod_{j=1}^Sc_{B,j}\right)
\prod_{r=0}^{S-1}\frac{\Gamma(r+3/2)\Gamma(2B+r+1)\Gamma(r+1)}
{\Gamma(2B+S+r+3/2)}}.
\tag{0.2}
\]
$U_{B,S}$ 是一个明确的有限维实算子，在下文指定的 Jacobi $L^2$ 范数中满足
\[
\boxed{\|U_{B,S}\|\le\varepsilon_B:=5B^2(2\log B+4)e^{-4B/5}<1/400.}
\tag{0.3}
\]
所以这个固定余子式对全部上述参数非零，而且
\[
(1-\varepsilon_B)^S\le\frac{(-1)^{S(S-1)/2}m_{B,S}}{\mathcal M_{B,S}}
\le(1+\varepsilon_B)^S,
\tag{0.4}
\]
\[
\log|m_{B,S}|=\log\mathcal M_{B,S}
+O\bigl(B^3(\log B+1)e^{-4B/5}\bigr).
\tag{0.5}
\]

这是同一个真实余子式的非消去和完整主项；并非由“每个 entry 相对小”推 determinant 相对小，也没有对交错 Cauchy–Binet 展开假设正性。核心是把全部高差分消去放入一个 Ferrers $\mathsf Q_B$ 核，然后在多项式空间控制**完整误差算子**。

它只解决这个 Catalan 残余块的一块解析困难。真实有限处分母预算仍须与 (0.2) 合并；本报告不因此宣称任何无理性结论。一般 $M$ 的核有精确积分推广，但上述实轴 Legendre 界不自动推广到全部角度，见 §8。

## 1. 来源与使用范围

已读一手来源：

1. Bertola–Gekhtman–Szmigielski, *Cauchy Biorthogonal Polynomials*, [arXiv:0904.2602v1](https://arxiv.org/pdf/0904.2602)，尤其 pp. 6–9 Theorem 2.1 及其对称化积分证明。这里只采用其清楚的原则：矩阵的全正性需要检查最终 kernel determinant，不能从正单点权重略去额外符号。
2. NIST DLMF [§14.7(i), (14.7.2), (14.7.4)](https://dlmf.nist.gov/14.7)：Ferrers $\mathsf Q_B$ 的对数部分和 Legendre 卷积多项式；[§14.10](https://dlmf.nist.gov/14.10)：递推和导数。本报告在 §4 另给所用变换恒等式的全阶归纳证明。
3. Sun/Wachs 指定版本和残余块定义已经由前置几何报告 `CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md` §1 核对。本报告不重复有限扫描，也不重做其 $2$-adic 漏项检查。

新证明不依赖 Sun 的实估计，也不依赖数值拟合。所有外来下载件只读，未执行外来脚本。

## 2. 一个严格收敛的单变量矩模型

置 $z=x^2$，定义
\[
A(z)=\int_z^1\frac{-\log t}{t(1+t)}dt,
\qquad W(z)=\frac{A(z)}{8\sqrt z}.
\tag{2.1}
\]
由 $1/(2m+1)=\int_0^1y^{2m}dy$、Tonelli 和变量代换，
\[
u_m=\int_0^1z^mW(z)dz.
\tag{2.2}
\]
$W>0$，在零点 $W=O(z^{-1/2}\log^2z)$，在 1 附近 $W=O((1-z)^2)$，故全部相关积分绝对收敛。

令 $E=z\,d/dz$，并定义
\[
v_{B,j}(z):=4^B\prod_{h=1}^B(E-h+1/2)^2[z^jW(z)].
\tag{2.3}
\]
因为 $E$ 关于 $dz$ 的形式伴随为 $-E-1$，对任意整数 $n\ge2B$，
\[
\sum_{i=0}^n(-1)^i\binom ni\Pi_i u_{i+j}
=\int_0^1(1-z)^n v_{B,j}(z)dz.
\tag{2.4}
\]

### 边界项核对

把 $\Pi(E)$ 展成阶数至多 $2B$ 的通常微分算子，其第 $k$ 阶项带 $z^k$。分部积分中，零点处每个边界项含至少 $z^{j+1/2}$ 乘有限次对数，因此趋零。1 处，$n\ge2B$ 保证 $(1-z)^n$ 的任意至多 $2B-1$ 阶导数为零；$W$ 在 1 处解析。因此可以在 $[\delta,1-\delta]$ 反复积分，再令 $\delta\downarrow0$，没有丢掉边界项。

公式 (2.4) 针对真实 $T_m$。把 $G$ 任意替换为复参数后，不再拥有此正矩模型；因此本定理不声称固定 $A_0$ 对所有复参数也不为零。

## 3. 全部低极点消去后的精确密度

定义
\[
h_{B,j}=(j-1)!^2(B-j)!^2,\qquad r=B-j+1,
\]
\[
J_B(z)=\prod_{h=1}^B(E+h)^2\left[\frac{-\log z}{1+z}\right].
\tag{3.1}
\]
则对 $1\le j\le B$、$0<z<1$，有精确恒等式
\[
\boxed{v_{B,j}(z)=\frac{4^B}{8}z^{j-1/2}
\left[h_{B,j}+(-1)^{B-j}\int_0^z t^{B-j}J_B(t)dt\right].}
\tag{3.2}
\]
因此，置
\[
g_{B,j}(z)=\frac{v_{B,j}(z)}{c_{B,j}z^{1/2}}=z^{j-1}+e_{B,j}(z),
\tag{3.3}
\]
就有
\[
e_{B,j}(z)=\frac{(-1)^{B-j}z^{j-1}}{h_{B,j}}
\int_0^z t^{B-j}J_B(t)dt.
\tag{3.4}
\]

### 证明

在 $|z|<1$，
\[
A(z)=\frac12\log^2z-\frac{\pi^2}{12}
+\sum_{l\ge1}(-1)^{l-1}z^l\left(\frac{-\log z}{l}+\frac1{l^2}\right).
\tag{3.5}
\]
从 (2.3) 提取 $z^{j-1/2}/8$ 后，剩余算子为
\[
4^B q_j(E),\qquad q_j(X)=\prod_{h=1}^B(X+j-h)^2.
\]
$X=0$ 为二重根，所以 $\tfrac12\log^2z$ 给出恰好 $h_{B,j}$；常数项被消掉。$l=1,\ldots,B-j$ 也都是二重根，故相应的一次对数项全部消掉。

对 $l=k+r$，
\[
q_j(l)=((k+1)_B)^2=:q_B(k),\qquad
q'_j(l)=q'_B(k).
\]
而
\[
J_B(z)=\sum_{k\ge0}(-z)^k\{q_B(k)(-\log z)-q'_B(k)\}.
\]
逐项积分 $\int_0^z t^{r-1}J_B(t)dt$ 得 (3.2)。对任意紧子区间 $0<z\le z_0<1$，上述级数及所需导数一致收敛；随后由连续性到达全部 $0<z<1$。

这也解释主项的来源：$\Pi_i$ 消掉前 $B$ 个二重 Mellin 极点，但 $u_{i+j}$ 在 $i=-j-1/2$ 本有三重极点，因而留下系数恰为 $c_{B,j}$ 的简单极点。这里并未将其它极点的交错贡献视为正。

## 4. 核的全阶 Legendre 恒等式

令 $\mathsf Q_B$ 表示 $(-1,1)$ 上的实 Ferrers 第二类函数，而不是任意选支的复 $Q_B$。有
\[
\boxed{J_B(z)=\frac{2(B!)^2}{(1+z)^{B+1}}
\mathsf Q_B\left(\frac{1-z}{1+z}\right),\qquad0<z<1.}
\tag{4.1}
\]

### 不依赖有限阶检查的归纳证明

设 $t=(1-z)/(1+z)$，$h=(1+t)/2=(1+z)^{-1}$，则
\[
E=-\tfrac12(1-t^2)\frac d{dt}.
\]
$B=0$ 时，$2\mathsf Q_0(t)=\log((1+t)/(1-t))=-\log z$，故 (4.1) 成立。令 $n=B$，使用
\[
(1-t^2)\mathsf Q'_n=(n+1)(t\mathsf Q_n-\mathsf Q_{n+1}),
\]
\[
(1-t^2)\mathsf Q'_{n+1}=(n+1)(\mathsf Q_n-t\mathsf Q_{n+1}),
\]
可直接得到
\[
(E+n+1)[h^{n+1}\mathsf Q_n]
=\frac{n+1}{2}h^{n+1}(\mathsf Q_n+\mathsf Q_{n+1}),
\]
\[
(E+n+1)^2[h^{n+1}\mathsf Q_n]
=(n+1)^2h^{n+2}\mathsf Q_{n+1}.
\]
这与 $J_{n+1}=(E+n+1)^2J_n$ 精确相合，完成归纳。

### 完整核的统一实界

DLMF 14.7.2 和 14.7.4 给出
\[
\mathsf Q_B(t)=\frac12P_B(t)\log\frac{1+t}{1-t}
-\sum_{k=1}^B\frac1kP_{k-1}(t)P_{B-k}(t).
\]
用 $|P_n(t)|\le1$（$-1\le t\le1$），得到
\[
\boxed{|J_B(z)|\le\frac{(B!)^2}{(1+z)^{B+1}}
(-\log z+2H_B),\qquad H_B=\sum_{k=1}^B1/k.}
\tag{4.2}
\]
这里 $(1+z)^{-B-1}$ 是先完整消去后才出现的关键衰减；若先对原来交错的 $i$ 和逐项取绝对值，会完全失去它。

注意 $\mathsf Q_B$ 会变号，(4.1) 不是正测度分解。下面不使用它的正性，只使用完整消去后成立的 (4.2)。

## 5. 从真实多重积分到有范数意义的完整行列式扰动

### 5.1 同一个 minor 的 Andréief 公式

由 (2.4)，任意行集 $A=\{a_1<\cdots<a_S\}$ 都满足
\[
\det R[A,1{:}S]=\frac1{S!}\int_{(0,1)^S}
\det[(1-z_l)^{2B+a_k}]_{k,l}
\det[v_{B,j}(z_l)]_{l,j}\,d\boldsymbol z.
\tag{5.1}
\]
这是有限维行列式、绝对收敛积分的展开，完全保留符号。对于 $A_0$，将行基 $(1-z)^a$ 换为 $z^a$ 的三角行列式是 $(-1)^{S(S-1)/2}$。设
\[
w_B(z)=z^{1/2}(1-z)^{2B},\qquad
M_{k,j}=\int_0^1z^kg_{B,j}(z)w_B(z)dz,
\quad0\le k<S,
\]
则
\[
m_{B,S}=(-1)^{S(S-1)/2}\left(\prod_jc_{B,j}\right)\det M.
\tag{5.2}
\]
令 $H=[\int z^{k+l}w_B]_{0\le k,l<S}$ 为正定 Hankel Gram 矩阵。Selberg 积分（或单项式的 Jacobi Gram 行列式）给出
\[
\det H=\prod_{r=0}^{S-1}
\frac{\Gamma(r+3/2)\Gamma(2B+r+1)\Gamma(r+1)}
{\Gamma(2B+S+r+3/2)}.
\tag{5.3}
\]

还可以写成完全相同的 Jacobi ensemble 期望
\[
\frac{\det M}{\det H}=\mathbb E_{B,S}
\left[\frac{\det[g_{B,j}(z_l)]}{\Delta(\boldsymbol z)}\right],
\tag{5.4}
\]
其概率密度正比于 $\Delta(\boldsymbol z)^2\prod_lw_B(z_l)$。被平均的函数可能变号；下文控制它的整体行列式效果，而不宣称点态正。

### 5.2 核误差的加权 $L^2$ 界

记
\[
d=3-2\sqrt2=\max_{0\le z\le1}\frac{z(1-z)}{1+z}.
\]
从 (3.4)、(4.2) 出发，令 $v=z/(1+z)$、$r=B-j+1$，变量代换 $u=t/(1+t)$ 给出
\[
|e_{B,j}(z)|\le C_{B,j}z^{j-1}v^r
\left[\frac{-\log v+2H_B}{r}+\frac1{r^2}\right],
\quad C_{B,j}=\frac{(B!)^2}{h_{B,j}}=\left(j\binom Bj\right)^2.
\tag{5.5}
\]
具体地，换元后的积分多出 $(1-u)^{j-1}$，可上界为 1；且 $-\log(t)=-\log u+\log(1-u)\le-\log u$。

再用 $v(-\log v)\le1/e$，以及
\[
v^{r-1}(1-z)^B=
\left(\frac{z(1-z)}{1+z}\right)^{B-j}(1-z)^j\le d^{B-j},
\]
得到
\[
\boxed{\|e_{B,j}\|_{L^2(w_B)}\le\sqrt{2/3}\ C_{B,j}
\left[\frac{2H_B+1/e}{r}+\frac1{r^2}\right]d^{B-j}.}
\tag{5.6}
\]
其中 $\int_0^1z^{1/2}dz=2/3$。对 $j\le S\le B/2$，右端统一不超过
\[
\sqrt{2/3}\left(S\binom BS\right)^2
\left[\frac{2H_B+1/e}{B-S+1}+\frac1{(B-S+1)^2}\right]d^{B-S}.
\tag{5.7}
\]

### 5.3 明确计入多项式恢复成本

对次数 $<S$ 的实多项式 $p(z)=\sum_{k=0}^{S-1}a_kz^k$，有
\[
\boxed{\sum_k|a_k|\le8^{3/4}S39^{S-1}(4/3)^B\|p\|_{L^2(w_B)}.}
\tag{5.8}
\]
证明：在 $I=[1/8,1/4]$ 上，$w_B\ge8^{-1/2}(3/4)^{2B}$。因此
\[
\|p\|_{L^2(I)}\le8^{1/4}(4/3)^B\|p\|_{L^2(w_B)}.
\]
$I$ 上的标准正交归一基为
\[
\phi_k(z)=\sqrt{8(2k+1)}P_k(16z-3).
\]
Legendre 三项递推给系数 $\ell^1$ 范数 $\|P_k(16z-3)\|_{\ell^1}\le39^k$：初值为 1 和 19，且递推上界为 $L_{k+1}\le38L_k+L_{k-1}$。将 $p$ 展开在 $\phi_k$ 中，用 Cauchy–Schwarz 和 $\sum_{k<S}(2k+1)=S^2$，即得 (5.8)。

因此 (5.8) **已经支付了逆矩阵/基底坏条件的成本**。它不把该成本假定为 1。

### 5.4 完整扰动算子与 determinant

在 $\mathcal P_{S-1}\subset L^2(w_B)$ 上定义
\[
Tp=\sum_{j=1}^Sa_{j-1}e_{B,j},\qquad U=\operatorname{Proj}_{\mathcal P_{S-1}}T.
\tag{5.9}
\]
由 (5.7)、(5.8) 和正交投影的压缩性，
\[
\|U\|\le\mathcal E_{B,S}:=
8^{3/4}\sqrt{2/3}\,S39^{S-1}(4/3)^B
\left(S\binom BS\right)^2
\left[\frac{2H_B+1/e}{B-S+1}+\frac1{(B-S+1)^2}\right]d^{B-S}.
\tag{5.10}
\]
单项式坐标中 $M=H(I+[U])$，因为 $\langle z^k,Tz^{j-1}\rangle=
\langle z^k,Uz^{j-1}\rangle$。所以
\[
\det M/\det H=\det(I+U).
\]
这是一个基底无关的算子估计，完全控制整个 determinant 的全部混合误差项。

## 6. Sun 参数范围内的统一指数与全参数非零

写 $\rho=S/B\le1/20$，熵函数
\[
\mathcal H(\rho)=-\rho\log\rho-(1-\rho)\log(1-\rho).
\]
使用 $\binom BS\le e^{B\mathcal H(\rho)}$、$H_B\le1+\log B$，(5.10) 中的指数系数至多
\[
\eta(\rho)=\log(4/3)+\rho\log39+2\mathcal H(\rho)+(1-\rho)\log d.
\tag{6.1}
\]
$\eta$ 在 $(0,1/20]$ 上严格递增，且
\[
\eta(1/20)=\log(4/3)+\tfrac1{20}\log39+2\mathcal H(1/20)
+\tfrac{19}{20}\log(3-2\sqrt2)<-4/5.
\tag{6.2}
\]
这只是固定初等常数不等式，不是从有限余子式表拟合的经验指数。两份独立的纯有理算术证书见 [verify_fixed_constants.py](residual-minor-constants/verify_fixed_constants.py) / [fixed_constants.json](residual-minor-constants/fixed_constants.json) 与 [verify_constants.py](residual-minor-constants/verify_constants.py) / [constant_certificates.json](residual-minor-constants/constant_certificates.json)。后一证书用 $\sqrt2>707/500$，故 $d<43/250$，并严格认证
\[
\log(4/3)<0.287683,\quad\log39<3.663562,\quad
\log20<2.995733,\quad\log(20/19)<0.051294,\quad
\log(43/250)<-1.760260.
\]
这些小数均表示精确的六位有理数上界；代入后 $\eta(1/20)<-402177/500000<-4/5$。认证用
$\log x=2\sum_{k\ge0}z^{2k+1}/(2k+1)$、$z=(x-1)/(x+1)$ 的有限正和及显式几何余项，不依赖浮点输出。

又 $8^{3/4}\sqrt{2/3}<4$、$B-S+1\ge(19/20)B$，故
\[
\mathcal E_{B,S}\le5B^2(2\log B+4)e^{-4B/5}=\varepsilon_B.
\]
对 $B\ge20$，右侧严格递减，其在 $B=20$ 的值小于 $1/400$。因此 $I+tU$ 对全部 $0\le t\le1$ 可逆，$\det(I+U)>0$。每个奇异值处于 $[1-\varepsilon_B,1+\varepsilon_B]$，得到 (0.4)，并且
\[
|\log\det(I+U)|\le\frac{S\varepsilon_B}{1-\varepsilon_B}.
\tag{6.3}
\]
至此 (0.1)–(0.5) 完成。

## 7. 二次主指数与算术账本接口

对 $S/B\to\rho\in(0,1/20]$，由 (0.2) 和 Stirling 求和，
\[
\log|m_{B,S}|=2BS\log B+B^2F(S/B)+O(B\log B),
\tag{7.1}
\]
其中
\[
F(\rho)=2\rho\log2-2\rho+
\int_0^\rho\{4t\log t+2(1-t)\log(1-t)
+(2+t)\log(2+t)-(2+\rho+t)\log(2+\rho+t)\}\,dt.
\tag{7.2}
\]
等价地，令 $\Phi(x)=\tfrac12x^2\log x-\tfrac14x^2$、$\Phi(0)=0$，则
\[
F(\rho)=2\rho\log2-2\rho+4\Phi(\rho)+2\Phi(1)-2\Phi(1-\rho)
+2\Phi(2+\rho)-\Phi(2)-\Phi(2+2\rho).
\tag{7.3}
\]
这里误差常数在固定紧致 $\rho$ 区间统一；也可直接使用完全有限的 (0.2)，不必先取比例极限。

前置几何报告所证的可剥 dyadic 内容为
\[
C_S=S(S-1)+2v_2\left(\prod_{r=0}^{S-1}r!\right)
=2S^2+O(S\log S).
\]
这里“primitive 重归一化”具体指前置几何报告同一个 scalar
\[
\widehat q_B=\pm F_Dm_{B,S}/P_B,\qquad
\widehat q_B^{\rm red}=2^{-v_2(F_D)-C_S}\widehat q_B,
\]
其中 $P_B=\prod_{0\le i<N}\Pi_i$ 为奇整数、$F_D=\prod_{r=0}^{2B-1}r!$。是在这个**完整** scalar 上同时剥去已证明的 $v_2(F_D)+C_S$ 分子内容；不是仅从一条未重归一化的实公式删除 $v_2(F_D)$。

所以相同预选 minor 的 primitive 实量有
\[
\log|m_{B,S}|-C_S\log2
=2BS\log B+B^2\{F(S/B)-2(S/B)^2\log2\}+O(B\log B).
\tag{7.4}
\]

**仍需证明/计算的兼容条件**：若采用前置几何报告相同奇素数预算，剩余净量仍是
\[
\log|m_{B,S}|-C_S\log2-
\sum_{p\ \mathrm{odd},\nu\ge1}m^{A_0}_{p^\nu,B}\log p.
\tag{7.5}
\]
本报告给出了第一项及 dyadic primitive 重归一化后的真实主指数，但不对最后的全奇素数和擅自加上遗漏区间或替换为某个局部近似。若不作 primitive 重归一化，则必须保留原来的 $v_2(F_D)\log2$。两个不同归一化不能混用。

(7.5) 若趋负无穷才可继续相关整数判据；本定理自身并不说明它趋负无穷。

## 8. 一般 Lobachevsky 核：精确可推广部分及真实障碍

固定 $0<\theta<\pi$、$c=\cos\theta$，令
\[
K_c(x)=\frac1{1-2cx+x^2},\quad
\tau_m(c)=\int_0^1x^m(-\log x)K_c(x)dx,
\quad \upsilon_m(c)=\frac{\tau_m(c)}{m+1}.
\]
有
\[
\upsilon_m(c)=\int_0^1x^mA_c(x)dx,
\quad A_c(x)=\int_x^1\frac{-\log t}{t(1-2ct+t^2)}dt.
\tag{8.1}
\]
并且 $\tau_0(c)=\operatorname{Cl}_2(\theta)/\sin\theta$。为匹配**全部整数 Taylor 次数**，改用
\[
\Pi^{\rm lin}_B(i)=\prod_{h=1}^B(i+h+1)^2,
\]
而不是把 Catalan 的偶次模型原封不动贴到一般二次核上。

令 $\mathcal R_{n,j}(c)=\sum_{i=0}^n(-1)^i\binom ni\Pi^{\rm lin}_B(i)\upsilon_{i+j}(c)$。与 §2 完全相同的伴随分部积分给
\[
\mathcal R_{n,j}(c)=\int_0^1(1-x)^n\mathcal V_{B,j,c}(x)dx,
\quad\mathcal V_{B,j,c}=\prod_{h=1}^B(E-h)^2[x^jA_c(x)].
\tag{8.2}
\]

由于
\[
K_c(x)=\sum_{l\ge0}U_l(c)x^l,\qquad U_l(c)=\frac{\sin((l+1)\theta)}{\sin\theta},
\]
有
\[
A_c(x)=\tfrac12\log^2x+C_c+
\sum_{l\ge1}U_l(c)x^l\left(\frac{\log x}{l}-\frac1{l^2}\right).
\tag{8.3}
\]
于是对于 $1\le j\le B$，
\[
\mathcal V_{B,j,c}(x)=h_{B,j}x^j+O_{B,j,c}(x^{B+1}|\log x|),\qquad x\downarrow0.
\tag{8.4}
\]
所有低于 $B+1$ 次的非对数主项**与角度无关**，它来自与 Catalan 同样的留下简单极点。它不是已经分离一般 period 方向的矩阵。

更明确地，置 $r=B-j+1$、$q_B(k)=((k+1)_B)^2$，定义收敛核
\[
\mathcal J_{B,r,c}(x)=\sum_{k\ge0}U_{k+r}(c)x^k
\{q_B(k)\log x+q'_B(k)\}.
\tag{8.5}
\]
则
\[
\boxed{\mathcal V_{B,j,c}(x)=x^j
\left[h_{B,j}+\int_0^x t^{r-1}\mathcal J_{B,r,c}(t)dt\right].}
\tag{8.6}
\]
在 $x<1$ 级数绝对收敛（固定角度下 $U_l$ 有界，$q_B$ 为固定次数多项式）。端点 $x=1$ 使用原积分/有理核的连续延拓。式 (8.6) 的积分符号、$q'_B$ 的加号由对 $\log x$ 的微分产生，不可直接复用 (3.2) 的符号。

### 为什么 §6 的强界不能直接移植

写 $\lambda=e^{i\theta}$，则 $U_{k+r}(c)$ 是 $\lambda^k,\lambda^{-k}$ 的固定线性组合。(8.5) 可分解为对
\[
\frac{\log x}{1-\lambda x},\quad\frac{\log x}{1-\bar\lambda x}
\]
施加 $\prod(E+h)^2$ 的组合。其 Cayley 变量为 $(1+\lambda x)/(1-\lambda x)$，通常不在 $[-1,1]$。因此用于 (4.2) 的 $|P_B(t)|\le1$ 不再成立；当 $\theta$ 很小时，$|1-\lambda x|^{-B-1}$ 也会很大。必须重新控制复 Legendre 核的指数，不能宣称每个角度仍有同样的 $d^{B-S}$。

若把各角度并列成 period 方向矩阵，(8.4) 的共同主项会使“角度维度”塌秩。角度差分后，首先出现的系数由 $U_{r}(c),U_{r+1}(c),\ldots$ 决定，需要单独的多方向首项/非消去分析。有限个不同 $c$ 的前若干 $U_l$ 具有 Vandermonde 结构，但“从第 $r$ 项开始的区段”不能无条件当成正 Vandermonde；需核对指数和可能零系数。

因此这里建立的是全 $M$ 的真实残余核接口；它没有把 Catalan 的 $1,G$ 无理性问题与 $M=4$ 的单值正性混同，也没有从正积分直接推出不同角度 period 的有理线性无关。

## 9. 与原目标尾和真正相接的全 $M$ step-block

本节范围纠正（2026-09-30）：下面的固定消去器非零主项仍成立，但高阶差分已经恒等杀掉原 period。因此所有残余 entries **无条件属于 K**，并非只有假设 ξ_q=0 后才代数；它们不能检测该关系。详见本节末尾的精确消去证明。Catalan §§2–7 的交错尾模型不受此纠正影响。


§8 的普通整数矩只是核接口，不能把它们自动当作原目标的尾和。本节给出不改变 period 方向的精确版本，并分开固定 $B$ 与 $B\to\infty$ 两种极限。

### 9.1 周期方向及精确尾和

令 $M\ge3$，$\zeta=e^{2\pi i/M}$，并取一个固定非零整数方向 $q$。记
\[
\alpha_q(k)=\sum_aq_a\frac{\zeta^{ak}-\zeta^{-ak}}{\zeta-\zeta^{-1}}\in\mathcal O_K,
\qquad K=\mathbb Q(\zeta+\zeta^{-1}).
\]
假设这些周期系数不全为零，令
\[
\xi_q=\sum_{k\ge1}\frac{\alpha_q(k)}{k^2},\qquad
m_0=\min\{1\le r<M:\alpha_q(r)\ne0\},\quad\beta=m_0/M.
\]
不要求 $\alpha_q(1)\ne0$。本节仅使用这个首次非零下标的定义，不依赖如何从字符导子计算它。

记 $\mathscr R=\{1\le r<M:\alpha_q(r)\ne0\}$、$d_q=|\mathscr R|$。由于 $M$ 周期性，
\[
\tau_i=\sum_{k\ge1}\frac{\alpha_q(k)}{(Mi+k)^2}
=\xi_q-\sum_{k=1}^{Mi}\frac{\alpha_q(k)}{k^2}.
\tag{9.1}
\]
所以在待排除关系 $\xi_q=0$ 下，每个 $\tau_i$ 都是**显式代数数**。若
\[
F_q(x)=\sum_{k\ge1}\alpha_q(k)x^k
=\frac{\sum_{r=1}^{M-1}\alpha_q(r)x^r}{1-x^M},
\]
则精确有
\[
\tau_i=\int_0^1x^{Mi-1}(-\log x)F_q(x)dx
=\frac1{M^2}\int_0^1t^{i-1}\frac{-\log t}{1-t}
\sum_{r\in\mathscr R}\alpha_q(r)t^{r/M}\,dt.
\tag{9.2}
\]
这才是与原 $\xi_q$ 完全相同的 $M$-step 尾和，而非未经证明的另一组 periods。

### 9.2 分数极点的完整消去器

令 $u_i=\tau_i/(i+\beta)$。其真矩密度为
\[
u_i=\int_0^1t^iW_\beta(t)dt,
\]
\[
W_\beta(t)=\frac{t^{\beta-1}}{M^2}
\int_t^1\frac{-\log s}{s(1-s)}
\sum_{r\in\mathscr R}\alpha_q(r)s^{r/M-\beta}\,ds.
\tag{9.3}
\]
这一般是有符号密度；没有假设其正性。

为消去**全部**在范围内出现的分数二重极点，定义
\[
P_{B,q}(i)=\prod_{h=1}^B\prod_{r\in\mathscr R}(i+h+r/M)^2,
\qquad D=2Bd_q.
\tag{9.4}
\]
其中 $\deg P_{B,q}=D$，故残余差分阶数必须取 $n\ge D$，不能仍用 Catalan 的 $2B$ 而忽略每个 residue class 的极点。

若要求整数多项式，则恰可改用
\[
\widetilde P_{B,q}(i)=\prod_{h=1}^B\prod_{r\in\mathscr R}(Mi+Mh+r)^2
=M^{2Bd_q}P_{B,q}(i).
\tag{9.5}
\]
这里显示的 $M^{2Bd_q}$ 是真实整体缩放；是否能在各局部处约去必须另证，不能隐去。$u_i= M\tau_i/(Mi+m_0)$ 也保留其自己的分母来源。

定义
\[
R^{(q)}_{n,j}=\sum_{i=0}^n(-1)^i\binom ni P_{B,q}(i)u_{i+j},\qquad1\le j\le S\le B.
\]
分部积分给
\[
R^{(q)}_{n,j}=\int_0^1(1-t)^nV^{(q)}_{B,j}(t)dt,
\]
\[
V^{(q)}_{B,j}=\prod_{h=1}^B\prod_{r\in\mathscr R}
(E-h-r/M+1)^2[t^jW_\beta(t)].
\tag{9.6}
\]
这仍是同一个明确的 residual minor，可以直接应用 (5.1) 的 Andréief 公式。

### 9.3 首次非零 residue 给出的真实主项

有
\[
\boxed{V^{(q)}_{B,j}(t)=c^{(q)}_{B,j}t^{j+\beta-1}
+O_{M,B,q,j}(t^{B+\beta}|\log t|),\quad t\downarrow0,}
\tag{9.7}
\]
其中
\[
\boxed{c^{(q)}_{B,j}=\frac{\alpha_q(m_0)}{M^2}
\prod_{\substack{1\le h\le B,\ r\in\mathscr R\\(h,r)\ne(j,m_0)}}
(h+r/M-j-\beta)^2\ne0.}
\tag{9.8}
\]

证明要点：在 (9.3) 内，$r=m_0$、几何级数的第 0 项给出
$\alpha_q(m_0)\log^2t/2$。消去器在其指数 $j+\beta-1$ 恰有二重根，故留下 (9.8)。常数积分项被同一个二重根消掉。其它项的指数均为 $j+k+r/M-1$，$k\ge0$；当 $j+k\le B$ 时都有对应的二重根，连同一次对数全部消失。第一个可能未消掉的整数 block 是 $j+k=B+1$，而 $r/M\ge\beta$，故余项至多如 (9.7)。不同 $(h,r)$ 不会给相同根，所以 (9.8) 的乘积非零。

因此首次系数为 $\alpha_q(m_0)$，不是未经保证的 $\alpha_q(1)$。在任一实嵌入下它仍非零；其符号可变，但剩下乘积都是非零有理数平方。

### 9.4 一个可严格证明、但不偷换增长范围的非消去结论

固定 $M,q,B,S$，并让共同差分阶数 $N\to\infty$，$N\ge D$。对行阶数 $N,N+1,\ldots,N+S-1$，(9.7) 给出
\[
\boxed{\det[R^{(q)}_{N+a,j}]_{0\le a<S,1\le j\le S}
=(-1)^{S(S-1)/2}\left(\prod_jc^{(q)}_{B,j}\right)
\mathscr H_{N,S,\beta}
\left(1+O_{M,q,B,S}(N^{-(B-S+1)}\log N)\right),}
\tag{9.9}
\]
其中
\[
\mathscr H_{N,S,\beta}=\prod_{k=0}^{S-1}
\frac{\Gamma(\beta+1+k)\Gamma(N+1+k)\Gamma(k+1)}
{\Gamma(N+S+\beta+1+k)}>0.
\tag{9.10}
\]
证明：先把连续行基换成 $t^a$。主矩阵是权 $t^\beta(1-t)^N$ 的 Jacobi Gram 矩阵。把第 $a$ 行乘 $N^a$、第 $j$ 列乘 $N^{j+\beta}$ 并除以 $c^{(q)}_{B,j}$，其主矩阵趋向 $[\Gamma(a+j+\beta)]$，该极限 Gram 矩阵正定。余项 (9.7) 的 Beta 积分在相同缩放下是 $O(N^{j-B-1}\log N)$，故整矩阵误差为 $O(N^{S-B-1}\log N)$；维度 $S$ 此时固定，所以连续性及可逆极限给出 determinant 的同阶相对误差。远离零点的积分指数小，不改变估计。

这证明：对每个固定方向、固定消去器，足够大的共同差分阶数确实给出**预选连续 minor 非零**，而在关系假设下它是代数数。它也给出一般 period 方向矩阵的一条真实接口。

但是 (9.9) 的常数允许依赖 $B$；不能把 $N=2Bd_q$、$B\to\infty$ 代入后声称统一成立。Catalan §§4–6 额外证明的正是这种共同增长 regime 中所需的完整核/算子界。对于此全 $M$ step-block，统一的共同增长估计和完整分母理想净量仍未证明。

## 10. 下一步验收

1. 独立审读 §§2–6，重点检查伴随边界项、(3.2) 与 Ferrers 支路、以及 $M=H(I+[U])$ 的坐标含义。
2. 将同一固定 $A_0$ 的 (0.2) 或 (7.1) 与**完整**奇素数预算合并。若旧预算选择别的行集，不能不核对其行依赖就混合使用。
3. 一般 $M$ 应先研究复 Cayley 点处的 Legendre 指数，再判断能否用多角度差分/本原 period 系数形成非退化矩阵；同时保持完整分母账本。

没有任何一步以“主猜想应当为真”充当估计前提。


## 11. M-step 原 period 的恒等消去与适用范围纠正

本节纠正 §9 的关系检测解释，不改变其积分恒等式或固定 B、N→∞ 的非零渐近。

由 τ_(i+j)=ξ_q−Σ_(k≤M(i+j))α_q(k)/k²，残余 entry 中 ξ_q 的系数恰为

Σ_(i=0)^N (−1)^i binom(N,i) P_(B,q)(i)/(i+j+β)。

在 1≤j≤S≤B 时，消去器内 h=j、r=m₀ 的因子是 (i+j+β)²。因此 P_(B,q)(i)/(i+j+β) 是次数 D−1 的 K 系数多项式。N≥D 的有限差分将它恒等消去，所以上述系数为零。全部剩余项为有限代数和，R_(N,j) 及其 minors 无条件属于 K。

这表明“使用原 ξ_q 的尾和”不足以保证经过算子后仍保留 ξ_q。§9 的非零 Gamma/Gram 主项属于一个已失去原 period 的代数对象，不能把关系假设送入范数反证。原来“关系假设下为代数数”的单向表述虽形式上不假，却遗漏了这一决定性限制，现明确纠正。

Catalan 的 T_m=(−1)^m(G−有限和) 额外带 (−1)^m；该符号与外部差分符号相消，因此不属于上述多项式差分消去情形。不得把此纠正扩大到正文已审 Catalan Selberg 主项。

真实全 M 的后续接口须另核 antiperiod 或 phase-step 后原 period 的实际系数；本稿不把该新机制列作已证。
