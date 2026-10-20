# 线路④续推：非零周期嵌入的精确行列式渐近

日期：2026-10-18。沿用提交 c1415b65b05e3f5e670587fd0ad5226419b377ad 的原自然周期矩阵。本文不声称已经完成主猜想。

## 1. 定理

设 $u(k)$ 为非零实 $N$ 周期序列，一周期和为零。令
$W(t)=\sum_{k\ge1}u(k)t^{k-1}$，它是实系数有理函数，在实闭区间 $[0,1]$ 的某个复邻域内全纯。定义

$$
M_{ij}=\sum_{k\ge1}\frac{u(k)}{(k+Ni)(k+Nj)}
=\int_0^1\int_0^1x^{Ni}y^{Nj}W(xy)\,dx\,dy.
$$

对任意固定实数 $\lambda\ne0$，令 $A_n=M_n-\lambda I_n$。则存在 $C\in\mathbb R\setminus\{0\}$ 和非负整数 $\kappa$，使

$$
\boxed{\det A_n=C(-\lambda)^n n^{-\kappa}(1+o(1)).}
\tag{1}
$$

若 $\lambda$ 不是无限算子 $M$ 的特征值，则 $\kappa=0$。若对应特征空间维数为 $m>0$，则可以选择该特征空间的基，使下文全纯函数 $g_1,\ldots,g_m$ 在 $1$ 的零点阶数是互异的非负整数 $\ell_1<\cdots<\ell_m$，并且

$$
\kappa=2\sum_{j=1}^m\ell_j+m.
\tag{2}
$$

特别地，式 (1) 同时给出最终非零性和
$\log|\det A_n|=n\log|\lambda|-\kappa\log n+O(1)$。

证明实际上只要求 $u$ 的部分和有界，且其生成函数在 $[0,1]$ 的复邻域内全纯；有限支撑序列也满足这些条件。周期零均值是本项目中的应用情形。

## 2. $M$ 是迹类算子

设 $a_k=\sum_{h=1}^ku(h)$，则 $|a_k|\le C_u$。在 $\ell^2(\mathbb N_0)$ 中记
$f_k=((k+Ni)^{-1})_{i\ge0}$。

积分比较给出

$$
\|f_k\|^2\le k^{-2}+(Nk)^{-1},\qquad
\|f_k-f_{k+1}\|^2\le k^{-4}+(3Nk^3)^{-1}.
$$

因此秩至多二的差满足迹范数界

$$
\|f_k\otimes f_k-f_{k+1}\otimes f_{k+1}\|_1
\le(\|f_k\|+\|f_{k+1}\|)\|f_k-f_{k+1}\|
=O_N(k^{-2}).
$$

对有限和 Abel 变换，再让边界项 $a_K f_K\otimes f_K$ 在迹范数下趋零，得到

$$
M=\sum_{k\ge1}a_k(f_k\otimes f_k-f_{k+1}\otimes f_{k+1}),
$$

右端绝对收敛于迹范数。这证明了迹类性。逐元素 Abel 界还给
$|M_{ij}|\le C_u/((1+Ni)(1+Nj))$。

## 3. 非零特征值对应的向量具有多项式尾部

若 $Mv=\lambda v$，定义

$$
F_v(y)=\sum_{i\ge0}v_i y^{Ni},\qquad
g_v(x)=\int_0^1W(xy)F_v(y)\,dy.
$$

对 $0\le y<1$ 有 $|F_v(y)|\le\|v\|_2(1-y^{2N})^{-1/2}$，右侧可积。由 $W$ 在 $[0,1]$ 附近全纯可知，$g_v$ 在 $[0,1]$ 的一个复邻域内全纯，且

$$
\lambda v_j=\int_0^1x^{Nj}g_v(x)\,dx.
\tag{3}
$$

求和与积分交换由上述可积上界保证。若 $g_v$ 在 $1$ 附近恒为零，恒等定理给 $g_v$ 在 $[0,1]$ 全部为零；式 (3) 与 $\lambda\ne0$ 随即给 $v=0$。

