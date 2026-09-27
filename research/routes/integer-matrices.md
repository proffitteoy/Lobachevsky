# 满秩整数矩阵与 Gram 最小值路线

本页保留旧主稿的满维整数判据和等价阻塞。当前 [MAIN](../../proof/MAIN.md)使用整数范数判据，两者不被写成彼此推出的步骤。

## 满秩整数判据

固定目标 $\xi_N\in\mathbb R^r\setminus\{0\}$，$r\ge2$。设 $c_d\in\mathbb Q^r$、$\varepsilon_d\in\mathbb Q_{>0}$，满足 $\|\xi_N-c_d\|_\infty\le\varepsilon_d\to0$。旧正滤波构造提供这样的包络。对满秩整数矩阵 $Q$ 的各行 $q_i$，令 $C_{r-2}(Q)$ 为最大 $(r-2)$ 阶子式绝对值（$C_0=1$），$\Delta_{r-1}(Q)$ 为全部 $(r-1)$ 阶子式的正 gcd。定义

$$
E_d(q)=|q\cdot c_d|+\varepsilon_d\|q\|_1,\qquad
\Xi_d(Q)=\frac{C_{r-2}(Q)}{\Delta_{r-1}(Q)}\max_iE_d(q_i).
$$

若同一无限递增子列上存在满秩整数矩阵 $Q_d$，使 $\Xi_d(Q_d)\to0$，则 $\xi_N$ 的坐标在 $\mathbb Q$ 上线性无关。证明使用固定假定关系替换合适的一行，以非零整数行列式的 gcd 下界，与沿 $Q_d\xi_N$ 展开的子式上界比较。所有行必须在同一矩阵、同一子列满足判据。详见[一般圆分报告 §4](../../history/submissions/2026-09-24/GLOBAL_CYCLOTOMIC_RESULTS_ZH.md)和[整数行平衡报告 §1](../../history/submissions/2026-09-25/RESULTS_ZH.md)。

## 行平衡算法及其未证输入

令

$$
\mathcal G_d=I_r+\varepsilon_d^{-2}c_dc_d^T,\qquad
m_d=\min_{0\ne q\in\mathbb Z^r}q^T\mathcal G_dq.
$$

原报告用有理 Gram LLL 和二的幂行缩放构造满秩 $Q_d$，证明

$$
\Xi_d(Q_d)\le K_r
\frac{\sqrt{\varepsilon_d^2+\|c_d\|_2^2}}{\sqrt{m_d}},
\qquad K_r=2^{r+r(r-1)/4}\sqrt{r+1}.
$$

因此独立证明 $m_d\to\infty$ 足以完成此路线。但对这个指定序列，

$$
m_d\to\infty\quad\Longleftrightarrow\quad
q\cdot\xi_N\ne0\quad\text{对每个 }0\ne q\in\mathbb Z^r.
$$

若有固定关系，由误差包络知该 $q$ 的 Gram 长度一致有界。反之，若最小值在无穷子列有界，因 $\mathcal G_d\succeq I$，最短整数向量属于有限集；取固定重复向量并令 $d\to\infty$，便得到关系。

这是等价定位，不是最小值逃逸的证明。有限格搜索、代数系统正规或有限高度排除都尚未提供独立逃逸论证。完整历史式号见[旧主稿 §§4—5，式 (7)—(10)](../../archive/submissions/2026-09-26-main-proof-018.md)。
