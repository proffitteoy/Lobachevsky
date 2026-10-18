# 合流矩与二维 Mellin：构造、证书及剩余接口

更新：2026-10-05。目标始终是一般有理角的 Milnor 猜想 B。固定偶分母 $M=2h$ 和不随逼近阶数改变的非零有理方向 $q$；$n,m$ 是辅助构造的阶数。以下族各有自己的有限和、误差和分母，原 [Rodrigues 主证明](../../proof/MAIN.md)的收尾仍见 [BLOCKER](../../proof/BLOCKER.md)。

来源是[合流矩阅读版](../../history/submissions/2026-09-30/CONFLUENT_MELLIN_READABLE.md)、[无限阶续推原稿](../../experiments/results/2026-09-30-infinite-continuation/REPORT_ZH.md)及[二维 Mellin 原稿](../../experiments/results/2026-09-30-pascal-mellin/REPORT_ZH.md)。下述全阶结论属于提交稿推导；本机有限复算的范围单列于[实验索引](../../experiments/README.md)。

## 一维合流矩：显式整系数替代逐阶求逆

沿用 $R_q(j)=\sum_{v=1}^{h-1}U_q(v)/(v+hj)^2$ 与组合尾项密度 $w_q$。取 $D=2(h-1)n$，定义

$$
C_h(j,n)=\frac{(h(j+n))!j!}{(hj)!(j+n)!(n!)^{h-1}},\qquad
P_n(x)=\sum_{j=0}^{D}(-1)^j\binom Dj C_h(j,n)^2x^j.
$$

阶乘赋值的每层 Landau 函数非负，故所有 $C_h(j,n)$ 为整数。设 $g_n$ 是系数的正公因子，$\widetilde P_n=P_n/g_n$、$A_n=P_n(-1)>0$、$c_n=C_h(D,n)^2$、$\widetilde A_n=A_n/g_n$。精确 Mellin 恒等式的分子在每个 $v/h+k$（$1\le v<h,0\le k<n$）有二重零点，因此同时消去普通矩和对数矩。合流 Chebyshev 系统给全部 $D$ 个零点位于 $(0,1)$，保证边界归一化非零。

令此前乘积公式的 $\widehat A_{j,n}=\prod_{v=1}^{h-1}\prod_{k=0}^{n-1}(hj+v+hk)$，则

$$
C_h(j,n)=\frac{h^n\widehat A_{j,n}}{(n!)^{h-1}}.
$$

因此两组原始系数只相差共同正有理因子，本原化后的无移位多项式是同一族。此前允许移位选择非零辅助数，续推稿进一步给以下固定有限和在充分大阶对所有非零有理方向统一非零：

$$
T_n(x)=\frac{\widetilde A_n-\widetilde P_n(x)}{1+x}
=\sum_{j=0}^{D-1}t_{n,j}x^j\in\mathbb Z[x],\qquad
\beta_n(q)=\frac1{\widetilde A_n}\sum_{j=0}^{D-1}t_{n,j}R_q(j).
$$

群谱在这里仅用于代数逼近矩阵的最终可逆性；不把指定实周期关系传播到其他周期。对所有实嵌入，提交稿给出

$$
|\xi_\sigma(q)-\sigma\beta_n(q)|\le E_n(q),\qquad
E_n(q)=\frac{7h\|q\|_1}{2}\left(\frac3{17}\right)^n\frac{c_n}{A_n}.
$$

设 $L_n=\operatorname{lcm}(1,\ldots,hD)$，则 $\widetilde A_nL_n^2\beta_n\in\mathcal O_K$。这覆盖全部有限处，但真实分母理想仍可能比该上界小。成功需对同一 $\beta_n$ 证明

$$
N\mathfrak d(\beta_n)E_n(M\|q\|_1+E_n)^{r-1}\longrightarrow0
$$

沿每个固定可能关系方向的同一无限子列成立。

## 已关闭的证书接法与仍开放的算术问题

无限阶续推稿 §7 不只报告有限失败：它证明上式把真实分母替换为 $(\widetilde A_nL_n^2)^r$ 后，在任何无限子列上都指数发散。进一步，允许任意 $K$ 系数多项式、全部系数理想公因子及对 $1/(1+x)$ 的最优一致逼近，**仍沿用整段 LCM 分母与一致范数乘积的证书**满足

$$
\liminf_{D\to\infty}\frac1D\log\mathcal U_K
\ge r\bigl(2h-\log(12+8\sqrt2)\bigr)>0.
$$

所以仅换核、增加次数、本原化或改善区间上确界不能修复这一证书。未被该结果排除的是：完整求和后额外的真实理想约消、比一致范数界更强的积分余项，或另造辅助对象。它不构成真实分母的同样下界，也不涵盖原 Rodrigues 的特殊余项。

圆分组合矩提供一个尚开放的构造入口。令 $F(z)=\int_0^1x^{z-1}p(x)dx$；对每个 $k$，所有目标方向的对数组合矩消去等价于

$$
\Phi_M(X)\mid\sum_{v=1}^{h-1}F'(k+v/h)(X^v-X^{M-v}).
$$

每个 $k$ 只有 $r$ 个独立有理条件。直接解压缩矩阵已经有限尝试，尚无兼顾低高度、边界非零和正净预算的全阶显式族。该入口需要可控的整数结构，以及超越上述已失败证书的算术或余项机制。

## 旧二维族：把目标周期留在低秩边界块

令 $G_q(t)=P_q(t)/(1+t^h)$。选择固定的代数正则化多项式 $Z_q$，使 $Z_q(t^h)G_q(t)\ge0$；必要时取固定有限扩域 $L$，并清成 $\mathcal O_L$ 系数。令 $d_L=[L:\mathbb Q]$、$p_0(x)=x^2(1-x)^2(1-2x)^2$、$F_m=Z_qp_0^m$。

二维矩 $\int x^ay^bG_q(xy)dxdy$ 在同相位移位下，非对角项的全部新增对数周期严格抵消。对 $M$ 的整数倍移位并展开 $F_m$，得到

$$
\mathcal I_{A,B}^{(m)}=F_m(-1)\xi_q\,\delta_{A,B}+c_{A,B}^{(m)},\qquad
c_{A,B}^{(m)}\in L.
$$

用下标 $0\le i,j\le n$ 构造 $N=(n+1)^2$ 阶有限代数矩阵 $A^0=(c_{i+k,j+l}^{(m)})$，记 $\Gamma_{n,m}=\det A^0$。在指定关系假设下它是正定 Gram 矩阵，故主行列式非零；其他嵌入保留周期残差，其系数矩阵秩恰为 $2n+1$。

取 $X=x^M,Y=y^M$，整可逆基

$$
1,X,\ldots,X^n,Y,\ldots,Y^n;\qquad
(XY-1)X^iY^j\quad(0\le i,j<n)
$$

把全部周期集中在左上角 $2n+1$ 阶块。右下角 $n^2$ 阶周期无关块的行列式 $\Delta_{n,m}$ 在指定嵌入中无条件为正。因 $XY-1=(xy)^{2h}-1$，该块在积分前消去 $1+(xy)^h$，具有多项式权重及有限 Cauchy 张量和的精确表示。

Pascal 换基保持行列式及其真实分母不变。Borchardt 恒等式须对合法展开后的 primitive Cauchy 项逐项使用，不能直接用于混合平方倒数核。归一化 $\Gamma/\Delta$ 是另一个代数数，须重新计入 $\Delta$ 分子带来的全部新素因子。