因此 $v\mapsto g_v$ 在有限维特征空间上单射。按在 $1$ 的零点阶数对该有限维全纯函数空间作消元，得到一组基 $v^{(1)},\ldots,v^{(m)}$，其对应 $g_i$ 的首项为
$g_i(x)=b_i(1-x)^{\ell_i}+O((1-x)^{\ell_i+1})$，其中 $b_i\ne0$，$\ell_i$ 两两不同。

Beta 积分给

$$
v^{(i)}_j=c_i j^{-\ell_i-1}(1+O(j^{-1})),\qquad
c_i=\frac{b_i\ell_i!}{\lambda N^{\ell_i+1}}\ne0.
\tag{4}
$$

尾部 Gram 矩阵 $G_n=(\sum_{j\ge n}v^{(i)}_jv^{(h)}_j)_{i,h}$ 因而满足

$$
G_n=D_n(H+O(n^{-1}))D_n,
\quad D_n=\operatorname{diag}(c_i n^{-\ell_i-1/2}),
\quad H_{ih}=\frac1{\ell_i+\ell_h+1}.
\tag{5}
$$

矩阵 $H$ 是互异单项式 $t^{\ell_i}$ 在 $L^2[0,1]$ 中的正定 Gram 矩阵。于是

$$
\det G_n\sim\left(\prod_i c_i^2\right)\det H\,n^{-\kappa},
\qquad \kappa=2\sum_i\ell_i+m.
\tag{6}
$$

## 4. 固定尾块的 Schur 补

令 $\varepsilon=\operatorname{sgn}\lambda$，$B=\varepsilon M-|\lambda|I$。由逐元素界，存在固定 $L$ 使 $\|P_{\ge L}MP_{\ge L}\|<|\lambda|/2$，故尾部 $H_\infty=P_{\ge L}BP_{\ge L}\le-\delta I$，可取 $\delta=|\lambda|/2$。
在前 $L$ 个坐标与其余坐标之间分块，定义有限和无限 Schur 补

$$
S_n=D-C_nH_n^{-1}C_n^{\mathsf T},\qquad
S_\infty=D-C_\infty H_\infty^{-1}C_\infty^{\mathsf T}.
$$

有限尾部 $H_n$ 继承相同的负定下界。由块消元有
$S_n\preceq S_{n+1}\preceq S_\infty$。记 $E_n=S_\infty-S_n\succeq0$。

为了同时控制奇异的 $S_\infty$，按三个区域 $[0,L)$、$[L,n)$、$[n,\infty)$ 对 $B$ 分块。令

$$
K_n=H_{\ge n}-Y_n^{\mathsf T}H_n^{-1}Y_n,
\qquad V_n=X_n-C_nH_n^{-1}Y_n.
$$

此处 $X_n$ 是第一与第三区域之间的块，$Y_n$ 是第二与第三区域之间的块。精确身份为

$$
K_n\le-\delta I,\qquad E_n=-V_nK_n^{-1}V_n^{\mathsf T}.
\tag{7}
$$

逐元素估计给
$\|X_n\|=O(n^{-1/2})$、$\|Y_n\|=O(n^{-1/2})$、$\|M_{\ge n}\|=O(n^{-1})$。因而

$$
\|E_n\|=O(n^{-1}),\qquad K_n=-|\lambda|I+O(n^{-1}).
\tag{8}
$$

无限 Schur 核与 $\ker B$ 同构。如果 $z_i$ 是特征向量 $v^{(i)}$ 的前 $L$ 个坐标，由无限核方程和尾部消元，

$$
z_i^{\mathsf T}E_nz_h
=-\langle P_{\ge n}v^{(i)},K_nP_{\ge n}v^{(h)}\rangle.
\tag{9}
$$

因此在 $\ker S_\infty$ 上，$E_n$ 的行列式与 $|\lambda|^m\det G_n$ 相差一个趋于非零常数的固定换基因子，再乘 $1+O(n^{-1})$。这里是二次型比较，能控制不同消失阶数，不能只以一个未经相对化的 $O(n^{-2})$ 误差替代。

## 5. 奇异 Schur 核与非核方向之间的误差

在 $\ker S_\infty$ 与其正交补之间分块。无限 Schur 补在正交补上为可逆矩阵 $S_0$，于是

