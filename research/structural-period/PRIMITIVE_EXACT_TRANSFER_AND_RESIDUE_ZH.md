# 圈 moment 的有理传递矩阵与对角 residue 的全参数结构

同一原 moment/Ore 接口：[Dixon–Anderson](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[精确可分离性](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[传递与residue](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md)、[显示证书边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)、[通用目标模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。目标系数存活与过滤误差最终非零须分别核准。

2026-09-30。独立续稿，已通过独立审读，见 [PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_REVIEW_ZH.md](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_REVIEW_ZH.md)。保留原来的 $M,f,R,d,W$、固定最终齐次化次数 $s$ 与 Cramer lobe 分块。以下是精确恒等式；不把 residue 为零误称为没有同构的 period 子模块。

## 1. 有理传递矩阵，不需要未知 period 初值

置 $A(X)=4-X^2$，$w_n(X)=A(X)^{n-1/2}f(X)^{2n}$。定义多项式线性算子
\[
\mathscr T_n(Q)=AfQ'+\bigl((n+\tfrac12)A'f+(2n+1)Af'\bigr)Q.
\tag{1.1}
\]
直接微分给
\[
(AfQw_n)'=\mathscr T_n(Q)w_n.
\tag{1.2}
\]
当整数 $n\ge0$ 时，每个 $I_i$ 的两个边界项都为零：在内节点至少有 $f^{2n+1}$，在 $\pm2$ 至少有 $A^{n+1/2}$。所以所有这些 exact terms 的区间积分均为零。

对 $Q=X^k$，最高项恰为
\[
\boxed{\mathscr T_n(X^k)
=-[k+d(2n+1)]X^{d+k}+\text{低次项}.}
\tag{1.3}
\]
系数对全部 $n\ge0$ 非零。因此每个多项式有唯一的线性余式，degree 小于 $d$，模掉的是 $\operatorname{im}\mathscr T_n$ 这个线性子空间，不是未经说明的多项式理想。

把 $W X^k$（$0\le k<d$）逐最高次降度：
\[
W X^k=\sum_{l=0}^{d-1}\mathsf A_{lk}(n)X^l+\mathscr T_n(Q_k),
\qquad\mathsf A(n)\in\operatorname{Mat}_d(\mathbb Q(n)).
\tag{1.4}
\]
逐区间积分得到同一个原矩阵的全 $n$ 恒等式
\[
\boxed{\mathcal M_{n+1}=\mathcal M_n\mathsf A(n).}
\tag{1.5}
\]
所有输入仅是整数多项式 $f$ 和符号 $n$；构造只需有理函数运算。

Dixon–Anderson 闭式给
\[
\boxed{\det\mathsf A(n)=r(n)=\tau_{n+1}/\tau_n\ne0.}
\tag{1.6}
\]
若 $\mathbf s_n$ 是 $S_n$ 的系数列，则
\[
\boxed{\mathbf s_{n+1}=\mathsf A(n)^{-1}\mathbf s_n,
\qquad\mathbf s_0=(1,0,\ldots,0)^{\mathsf T}.}
\tag{1.7}
\]
所以每个系数都是一个有限维原 $\mathbb Q(n)$ 差分系统的解。该结论不自动给最小 scalar recurrence，也不以一般 P-recursive 序列的零点判定取代已审 signed density 方法。

## 2. 传递矩阵在无穷远的精确谱

令 $g=Xf-Af'$，它的 degree 为 $d$，首项系数 $d$，全部 $d$ 个根是已审圈峰 $x_i$。有
\[
\frac1n\mathscr T_n(Q)\longrightarrow -2gQ.
\]
在 (1.4) 的有限次最高项降度中，每个分母对 $n$ 为一次，故可逐步取极限。得到
\[
\boxed{\mathsf A(\infty)=\text{在 }\mathbb Q[X]/(g/d)
\text{ 上乘以 }W\text{ 的矩阵}.}
\tag{2.1}
\]
对 $\mathbf v(x)=(1,x,\ldots,x^R)$，
\[
\mathbf v(x_i)\mathsf A(\infty)=M_i\mathbf v(x_i).
\]
$\mathbf v(x_i)$ 构成可逆 Vandermonde 矩阵，因此即使某些 $M_i$ 相等，极限矩阵仍可对角化，谱是全部真实圈峰高。其 determinant 是 $\prod_iM_i=\mathcal P$，与精确 $r(\infty)$ 一致。

这把 Angelesco 实谱、Dixon–Anderson determinant 和原域有理差分系统放到同一个对象上；没有把局部临界根当成原域的全部嵌入。

## 3. Cramer lobe 在单位圆 pole 上的 residue

对三角形 $a$，沿弦参数 $v$ 取一个 lobe，其角坐标 $\phi$ 正好覆盖某个圈区间 $I_k$（在 $X=2\cos\phi$ 坐标中反向走过，但正测度 $d\phi$ 对应 $dX/\sqrt A$）。缺省 Cramer 行记 $i$。

取该未乘 $\ell_i$ 的块的普通生成积分
\[
\mathscr B_{a,i,k}(z)=\int
\frac{\rho^{s+1}r(v)^s\Delta_i(X(v);\mathbf x)}
{(1-\rho^2r(v)^2)(1-z\rho^{2d}H_a(v)\prod_{j\ne i}W(x_j))}
\,d\rho\,dv\prod_{j\ne i}d\mu(x_j).
\tag{3.1}
\]
在 $z=0$ 的足够小邻域，系数就是 signed 主稿的同一块。单位圆 pole 位于 $\rho=1/r(v)$，通常在原实 domain $\rho\le1$ 外。

在这个 pole 上，$H_a(v)/r(v)^{2d}=W(X(v))$，而
\[
\operatorname{Res}_{\rho=1/r(v)}
\frac{\rho^{s+1}r(v)^s}{1-\rho^2r(v)^2}\,d\rho
=-\frac1{2r(v)^2}.
\]
又 $d\phi/dv=\sin\theta_a/r(v)^2$。故把 residue 在其余变量上积分，恰为
\[
-\frac1{2\sin\theta_a}
\int_{X\in I_k,\ x_j\in I_j(j\ne i)}
\frac{\Delta_i(X;\mathbf x)}{1-zW(X)\prod_{j\ne i}W(x_j)}
\,d\mu(X)\prod_{j\ne i}d\mu(x_j).
\tag{3.2}
\]
这里没有额外 $s$ 或 $n$ 因子。

若 $k\ne i$，第 $k$ 行变量与新第 $i$ 行变量在同一个区间积分，分母和测度在交换它们时不变、Vandermonde 变号。因此 (3.2) 精确为零。若 $k=i$，它正是 $D_n$ 的生成函数。综上
\[
\boxed{\operatorname{Res}_{\rm circle}\mathscr B_{a,i,k}(z)
=-\frac{\delta_{ik}}{2\sin\theta_a}\sum_{n\ge0}D_nz^n.}
\tag{3.3}
\]
等式先在共同收敛邻域成立，再可沿其解析延拓理解。$2\pi i$ 是围 pole 实际积分时另乘的绕数因子，本式只写 residue。

## 4. 所有不衰减实块都是 off-diagonal

设弦 lobe 对应圈区间 $I_k$。在其内部，弦半径 $r(v)<1$，所以
\[
H_a(v)=r(v)^{2d}W(X(v))<M_k.
\]
弦 lobe 两端相位为0，正最大值在内部，因此
\[
\boxed{G_{a,k}<M_k.}
\tag{4.1}
\]
对角 $i=k$ 块的真实指数候选满足
\[
E_{a,k,k}/\mathcal P=G_{a,k}/M_k<1.
\]
于是每个 $\lambda\ge1$ 的候选块必有 $i\ne k$，其完整圆周 pole residue 为零。

这个结论比只列实峰高多了一项严格的几何–模块定位：直接携带 determinant residue 的块必衰减，不衰减块位于上述 residue 映射的核。

## 5. 不能跳过的逻辑边界

(3.3) 的 residue 为零，**不等价于**该块的最小 Picard–Fuchs/Ore 模块没有一个与 $\tau$ 同构的子商。核本身仍可能通过 extension 或其它 cycles 包含相同的一阶 difference constituent。因此不能直接断言所有 off-diagonal 坏块可被保留 period 的算子消去；仍须用 `PRIMITIVE_ORE_SEPARABILITY_ZH.md` 的原域最小化与最终右余式检验。

也不能把“只保留对角实积分”直接当成合法新算术线性形式：按 lobe 切分会引入内部边界和可能的新 dilogarithm periods，原完整和才有已审算术格。合法改造必须是原完整序列的认证固定 shift 组合，或另证切分后所有新 periods 与分母如何消去。

本稿没有把 $\mathcal P$ 当成坏块微分方程的普通点。虽然物理 domain 的非零临界值只有 $E$，复延拓后的 pole/其它 cycles 可以产生额外奇性；这正是完整最小模块判定而不是实峰比较的必要性。
