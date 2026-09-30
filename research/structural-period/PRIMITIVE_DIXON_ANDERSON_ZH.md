# 原 moment determinant 的 Dixon–Anderson 闭式与无指数损失的 Ore 接口

同一原 moment/Ore 接口：[Dixon–Anderson](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[精确可分离性](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[传递与residue](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md)、[显示证书边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)、[通用目标模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。目标系数存活与过滤误差最终非零须分别核准。

2026-09-30。独立全参数续稿，已通过独立审读，见 [PRIMITIVE_DIXON_ANDERSON_REVIEW_ZH.md](PRIMITIVE_DIXON_ANDERSON_REVIEW_ZH.md)。不改已审 signed saddle 主体。本稿识别同一个原 moment determinant 为经典 Dixon–Anderson 积分，得到精确有理超几何归一化；经典积分公式本身不是本稿的新结果。

## 0. 结论

令 $f=f_M$ 为已审本原对称实圆分多项式，$R=\deg f$、$d=R+1$，
\[
W(X)=(4-X^2)f(X)^2,\quad
V=|f(2)f(-2)|,\quad\Delta=\operatorname{disc}(f)>0.
\]
设根及区间为 $-2=a_0<a_1<\cdots<a_R<a_{R+1}=2$，$I_i=(a_i,a_{i+1})$。同一个矩阵
\[
\mathcal M_n(i,k)=\int_{I_i}\frac{X^kW(X)^n}{\sqrt{4-X^2}}dX,
\quad 0\le i,k\le R,
\]
对每个整数 $n\ge0$ 有
\[
\boxed{D_n:=\det\mathcal M_n
=\pi\alpha_M\tau_n,\qquad
\alpha_M=\sqrt{V\Delta}>0,}
\tag{0.1}
\]
\[
\boxed{\tau_n=\frac{((2n)!)^{R+2}V^{3n}\Delta^{2n}}
{(n!)^2(2dn+R)!}\in\mathbb Q_{>0}.}
\tag{0.2}
\]
而且 $\alpha_M$ 属于原实圆分域 $K$。特别地
\[
\boxed{r(n):=\frac{\tau_{n+1}}{\tau_n}
=\frac{V^3\Delta^2[(2n+1)(2n+2)]^{R+2}}
{(n+1)^2\prod_{j=1}^{2d}(2dn+R+j)}\in\mathbb Q(n).}
\tag{0.3}
\]
这并非仅渐近公式。任意固定 shift 的 $\tau_{n+j}/\tau_n$ 是显式有理函数。

因此，对任意已认证的固定阶 Ore 算子 $L=\sum_{j=0}^Jp_j(n)S^j\in K(n)\langle S\rangle$，$S u_n=u_{n+1}$，令
\[
R_L(n)=\sum_{j=0}^Jp_j(n)\frac{\tau_{n+j}}{\tau_n}.
\tag{0.4}
\]
其 period 系数存活的条件恰是有理函数 $R_L\ne0$，也即 $L$ 对一阶算子 $S-r(n)$ 的右余式非零。若此条件成立，归一化的新辅助族是**固定有限个原族项、系数和为1的有理函数线性组合**，有限处分母与所有嵌入仅多 $\exp(O_M(\log n))$ 成本。坏谱能否被这样的算子精确消去仍须完整 minimal-module 检查，不能由不同指数直接推出。

## 1. 一手来源与自足证明

已读 Eric M. Rains, [Transformations of elliptic hypergeometric integrals](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p03-p.pdf), Annals of Mathematics 171 (2010), 169–243，印刷第175页 Theorem2.1，第176页的 determinant 解释。该文把公式归于 Anderson，并注明 Dixon 1905 的先行工作。Anderson 原论文出版信息是 [Forum Mathematicum 3 (1991), 415–418](https://doi.org/10.1515/form.1991.3.415)。本稿不依赖未获取的原文细节，下面独立证明所用公式。

**Dixon–Anderson 引理。** 给定节点 $b_0<\cdots<b_d$ 与正参数 $s_0,\ldots,s_d$，则
\[
\int_{b_0<x_0<b_1<\cdots<x_{d-1}<b_d}
\Delta(\mathbf x)\prod_{i=0}^{d-1}\prod_{j=0}^d|x_i-b_j|^{s_j-1}d\mathbf x
\]
\[
=\frac{\prod_{j=0}^d\Gamma(s_j)}{\Gamma(\sum_js_j)}
\prod_{j<k}(b_k-b_j)^{s_j+s_k-1}.
\tag{1.1}
\]

证明用残数坐标
\[
\frac{\prod_i(z-x_i)}{\prod_j(z-b_j)}
=\sum_{j=0}^d\frac{t_j}{z-b_j},\qquad
 t_j=\frac{\prod_i(b_j-x_i)}{\prod_{k\ne j}(b_j-b_k)}.
\]
交错性给 $t_j>0$，无穷远首项给 $\sum_jt_j=1$。反过来，每个正 $\mathbf t$ 使右边在每个 $(b_i,b_{i+1})$ 严格递减，从 $+\infty$ 到 $-\infty$，恰有一个简单零点。因此该变换是开交错域与开标准单纯形之间的微分同胚。

由 $\partial t_j/\partial x_i=-t_j/(b_j-x_i)$ 及 Cauchy determinant，
\[
\left|\frac{\partial(t_0,\ldots,t_{d-1})}{\partial(x_0,\ldots,x_{d-1})}\right|
=\frac{\Delta(\mathbf x)}{\Delta(\mathbf b)}.
\tag{1.2}
\]
将 $\prod_jt_j^{s_j-1}$ 连同这个 Jacobian 展开，每个节点差 $b_k-b_j$ 的分母指数恰为 $1+(s_j-1)+(s_k-1)=s_j+s_k-1$。于是 (1.1) 正是 Dirichlet 单纯形积分 $\prod\Gamma(s_j)/\Gamma(\sum s_j)$。全部参数正，因此边界可积；证明无需整数参数延拓。证毕。

## 2. 在同一个矩阵上代入

逐行积分把 $D_n$ 精确写成
\[
D_n=\int_{x_i\in I_i}\Delta(\mathbf x)
\prod_i(4-x_i^2)^{n-1/2}\prod_{j=1}^R|x_i-a_j|^{2n}d\mathbf x.
\tag{2.1}
\]
这里 $d=R+1$ 个积分变量，$d+1=R+2$ 个节点。Dixon–Anderson 参数是
\[
s_0=s_{R+1}=n+\tfrac12,\qquad s_j=2n+1\ (1\le j\le R).
\]
它们的和为 $d(2n+1)$。逐类配对：

- 两个端点的距离为4，指数为 $2n$，给 $16^n$
- 每个内点与两个端点的配对指数均为 $3n+1/2$，总共给 $V^{3n+1/2}$
- 内点之间的差指数为 $4n+1$，给 $\Delta^{2n+1/2}$

故
\[
D_n=\frac{\Gamma(n+1/2)^2\Gamma(2n+1)^R}{\Gamma(d(2n+1))}
16^nV^{3n+1/2}\Delta^{2n+1/2}.
\tag{2.2}
\]
利用 $\Gamma(n+1/2)=\sqrt\pi(2n)!/(4^nn!)$，$16^n$ 完全消去，得到 (0.1)–(0.2)。没有额外 $d!$，因为 domain 已按交错顺序固定；没有把正 Vandermonde 错写成其平方。

## 3. 原 K 与 π rank-one 分解的交叉核验

$f(-X)=(-1)^Rf(X)$，所以
\[
V=f(2)^2,\qquad f(2)>0.
\]
所有内根 $a_j$ 都在原 $K=\mathbb Q(\zeta_M+\zeta_M^{-1})$，故按指定实嵌入排序取
\[
\sqrt\Delta=\prod_{j<k}(a_k-a_j)\in K.
\]
因此
\[
\alpha_M=f(2)\prod_{j<k}(a_k-a_j)\in K.
\tag{3.1}
\]
其它嵌入只可能把 $\alpha_M$ 变成其正负值，$\tau_n$ 本身有理。即便不使用 (3.1)，实际谱滤波也可直接用有理标量 $\tau_n$，无需扩大数域。

另可从一维代数 de Rham 分解看出唯一的 $\pi$ 因子。对任意 $F\in\mathbb Q[X]$，存在唯一 Fourier 常项 $b_F\in\mathbb Q$ 及 $P_F\in\mathbb Q[X]$，使
\[
F=b_F+\mathcal D(P_F),\qquad
\mathcal D(P)=XP-(4-X^2)P'.
\]
因此
\[
\int_{I_i}\frac{F}{\sqrt{4-X^2}}dX
=b_F\ell_i-u_{i+1}+u_i,
\qquad u_j=\sqrt{4-a_j^2}P_F(a_j),\quad u_0=u_{R+1}=0.
\tag{3.2}
\]
把 $P_F$ 对首一 $f$ 取余后，代数边界矩阵分成 incidence、对角 $\sqrt{4-a_j^2}$、Vandermonde、一个有理系数矩阵。增广 incidence 的首列为 $e_i=\ell_i/\pi$，其 determinant 为 $\sum e_i=1$。所以 $D_n/(\pi\alpha_M)\in\mathbb Q$。Dixon–Anderson 进一步精确计算这个有理数为 $\tau_n$。

注意：单个未合并的 sine 边界项不必直接属于 $K$；本段用全部 determinant 的明确因子化，不偷换单项的定义域。

## 4. 与已审峰高乘积和 Stirling 的完全一致

(0.3) 的极限是
\[
\lim_{n\to\infty}r(n)
=\frac{4V^3\Delta^2}{d^{2d}}.
\tag{4.1}
\]
已审 [critical resultant](PRIMITIVE_CRITICAL_RESULTANT_ZH.md) 给
\[
\mathcal P:=\prod_iM_i=\frac{4V^3\Delta^2}{d^{2d}}.
\]
两者完全一致。Stirling 还给 $D_n$ 的 $n^{-d/2}$ 次幂，与 signed saddle 主稿的 $\beta=d/2$ 吻合。这个核验是两个全参数推导的一致性，不是用几个数值样本替代证明。

## 5. period 系数存活的精确右余式

对 $\tau_n$，一阶算子
\[
H=S-r(n)
\]
是最小非零 monic annihilator。对任意固定 $L=\sum p_j(n)S^j\in K(n)\langle S\rangle$ 作右除：
\[
L=QH+R_L(n),\qquad R_L(n)\in K(n).
\]
把等式作用于非零 $\tau$，即得 (0.4)。因此
\[
\boxed{L\tau\ne0\Longleftrightarrow R_L\ne0.}
\tag{5.1}
\]
非零有理函数只有有限多个整数零点或极点，故存活时 $L\tau$ 最终非零。

现在假设 $L$ 已被独立证明消去 $\tau_nJ_n(q)$ 的某些完整坏谱块。不能仅凭正式前几个渐近项来称“消去”。若 $R_L\ne0$，定义
\[
\widehat J_n(q)=\frac{L(\tau J(q))_n}{\tau_nR_L(n)}
=\sum_{j=0}^Jc_j(n)J_{n+j}(q),
\]
\[
 c_j(n)=\frac{p_j(n)}{R_L(n)}\prod_{h=0}^{j-1}r(n+h),
\qquad \sum_jc_j(n)=1.
\tag{5.2}
\]
于是若原族 $J_n(q)=\xi_q-a_n(q)$，新族仍是
\[
\widehat J_n(q)=\xi_q-\sum_jc_j(n)a_{n+j}(q).
\tag{5.3}
\]
它保留同一个原 period 组合，系数为1；不把关系对象换成额外的 period 或加入常数1的独立性问题。

## 6. 固定 Ore 阶不增加有限处指数预算

这里固定 $M,q,L$，其阶数和系数有理函数均不随 $n$ 改变。每个 $c_j(n)\in K(n)$，全部嵌入下的高度以及共同分母的对数为 $O_{M,q,L}(\log n)$；可以选一个固定整系数多项式的非零值同时清去全部共轭分母。

实际次数已最终稳定为 $s$，故 $m_n=dn+s/2$，$m_{n+j}=m_n+dj$。固定长度的 lcm 移动满足
\[
L_{N+C}/L_N\mid\prod_{h=1}^C(N+h),
\]
因此把已审 $2T L_{2m_n}^2$ 清分母格统一到有限个 $n+j$，也只多多项式因子。

对已削去外侧大素数一层的 $E_m$ 格，固定移动只改变 $m$ 与 $2m$ 附近固定长度窗口内的素数，仍只多多项式因子。所以 (5.2) 的认证谱滤波若存活，原 $3d[K:\mathbb Q]$ 的指数级有限预算不会增加。所有嵌入的固定有理函数系数也只带多项式尺度，不给新的指数费用。

这不是说直接乘 $\delta_n=D_n/\pi$ 不付代价；本段利用精确 ratio 把它完全消去，只留下 (5.2) 的同对象有限 shift 组合。若算子阶数随 $n$ 增长，或 $p_j$ 依赖新的数域/参数，本段结论不能照搬。

## 7. 真正还需解决的模块包含关系

令 $\mathcal I_{\rm bad}$ 为所有能在充分大 $n$ 精确消去所选完整坏谱块的算子组成的左理想。在 Ore 域 $K(n)\langle S,S^{-1}\rangle$ 中，若 $L_{\rm bad}$ 是其最小 monic 生成元，则
\[
\boxed{\exists L\in\mathcal I_{\rm bad}:L\tau\ne0
\Longleftrightarrow H\text{ 不是 }L_{\rm bad}\text{ 的右因子}.}
\tag{7.1}
\]
这是一个严格的模块条件。这里的算子必须先认证在原 $K(n)\langle S\rangle$ 中。局部峰点计算得到的算子起初可能只在有限临界点域 $F$；若如此，应先在一个正规闭包内对 $\operatorname{Gal}(F/K)$ 的共轭取 monic 公共左倍数下降到 $K$，然后对下降后的算子重新计算 $R_L$。下降可能同时杀掉本来保留的好块或 $\tau$，不能把 $F$ 内的存活结论直接搬回 $K$。若选择保留扩域，必须重新计算其范数维数和全部 places，§6 的原 $K$ 指数账目不再原样适用。

任意已有原域认证算子的右余式非零就给正面证书；但若某个非最小算子的余式为零，不能据此断言整个理想都杀掉 $\tau$。

不同实指数可能对应同一 Picard–Fuchs 系统中的不同局部 cycle。精确 annihilator 可能把坏实解与 period 系数一起消去。尤其不能由 $E\ne\mathcal P$ 推出 (7.1)。接下来的研究应处理完整最小理想或给不可分离反例，再谈实际净量。

在其它嵌入处，未知的原 period 关系仍不能直接共轭；式 (5.3) 只保留其未消主项。当前一般猜想仍未证明。