$$
S_n=\begin{pmatrix}
-E_{00}&-E_{01}\\
-E_{10}&S_0-E_{11}
\end{pmatrix}.
$$

由式 (5)、(9)，$E_{00}$ 对充分大 $n$ 正定。因为 $E_n\succeq0$，其 Schur 不等式给
$E_{10}E_{00}^{-1}E_{01}\preceq E_{11}$。故

$$
\left\|E_{00}^{-1/2}E_{01}(S_0-E_{11})^{-1}E_{10}E_{00}^{-1/2}\right\|
=O(n^{-1}).
$$

这证明 $S_n$ 的小 Schur 块为 $-E_{00}$ 的相对 $I+O(n^{-1})$ 扰动，并且

$$
\det S_n=C_S n^{-\kappa}(1+o(1)),\qquad C_S\ne0.
\tag{10}
$$

若核为零，直接由 $S_n\to S_\infty$ 得到式 (10)，取 $\kappa=0$。

## 6. 尾部 Fredholm 行列式

$M$ 为迹类，故尾部压缩在迹范数下收敛。有限尾块的归一化行列式满足

$$
\frac{\det H_n}{(-|\lambda|)^{n-L}}
\longrightarrow
\det\left(I-\frac\varepsilon{|\lambda|}P_{\ge L}MP_{\ge L}\right)\ne0.
$$

此处也可直接验证收敛与非零性：令 $T=\varepsilon P_{\ge L}MP_{\ge L}/|\lambda|$，则 $\|T\|<1/2$，而 $\log\det(I-T_n)=-\sum_{k\ge1}\operatorname{tr}(T_n^k)/k$。各项按迹范数收敛，且由 $\|T_n^k\|_1\le\|T\|_1 2^{1-k}$ 一致可求和，故对数趋于有限实数。结合 $\det B_n=\det H_n\det S_n$ 和 $\det A_n=\varepsilon^n\det B_n$，得到定理 (1)。

## 7. 对原自然矩阵的应用

本节回到 $q\in\mathbb Q^{I_N}$、$A_n(q)\in M_n(K_N)$ 的原项目设置。

对每个满足 $\xi_\sigma\ne0$ 的实嵌入，将 $u(k)=\sigma(U_q(k))$、$\lambda=\xi_\sigma$ 代入，即得

$$
\sigma(\det A_n)=C_\sigma(-\xi_\sigma)^n n^{-\kappa_\sigma}(1+o(1)).
\tag{11}
$$

[完整 regulator 非退化](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md)已保证至少有一个这样的嵌入。所以一般充分大阶非零性也由本定理推出。令 $Z(q)=\{\sigma:\xi_\sigma=0\}$，则

$$
\log\left|\mathrm N_{K_N/\mathbb Q}(\det A_n)\right|
=\sum_{\sigma\in Z(q)}\log|\det\mathcal M_{\sigma,n}|
+n\sum_{\sigma\notin Z(q)}\log|\xi_\sigma|
-\left(\sum_{\sigma\notin Z(q)}\kappa_\sigma\right)\log n+O_q(1).
\tag{12}
$$

因此非零周期嵌入在 $n^2$ 尺度上的费用精确为零，既没有遗漏增长，也没有隐藏的二次指数收缩。主猜想的缺口集中在零周期嵌入的真实行列式和完整分母上；本定理没有估计 $\xi_\sigma=0$ 的情形。

## 8. 有限核验设计

除了原自然矩阵，必须检查无限算子确实有核的模型。取 $f_j=(1/(i+j+1))_{i\ge0}$。对 $d\ge0$，令 $v=\sum_{j=0}^d(-1)^j\binom dj f_j$，并设
$a_j=(-1)^j\binom dj/\langle f_j,v\rangle$。
于是 $M=\sum_{j=0}^d a_j f_j\otimes f_j$ 满足 $Mv=v$，对应 $g_v(x)=(1-x)^d$。只要另行核对特征值 $1$ 为单重，定理预测 $\kappa=2d+1$。

这些有限秩模型具有完全独立的低维行列式公式，可核验奇异无限 Schur 补中的幂次；它们不承担一般定理的证明。