## 旧二维族的可验收接口

原稿 §6 固定同一矩阵的有理上界 $\mathcal B_{n,m}$（关系嵌入）与 $\mathcal C_{n,m}$（保留周期的各嵌入）。归一化族的完整净证书为

$$
\mathcal Q_{n,m}=
\frac{N\mathfrak d_L(\Gamma_{n,m}/\Delta_{n,m})}{|N_{L/\mathbb Q}\Delta_{n,m}|}
\mathcal B_{n,m}\mathcal C_{n,m}^{d_L-1}.
$$

这是下一步真正需要趋零的对象。为吸收一维 Hankel 的共同成本教训，直接将该证书改写为

$$
W_{n,m}=\log\frac{N\mathfrak d_L(\Gamma/\Delta)}{|N\Delta|}
+d_L\log\mathcal C_{n,m},\qquad
G_{n,m}=\log\frac{\mathcal C_{n,m}}{\mathcal B_{n,m}},\qquad
\log\mathcal Q_{n,m}=W_{n,m}-G_{n,m}.
$$

当 $\Gamma\ne0$ 时，所有嵌入保留周期的上界与整数范数给 $W_{n,m}\ge0$。共同三次衰减不能作为无条件净收益。由原稿有理证书，差额精确为

$$
G_{n,m}=\log\sum_{j=0}^{2n+1}\binom{(n+1)^2}{j}
\bigl(3888^m a_n^4\bigr)^j,\qquad
a_0=1, a_1=3, a_{n+1}=6a_n-a_{n-1}.
$$

固定 $m=O(n)$ 时差额为 $O(n^2)$。后续必须在同一子列上控制**归一化完整成本减去这个差额**。现有有限归一化改善没有提供该无限阶估计；常规逐项 LCM 预算亦不足。周期无关块的可识别整因子、归一化新素数以及所有移动素数层是可直接接入的算术对象。

## 新二维族：原域正则化与共同理想成本

[算法整合稿 §2—5](../../experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md)补齐一个对所有固定目标方向有效的新族。它直接在原域 $K$ 中构造正密度，并保持唯一目标周期。旧族的构造、误差及证书仍按上节使用；以下解析界属于新族。

### 正则化为何保持同一周期

将 $G_q$ 约分为 $R/D$，取首一分母，令 $s_q$ 为 $q$ 中非零坐标数。不同方向的二次极点互异，故 $\deg D=2s_q$、$\deg R\le2s_q-2$ 且 $D\mid1+t^h$。扩展 Euclid 给 $RS_0+DT_0=1$。清分母得 $S_1=\lambda S_0$，再取足够大的显式整数 $c$，令

$$
S=S_1+cD,\qquad Z=RS,\qquad
Z\equiv\lambda\pmod D,\qquad
\sigma S(t)\ge1\quad(0\le t\le1).
$$

这里 $\lambda>0$，$S,Z\in\mathcal O_K[t]$，所有实嵌入中的 $D$ 都严格正。因此 $ZG_q=R^2S/D$ 为正密度，$\deg Z\le4s_q-2$。同时，首一除法给 $ZG_q=\lambda G_q+H$，其中 $H$ 整系数。进一步取 $F_m(t)=Z(t)p_0(t^h)^m$；模 $D$ 时 $t^h=-1$、$p_0(-1)=36$，故

$$
F_mG_q=\lambda36^mG_q+H_m,\qquad H_m\in\mathcal O_K[t].
$$

只有原周期的系数被乘以 $\lambda36^m$，其余部分是有限代数矩。无需扩域，但 $Z$、$\lambda$ 的高度必须支付。所有嵌入的正密度使内部块 $\Delta$ 无条件非零；完整主行列式 $\Gamma$ 仍在指定关系假设下由 Gram 正定性保证非零。

### 新族自己的完整证书

令 $N=(n+1)^2$、$s=2n+1$，以 $Z_*$ 为全部嵌入系数高度的有理上界，定义

$$
c_m=MQZ_*108^{-m},\qquad e_m=MQ\lambda36^m a_n^4,\qquad
f_n=\frac{\lceil\sqrt{N^N}\rceil}{2^{4n^2(n+1)}}.
$$

Chebyshev 换基和秩至多 $s$ 的周期残差展开给新族有理证书

$$
\mathcal B=f_nc_m^N,\qquad
\mathcal C=f_n\sum_{j=0}^{s}\binom Nj c_m^{N-j}e_m^j.
$$

关系嵌入用 $\mathcal B$，全部嵌入用 $\mathcal C$。同一族的差额为
$G=\log\sum_{j=0}^{s}\binom Nj((\lambda/Z_*)3888^ma_n^4)^j$；它与旧族的差额公式有高度比因子的区别。

对非零 $\Gamma,\Delta$，定义共同分式理想 $I=\Gamma\mathcal O_K+\Delta\mathcal O_K$。每个素理想处的恒等式 $\max(0,b-a)-b=-\min(a,b)$ 给

$$
\frac{N\mathfrak d(\Gamma/\Delta)}{|N_{K/\mathbb Q}\Delta|}
=\frac1{NI},\qquad
\mathcal Q=\frac{\mathcal B\mathcal C^{r-1}}{NI}.
$$

这将归一化的完整成本写成共同理想，便于精确 HNF 计算。若 $D_0$ 同时清掉两者的整基分母，横拼乘法矩阵的 HNF 指数为 $g=N(D_0\Gamma,D_0\Delta)$，成本就是 $D_0^r/g$。有理范数的 gcd 无法识别不同素理想分支，不能替代 $I$。恒等改写本身没有带来额外收益。

### 哪些内部因子能够保留下来

在某个局部 DVR 中将同一个完整矩阵清成整矩阵，内部 $t=n^2$ 阶块的 Smith 赋值为 $\alpha_1\le\cdots\le\alpha_t$。沿 $s$ 阶边界展开，每项含至少 $t-s$ 阶内部子式，因而

$$
v(\det\widehat A)\ge\sum_{j=1}^{\max(0,t-s)}\alpha_j.
$$

所以共同理想可保留的是内部**较小**的 $t-s$ 个因子；内部行列式的总赋值不能直接充当收益。在整基有理正则表示中，取最小 $r\max(0,t-s)$ 个截断 $p$-Smith 赋值之和 $L_p$，得到统一下界。若同一矩阵用 $p^\ell$ 清分母，则

$$
v_p(1/NI)\le r\ell N-L_p.
$$

这仍需对全部素数求和并和解析证书比较。精度截断给下界；其增长分布尚未证明。

### 首极点层为何可以拆成 Hankel 块

内部块权重为整系数多项式 $W(t)=(t^M-1)^2F_m(t)R(t)/D(t)=\sum_{a=0}^{d}w_at^a$。若 $T=d+1+2M(n-1)$ 且 $2p>T$、$p>2M(n-1)$，则

$$
p^2D^{\mathrm{int}}_{ij,kl}\equiv
w_{p-1-M(i+k)}\,1_{i+k=j+l}\pmod p.
$$

按指标差分组得到大小 $n,n-1,\ldots,1$ 的一维 Hankel 块，非零指标差的块出现两次。这使首层普通消元操作数由 $O(r^3n^6)$ 降到 $O(r^3n^4)$；没有墙钟性能结论。模 $p^2$ 及以上须回到完整 Schur 余块，跨块耦合不能丢失。

