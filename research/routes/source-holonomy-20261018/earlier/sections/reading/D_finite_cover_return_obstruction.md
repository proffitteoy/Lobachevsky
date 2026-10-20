# 线路⑥研究——原完整反射返回的有限覆盖修复障碍

> 阅读维护：2026-10-20。来源：[逐字节原件](../D_finite_cover_return_obstruction.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


## D. 原完整反射返回的有限覆盖修复障碍

本节以固定提交的 source 重构恒等式和完整原点修复定理为输入，补充一个关于任意有限局部分歧覆盖的推论。所有 monodromy 均沿原稿同一组基点与路径定义，且完整边界状态、逆 Euler 状态及齐次核全部保留。

### 1. 结论与对象

固定原分母 $M\ge3$、原方向 $q$ 和原允许整数 $d\ge2$。记原点 monodromy 为 $B_0$，$1/16$ 的反射为 $T$，并令 $E=(I-T)/2$。令

$$
f_q=\operatorname{restore}(Ev_a(q))
$$


为原完整反射返回的实际标量恢复。这里 $f_q$ 不等于原 Taylor 目标 $a_q$，也不等于原周期敏感投影的标量恢复。

**定理。** 对任意 $R\in\mathbb C(z)[\partial_z]$，若 $Rf_q$ 在原点的某个有限局部分歧覆盖上单值，则

$$
\boxed{Rf_q=0.}
$$


单值可以只指穿孔邻域单值，不必预先要求可去、全纯或亚纯。因此，任何非零的此类微分输出都不能通过有限局部分歧覆盖成为算术 Taylor 芽。

### 2. 将重构公式推广到任意共同绕行倍数

令 $L$ 为 $2M$ 的任意正整数倍，并置

$$
\begin{aligned}
\Delta_L&=(B_0^L-I)^{10},&
\Omega_L&=\Delta_L(I-T),\\
\alpha_r&=2-\zeta_M^r-\zeta_M^{-r},&
\mu_{r,L}&=4L^{10}\alpha_r^5,
\qquad 1\le r\le s=\lfloor(M-1)/2\rfloor,\\
F_L(X)&=\prod_{r=1}^s(X-\mu_{r,L}),&
D_L&=F_L(0)^2>0,\\
H_L(X)&=\frac{F_L(X)^2-D_L}{X}.&&
\end{aligned}
$$


$F_L,H_L\in\mathbb Z[X]$。非中心的共轭源对被 Galois 群置换，故 $F_L$ 的系数为有理代数整数。

需要核实的关键点，是原 source 返回恒等式在改变 $L$ 后仍保留一阶参数导数。以下单源计算先固定 $2\le d\le5$，作用于原 raw 源；一般 $d$ 随后在明确的源商中处理。固定 $c=\cos(2\pi r/M)$，原源稿使用

$$
Q_c(X)=X^4-2cX^2+1
$$


及单源返回恒等式

$$
(B_0-I)^{10}Q_c(B_0)(I-T)S
=4(2-2c)^6S,\qquad B_0S=S.
$$


$Q_c$ 的根都是 $2M$ 次单位根，且非中心、非零参数处不含 $1$。即使保留中心参数作为代数检查，其根重数也至多为 $2$。因为 $2M\mid L$，多项式

$$
h_L(X)=\left(\frac{X^L-1}{X-1}\right)^{10}
$$


在这些根上均有十重零，所以 $Q_c(X)^2\mid h_L(X)$。

在 $2\le d\le5$ 的原 raw 源上，单重整除给出

$$
\Omega_L S_{r/M,d}=\mu_{r,L}S_{r/M,d}.
$$


双重整除保证一阶参数 jet 的余式及其一阶参数导数同时为零。具体地，令 $c_0=\cos(2\pi r/M)$、$\delta=c-c_0$，写 $h_L=Q_{c_0}^2J$，则

$$
h_L=Q_c(Q_c+4\delta X^2)J+4\delta^2X^4J.
$$


因此不能直接对离散参数上的等式求导的问题，在任意这样的 $L$ 上都以同一个双重整除身份解决。每个实际源 jet 块仍为 $\mu_{r,L}I+N_r$，其中 $N_r^2=0$。由此在规范源商中有 $F_L(\Omega_L)^2=0$。

一般原固定 $d$ 使用原稿的明确交织 $J_d=(\theta+1)^{2d-4}$，在所得 $d=2$ 源商中使用上述同一谱恒等式；不声称恢复整个 raw 源。未被交织检测的 Euler 核继续保留在核空间中。这个交织与改变 $L$ 没有冲突。

### 3. 完整状态与实际标量的重构

在规范源商的完整逆像 $\mathcal W$ 中，令 $N=\ker\pi$。已有完整系统满足 $T|_N=I$。前节给出

$$
F_L(\Omega_L)^2\mathcal W\subseteq N,
\qquad \Omega_LN=0.
$$


所以原状态分解为

$$
\begin{aligned}
v_a&=h_L+s_L,&
h_L&=\frac{F_L(\Omega_L)^2}{D_L}v_a\in N,\\
s_L&=-\frac1{D_L}H_L(\Omega_L)\Delta_L(I-T)v_a.
\end{aligned}
$$


因 $Eh_L=0$，对完整状态先施加 $E$，再应用与解析继续交换的实际标量恢复，得到

$$
\boxed{
D_L f_q=-2E H_L(\Omega_L)\Delta_Lf_q.
}
\tag{FC}
$$


非交换算子的次序保持为 $E H_L(\Omega_L)\Delta_L$；没有交换 $\Delta_L$ 与 $E$，也没有假设基点投影是水平联络分裂。

### 4. 有限覆盖上的单值性强迫输出为零

若 $Rf_q$ 在某个有限局部分歧覆盖上单值，取该覆盖的局部次数 $e\ge1$。局部坐标可将覆盖写成 $z=t^e$，故

$$
B_0^e(Rf_q)=Rf_q.
$$


取前节 $L=2Me$，则

$$
\Delta_L(Rf_q)=(B_0^L-I)^{10}(Rf_q)=0.
$$


有理函数系数为单值函数；微分与解析继续交换。因此 $R$ 与 $B_0,T$ 及它们的全部群代数组合交换。将 $R$ 作用于 (FC)，得

$$
D_LRf_q=-2E H_L(\Omega_L)\Delta_L(Rf_q)=0.
$$


$D_L\ne0$，所以 $Rf_q=0$，定理得证。算子系数的有限极点可从所选回路中避开，不影响证明。

### 5. 不能扩张的量词

此定理只处理完整反射返回 $f_q$ 的有理系数微分输出。它不排除原 $a_q$、保留周期敏感性的 $h_q$、新的多重积分源或其他独立构造。它也不证明实际 saddle 探针非零。

不能未经证明将 $R$ 的系数改为代数函数：这种系数可能在 $T$ 的回路上发生变化，证明所需的交换关系随即失效。

### 来源

- [原规范 source 的统一有理重构，§§2–6](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/source-retraction-20261004/PROOF_ZH.md)。
- [原完整反射返回的有理微分修复障碍，§1](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)。

正文给出任意有限覆盖次数的证明；所作有限多项式整除检查只用于核验实现。

