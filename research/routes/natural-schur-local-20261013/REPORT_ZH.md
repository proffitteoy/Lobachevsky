# 自然周期矩阵：完整局部 Schur 更新、核逃逸与约消赋值的平方变化

日期：2026-10-13。性质：本地数学推导及内部复核，不称外部独立审定。固定对象继承[首活跃带与完整 Schur 补](../five-routes-20261009/REPORT_READABLE_ZH.md#full-schur)及[剩余域秩一递推](../schur-hankel-20261009/REPORT_READABLE_ZH.md#schur-recursion)。本报告把相邻阶更新提升到完整局部环，并分析一维剩余核持续时约消赋值的变化方式。

**主猜想仍未证明。** [MAIN](../../../proof/MAIN.md) 与 [BLOCKER](../../../proof/BLOCKER.md) 的原 Rodrigues 构造及未证命题保持。本报告不证明自然矩阵成功所需的无限子列线性阶约消，不提供全部素数的净预算。

针对性精确检查与运行结果位于本目录的 [check.py](check.py) 和 [result.json](result.json)。它们检查这里的恒等式及所列有限实例，不能替代一般证明或提供约消的渐近频率。

## 1. 固定对象与局部假设

固定偶数 $M\ge4$、$h=M/2$、$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$，并固定不随阶数或素数变化的 $0\ne q\in\mathbb Z^{I_M}$，其中

$$
I_M=\{a:0<a<M/2,\ (a,M)=1\},\qquad
\nu_k=\frac{\zeta_M^k-\zeta_M^{-k}}{\zeta_M-\zeta_M^{-1}},\qquad
U(k)=\sum_{a\in I_M}q_a\nu_{ak}.
$$

记 $S_j(t)=\sum_{k=1}^tU(k)/k^j$，自然矩阵为

$$
(A_n)_{ab}=\begin{cases}
-S_2(Ma),&a=b,\\
\dfrac{S_1(Mb)-S_1(Ma)}{M(b-a)},&a\ne b,
\end{cases}\qquad 0\le a,b<n.
\tag{1.1}
$$

其指定实嵌入中的周期是 $\xi_q=\sum_{k\ge1}U(k)/k^2$。以下局部结论**不使用** $\xi_q=0$，也不把指定实关系运输到有限处。

令 $k_0=\min\{1\le k<M/2:U(k)\ne0\}$。继承旧报告已建立的 $k_0$ 存在性、代数恒等式 $U(pk)=\nu_p\sigma_p(U(k))$ 及圆分单位性质。固定不整除 $M N_{K/\mathbb Q}(U(k_0))$ 的素数 $p$，并固定任一 $\mathfrak p\mid p$。取

$$
\mathcal O=\mathcal O_{K,\mathfrak p},\qquad
\kappa=\mathcal O/p\mathcal O,
$$

赋值规范为 $v_{\mathfrak p}(p)=1$。因 $p\nmid M$，该处未分歧，$\mathcal O$ 是以 $p$ 为一致化元的离散赋值环。**不要求 $p$ 在 $K$ 全分裂。** 当前计算实现只检查完全分裂素数的分支；一般推导直接在 $\kappa$ 上成立。

设相邻整数阶 $n,n+1$ 均满足首活跃带条件：对 $m=n,n+1$，

$$
\frac{M(m-1)}{k_0+1}<p<\frac{M(m-1)}{k_0},\qquad
p>m-1,\quad p^2>M(m-1),\quad p>k_0.
\tag{1.2}
$$

于是两阶共享

$$
\ell=\left\lceil\frac{k_0p}{M}\right\rceil,\qquad
\nu=U(pk_0)\in\mathcal O^\times,\qquad c=\frac{\nu}{k_0^2}\in\mathcal O^\times.
$$

对每个合法阶 $m$，记 $R_m=m-\ell$、$D_{p,m}=\operatorname{diag}(I_\ell,pI_{R_m})$、$B_m=D_{p,m}A_mD_{p,m}$。旧完整 Schur 结论保证 $B_m$ 局部整，且其高指标块 $H_m$ 满足 $\overline{H_m}=-\overline c I_{R_m}$。因此 $H_m\in\operatorname{GL}_{R_m}(\mathcal O)$，完整补矩阵为

$$
\mathscr S_m=(B_m)_{LL}-(B_m)_{LH}H_m^{-1}(B_m)_{HL},\qquad
v_{\mathfrak p}(\det A_m)=-2R_m+\eta_m,
\quad \eta_m=v_{\mathfrak p}(\det\mathscr S_m).
\tag{1.3}
$$

行列式为零时采用 $v(0)=+\infty$；需要非零辅助数的最终范数步骤仍须另证非零。

## 2. 完整局部环中的相邻阶更新

### 命题 1：单位高位消元与精确秩一更新

以低指标、已有高指标、新指标 $n$ 为次序，将新矩阵写为

$$
B_{n+1}=\begin{pmatrix}
L&C&x\\
C^{\mathsf T}&H&y\\
x^{\mathsf T}&y^{\mathsf T}&a
\end{pmatrix},\qquad
B_n=\begin{pmatrix}L&C\\C^{\mathsf T}&H\end{pmatrix}.
$$

定义

$$
\delta=a-y^{\mathsf T}H^{-1}y,\qquad
w=x-CH^{-1}y.
\tag{2.1}
$$

则 $\delta\in\mathcal O^\times$，且在完整局部环中有

$$
\boxed{\mathscr S_{n+1}=\mathscr S_n-\delta^{-1}ww^{\mathsf T}.}
\tag{2.2}
$$

若 $v_n=((n-a)^{-1})_{0\le a<\ell}\in\kappa^\ell$，则

$$
\overline\delta=-\overline c,\qquad
\overline w=\frac{\overline\nu}{k_0M}v_n.
\tag{2.3}
$$

**证明。** 高指标之间的非对角元在 $B_{n+1}$ 中可被 $p$ 整除，故 $\overline y=0$；新对角元满足 $\overline a=-\overline c$。这给出 $\overline\delta=-\overline c\ne0$。先对已有高块 $H$ 作块消元，剩余矩阵恰为

$$
\begin{pmatrix}\mathscr S_n&w\\w^{\mathsf T}&\delta\end{pmatrix}.
$$

再消去单位标量 $\delta$ 即得 (2.2)。交叉首层为 $\overline x_a=\overline\nu/[k_0M(n-a)]$，而 $\overline y=0$，所以得到 (2.3)。两次消元均只除以局部单位，**无需假设 $\mathscr S_n$ 可逆**。证毕。

约化 (2.2) 后，$-\overline\delta^{-1}(\overline\nu/(k_0M))^2=\overline\nu/M^2$，因此恢复旧式

$$
\overline{\mathscr S}_{n+1}=\overline{\mathscr S}_n+
\frac{\overline\nu}{M^2}v_nv_n^{\mathsf T}.
$$

这里的新输入是 (2.2) 的**全部局部精度**，而非又一次首层重写。

## 3. 一维剩余核的相邻阶逃逸

### 命题 2：核配对的充要判据

设 $\ker\overline{\mathscr S}_n=\kappa z$ 恰为一维，其中 $z\ne0$。则

$$
\boxed{\overline{\mathscr S}_{n+1}\text{ 可逆}
\quad\Longleftrightarrow\quad z^{\mathsf T}v_n\ne0.}
\tag{3.1}
$$

当配对非零时，$\eta_{n+1}=0$，无论旧阶的 $\eta_n$ 有多大。当配对为零时，$z$ 仍在 $\overline{\mathscr S}_{n+1}$ 的核中；若新核也恰为一维，则两核线相同。

**证明。** 对任一剩余域上的对称矩阵 $S$，若秩为 $\ell-1$、核为 $\kappa z$，则其伴随矩阵非零，所有列与行均在同一核线，故 $\operatorname{adj}(S)=\alpha zz^{\mathsf T}$，其中 $\alpha\in\kappa^\times$。无须 $S$ 可逆的行列式秩一恒等式给出

$$
\det(S-\overline\delta^{-1}\overline w\,\overline w^{\mathsf T})
=-\overline\delta^{-1}\alpha(z^{\mathsf T}\overline w)^2.
$$

由 (2.3)，右端非零恰当且仅当 $z^{\mathsf T}v_n\ne0$。配对为零时，直接把 $z$ 代入更新式即可验证其仍在新核中。证毕。

同理，若 $n-1,n$ 也同属合法带，则对 $\overline{\mathscr S}_n$ 的一维核 $z$，前阶可逆恰当且仅当 $z^{\mathsf T}v_{n-1}\ne0$。因此两个非零配对可以直接认证该奇异阶在首层上双侧孤立。

这个判据处理旧程序可逆更新公式没有覆盖的奇异支路。它不提供奇异阶的频率，也不限制这些阶自身的高层赋值。

## 4. 持续一维核支路的平方定律

### 命题 3：固定核提升下的完整标量更新

假设 $\overline{\mathscr S}_n$ 与 $\overline{\mathscr S}_{n+1}$ 的核均恰为一维，且 (3.1) 的配对为零。两核因此是同一条线。**只选择一次**该核向量的局部整提升 $\widetilde z$，其中至少一个坐标为单位；固定 $Q\in\operatorname{GL}_\ell(\mathcal O)$，末列为 $\widetilde z$，其他列提升一个核线的补空间基。写

$$
Q^{\mathsf T}\mathscr S_nQ=\begin{pmatrix}E&b\\b^{\mathsf T}&d\end{pmatrix},\qquad
Q^{\mathsf T}w=\begin{pmatrix}u\\t\end{pmatrix},\qquad
\lambda=-\delta^{-1}\in\mathcal O^\times.
\tag{4.1}
$$

则 $E\in\operatorname{GL}_{\ell-1}(\mathcal O)$，$b\in p\mathcal O^{\ell-1}$、$d,t\in p\mathcal O$。又令

$$
E'=E+\lambda uu^{\mathsf T},\qquad
\gamma=1+\lambda u^{\mathsf T}E^{-1}u,
$$

$$
r_n=d-b^{\mathsf T}E^{-1}b,\qquad
\epsilon=t-u^{\mathsf T}E^{-1}b.
\tag{4.2}
$$

在**同一个 $Q$** 中，$E'\in\operatorname{GL}_{\ell-1}(\mathcal O)$、$\gamma\in\mathcal O^\times$、$\epsilon\in p\mathcal O$，并有

$$
\boxed{r_{n+1}=r_n+\frac\lambda\gamma\epsilon^2,\qquad
\eta_n=v(r_n),\quad\eta_{n+1}=v(r_{n+1}).}
\tag{4.3}
$$

**证明。** 旧核与新核的剩余线均为 $\kappa z$。任意与该核线互补的空间上，对称双线性型的限制非退化：若补空间中的向量与补空间正交，它也与核线正交，从而与全空间正交；它位于核与补空间的交中，只能为零。因此固定 $Q$ 下的旧块 $E$ 与新块 $E'$ 均为局部单位可逆矩阵。旧核条件给 $b,d\equiv0\pmod p$，零更新配对给 $t\equiv0\pmod p$。

矩阵行列式引理给 $\gamma=\det(E')/\det(E)\in\mathcal O^\times$，故 Sherman–Morrison 公式在 $\mathcal O$ 中合法：

$$
(E')^{-1}=E^{-1}-\frac\lambda\gamma E^{-1}uu^{\mathsf T}E^{-1}.
$$

更新后的其他块是 $b'=b+\lambda ut$ 与 $d'=d+\lambda t^2$。记 $A=u^{\mathsf T}E^{-1}u$、$B=u^{\mathsf T}E^{-1}b$，直接展开得

$$
\begin{aligned}
r_{n+1}-r_n
&=\lambda t^2-2\lambda tB-\lambda^2t^2A
+\frac\lambda\gamma(B+\lambda tA)^2\\
&=\frac\lambda\gamma(t-B)^2.
\end{aligned}
$$

这就是 (4.3)。$b,t\in p\mathcal O$ 保证 $\epsilon\in p\mathcal O$。最后，$\det Q$、$\det E$ 和 $\det E'$ 均为单位；块行列式公式给出两个赋值等式。证毕。

### 推论 3.1：赋值改变时，较小赋值必为偶数

若 $\epsilon\ne0$，则

$$
\boxed{v(r_{n+1}-r_n)=2v(\epsilon)\ge2.}
\tag{4.4}
$$

若 $\epsilon=0$，则两个完整标量相同。若 $\eta_n\ne\eta_{n+1}$，则较小者有限，且由离散赋值的超距性，

$$
\boxed{\min(\eta_n,\eta_{n+1})=2v(\epsilon)\in2\mathbb Z_{\ge1}.}
\tag{4.5}
$$

(4.5) 也涵盖其中一个赋值为 $+\infty$、另一个有限的情况。因此，在持续一维核的支路中，赋值可以从 $2$ 变为 $3$，也可以从 $3$ 变为 $2$；但两个不同奇数赋值不可能相邻。这里“可以”只表示平方定律没有排除，不宣称这些变化已在本自然矩阵中出现。

### 推论 3.2：一重与至少二重约消的段内不变性

在任一连续的一维核奇异段上，$r_n\pmod{p^2}$ 保持不变。因此，“$\eta_n=1$”或“$\eta_n\ge2$”的二分状态在整段内不变：一重约消不能直接变为二重，至少二重也不能直接变回一重。

等价地，固定核提升下的

$$
\frac{\widetilde z^{\mathsf T}\mathscr S_n\widetilde z}{p}\pmod p
\tag{4.6}
$$

在段内不变，其非零恰对应 $\eta_n=1$。因为 $b\in p\mathcal O^{\ell-1}$，有 $r_n\equiv d\pmod{p^2}$；而 (2.2) 中 $\widetilde z^{\mathsf T}w\in p\mathcal O$，直接给出 $d$ 的模 $p^2$ 不变性。改变提升 $\widetilde z$ 为 $\widetilde z+pv$ 也只改变二次型一个 $p^2$ 倍数，但精确式 (4.3) 的比较仍须使用同一个 $Q$。

旧报告[单阶第二层判据](../schur-hankel-20261009/REPORT_READABLE_ZH.md#double-cancellation)决定一个阶是否恰好二重。本节新增的是**相邻阶持续支路的完整平方更新与赋值变化限制**。它不把 $\eta_n\ge2$ 加强为 $\eta_n=2$，也不把模 $p$ 的核亏损误记为高层约消。

## 5. 连续一维核奇异段的长度与范围

### 命题 4：固定核配对多项式与段长

在同一固定 $p,\mathfrak p,\ell$ 的合法连续阶区间内，如果 $L$ 个连续补矩阵都奇异且剩余核均恰一维，则 $L\le\ell$。

**证明。** 每个内部更新都未逃逸，故由命题 2，整段核线固定为 $\kappa z$。考虑

$$
f_z(X)=\sum_{a=0}^{\ell-1}\frac{z_a}{X-a},\qquad
P_z(X)=\sum_{a=0}^{\ell-1}z_a\prod_{\substack{0\le b<\ell\\b\ne a}}(X-b).
\tag{5.1}
$$

其分子 $P_z$ 的次数至多为 $\ell-1$，且非零：$\ell<p$，所以

$$
P_z(a)=z_a\prod_{b\ne a}(a-b),
$$

只要 $z_a\ne0$，这个值就非零。每个内部更新索引 $j$ 必须满足 $z^{\mathsf T}v_j=0$，即 $P_z(j)=0$；这些 $j$ 与低指标互异，且由 $j<p$ 在 $\kappa$ 中也互异。$L-1$ 个内部更新因此给出 $L-1\le\ell-1$。证毕。

这个结论有两个必要限制：

- 每个矩阵都须恰为一维剩余核。若中途核维数升至二或更高，固定核线的论证不能给出所有奇异段的长度界。
- 首活跃带的合法阶区间长度本身约为 $p/M$，而 $\ell$ 约为 $k_0p/M$。因此 $L\le\ell$ 通常不改善整个带的长度尺度，不推出约消阶稀疏、不推出线性阶高层约消的缺失。

一般核维数下，固定向量若同时属于 $\ell+1$ 个连续补矩阵的核，则它与 $\ell$ 个不同的 Cauchy 更新向量均正交，因 (5.1) 只能为零。但“共同核交为零”不等于这些矩阵中有一个可逆；本报告不混用这两个命题。

## 6. 验证范围与仍开放的接口

本次在项目基线 `659c368` 上，用 Python 3.12.0rc3、SymPy 1.14.0、Python 任意精度整数及精确有理数 `Fraction` 验收；局部精度统一为 $p^5$。程序读取旧表选取25个奇异分支，重新构建它们及全部合法相邻阶，没有重新扫描旧2194分支，更没有推断渐近频率。

| 检查范围 | 精确结果 |
|---|---|
| 25个旧奇异分支 | 全部核恰为一维；24个 $\eta=1$、1个 $\eta=2$ 与旧表一致 |
| 36次互异合法相邻更新 | 完整 $p^5$ Schur 更新、首层向量与单位标量、正向／反向逃逸判据全部通过 |
| 唯一持续一维核更新 $M=8,q=(1,-2),p=17,\zeta\equiv9,n=4\to5$ | 两核均为 $(11,3,1)$，Cauchy 配对为零，$r_4\equiv r_5\equiv34\pmod{17^2}$，两阶 $\eta=1$；完整平方恒等式通过 |
| $M=10,q=(1,-1),p=181,\zeta\equiv46,n=32$ | 两侧核配对分别为90、112，故 $\eta_{31}=\eta_{33}=0$；$\eta_{32}=2$ |
| 从原始有理 $A_n$ 独立重建5个完整矩阵 | 上述 $M=8$ 的两阶及 $M=10$ 的31、32、33阶逐项一致；整数代表矩阵的完整行列式赋值分别为1、1、0、2、0；二重实例另复得 $\det B/p^2\equiv47\pmod{181}$ |

“独立重建”指第二种计算路径：先在 $\mathbb Q[Z]/(\Phi_M)$ 中用 `Fraction` 对全部原始项精确求和，再施加 $D_{p,n}$ 并约化到 $p^5$。它复用圆分系数表示与根提升，不是来自独立机构的复核。全部5个重建矩阵还交给 SymPy 计算整数代表的完整行列式；这里只因测得赋值小于5，模 $p^5$ 数据才能确定真实局部赋值。

**高层限制的精确对照。** 取 $p=17$、$S=\operatorname{diag}(1,p^2)$、$w=(1,p)^{\mathsf T}$、$\lambda=(p-1)/(2-p)=-16/15$。$S'=S+\lambda ww^{\mathsf T}$ 的首块 $1+\lambda=-1/15$ 为单位，两矩阵均有同一一维剩余核，然而

$$
r'=p^2+\lambda p^2-\frac{\lambda^2p^2}{1+\lambda}=p^3.
$$

因此约消赋值可以由2变为3，模 $p^2$ 不变性不能无条件提升至模 $p^3$。这是通用局部代数的精确对照，**不是本自然矩阵中新增的三重约消实例**。

从仓库根目录复算，输出必须使用一个不存在的新路径，例如：

```powershell
py -3.12 -B research/routes/natural-schur-local-20261013/check.py --output "$env:TEMP/schur-local-recheck-20261013.json"
```

验收依赖 Python 断言，不得使用 `-O` 或 `PYTHONOPTIMIZE`。若该路径已存在，换一个新文件名。程序拒绝覆盖结果；冻结输入与新程序的 SHA256、完整参数、环境及逐例结果保存在 [result.json](result.json)。旧实现 `finite_matrices` 的两个附属赋值字段仍使用历史精度3；新程序只读取它的矩阵数据，自行从完整 Schur 标量和整数行列式确定本次赋值，不使用这些附属字段。既有冻结源码未修改。

理论在所有满足假设的未分歧素理想上成立；本次程序使用 $p\equiv1\pmod M$ 的根提升，只验收完全分裂分支，未计算剩余次数大于1的分支或首活跃带以外的费用。

本报告所得均为无须实周期零关系的局部一般结论。成功预算仍须作用于同一固定方向、同一非零无限子列，并控制[二次约消门槛](../schur-hankel-20261009/REPORT_READABLE_ZH.md#cancellation-threshold)要求的加权高层质量及其他全部有限处。一次逃逸证明下一个分支没有额外约消；平方定律限制持续支路的变化方式；两者均不给出各素数处约消层数的渐近上界或下界。因此它们没有完成 MAIN/BLOCKER，也没有排除本族未来通过更强解析估计或特殊无限子列成功的可能。