直接计算接口见 [algorithms.py](../../experiments/results/2026-09-30-arithmetic-integration/algorithms.py)：`bezout_regularizer`、`make_mellin`、`joint_cost`、`high_prime_blocks`、`retained_smith_lower`。验收目标始终是同一无限子列上 $\mathcal Q\to0$，或 $-\log NI+r\log\mathcal C-G\to-\infty$。现有23个有限证书均未过关；新的全阶输入应控制保留因子分布、全部有限处及正则化高度。

### 固定 m=0：直接对同一商取 Schur 证书

最新[原域 Schur 定理](../structural-period/bezout-mellin-schur-20261003/README.md)固定本节实际 Bézout 正则化，取 $m=0$ 和 $b_n=\Gamma_{n,0}/\Delta_{n,0}$。内部块在所有实嵌入无条件正定；指定关系下 $b_n>0$。对同一双曲线基中的参考 $H=C_n\otimes C_n$、$U_{(i,j),a}=1_{i-j=a}$、$T_n=U^tH^{-1}U$，其中 $(C_n)_{ij}=1/(1+M(i+j))$，有完全有理界

$$
B_s=\frac{A^s}{\det T_n},\qquad C_s=\frac{\det(AI_s+c_0T_n)}{\det T_n},
\quad A=Z_*M^3Q/64,\quad c_0=\lambda hQ,\quad s=2n+1.
$$

这里 $|b_n|\le B_s$ 在指定关系下成立；其他嵌入用 $C_s$，没有对其实周期作共轭零假设。完整证书直接为 $\mathcal Q_n=N\mathfrak d_K(b_n)B_sC_s^{r-1}$。

既有[完整 M-step Schur 率](../structural-period/BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md)经[逐项适用性核对](../structural-period/bezout-mellin-schur-20261003/PRIOR_SCHUR_RATE_COMPARISON_ZH.md)适用于此实际权及参考权 $\rho=1$，因此采用

$$
C_*=4\log2+\frac{16G_{\rm Cat}}\pi\approx7.4375631867,
\qquad \log B_s=-C_*n^2+o(n^2),\qquad \log C_s=O_{M,q}(n).
$$

一个足够而未证的算术输入是同一无界子列上 $\log N\mathfrak d_K(b_{n_j})\le(C_*-\varepsilon)n_j^2$，其中 $\varepsilon>0$ 可以依赖固定方向。较弱 $4\log2$ 门槛的初稿及定位纠正留在[历史记录](../../history/docs/structural-period-stage-notes-2026-10-03.md)。强率适用性不把 Brown 双线性共同模的费用变成这个 scalar 商的费用，也不自动覆盖一般 $m$。

完整费用仍保留 $N\mathfrak d_K(\Gamma/\Delta)=|N\Delta|/N(\Gamma,\Delta)$，包括 $\Delta$ 分子在显示 cutoff 外产生的所有新素数。最新[上半素数带递归](../structural-period/mellin-upper-half-recursion-20261003/README.md)在原端点、坏素数条件下给

$$
v_{\mathfrak P}(b_n)=-2L+v_{\mathfrak P}\det E_A-v_{\mathfrak P}\det E_D.
$$

模素数的两个实际整余块返回同构造较小阶；只有较小原 $\Gamma$ 为单位才保证分母指数至少 $2L$。异常余块、零类、其他层和全部素数不能删去，局部下界也不是完整二次上界。

[平方压缩边界](../structural-period/mellin-compression-boundary-20261003/README.md)证明参考 Cauchy 逆的最小共同分母仅含 $M$ 的素因子；实际正权的平方压缩缺陷则严格正定、满秩 $n^2$。参考 Jacobi 的线性秩边界修正不能原样用于实际 $\Delta$；低位移秩、其他分解、近似或真实约消仍开放。平方根矩没有被当成原域代数矩阵，该结果也不提供特征值大小或新素数总量界。

<a id="mellin-new-prime-coupling"></a>

