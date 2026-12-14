# 引理 1：奇分母到偶分母的有理约化

本引理服务于 [MAIN](../MAIN.md) 第 1 节。来源：[一般分母正滤波报告 §1，命题 1.1](../../../history/submissions/2026-09-24/GLOBAL_FILTER_RESULTS_ZH.md)。以下保留其直接证明。

令 $\theta_N=(\Lambda(\pi a/N))_{a\in I_N}$。若 $N$ 为奇数，则 $r=\varphi(N)/2=\varphi(2N)/2$，且存在 $T_N\in GL_r(\mathbb Q)$ 满足

$$
\theta_N=T_N\theta_{2N},\qquad
\|T_N\|_\infty\le2,\qquad \|T_N^{-1}\|_\infty\le3/2.
$$

## 证明

用奇性和 $\pi$ 周期性把模 $N$ 的单位写成 $I_N$ 上的带符号代表。令 $P$ 为乘 $2^{-1}\pmod N$ 对应的带符号置换矩阵。对每个 $a\in I_N$，在 $a,a+N$ 中选唯一奇数，再写成模 $2N$ 的带符号代表，由此定义带符号置换矩阵 $J$。

二倍分布关系逐坐标给出

$$
\theta_N=2J\theta_{2N}+2P\theta_N.
$$

带符号置换矩阵有有限阶。取 $\ell\ge1$ 使 $P^\ell=I$，则

$$
(I-2P)^{-1}=
\frac{I+2P+\cdots+2^{\ell-1}P^{\ell-1}}{1-2^\ell},
\qquad T_N=2(I-2P)^{-1}J.
$$

所有矩阵均为有理矩阵，且 $T_N$ 可逆。取最大行绝对值和范数，分子至多 $2^\ell-1$，得 $\|T_N\|_\infty\le2$。又

$$
T_N^{-1}=\tfrac12J^{-1}(I-2P),
$$

故 $\|T_N^{-1}\|_\infty\le3/2$。

若 $q\cdot\theta_N=0$，则 $(T_N^Tq)\cdot\theta_{2N}=0$；非零有理向量 $T_N^Tq$ 清除固定分母后仍为非零整数向量。逆方向同理。因此该约化保持有理线性无关性。

## 共同归一化

对偶分母 $M\ge4$，$\sin(2\pi/M)>0$。全部坐标同乘 $2/\sin(2\pi/M)$，得到

$$
\xi_a=\frac{2\Lambda(\pi a/M)}{\sin(2\pi/M)}.
$$

这一共同缩放保持所有有理关系；证明不需要对不同坐标作各自的代数缩放。基本恒等式及原文页码见[问题说明](../../../docs/problem.md)。
