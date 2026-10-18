# 线路②：完整 scalar 分母的局部耦合与小素数质量检查

本稿为 2026-10-18 本轮独立推导的研究稿。原对象始终是固定原域、固定合法方向、固定 `m=0` 的 Bézout–Mellin 商 $b_n=\Gamma_n/\Delta_n$。没有得到使 $7.437563\ldots$ 门槛闭合的完整分母上界，下面的结果不能写成 Milnor 猜想的证明。

## 1. 任意正整数 shift 的 Cauchy 逆在非 M 素数处整

设 $c,M\ge1$ 为固定整数，$C_c=(1/[c+M(i+j)])_{0\le i,j<n}$，$\alpha=c/M$。标准 Cauchy 逆乘积式重排为

$$
(C_c^{-1})_{ij}=M(-1)^{i+j}(\alpha+i+j)
\frac{(\alpha+i)_j}{j!}\frac{(\alpha+j)_i}{i!}
\frac{(\alpha+i+j+1)_{n-1-j}}{(n-1-j)!}
\frac{(\alpha+i+j+1)_{n-1-i}}{(n-1-i)!}.
$$

对每个 $p\nmid M$，$\alpha\in\mathbb Z_p$。每个 rising factorial 除以对应阶乘都是整数值二项式多项式，因而在 $\mathbb Z_p$ 上取整值。因此 $C_c^{-1}\in\operatorname{Mat}_n(\mathbb Z_p)$。此证明与仓库原 $c=1$ 参考逆证明相同，推广只把 $1/M$ 改成 $c/M$。

若同时 $p$ 不整除任何 $c+M(i+j)$，则 $C_c$ 及其逆均整，即 $C_c\in\operatorname{GL}_n(\mathbb Z_p)$。

这没有证明 $D_n=\sum_a w_a C_{a+1}\otimes C_{a+1}$ 的逆整。有限和的逆一般不继承各项逆的整性；原完整分母恰有可能由这个差别产生。

## 2. 正 Gram 与全部 shift 逆整性不足以推出小素数正 Smith 质量次三次

以下是一个明确的对照族，**不保留原非零周期**，故仅排除使用这些通用输入的论证。取固定正多项式 $W(t)=t^{M-1}$，$M\ge4$，原稀疏单项式空间上的加权矩阵为

$$
D_n=C_M\otimes C_M,\qquad H_n=C_1\otimes C_1,\qquad Q_n=H_n^{-1}D_n.
$$


本稿沿用原参考的完整记账定义。令 $e_{\mathfrak P,i}(Q_n)$ 为局部 Smith 指数，并取 $T_n=2Mn+O_{M,q}(1)$ 覆盖原完整矩、内部矩与参考矩的全部显示分母。置

$$
P_{\le T}(n)=\sum_{p\le T_n}\sum_{\mathfrak P\mid p}
\sum_i\max(e_{\mathfrak P,i}(Q_n),0)\log N\mathfrak P.
$$

对原 $\Gamma_n\ne0$，另置

$$
G_{>T}(n)=\sum_{p>T_n}\sum_{\mathfrak P\mid p}
\min(v_{\mathfrak P}\Gamma_n,v_{\mathfrak P}\Delta_n)\log N\mathfrak P.
$$

后者是在原分子、分母都整的地方计算的实际共同理想费用。这两个量均不是完整 scalar 分母本身。

考虑 $Mn<p<2Mn$、$p\equiv1\pmod M$ 的素数，令 $k=(p-1)/M$、$L=\max(0,2n-1-k)$。$p>2n$，所以 $C_M=(1/M)(1/[1+i+j])$ 及其逆在 $p$ 处均整。故 $D_n$ 在 $p$ 处为单位矩阵。

$C_1$ 的每个元素只可能有一重 $p$ 极点；上一节给 $C_1^{-1}$ 整，所以其 Smith 指数只能为 $-1$ 或 $0$。Cauchy determinant 的分子只含 $M$ 与小于 $n$ 的整数之差，全部为 $p$ 单位；分母中恰有 $L$ 个因子等于 $p$。因此 $C_1$ 恰有 $L$ 个 $-1$ 指数，$n-L$ 个零指数。

于是 $Q_n$ 的正 Smith 指数恰为

$$
2:L^2\ ;\qquad 1:2L(n-L),
$$

总正质量为 $2nL$。在任意固定数域 $K$ 上排除有限分歧素数后，全部分支合计乘 $r=[K:\mathbb Q]$。固定模数素数定理给

$$
\sum_{\substack{Mn<p<2Mn\\p\equiv1\pmod M}}2rnL\log p
=\frac{rM}{\varphi(M)}n^3+o(n^3).
$$

