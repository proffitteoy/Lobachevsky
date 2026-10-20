# 原 Bézout–Mellin 内部的精确位移结构与共振数据

> 阅读维护：2026-10-20。来源：[逐字节原件](../DISPLACEMENT_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


2026-10-18。本轮数学推导；未把本稿列为 Milnor 猜想的证明。对象始终是原域、固定 $m=0$、固定正则化的内部 $D_n$，没有替换成饱和内部、Brown 矩阵或 signed Loewner 族。本稿不给完整 scalar 分母上界。

## 1. 原对象与两个一变量矩

固定偶数 $M$、数域 $K$ 和原非零方向。原正则化给出

$$
\rho(t)=R(t)^2S(t)/D(t),\qquad
W(t)=(1-t^M)^2\rho(t)=\sum_{a=0}^{d}w_at^a\in K[t].
$$


这里 $D(t)$ 是约分核的固定多项式分母；下文 $D_n$ 是矩阵。每个实嵌入下，$W$ 非负且不恒为零。对 $0\le i,j,k,l<n$，原内部矩阵是

$$
(D_n)_{(i,j),(k,l)}
=\sum_a\frac{w_a}{[a+1+M(i+k)][a+1+M(j+l)]}.
$$


定义 $0\le u\le2n-2$ 的原域数

$$
h_u=\sum_a\frac{w_a}{a+1+Mu},\qquad
k_u=\sum_a\frac{w_a}{(a+1+Mu)^2},\qquad
F_n=(h_{i+j})_{0\le i,j<n}.
$$


这给同一矩阵的逐项表达：若 $u=i+k$、$v=j+l$，则 $u\ne v$ 时 $(D_n)_{(i,j),(k,l)}=(h_u-h_v)/(M(v-u))$，$u=v$ 时等于 $k_u$。所有条目只需这 $4n-2$ 个一变量矩；这描述输入的结构，尚未控制行列式分子的高度。

## 2. 精确位移秩与惯性

令 $e=(1,\ldots,1)^t$，$E_n=M\operatorname{diag}(i-j)_{(i,j)}$。则

$$
\boxed{E_nD_n+D_nE_n=ee^t\otimes F_n-F_n\otimes ee^t.}
$$


**证明。** 对每个 $a$，将矩阵条目乘以 $M[(i+k)-(j+l)]$，使用

$$
\frac{M[(i+k)-(j+l)]}{[a+1+M(i+k)][a+1+M(j+l)]}
=\frac1{a+1+M(j+l)}-\frac1{a+1+M(i+k)}.
$$


对 $a$ 求和即可。这里未使用目标周期关系为零。

**精确秩定理。** 对全部 $n\ge1$ 及每个实嵌入，位移右端的秩恰为 $2n-2$，惯性为

$$
(n-1,\ n-1,\ n^2-2n+2).
$$


**证明。** $F_n$ 是权 $W(t)$ 下单项式 $1,t^M,\ldots,t^{M(n-1)}$ 的 Gram 矩阵，所以严格正定。用 $F_n^{-1/2}\otimes F_n^{-1/2}$ 作实合同变换，右端变成

$$
vv^t\otimes I-I\otimes vv^t,\qquad v=F_n^{-1/2}e\ne0.
$$


在 $\langle v\rangle\otimes v^\perp$ 上特征值为 $\|v\|^2$，在 $v^\perp\otimes\langle v\rangle$ 上为 $-\|v\|^2$，在其余两个张量直和分量上为零。Sylvester 惯性定律给结论。平方根只用于这个实线性代数证明；没有建立或调用新的代数辅助数。

## 3. 原矩阵的重复节点 Loewner 表示

令 $J_n$ 为交换 $(i,j)\mapsto(j,i)$ 的置换矩阵。原 $D_n$ 与 $J_n$ 对易。置 $K_n=D_nJ_n$，则 $K_n$ 对称，并且

$$
E_nK_n-K_nE_n=(ee^t\otimes F_n-F_n\otimes ee^t)J_n.
$$


因此 $K_n$ 有位移秩恰 $2n-2$。这是重复节点的 Loewner 型结构，节点为 $Md$，$-(n-1)\le d\le n-1$，节点 $Md$ 的重数为 $n-|d|$。

按差 $d=i-j$ 分组。组内用 $0\le r<n-|d|$ 标记 $(i,j)=(r+\max(d,0),r+\max(-d,0))$。列组 $e$ 类似。记

$$
u=r+s+\max(d,0)+\max(-e,0),\qquad
v=r+s+\max(-d,0)+\max(e,0).
$$


若 $d\ne e$，则精确有

$$
(K_n)_{d,e}[r,s]=\frac{h_v-h_u}{M(d-e)}.
$$


若 $d=e$，位移式本身不给该块；实际共振块为

$$
\boxed{(K_n)_{d,d}[r,s]=k_{r+s+|d|}.}
$$


这些块均是正定 Hankel 矩阵。它们来自正权 $W(t)(-\log t)t^{M|d|}$，不是可以设为零的自由误差。

更精确地，全部共振块共用一个 $n\times n$ Hankel 核 $H_n=(k_{r+s})$：当 $|d|=2a$，取 $H_n$ 行列 $a,\ldots,n-a-1$；当 $|d|=2a+1$，取行 $a,\ldots,n-a-2$、列 $a+1,\ldots,n-a-1$。因此它们只增加 $2n-1$ 个矩数据，不能据此把内部逆的算术成本判成线性。

## 4. 位移压缩真正保留了什么

上述表示允许用低秩生成元和共振块重建原矩阵，避免存储完整 $n^4$ 个条目。单凭位移等式，线性算子 $X\mapsto E_nX-XE_n$ 的核维数仍为

$$
\sum_{d=-(n-1)}^{n-1}(n-|d|)^2=\frac{2n^3+n}{3}.
$$


对实际矩阵，这些共振块受到上节共享 Hankel 矩数据的强约束；不能把这个一般核维数说成实际家族的自由参数数目。同样，输入只有 $O(n)$ 个矩，也不保证 determinant 或核格基的高度为 $O(n)$。

目前没有从该表示导出保持同一 $\Gamma_n/\Delta_n$ 的 $O(n)$ 阶末端 determinant 身份。若进一步执行 Schur 消元，所有主元与其逆都要保留，尤其各共振 Hankel 块的分子素数不能被先行删除。

## 5. 共振块会制造随后完全消去的新素数：一个精确对照

这里用参考权 $W=1$、$M=12$、$n=2$ 检查一种容易混淆的计费方式。这个对照不保留原周期，不能移作原 Bézout 商的算术定理。

原矩阵为 $D_2=C\otimes C$，其中

$$
C=\begin{pmatrix}1&1/13\\1/13&1/25\end{pmatrix},
\qquad \det C=144/4225.
$$


差为零的共振块为

$$
H_2=\begin{pmatrix}1&1/169\\1/169&1/625\end{pmatrix},
\qquad \det H_2=\frac{144\cdot194}{13^4\,25^2}.
$$


所以 $97$ 整除 $\det H_2$ 的分子，$H_2^{-1}$ 确实含 $97$ 分母；但

$$
\det D_2=(144/4225)^4
$$


在 $97$ 处是单位，而且 $D_2^{-1}=C^{-1}\otimes C^{-1}$ 在 $97$ 处整。可见先对共振块求逆出现的 $97$ 必须在后续完整重组中消去。

这个例子同时说明两点：结构性约消确实可能发生；单个中间主元的新素数不能充当原 scalar 分母下界。实际 Bézout 权已有满秩平方压缩缺陷，故此参考 cancellation 也不能直接升级成原对象的全阶 cancellation。

## 6. 常数残数提升：固定通道数仍有满维耦合

另一种尝试是把原空间 $V_n=K[x^M,y^M]_{\deg_X,\deg_Y<n}$ 放进普通整数幂网格

$$
\mathcal U_n=K[x,y]_{\deg_x,\deg_y<Mn}
=\bigoplus_{0\le a,b<M}x^ay^bV_n.
$$


这确实只有固定的 $M^2$ 个残数通道，且 $V_n$ 是 $(a,b)=(0,0)$ 的原通道。补空间维数却为 $(M^2-1)n^2$。

**满维通道耦合引理。** 对 $M\ge2$，在任何给定正权且具有内部开集支持的多项式内积中，令 $P_{V_n}$ 为到 $V_n$ 的正交投影，则

$$
(I-P_{V_n})M_x|_{V_n}
$$


为单射，秩为 $n^2$。$xV_n$ 全部包含于 $\mathcal U_n$。

**证明。** 若 $xp\in V_n$ 且 $p\in V_n$，多项式 $xp$ 的 $x$ 指数全部为 $1\pmod M$，而 $V_n$ 的 $x$ 指数全部为 $0\pmod M$。两类单项式不交，故 $p=0$。正权在开集上的多项式等式可提升为通常多项式等式。由于最高 $x$ 指数为 $M(n-1)+1\le Mn-1$，没有截断边界遗漏。

因此普通 Jacobi 乘法在完整网格中的固定带宽，不能直接变成原稀疏通道相对于其他通道只有 $O(n)$ 秩耦合。一次最简单的乘法已经耦合全部 $n^2$ 个方向。

若完整网格 Gram 为 $\mathcal G_n$，$C$ 指补通道，Jacobi 子式恒等式仍准确给

$$
\det D_n=\det\mathcal G_n\cdot
\det\bigl((\mathcal G_n^{-1})_{C,C}\bigr).
$$


补逆块大小为 $(M^2-1)n^2$。把完整网格固定带宽结构用于右端，需要支付这一个真实补块；不能只使用完整网格自身的末端 determinant。此引理排除了直接照搬有限秩边界修正的步骤，**没有**排除进一步的多通道递推、特殊 Schur 身份或高度更低的表示，也没有给原 scalar 分母的三次下界。

## 7. 与既有材料的关系与剩余结论

已核对仓库 `BROWN_ANOMALOUS_PEARSON_CAUCHY_ZH.md`、`BROWN_TWO_BULK_PEARSON_OPERATORS_ZH.md`、`signed-dominance-recurrence/SIGNED_NODE_DOMINANCE_AND_EXACT_DISPLACEMENT_RECURRENCE_ZH.md`。这些稿件分别处理 Brown 局部算子或 signed Loewner 对象，不能将其有限域秩或 determinant 公式直接移植给本文原内部。

本稿使用标准的矩恒等式、合同变换和重复谱分块，不宣称低位移理论本身为新。此次针对同一原对象严格整理的是：准确适用的位移式、精确秩与惯性、全部共振块的共享 Hankel 核，以及中间分母必须完整重组的精确示例。

没有得到充分共同理想约消，没有得到完整 scalar 分母的二次上界。原有足够条件是在同一无限子列上证明完整分母对数不超过 $(C_*-\varepsilon)n^2$。本轮[解析精化 §9](../ANALYTIC_ZH.md)将其放宽为

$$
\log N\mathfrak d_K(\Gamma_{n_j}/\Delta_{n_j})
\le C_*n_j^2-(4-8/M+\varepsilon)n_j\log n_j,
\qquad C_*=4\log2+16G_{\rm Cat}/\pi.
$$


位移结构没有证明上述任何一个充分算术条件，也没有证明它们不可能成立。

## 8. 有界精确核验

`check_displacement.py` 只用 Python 标准库 Fraction，在 $K=\mathbb Q(\sqrt3)$ 中重建真实 $M=12$、$q=(1,-2)$ 的固定 $R,D,S,W$，核对 $n=1,2,3$ 的直接有限和、位移式、精确秩及共振分块；另核对上节参考 $97$ 的完整消去。一般定理由正文承担，有限计算只排除符号、索引和矩阵顺序错误。

### 原对象来源

- [原构造、完整 scalar 接口及 arithmetic 边界](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/mellin-constructions.md)
- [实际平方压缩缺陷](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/mellin-compression-boundary-20261003/ACTUAL_MSTEP_FULL_RANK_COMPRESSION_DEFECT_ZH.md)
- [原 scalar Schur 证书](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/bezout-mellin-schur-20261003/SCHUR_QUOTIENT_CERTIFICATE_ZH.md)

