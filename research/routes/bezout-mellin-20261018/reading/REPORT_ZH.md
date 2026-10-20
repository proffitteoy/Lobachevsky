# 线路② Bézout–Mellin：完整证明尝试与可核验的推进

> 阅读维护：2026-10-20。来源：[逐字节原件](../REPORT_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。输入固定于仓库提交 [c1415b6](https://github.com/proffitteoy/Lobachevsky/commit/c1415b65b05e3f5e670587fd0ad5226419b377ad)。本文及配套证明是本轮研究推导；完整 Milnor 猜想 B **仍未证明**。

本轮始终研究原域、固定正则化、固定 $m=0$ 的同一个商 $b_n=\Gamma_n/\Delta_n$。获得了带显式余项的全阶 Schur 界、更弱的充分分母门槛、全部有限处的边界耦合公式，以及原内部的精确位移与共振结构。没有取得最后所需的完整分母上界。

## 1. 结论及阅读顺序

| 结果 | 数学作用 | 完整证明 |
|---|---|---|
| Chebyshev 双重对数和的有符号有界余项 | 将旧 $o(n^2)$ 主率变为全阶上界与明确余项 | [解析稿 §§3–6](../ANALYTIC_ZH.md) |
| 同一原商的临界分母接口 | 固定比例的二次节省可弱化为足量的 $n\log n$ 节省 | [解析稿 §9](../ANALYTIC_ZH.md) |
| 原 $C_s$ 的对数余项精化及非零周期嵌入乘性渐近 | 全嵌入估计只需线性主项，余项为 $O(\log n/n)$ | [解析稿 §§7–8](../ANALYTIC_ZH.md) |
| 全有限处外幂耦合公式 | 明确哪些边界求和产生真实分母约消 | [算术稿 §4](../ARITHMETIC_ZH.md) |
| 真正 Bézout 族的小素数三次正质量实例 | 排除仅靠通用正性与参考逆整性删除小素数项的做法 | [算术稿 §2.1](../ARITHMETIC_ZH.md) |
| 原内部位移秩恰为 $2n-2$，共振块共享一个 Hankel 核 | 把全部原内部输入写成 $4n-2$ 个一变量矩 | [位移稿 §§1–4](DISPLACEMENT_ZH.md) |

这些结论没有给出成功的无限子列。原 MAIN 中的 Rodrigues 条件链继续保留；本包是用户指定线路②的研究补充。

## 2. 固定目标、原域和关系

目标是对每个 $N\ge3$，证明 $(\Lambda(\pi a/N))_{a\in I_N}$ 在 $\mathbb Q$ 上线性无关，其中 $I_N=\{1\le a<N/2:(a,N)=1\}$。奇数 $N$ 经已有有理可逆分布约化进入 $M=2N$，偶数情形取 $M=N$。

固定偶数 $M\ge4$、$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$、$r=[K:\mathbb Q]$ 和非零整数方向 $q$。原共同归一化将目标关系写成指定实嵌入中的 $\Xi_{\mathrm{id}}(q)=0$。其余 $\Xi_\sigma(q)$ 按共轭代数系数的收敛级数分别定义，不能由指定关系一并设零。

已有原域 Bézout 构造给出 $G_q=R/D$、$RS\equiv\lambda\bmod D$，其中 $\lambda>0$，并使每个实嵌入中的密度 $\rho=R^2S/D$ 非负、非零、有界。令 $X=x^M,Y=y^M$，完整空间为 $\mathcal P_{n,n}$，内部为 $(1-XY)\mathcal P_{n-1,n-1}$，边界维数为 $s=2n+1$。同一个原商满足

$$
\sigma b_n=\det(S_{\sigma,n}-\lambda\Xi_\sigma(q)J),
\qquad S_{\sigma,n}>0,\qquad J^2=I.
$$


因此，在指定关系假设下，$b_n=\det S_{\mathrm{id},n}>0$ 对每个 $n\ge1$ 成立。原商不存在需要另找非零子列的缺口。

上述一般分母约化、原域正则化与原商身份是既有输入，来源见 [SOURCES.md](SOURCES.md)。

## 3. 解析侧完成了怎样的加强

记 $G_{\mathrm{Cat}}=\sum_{j\ge0}(-1)^j/(2j+1)^2$，$C_*=4\log2+16G_{\mathrm{Cat}}/\pi$。旧稿已经证明同一对象的精确二次主率 $C_*\approx7.4375631867$。本轮从 Chebyshev 的精确乘积出发，证明对其节点 $x_i=(1+\cos((2i-1)\pi/(2n)))/2$，

$$
0\le
\sum_{i,j=1}^n\log(1-x_ix_j)
-n^2\left(-4\log2+\frac{8G_{\mathrm{Cat}}}{\pi}\right)
\le
\frac{\pi^2}{48}+\frac{e^{-\pi}}{1-e^{-2\pi}}.
$$


这个有符号余项对全部 $n\ge1$ 成立。它给出同一边界与内部空间的 arcsine Schur 补全阶上界 $\log\det S_{\omega,n}\le-C_*n^2$。

取已有完全有理密度上界 $A=Z_*M^3\lVert q\rVert_1/64$。一变量权 $\alpha X^{\alpha-1}dX$、$\alpha=1/M$，在区间 $[0,(n+1)^{-2}]$ 与其补集上的直接比较给出

$$
L_{M,q}(n)=A(2+\pi/M)^2(n+1)^{2-4/M},
\qquad
0<b_n\le L_{M,q}(n)^{2n+1}e^{-C_*n^2}.
$$


故在指定关系下，

$$
\boxed{\log b_n\le-C_*n^2+(4-8/M)n\log n+O_{M,q}(n).}
$$


原精确有理证书 $B_s=A^s/\det T_n$ 也满足这个上界。逐阶计算时仍可以使用原精确有理量；无需用指数上界替代它。

其余嵌入继续用原完全有理 $C_s$。记 $c_0=\lambda(M/2)\lVert q\rVert_1$，末端链代表的迹界进一步给出
$\log C_s=(2n+1)\log c_0+O_{M,q}(\log n/n)$。
因此它们的总成本没有新增二次项。

### 更弱而仍未证明的算术命题

对每个固定可能关系方向，只要能证明存在 $\varepsilon>0$ 与同一无界子列 $n_j$，使

$$
\boxed{
\log N\mathfrak d_K(b_{n_j})
\le C_*n_j^2-(4-8/M+\varepsilon)n_j\log n_j,
}
$$


便得到
$\log(N\mathfrak d_K(b_{n_j})B_sC_s^{r-1}) \le-\varepsilon n_j\log n_j+O_{M,q}(n_j)\to-\infty$。
非零整理想的范数至少为 $1$，因而这将完成反证。

该条件比旧的 $(C_*-\varepsilon)n_j^2$ 条件更弱：它允许分母增长的二次系数达到 $C_*$，只要求在下一量级取得足够节省。**本轮没有证明这个新条件。**

例如 $M=12$ 时，新的充分目标是
$\log N\mathfrak d_K(b_{n_j})\le C_*n_j^2-(10/3+\varepsilon)n_j\log n_j$。
这只是一般公式的一个特化，并未将研究目标缩回 $N=12$。

## 4. 真实分母究竟需要控制哪个量

全部有限处始终由

$$
N\mathfrak d_K(\Gamma_n/\Delta_n)
=\frac{|N_{K/\mathbb Q}\Delta_n|}
{N(\Gamma_n\mathcal O_K+\Delta_n\mathcal O_K)}
$$


精确给出。原矩阵条目清分母之后，内部行列式的分子仍可能产生 cutoff 外的任意大素数；这些素数不能从式中删去。

本轮把这个问题进一步落实到每个离散赋值环。对同一个完整矩阵取统一清分母指数 $\ell$，将内部的非单位 Smith 因子写为 $d_i=u_i\varpi^{\alpha_i}$，并消去单位块；$k$ 为非单位因子的个数。边界块记为 $B_0,E_0,F_0$。对 $|I|\le s$，令
$c_I=\det\begin{pmatrix}B_0&(E_0)_I\$F_0)_I&0\end{pmatrix}$。
令 $a$ 为最大的 $\min(s,k)$ 个 $\alpha_i$ 之和，定义实际求和

$$
\mathscr L=
\sum_{|I|\le s}c_I
\left(\prod_{i\in I}u_i^{-1}\right)
\varpi^{a-\sum_{i\in I}\alpha_i}.
$$


则精确有

$$
\boxed{
v_{\mathfrak P}\mathfrak d_K(b_n)
=\max\{0,\ell s+a-v_{\mathfrak P}(\mathscr L)\}.
}
$$


cutoff 外可取 $\ell=0$；小素数与分歧处使用各自完整清分母指数。全局分母对数是这些局部指数乘以 $\log N\mathfrak P$ 后求和。

这个公式说明：决定实际约消的是**整个边界求和 $\mathscr L$ 的赋值**。最大 Smith 因子之和只给一个未经约消的上界；逐个 $c_I$ 非零也不能替代整个求和的赋值。尚欠缺的是把这些局部量在同一无限子列上控制到第 3 节的门槛之内。

## 5. 两项结构检查的意义与限度

### 原内部确实有低位移结构

对原多项式权 $W=(1-t^M)^2\rho=\sum_aw_at^a$，定义
$h_u=\sum_aw_a/(a+1+Mu)$、$k_u=\sum_aw_a/(a+1+Mu)^2$。
全部 $n^2\times n^2$ 原内部条目可以由这 $4n-2$ 个原域数重建。

进一步，令 $E_n=M\operatorname{diag}(i-j)$、$F_n=(h_{i+j})$、$e=(1,\ldots,1)^t$，则
$E_nD_n+D_nE_n=ee^t\otimes F_n-F_n\otimes ee^t$，右端秩恰为 $2n-2$。
各重复节点的共振块为 $k_{r+s+|d|}$，共用一个一维 Hankel 核。

这明确了原对象的数据结构。它尚未给出同一商的低高度末端行列式，因而不能据此推断完整分母只有二次增长。

### 小素数正 Smith 质量确实可能承担三次量

本轮在真正合法的 Bézout 族中构造了 $M=12,q=(1,-1)$ 的例子，使原参考下的小素数正 Smith 质量满足
$P_{\le T}(n)\ge6n^3+o(n^3)$。
因此“每个合法方向的这个量都是次三次”不能由通用正性或各移位 Cauchy 逆的整性推出。

这个方向的原周期已经由正性排除为零关系；它不反驳限定于可能关系方向的更强算术命题。原稿对可能关系的三次必要质量转移继续保留完整 $P_{\le T}+G_{>T}$，不能删掉其中任何一项。

## 6. 已执行的核验

三个检查器只使用 Python 标准库与精确整数／有理数运算：

- [check_analytic.py](../check_analytic.py)：核对 Chebyshev 多项式与乘积身份、四阶 arcsine Schur 实例及九组原参考 Schur／迹／全嵌入界；使用严格有理包围与指数级数上界处理 $C_*$，所有 PASS 不依赖浮点。
- [check_arithmetic.py](../check_arithmetic.py)：核对移位逆、Cauchy 行列式、小素数质量实例和多边界外幂展开；另验证真正 Bézout 权实例。
- [check_displacement.py](../check_displacement.py)：从原 $M=12,q=(1,-2)$ 的固定 $R,D,S$ 重建 $W$，检查 $n=1,2,3$ 的位移式、秩和全部共振块，并核对中间素数 $97$ 的完整消去。

准确参数、计数和运行环境见 [VALIDATION.json](../VALIDATION.json) 与各结果文件。数学推导及代码经过本次内部交叉审读，记录见 [REVIEW.md](REVIEW.md)。这些有限检查用于排除索引、符号、常数与有限算术错误，全阶结论由证明正文承担。

## 7. 当前准确停点

本轮没有发现可把完整 scalar 分母压到临界上界以下的全阶约消定理。有限阶公式、数据压缩和新的充分条件都不能替代这个定理。

后续沿线路②需要直接研究：在原可能关系方向上，如何使所有有限处的 $\mathscr L$ 赋值与内部 Smith 质量共同满足第 3 节的上界。解析精化已把需要比较的次主项明确到 $n\log n$，但算术端仍缺无条件估计。

**本文交付的是线路②的严格研究推进及完整局部证明，未完成用户要求的一般 Milnor 猜想 B 证明。**