因此，原 canonical normalization 的小素数正质量确实可达到三次量级；仅由正 Gram、固定多项式权、各 $C_c^{-1}$ 在 $p\nmid M$ 处整，无法推出 $P_{\le T}=O(n^2\log n)$。对真正 Bézout 权若要证明这个上界，必须实质使用其保留周期的残数恒等式及完整求和的局部耦合，不能删除这些附加条件。

### 2.1 原 Bézout 族本身的明确三次正质量方向

写 $W(t)=\sum_{k=0}^{d}w_kt^k$。对 $0\le c<M$ 定义整个残数多项式

$$
W_c(z)=\sum_{j\ge0}w_{c+Mj}z^j,
$$

越界系数取零。$W_c=0$ 表示它在 $K[z]$ 中恒为零，等价于所有 $w_{c+Mj}=0$；特别 $W_0=0$ 不能仅由单个常数项 $w_0=0$ 推出。

还能在真正原 Bézout 族中给出固定方向。取 $M=12$、$q=(1,-1)$，则

$$
G_q(t)=\frac{2\sqrt3\,t}{t^4-t^2+1},\qquad
R=2\sqrt3\,t,\qquad D=t^4-t^2+1.
$$

令 $S_0=\sqrt3(t-t^3)$、$S=S_0+4D$。由于 $t^2-t^4=1-D$，严格有 $RS_0=6-6D$，故 $RS\equiv6\pmod D$，可取 $\lambda=6$。在 $0\le t\le1$ 上，

$$
D=(t^2-1/2)^2+3/4\ge3/4,
\qquad 0\le t-t^3\le\frac{2}{3\sqrt3}.
$$

第二式由导数 $1-3t^2$ 的唯一内部零点 $t=1/\sqrt3$ 直接求得。因此两个实嵌入均有 $\sigma S\ge4(3/4)-2/3=7/3>1$，满足原正则化条件。

实际权为

$$
W(t)=(t^{12}-1)^2\frac{R^2S}{D}.
$$

其中 $(t^{12}-1)^2R^2S_0/D$ 是奇多项式；$D\mid t^{12}-1$ 保证它是多项式。偶多项式部分恰为 $48t^2(t^{12}-1)^2$。因此在所有单位剩余类 $a\bmod12$ 上都有 $W_{a-1}=0$，特别 $W_0=0$。

对 $12n+O(1)<p<24n-O(1)$、$p\equiv1\pmod{12}$ 的素数，取端点固定宽度保证 $2p>T_n$。若显示分母 $k+1+12(i+r)$ 被 $p$ 整除，它必等于 $p$，从而 $k\equiv0\pmod{12}$。本例奇部仅含奇指数，偶部仅含指数 $2,14,26$，所以全部 $w_{12j}=0$；所有可能产生极点的项均消失，原 $D_n$ 的全部条目在每个 $\mathfrak P\mid p$ 处整。此时 $H_n^{-1}$ 也整，故 $Q_n$ 整。上一节的参考 Cauchy 计算给 $v_{\mathfrak P}\det H_n=-2nL$，而 $v_{\mathfrak P}\Delta_n\ge0$。所以

$$
\sum_i\max(e_{\mathfrak P,i}(Q_n),0)
=v_{\mathfrak P}\det Q_n\ge2nL.
$$

对全部素数分支求和，$r=2$，得到同一个原 P 的全阶下界

$$
P_{\le T}(n)\ge6n^3+o(n^3).
$$

**量词限制：** 此方向的周期 $\Xi_{(1,-1)}=2\Lambda(\pi/6)>0$，已知不可能是零关系；N12 的未知关系须有 $q_1+q_5\ne0$。因此本例严格否定“对所有合法固定方向均有 $P_{\le T}=O(n^2\log n)$”这一无条件算术命题，但没有否定仅对可能关系方向成立的额外估计，也没有把旧 $\kappa=18$ 的范围扩大到本例。

## 3. 另一个合法记账参考覆盖全部活跃单位类，但改变了 P

仅用于记账，可改用 $\widetilde H_n=C_M\otimes C_M$，仍跟踪同一原 $D_n$ 与同一 $b_n$。$\widetilde H_n$ 在整个上半素数带内均整可逆，因此既有两负层对所有活跃单位剩余类均保留，不必排除 $a=1$。

设 $\widetilde A_q=\{a\in(\mathbb Z/M\mathbb Z)^\times:W_{a-1}\ne0\}$。沿真实分母为 $O(n^2)$ 的同一子列，按这个新参考定义的 $\widetilde P_{\le T}$ 满足

$$
\widetilde P_{\le T}+G_{>T}
\ge \frac{rM|\widetilde A_q|}{\varphi(M)}n^3+o(n^3).
$$

理由是原 prime-mass 证明逐项成立，且 $\log|N\det(\widetilde H_n^{-1}D_n)|=O(n^2\log n)$。后一式可直接用 $X=x^M,Y=y^M$ 后固定 Jacobi 权与平坦参考的有限维多项式谱比较证明：上界由 $\|p\|_\infty^2\le n^4\|p\|_2^2$ 与固定权可积性得到，下界由固定多项式零集的小值集估计得到。