[五路线续稿 §1](five-routes-20261005/REPORT_READABLE_ZH.md#route1-mellin)在 $K=\mathbb Q(\sqrt3)$、$M=12$、$q=(1,-2)$、原内部 $n=1,m=0$ 上给出精确实例。固定与融合稿相同的 $R=-1+3\sqrt3t-t^2$、$D=t^4-t^2+1$、$S=2+3\sqrt3t-t^2-3\sqrt3t^3+3D$，有 $RS\equiv24\pmod D$。完整 $4\times4$ 有限矩阵及一维内部给同一原商 $b=\Gamma/\Delta$；显示分母的素数均不超过29，但其真实分母范数在 $p>29$ 的全部部分恰为

$$
R_{\rm new}=150819738738130948176790998711171766745102395667,
\qquad \log R_{\rm new}\approx108.6324145.
$$

精确整数 gcd 核验表明该数与显示小素数及 $N\Gamma$ 的最简分子均互素，坐标分母也互素；无需分解该合数。这里用范数互素作为无共同素理想的充分证书，没有把一般有理范数 gcd 当作共同理想范数。实例仅否定归一化新素数会自动消失的接法，不给全阶下界。

一般固定阶在离散赋值环中，若内部具有单位补块、剩余非单位标量为 $d$，完整边界耦合为 $E,u,v$，则

$$
b=\det E-\frac{v^t\operatorname{adj}(E)u}{d}.
$$

若所有边界数据整且耦合量为单位，真实极点阶恰为 $v(d)$；若 $v(d)=1$ 且耦合量模最大理想为零，则该处分母消失。内部 Smith 赋值必须与边界对实际局部核的耦合一起检查。

专用量词与完整门槛维护在[推进接口](../../docs/research-main-direction-action.md#mellin-schur-interface)，不会覆盖上方旧族或一般滤波族的验收式。

### 正基线不能当作真实成本下界

[素数幂续稿 §0](../../experiments/results/2026-09-30-prime-power-lift/prime_power_lift/REPORT_ZH.md)明确撤回此前聊天中由正三次基线推断路线失败的说法。局部式 $v_p(1/NI)\le r\ell N-L_p$ 中，清分母正基线还须减去共同理想收益；只对正基线求和不能给真实成本下界。共同分式理想在其他有限处可以有正赋值，成本相应为负。一个素数窗口的正贡献不足以排除完整净证书趋零。原稿作为历史保留，当前路线继续开放。

## 当前原商与新 Schur／Jacobi 族的算术位置

原 $m=0$ Bézout 商现在有[prime-mass 必要定理](normalized-prime-mass-20261004/NORMALIZED_PRIME_MASS_ALTERNATIVE_ZH.md)：若真实商分母在同一子列为二次量级，则参考 Cauchy 左归一化后的正 Smith 小素数质量加 cutoff 外共同理想抵扣至少为 $\kappa_{M,q}n^3+o(n^3)$。它保留全部分支，不能删掉小素数项而只给新素数下界。原商的强 Schur 门槛和完整有限处估计仍开放，定义见[接口](../../docs/research-main-direction-action.md#mellin-prime-mass-interface)。

[连续内部新族](parity-denominator-20261004/README_ZH.md)已在自己的完整商上取得含全部新分子素数的二次上界；Hilbert 左归一化只收费固定宽度末列，完整代数式为 $b_q=Z(q)/(a^sU)$。q-free 向量提升把原方向移到边界，最优统一理想由 Newton content 精确给出。该统一理想也清无条件全正零方向，不能作为单嵌入获胜费用；固定方向额外共同因子仍可研究。它不是上方冻结 Bézout 商的算术上界。

[整数 Jacobi、native 与 tensor](signed-schur-20261004/TERMINAL_AND_TRIAL_STATUS.md)分别提供自己的真实内部 determinant、整行清分母、whole-wedge／逐行共同因子。原稿双嵌入整数族上界约 318.111548、解析门槛约 11.828363；tensor 上界约 244.664974、门槛约 5.105076。新界均未达到对应门槛，也不是最小分母的下界。所有顶部、bottom lift、regular border、各素数类及新 numerator primes 继续保留，不把相交因子重复累计。

[一般共同正密度](signed-schur-20261004/trial-span/general-common-positive/GENERAL_SIGNED_CONSTANT_COMMON_INTERIOR_ZH.md)覆盖写明的偶 $M\ge6$、全实域及半周期因子源条件，给安全上界 $d[25M/2+C_J-4\log2]k^2+o(k^2)$。仍需从原有理目标作合法约化；该条件构造不能直接扩大为所有 conductor 已完成。

各新族的可交付共同理想与范数公式维护在[完整 Schur 算术接口](../../docs/research-main-direction-action.md#complete-schur-interface)。上文旧扩域族、一般滤波参数、原 Bézout 商及新试探空间的对象继续分开。

<a id="saturated-interior"></a>

## 饱和有理内部：构造级组合及同对象完整证书

来源为[方法融合原稿 §§2–3](method-fusion-20261004/INTEGRATION_REPORT_ZH.md)。这是基于既有输入的本地组合推导，尚无外部独立审定；本次接入核对所用引理的适用条件并重放有限程序。此节把参数、代数对象及未完成任务连成一条可接续的构造链。

### 输入与内部扩张

固定原 Bézout 正则化的偶 $M$、原实域 $K$、非零整数方向 $q$，满足 $G_q=R/D$、$RS\equiv\lambda\pmod D$。$R,D,S\in\mathcal O_K[t]$，$D$ 首一、次数为正、整除 $t^M-1$，全部实嵌入在 $[0,1]$ 有 $D>0$、$S\ge1$，$\lambda$ 为正整数。保留原密度 $\rho=R^2S/D$、边界 $(1,x^M,\ldots,x^{Mn},y^M,\ldots,y^{Mn})$ 和周期块 $\lambda\xi_qJ$，$s=2n+1$。

令 $w=\deg(DS)$、$d_n=\max(Mn+\deg(RS)+1,w)$，定义

$$
\mathcal I_n^{\rm sat}=\frac{D(xy)}{R(xy)}K[x,y]_{\deg_x,\deg_y<d_n}.
$$

与边界相乘时 $\rho(D/R)=RS$，两内部相乘时 $\rho(D/R)^2=DS$，所以真实内积没有 $R$ 的零点极项，交叉矩和内部矩均为有限代数矩。由 $D\mid t^M-1$，旧内部的 $P=(t^M-1)R/D$ 为整多项式，且 $P(xy)x^{Mi}y^{Mj}$ 的次数落在新截断内，故原内部包含于新内部。

若边界的组合 $B$ 属于新内部，则 $D(xy)\mid R(xy)B$。Bézout 恒等式使 $R,D$ 互素；在任一 $D$ 的根 $z$ 处令 $y=z/x$，得到互异幂次的 Laurent 多项式。因为 $z^M=1$，恒为零迫使所有边界系数为零。因此全部实嵌入的完整 Gram 正定。

### 周期、非零性与继承解析界

新有限矩阵由真实 Gram 去掉同一边界周期块得到，内部行列式无条件正。新商 $b_n^{\rm sat}=\Gamma_n^{\rm sat}/\Delta_n^{\rm sat}\in K$ 满足

$$
\sigma b_n^{\rm sat}=\det(S_{{\rm sat},\sigma}-\lambda\xi_{q,\sigma}J),
\qquad 0<S_{{\rm sat},\sigma}\le S_{{\rm old},\sigma}.
$$

关系只在指定嵌入假定；该处 $b_n^{\rm sat}=\det S_{{\rm sat},{\rm id}}>0$。Schur 变分式和原有扰动界使本商继承原 $B_s,C_s$，因此 $\log|b_n^{\rm sat}|\le-C_*n^2+o(n^2)$、其他嵌入界的对数为 $O_{M,q}(n)$，其中 $C_*=4\log2+16G_{\rm Cat}/\pi$。这给至少此速度的衰减保证，未确定新族的精确衰减常数。

<a id="saturated-direct-certificate"></a>

### 同一饱和商的直接 Chebyshev 界与有理证书

[五路线续稿 §4](five-routes-20261005/REPORT_READABLE_ZH.md#route4-saturated)使用本节原有截断和同一个 $b_n^{\rm sat}$。对每个 $D$ 的根 $z$，选择 $w_z=2z-1+\sqrt{(2z-1)^2-1}$ 的 $|w_z|>1$ 分支，并令 $\rho_*=\min_z|w_z|>1$。Chebyshev 尾界给次数 $\ell$ 的实试探多项式，误差不超过 $C_F\rho_*^{-(\ell+1)}$。其系数仅用于 Hilbert 空间估计，不进入辅助数或改变原系数域。

对边界 $x^{Mj}$ 选 $\ell_j=d_n-1-Mj$，$y$ 边界对称，常数边界用 $\ell_0=d_n-1$。加权误差变为 $DS\,x^{2Mj}(R/D-P_{\ell_j})^2$；Schur 比较与 Hadamard 界给

$$
\det S_n\le K_0^{2n+1}\rho_*^{-2[(2n+1)d_n-Mn(n+1)]},
\qquad \log b_n^{\rm sat}\le-2M\log\rho_*\,n^2+O_{M,q}(n)
\quad(\xi_q=0).
$$

这是本商的衰减保证，未证明它是精确渐近率。对上述固定 $M=12,q=(1,-2)$ 模型，$d_n=12n+7$，$\rho_*\approx2.65922705863510$，保证率由继承的约7.437563提高到 $24\log\rho_*\approx23.47285202656$。

在这个固定模型取保守 $\rho=5/2$，两实嵌入都有 $0<DS\le7$、$C_F<65$，可用 $K_0=29575$。由完全有理的椭圆外和 Schur trace 证书，关系嵌入及另一嵌入分别满足

$$
0<b_n^{\rm sat}\le B_n:=29575^{2n+1}(2/5)^{24n^2+28n+14},\qquad
|\sigma b_n^{\rm sat}|\le C_n:=433^{2n+1}.
$$

因此可直接核验同对象净量 $\mathcal Q_n^{\rm sat}=N\mathfrak d_K(b_n^{\rm sat})B_nC_n$。保守二次率为 $24\log(5/2)\approx21.990977565$；真实分母若使某阶净量小于1，即可反证这个固定关系方向。该一变量证书继续有效；下节补齐同一饱和商的双变量界及完整 $n=1$ 精算。上方原内部的 $4\times4$ 分母不能替代新商的分母；这些有理常数依赖本模型，不能用于其他方向或 Jacobi/tensor 辅助数。

<a id="saturated-bivariate-certificate"></a>

### 同一商的双变量解析界：任意固定偶分母

[续推定理 §2](continuation-20261005/REPORT_READABLE_ZH.md#saturated-bivariate)直接使用本节完整双变量内部。固定偶 $M\ge4$、原域和合法非零方向，在闭乘积 Bernstein 椭圆 $E_\varrho^2$ 上逼近 $R(xy)/D(xy)$。定义

$$
\gamma_M=1+2\sin\frac\pi{2M},\qquad
\varrho_M=\gamma_M+\sqrt{\gamma_M^2-1},\qquad
\alpha_M=\frac{\gamma_M+1}{2},\qquad
\mathscr C_M=2M\log\frac{\varrho_M^2}{\alpha_M}.
$$

每个 $1<\varrho<\varrho_M$ 的闭乘积域都避开 $D(xy)$ 的全部单位根极点。双变量矩形截断属于原允许空间；加权误差仍精确变为 $DS(BR/D-P)^2$。令 $a_\varrho=(\varrho+\varrho^{-1}+2)/4$，Schur 比较和 Hadamard 给

$$
\det S_{n,\sigma}\le K_\varrho^{2n+1}
\varrho^{-2(2n+1)d_n}a_\varrho^{2Mn(n+1)}.
$$

因此指定关系嵌入中，对每个 $\varepsilon>0$，

$$
\log b_n^{\rm sat}\le-(\mathscr C_M-\varepsilon)n^2+O_{M,q,\varepsilon}(n),
\qquad \limsup_{n\to\infty}n^{-2}\log b_n^{\rm sat}\le-\mathscr C_M.
$$

这是保证上界；临界域可能触及极点，不能声称边界处固定 $O(n)$ 界或真实渐近常数。其余嵌入保留周期残差，仍只付 $O_{M,q}(n)$ 的对数高度。实试探系数不进入代数辅助数，未扩展系数域。

对 $N=12$，取合法域内部的 $\varrho=2$，安全二次率为 $24\log(32/9)\approx30.4442718111$；极限保证率约 $31.0255170968$。该安全率适用每个合法固定方向。[显式输入 §3.2](continuation-20261005/REPORT_READABLE_ZH.md#n12-certificates)对可能关系 $q=(a,b)$、$Q=|a|+|b|$ 给 $S=S_0+4QD$ 和 $d_n=12n+7$。下节精算仍使用旧 $q=(1,-2),S=S_0+3D$；两个正则化的商分别核算。

固定旧模型另有完全有理证书

$$
K=46976204800000000000000,\qquad
B_n^{(2)}=K^{2n+1}2^{-(48n^2+52n+14)}(9/8)^{24n^2+24n},
$$

$$
B_n^{(1)}=29575^{2n+1}(2/5)^{24n^2+28n+14},\qquad
C_n=433^{2n+1},\qquad
\mathcal Q_n^{\rm sat}=N\mathfrak d_K(b_n^{\rm sat})
\min(B_n^{(1)},B_n^{(2)})C_n.
$$

两种解析证书均控制同一个旧商；大常数只影响线性项及小阶，$n=1$ 仍采用较小的旧证书。

<a id="saturated-exact-certificate"></a>

### 完整 364 维构造的固定阶真实分母

[完整精算 §4](continuation-20261005/REPORT_READABLE_ZH.md#saturated-exact)固定旧 $q=(1,-2)$、$S=S_0+3D$、$n=1,d=19$。内部361维、边界3维，交换对称内部190维、反对称内部171维。边界换基行列式平方为4，内部因子抵消，所以原完整商恰为 $b_1=b_+b_-/4$。用精确线性方程求 Schur 商，无需直接展开大行列式。

本机从定义重建两个整数矩阵，全部整数条目与冻结证据相同；551个二次域方程的1102个整数残差均为零，完整商非零。二次域本原坐标的分母理想公式与 Smith 公式一致。完整真实分母范数有6467位，$\log N\mathfrak d_K(b_1)=14889.7806303564$；较小的旧证书给 $\log\mathcal Q_1^{\rm sat}=14878.4017093032>0$，严格大于1由整数比较验收，尚无矛盾。

剔除全部 $p\le45$ 后，完整分母范数的对数仍为 $14585.2078997411$；两分块的大素数部分互素，乘积精确等于完整商该部分，没有跨分块约消。完整坐标、矩阵、解和验证器见[证据收据](continuation-20261005/INTAKE_REPLAY.json)和[接入／复算记录](../../history/docs/continuation-intake-2026-10-05.md)。这只是固定阶、固定方向结果，不是全阶下界，不排除无限稀疏获胜子列。

### 完整二次分母及真正停点

用连续 Hilbert 张量 $H$ 左归一化新内部矩；固定宽度末 $w$ 列清整。令 $a_n=\operatorname{lcm}(1,\ldots,2d_n-1)^2$。未截断交叉投影本来为整系数，$a_n$ 清掉全部上方 $s$ 行。真实整数行列式 $U_n,V_n$ 给出

$$
b_n^{\rm sat}=\frac{V_n}{a_n^sU_n},\qquad
N\mathfrak d_K(b_n^{\rm sat})=
\frac{|N_{K/\mathbb Q}(a_n^sU_n)|}
{N(V_n\mathcal O_K+a_n^sU_n\mathcal O_K)}.
$$

$U_n$ 包含的新分子素数全部保留。若 $0<W_\sigma\le B_\sigma$、$W=DS$，固定 $r=[K:\mathbb Q]$ 后，完整上界的 $n^2$ 主系数可取

$$
C_{\rm arith}=8rM+4rwM^2\log2+M^2\sum_\sigma\log B_\sigma.
$$

它是本新商的上界，没有推出原冻结 Mellin 商的二次分母界。冻结算例中该粗系数约 $7140.466539$；同一饱和商的双变量安全率约 $30.444272$、临界 limsup 保证率约 $31.025517$，已强于一变量保证率约 $23.472852$ 与继承率约 $7.437563$，但当前粗分母上界仍没有给矛盾。上述算术常数是分母上界，解析常数是衰减保证，不能反向推出真实分母下界或最强解析速度。

接续工作须对同一 $V_n,a_n^sU_n$ 给足够强的实际共同理想约消，与已补齐的本商直接解析界合账；也可继续提高全嵌入界，达到[饱和融合接口](../../docs/research-main-direction-action.md#saturated-fusion-interface)。旧结构核验的有限边界见[原核验记录](../../history/docs/method-fusion-intake-2026-10-04.md)；完整 $n=1$ 商的真实分母已补齐；下节进一步给质量责任和完整费用账本，下一步仍须给无限子列的充分分母估计。

<a id="saturated-arithmetic-mass"></a>

### 同一饱和商的全阶算术质量必要条件

[核心算术稿 §§1–3](core-arithmetic-20261005/REPORT_READABLE_ZH.md#arithmetic-mass)固定上述同一个 $b_n=\Gamma_n/\Delta_n$。令 $G_d$ 为真实内部、$H_d=C_d\otimes C_d$ 为连续 Hilbert 参考矩阵、$\mathscr A_d=H_d^{-1}G_d$，$d=d_n$、$w=\deg(DS)$、$T_n=2d_n+w-1$。左归一化只跟踪原矩阵，不另造辅助数。定义

$$
P_n=\sum_{p\le T_n}\sum_{\mathfrak P\mid p}f_{\mathfrak P}
\sum_i\max(e_{\mathfrak P,i}(\mathscr A_d),0)\log p,\qquad
G_n=\sum_{p>T_n}\sum_{\mathfrak P\mid p}f_{\mathfrak P}
\min(v_{\mathfrak P}\Gamma_n,v_{\mathfrak P}\Delta_n)\log p,
$$

$$
H_{\mathrm{fin},n}=\log N\mathfrak d_K(b_n).
$$

$P_n$ 是小素数正 Smith 质量，$G_n$ 是原两行列式的大素数共同理想；不将前者换成小素数 gcd。$n$ 充分大时 $T_n$ 覆盖所有显示分母；$G_n$ 要求 $\Gamma_n\ne0$，在原关系假设下由已有 Gram 正定性保证。

[全部中央进位带定理](saturated-carry-20261018/LOCAL_SMITH_ZH.md)把首个素数带升级为实际左归一化矩阵的完整负谱。对奇数好素数 $p>2w$、$p^2>2(d+w)$，若 $(p+1)/2\le d\bmod p\le p-w$，则 $\mathscr A_d$ 的全部负指数恰为 $-2:w^2$、$-1:2w(d-w)$，其余非负。在所有有限处有投影格上界

$$
E_{-,\mathfrak P}(\mathscr A_d)\le2d\sum_{j=d}^{d+w-1}v_{\mathfrak P}\binom{2j}{j}.
$$

端点例外素数均整除 $\prod_{j=1}^{w-1}(d+j)\prod_{j=1}^{2w-2}(2d+j)$。完整求和计入小素数、分歧与固定坏集，得到全阶定理

$$
E_-(d)=4rw\log2\,d^2+O_{K,W}(d^{3/2}\log d).
$$

证明不需要素数定理。原核心稿的首带下界仍成立，但不再是最强已知责任。令 $H_{\mathrm{small},n}$ 为原商在 $p\le T_n$ 的真实分母对数，$I(W_\sigma)$ 为已有[末列证书 §9](parity-denominator-20261004/CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md)的双弧正弦平均。其 $O(d)$ 实主项属于继承输入；组合得到同一原商的精确账本

$$
H_{\mathrm{fin},n}+P_n+G_n-H_{\mathrm{small},n}
=\kappa_Wd_n^2+O_{K,W}(d_n^{3/2}\log d_n),\qquad
\kappa_W=4rw\log2+\sum_\sigma I(W_\sigma).
$$

全 N12 方向规范 $S=S_0+4QD$ 满足 $r=2,w=8,d_n=12n+7$，两嵌入 $DS\ge Q/4$、可能关系 $Q\ge3$，所以

$$
H_{\mathrm{fin},n}+P_n+G_n\ge
[9216\log2+288\log(Q/4)]n^2+o_q(n^2).
$$

若同一子列达到 $H_{\mathrm{fin},n_j}\le(\mathscr C_{12}-\eta)n_j^2$、$\eta>0$，则必须支付

$$
P_{n_j}+G_{n_j}\ge[9216\log2+288\log(3/4)-\mathscr C_{12}+\eta]n_j^2+o_q(n_j^2).
$$

必要补偿系数约为 $6274.166462077529+\eta$，提高了原先约 $4494.122046$ 的首带必要值；仍未证明足量实际抵扣。旧 $q=(1,-2),S=S_0+3D$ 模型另有严格实平均区间，给 $144\kappa_W\in[6798.719015461160705161,6798.719015461160707123]$，不与全方向规范混用。

[固定内容分析](saturated-carry-20261018/LOCAL_SMITH_ZH.md)给 $P_n(cW)-P_n(W)=rd_n^2\log c+O(d_n\log d_n)$，真实商仅乘 $c^{2n+1}$。当前全 N12 规范中 $q=(1,-3)$ 已有 $W=2W'$，所以未经内容处理的统一 $P_n=O_q(n\log n)$ 不成立；不声称该方向实际存在关系。每处本原 W 的正、负指数个数各至多 $2wd-w^2$，该个数界不提供长度界。

[任意固定截断比例](saturated-carry-20261018/ANALYTIC_RESIZING_ZH.md)允许 $d=\tau n+O(1)$，补齐高次源投影的二项式清整、同一新商的全部有限处和其他嵌入费用。对实际源 $\deg D\ge2$，现有固定列清整加逐列 Chebyshev/Hadamard 证书对全部固定 $\tau>0$ 和合法椭圆参数仍有严格正预算，即使删去全部边界和源列清整费用。此结论只限制所写证书，不是实际分母下界，也不排除新的共同理想或更强解析机制。

[实际边界共同理想](saturated-carry-20261018/BOUNDARY_VISIBILITY_ZH.md)把每处共同赋值准确写为 $u+o+\min(w,z)$，其中公共行因子对应 u，可见极点长度为 w，标量局部零点长度为 z。公共行饱和已包含于原约消，不能重复抵扣；实际亏秩及边界判据仍须全阶控制。完整定理、精确验证及尚未证明的充分净抵扣量见[本次研究补充](saturated-carry-20261018/REPORT_ZH.md)。

### 固定内部最优性、完整原边界与新 Jacobi 商

[持续推进的完整证明与证据](saturated-edge-jacobi-20261018/REPORT_ZH.md)在上述精确账本之后继续处理真正的抵扣。固定内部的任意整行列清整至少支付全负 Smith 质量，原尾列因子已达到该二次主项；仅进一步饱和不会产生新的二次节省。原源 $F=M_S(RB)$ 直接保证的联合不可见部分可在所有素数幂层压缩到至多 $2\deg D\deg S$ 个变量，其大素数总 Fitting 长度为 $O(d\log d)$，不等于全部 G 的上界。

原完整边界在局部单位方向消去后仍带真实剩项；素数幂反射和低阶支撑相同不能代替正 Smith 长度与标量赋值。N12 的现行 q=(1,-2)、S=S0+12D、n=2 处，p=47 两素理想的原商分母赋值均精确为2，而内部正质量为0。半周期修正另保持原关系的准确倍数与注入性，须重新收费新 D、S、原域和实际共轭。

[交叉形和新坐标 Jacobi 族](saturated-edge-jacobi-20261018/CROSS_AND_COORDINATE_JACOBI_ZH.md)给完整的新辅助数。新坐标使用 $u=1-xy,v=(1-x)/(1-xy)$，移动余式 $R_{b,m}$ 保留固定原周期，内部乘 x 即可使参考成为整逆的张量 Jacobi。N12 的 c=1 固定乘法宽度为9／1，行列共享 LCM、真整源列及内部整数范数在指定旧权模型中合计上界约226.961314；[完整边界形状](saturated-edge-jacobi-20261018/BOUNDARY_DETERMINANT_ZH.md)使同商指定率为约5.683850。当前完整证书仍不闭合；实际分母估计、足量共同理想及一般方向的最终反证均未得到。

<a id="saturated-complete-ledger"></a>

### 固定原实例的真正共同理想与全部有限处账本

[精确共同理想与小素数表 §§4–5](core-arithmetic-20261005/REPORT_READABLE_ZH.md#actual-common-ideal)补齐对称190维、反对称171维内部行列式及完整分子。对整元素 $x=A+B\sqrt3,y=C+E\sqrt3$，横拼两个乘法矩阵的最大子式给

$$
N(x,y)=\gcd(|A^2-3B^2|,|C^2-3E^2|,|AE-BC|,|AC-3BE|).
$$

这是真正的共同理想范数，不是一般的 $\gcd(Nx,Ny)$。在 $p>45$，原整数化和换基的因子均为单位，两分块及原完整 $(\Gamma,\Delta)$ 的共同理想部分恰为1；全部内部新素理想存活到最终分母，费用对数14585.207899741081，未分解巨整数。反对称内部在这些地方亏秩恰1、边界耦合非零，对称亏秩至多2；[既有边界阶 Smith 引理](parity-denominator-20261004/BORDER_DETERMINANT_IDEAL_CANCELLATION_ZH.md)只保留最后 $s$ 个因子，在该实例这些地方没有额外削费。

全部14个 $p\le45$ 用722维限制标量矩阵，精度 $2\lfloor\log_p45\rfloor$ 精确确定负层，包括分裂、惰性及分歧处；正质量由真实 determinant 范数赋值恢复，不用有限精度猜高正层。结果为

$$
P_{\le45}=\log(2^{70}5^{12}11\cdot13^7\cdot23^4)
\approx100.7280752271511,\qquad G_{>45}=0.
$$

全部有限处的 $E_+-E_-=\log|N\det\mathscr A_d|$ 已按整数乘积恒等式验收。原矩阵的两层 $p=37$ 两分支、原解1102个整数方程、12个模素数 determinant 交叉检查及完整缺陷秩均已本机重放；两内部 determinant 的全量精确重算范围见[接入记录](../../history/docs/core-arithmetic-intake-2026-10-05.md)。该表仅属原固定 $n=1$，不将 $G_{>45}=0$ 或小素数质量外推到所有阶，也不把渐近常数删去低阶项套给 $n=1$。

<a id="saturated-compression-defect"></a>

### 压缩乘法不能免费消去公共多项式

[截断缺陷定理 §6](core-arithmetic-20261005/REPORT_READABLE_ZH.md#compression-defect)令 $V_d$ 为完整矩形多项式空间、$P_d$ 为标准 $L^2$ 正交投影、$Q_d=I-P_d$、$M_F=P_d\mu_F|_{V_d}$。真实左归一化满足

$$
M_{DS}=M_SM_D+E_d,\qquad E_d=P_d\mu_SQ_d\mu_D|_{V_d}.
$$

原交叉列为 $M_Sf$，实际方程是 $(M_SM_D+E_d)x=M_Sf$，不能改成 $M_Dx=f$；使用 $M_S^{-1}$ 仍须付其全部算术成本。若 $\deg D=\deg S=a,d\ge a$，则

$$
\max(0,2ad-3a^2)\le\operatorname{rank}E_d\le2ad-a^2.
$$

全 N12 规范及旧固定模型都有 $a=4,d=12n+7$，对每个 $n\ge1$ 得 $96n+8\le\operatorname{rank}E_{d_n}\le96n+40$。原 $n=1$ 在合法模1009分支得秩136，等于特征零上界；225个内部输入列为零，其余136个方向活跃。该结果排除把整个缺陷当作秩不超过原边界 $2n+1$ 的修正，不排除更大空间或其他结构；秩本身不提供共同理想大小或分母增长下界。

<a id="strip-compression"></a>

### 同一辅助数的全阶条带压缩

[条带稿 §§2–3](strip-reduction-20261005/REPORT_READABLE_ZH.md#polynomial-strip)固定原 $W=DS$、$Z=RS$、$V_d$ 与 $M_W=P_d\mu_W|_{V_d}$，$w=\deg W$、$d\ge w$。沿指数差作一变量除法，得到

$$
f=WQ_Wf+R_Wf,\qquad Q_Wf\in V_{d-w},\qquad
R_Wf\in N_{d,w},\quad
N_{d,w}=\operatorname{span}\{x^iy^j:\min(i,j)<w\}.
$$

未知量的上边缘条带 $U_{d,w}$ 由 $\max(i,j)\ge d-w$ 的单项式组成；它与余式条带是不同坐标空间，维数均为 $k=2wd-w^2$。本文将报告中的条带矩阵 $C_d,X_d$ 记为 $\mathcal C_d,\mathcal X_d$。由于 $WV_{d-w}\subset V_d$，这些被消去的列没有投影截断，完整实际变换为

$$
\begin{pmatrix}Q_W\\R_W\end{pmatrix}
M_W\begin{pmatrix}\iota_{V_{d-w}}&\iota_{U_{d,w}}\end{pmatrix}
=\begin{pmatrix}I&\mathcal X_d\\0&\mathcal C_d\end{pmatrix}.
$$

在原 $d>Mn+\deg Z$ 下，交叉右端 $F=ZB$ 属于 $V_d$；$\deg Z<w$ 又使 $Q_WF=0$、$R_WF=F$。所以原完整方程等价于 $\mathcal C_dx_1=F$、$x_0=-\mathcal X_dx_1$。边界块保持，低次数解对交叉行的贡献完整进入重构。该消元与上一节的非零截断缺陷相容，没有假定一般压缩乘法可交换。

<a id="strip-integer-row-replacement"></a>

### 仅替换原边界数量的整数行

[整数化与源主元 §§3–4](strip-reduction-20261005/REPORT_READABLE_ZH.md#row-replacement)保留原 $L$，用固定首系数素数支撑的整数 $\delta$ 清多项式除法分母，$E=L\delta$。原源列在互异指数差的最高次单项式行上有 $F_I=\beta I_s$，$\beta$ 为 $RS$ 的首系数。这给出实际 $k$ 阶整数矩阵 $A_*,B_*$，前 $k-s$ 行逐项相同，仅末 $s$ 行不同，并严格满足

$$
b_n=\left(-\frac{\beta}{L}\right)^s\frac{\det B_*}{\det A_*},\qquad
\mathfrak d_K(b_n)
=(L^s\det A_*)\bigl(L^s\det A_*,(-\beta)^s\det B_*\bigr)^{-1}.
$$

负号、$L^s$、$\beta^s$ 与 $\delta$ 在两张矩阵内的费用均保留。对 cutoff 外且避开固定首系数及源系数坏集的素理想，局部整可逆变换严格保持原 $(\Gamma_n,\Delta_n)$ 的共同理想；小素数继续由上述完整理想公式收费。这是原 gcd 问题的整数表示，没有制造有利共同因子。

N12 原截断 $d=12n+7,w=8,s=2n+1$ 给 $k=192n+48$；交换对称两块的尺寸为 $96n+28$、$96n+20$，替换行数分别为 $n+1$、$n$，原完整商的 $4^{-n}$ 因子保持。固定旧 $n=1$ 将190／171维内部压缩到124／116维；1102个条带／重构整数等式和另外1102个原矩阵等式均已本机验收，八份新整数数据全部复算一致。新矩阵的 determinant 整数对由全阶身份和上一轮全量验收的原det恢复，再以48项直接模素数检查核对，没有重新独立做新矩阵的完整 Bareiss 消元。原完整数、6467位分母范数及 cutoff45外费用均不变。

<a id="strip-finite-crt"></a>

### 有限矩形 CRT 的角落约束与坐标费用

[CRT 稿 §5](strip-reduction-20261005/REPORT_READABLE_ZH.md#finite-crt)要求 $RS\equiv\lambda\pmod D$、$\lambda\ne0$，从而 $D,S$ 互素。令 $a=\deg D,b=\deg S$，对 $d\ge a+b$ 有自然单射

$$
\mathcal Q_d(DS)\longrightarrow\mathcal Q_d(D)\oplus\mathcal Q_d(S),
\qquad \mathcal Q_d(P)=V_d/P(xy)V_{d-\deg P},
\qquad \dim\operatorname{coker}=2ab.
$$

沿指数差，长度至少 $a+b$ 的对角线使用同一个固定一变量 CRT；较短的有限角落保留原坐标。由此形成方形坐标变换，条目及逆来自固定有限目录，

$$
\det T_d=\pm(\det T_{\rm CRT})^{2(d-a-b)+1}.
$$

该坐标变化仅有固定素数支撑，所有附加高度与分母对数费用为 $O_{K,q}(d)$；原条带矩阵的费用继续保留。N12 有 $a=b=4$、32个相容条件；$\det T_{\rm CRT}=\lambda^2/c^4$，坏素数支撑来自固定 $\lambda c$。旧 $c=3,\lambda=24$ 实际det为 $64/9$，矩阵及逆的分母仅含2、3。

实际源的两个分量严格为 $RSB\bmod D=\lambda B$、$RSB\bmod S=0$；全部 $S$ 方程和32个角落约束继续保留，内部算子仍有真实截断与耦合。再对这些方程求核或作 Schur 消元，须另付完整新分母。固定实例的124→70+70及116→66+66单射、源身份与实际复合秩已复算，余维各16；全阶单射性仍来自正文证明。后续任务是同一原辅助数的充分共同理想约消，接入[原预算接口](../../docs/research-main-direction-action.md#saturated-fusion-interface)。

<a id="kernel-lattice-boundary"></a>

### 公共行核格与边界行列式理想：所有有限处保持原商

[核格定理 §§2–4](kernel-lattice-20261005/REPORT_READABLE_ZH.md#kernel-theorem)取原整数矩阵对 $A_*=(C;R_A)$、$B_*=(C;R_B)$，$C$ 为公共的前 $k-s$ 行。核格 $\mathcal L=\ker(C:\mathcal O_K^k\to\mathcal O_K^{k-s})$ 饱和且秩为 $s$；若 $\mathcal S$ 为 $C$ 行模的饱和，则准确关系为 $(\mathcal O_K^k)^*/\mathcal S\simeq\mathcal L^*$。一般 Dedekind 域只保证局部自由，须使用局部基或伪基，不能自动假定全局自由。

令 $\mathfrak i(C)$ 为公共行最大子式理想，$\mathfrak a_A,\mathfrak a_B$ 为 $R_A(\mathcal L),R_B(\mathcal L)$ 的行列式理想。提交正文逐处补核基为整可逆列变换，给出

$$
(\det A_*)=\mathfrak i(C)\mathfrak a_A,\qquad
(\det B_*)=\mathfrak i(C)\mathfrak a_B,\qquad
(\det A_*,\det B_*)=\mathfrak i(C)(\mathfrak a_A+\mathfrak a_B).
$$

保持原 $b=(-\beta/L_0)^s\det B_*/\det A_*$，真实分母恰为

$$
\mathfrak d_K(b)=(L_0^s)\mathfrak a_A
\big((L_0^s)\mathfrak a_A+((-\beta)^s)\mathfrak a_B\big)^{-1}.
$$

这里 $L_0$ 是前轮整数化参数。域上任意核基 $N$ 给 $\det B_*/\det A_*=\det(R_BN)/\det(R_AN)$；它本身没有整性或高度上界。公共行因子已包含在原完整共同理想中，只能扣一次。

固定旧 $n=1,d=19,q=(1,-2),S=S_0+3D$ 的公共行尺寸为115×116、122×124，核秩为1、2。12／26个最大子式 gcd=1 精确证书验收饱和整数核；$\sqrt3$ 的整数作用平方为 $3I$；两向整生成式验收真正的 $\mathbb Z[\sqrt3]$ 基。单位换基的行列式范数绝对值为1，实际边界矩阵为1×1／2×2。完整 K 标量交叉相乘与所有有限处分母均通过，原完整商仍为 $b_+b_-/4$。公共行理想范数由上述身份与已验收原 determinant 恢复，没有穷举公共行全部最大子式。

两个公共行理想及剩余边界共同理想范数都完全支持于 $p\le45$，原大素数费用仍为6908.288293683455、7676.919606057626，总14585.207899741081。完整分母未改善；该固定结论不证明全阶互素或所有无限子列失败。

[固定坐标高度证书 §5](kernel-lattice-20261005/REPORT_READABLE_ZH.md#height)在原条带整数系数坐标中，以完整 Gram 行列式和 Hadamard 不等式给

$$
\operatorname{covol}(\mathcal L)^2\le(20k^2)^sH^{4s}.
$$

整数比较严格给反对称／对称核的任意整基至少1509／843位系数，交付约化基为1510／844位。该结论不外推全阶增长，也不对任意环境坐标变化声称不变；换基及逆的实际费用仍须计算。

<a id="kernel-block-transfer"></a>

### 原内部的精确块递推与增长的末端矩阵

[递推推导 §6](kernel-lattice-20261005/REPORT_READABLE_ZH.md#transfer)使用 shifted Legendre 基。$K_a^{(d)}$ 是无限 Jacobi 乘法矩阵 $J^a$ 的前 $d$ 阶块，计算前 $d+w$ 层已足够；不能用 $J_d^a$ 代替它，因为路径可以越过截断再返回。原内部左归一化矩阵与最外块（$0\le i<d-w$）为

$$
\mathcal M_d=\sum_{a=0}^wW_aK_a^{(d)}\otimes K_a^{(d)},\qquad
M_{i,i+w}=W_w\theta_iK_w^{(d)},\qquad
\theta_i=\prod_{j=i+1}^{i+w}\frac{j}{2(2j+1)}.
$$

Cauchy 行列式给

$$
\det K_w^{(d)}=\prod_{i,j=0}^{d-1}\frac{i+j+1}{i+j+w+1}.
$$

故推进主元及其逆的坏素数只在 $p\le2d+w-1$ 或固定首系数 $W_w$ 的支持内。前 $d-w$ 个块行从最初 $w$ 个 $d$ 维块推进，末 $w$ 个块行形成 $wd$ 阶条件 $\mathcal E_d$（区别于上文压缩缺陷的 $E_d$），并严格满足

$$
\det\mathcal M_d=(-1)^{w(d-w)d^2}
\left[\prod_{i=0}^{d-w-1}\det(W_w\theta_iK_w^{(d)})\right]\det\mathcal E_d.
$$

齐次初值映射 $U_d$、初值为零的特解 $u^p$ 和末端右端 $r_d$ 保持同一个完整 Schur 商：

$$
b=\det\left(A_B-Vu^p-(VU_d)\mathcal E_d^{-1}r_d\right).
$$

它也可写为 $wd+s$ 阶带边界矩阵除以 $wd$ 阶末端矩阵的 determinant 比。范围外整可逆推进保持原真实共同理想，大素数费用集中到末端 determinant，所有小素数仍须收费。N12 的 $w=8,d=12n+7$ 给 $wd=96n+56$，状态至多 $2wd$；块阶数固定而块大小增长，不能据此声称最终分母对数为 $O(n)$。

[本机证书核验](../../history/docs/kernel-lattice-intake-2026-10-05.md)默认验收交付 HNF、整基与约化证书，未从零生成全部基。1009、1069的两个平方根分支各核对3249个投影条目、361→152维 determinant 身份及1083个原源解坐标。未重构 K 上152维全部有理条目；模素数数据不是末端矩阵的完整分母测量。全阶充分共同理想估计仍开放。

## 其他已审计的迁移接口

无限阶续推稿还证明：原始尾项递推在无限多个移动素数处有不可消去的极项，故不能用固定有限局部化中的有限种子 Laurent 表示覆盖整个序列；自然镜像对数伴随及指定周期加权指数级数也有显式坏系数和公分母增长下界。这些结论只限制报告定义的接法。它们没有证明个别子式、子列或不同递推无法额外约消，更没有给出原 BLOCKER 的分母下界。