对 N12 的全部可能关系方向，$|\widetilde A_q|=4$，新记账的系数为 $24$。原参考的系数为 $18$。**这不是对原 P 的直接加强**：$\widetilde P$ 随参考改变，第二节已说明参考变化本身可产生三次正质量。不得用 24 替换旧定理中的 18 而保持旧 P 定义。

## 4. 任意有限处的边界外幂耦合公式

令 $\mathcal O$ 为离散赋值环，一致化元 $\varpi$，固定边界阶 $s$、内部阶 $t$。在同一个清分母指数 $\ell\ge0$ 下，将完整块矩阵写成

$$
\widehat A=\varpi^\ell A=
\begin{pmatrix}B&E\\F&\widehat D\end{pmatrix},\qquad
\widehat D=\varpi^\ell D,
$$

所有块均整，$\det A,\det D\ne0$。对 $\widehat D$ 作局部整可逆 Smith 变换并消去其单位块。剩余非单位对角元记为 $d_i=u_i\varpi^{\alpha_i}$，$1\le i\le k$，$0<\alpha_1\le\cdots\le\alpha_k$；边界 Schur 更新仍整，记为 $B_0,E_0,F_0$。这些操作只乘行列式单位，且同乘于分子分母，商不变。

对任意子集 $I\subseteq\{1,\ldots,k\}$、$|I|\le s$，定义整系数

$$
c_I=\det\begin{pmatrix}B_0&(E_0)_I\$F_0)_I&0\end{pmatrix},\qquad c_\varnothing=\det B_0.
$$

行列式的多线性展开（或先在 $B_0$ 可逆的稠密情形用 Sylvester 恒等式，再作多项式延拓）给精确恒等式

$$
\frac{\det A}{\det D}
=\varpi^{-\ell s}\sum_{|I|\le s}\frac{c_I}{\prod_{i\in I}d_i}.
$$

置 $a=\sum_{i=k-\min(k,s)+1}^{k}\alpha_i$，并令

$$
L=\sum_{|I|\le s}c_I\left(\prod_{i\in I}u_i^{-1}\right)
\varpi^{a-\sum_{i\in I}\alpha_i}\in\mathcal O.
$$

则真实 scalar 分母的局部指数恰为

$$
v_{\mathfrak P}\mathfrak d(b)
=\max\{0,\ell s+a-v(L)\}.
$$

这保留所有有限处；在 cutoff 外可取 $\ell=0$。忽略 $v(L)$ 仅得到已知边界 Smith 上界 $v\mathfrak d(b)\le\ell s+a$。当 $\ell s+a>0$ 时，达到该上界当且仅当 $L$ 是单位；当 $\ell s+a=0$ 时两侧恒为零，不要求 $L$ 为单位。若最大指数和对应唯一子集 $I_*$，则 $L$ 为单位的充要条件简化为 $c_{I_*}$ 为单位；若多个子集同权，则必须检查其实际有限域和，不能把逐项非零替代求和非零。

当 $k=1$ 且 $\ell=0$ 时，它退化为仓库已有的 $b=\det B_0-f\operatorname{adj}(B_0)e/d$；一般 $\ell$ 仍须保留前因子 $\varpi^{-\ell s}$。本节只是一般边界秩及所有清分母层的完整版本，不把它宣称为新的充分分母上界。

## 5. 准确结果

本轮核查未证明原 Bézout 权的 $P_{\le T}=O(n^2\log n)$，也未给 $G_{>T}$ 的充分下界。shift 逆整性的全阶推广可用，但求和后的逆整性没有得到。小素数质量不能凭通用正性或参考逆整性删掉；全局 success budget 仍要求对同一原商证明实际 $L$ 的足够赋值、控制所有新素数，或给其他真正的 scalar 约消定理。

## 已读仓库来源

- `research/routes/normalized-prime-mass-20261004/NORMALIZED_PRIME_MASS_ALTERNATIVE_ZH.md`：原对象、P 与 G 的定义、旧必要质量转移。
- `research/structural-period/mellin-compression-boundary-20261003/ACTUAL_MSTEP_FULL_RANK_COMPRESSION_DEFECT_ZH.md`：原 c=1 逆公式及其完整素数范围。
- `research/structural-period/mellin-upper-half-recursion-20261003/ACTUAL_UPPER_HALF_TWO_LAYER_RECURSION_ZH.md`：原两层 Smith 与较小阶余块。
- `research/routes/mellin-constructions.md`：冻结原商的完整有限处、边界 Smith 保留和既有一维核耦合。
- `research/structural-period/bezout-mellin-schur-20261003/SCHUR_QUOTIENT_CERTIFICATE_ZH.md`：实际 Schur 商、真实分母和非零性范围。
