# 算法整合推进：原域 Bézout 正则化、共同理想与多层 Smith

日期：2026-09-30。冻结输入：`b698cfa1cf68de0f7ae27d200df00d46eaccab00`（#026）。

**Milnor 猜想 B、原 Rodrigues BLOCKER、本文新族的无限阶净预算均未证明。** 本文给出可逐项核对的全阶结构命题及其证明，并提交精确验证器。全阶推导、有限回归测试与独立同行审定是三种不同的证据；本文不主张这些通用代数工具的文献首创性。

本轮整合的输入是既有二维 Mellin 矩、整可逆双曲线基、实圆分整基与分母理想算法，以及带边框报告的两层 Smith 消元。新的输出包括：一般偶分母的原域正正则化；无需形成商的共同理想成本；内部 Smith 因子的边界保留界；二维首极点层的一维 Hankel 分解；完整 Rodrigues 分子—归一化的任意精度局部算法。

## 1. 固定对象和逻辑边界

固定偶数 $M=2h\ge4$，$r=\varphi(M)/2$，$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$，以及固定非零整数方向 $q=(q_a)_{a\in I_M}$。沿用主稿的 $u_k,U_q(k),\xi_q,Q=\sum_a|q_a|$，令

$$
P_q(t)=\sum_{v=1}^{h-1}U_q(v)t^{v-1},\qquad
G_q(t)=\frac{P_q(t)}{1+t^h},\qquad
\xi_q=\int_0^1\!\int_0^1G_q(xy)\,dx\,dy.
$$

每个嵌入的周期重新定义为 $\xi_\sigma=\sum_{k\ge1}\sigma U_q(k)/k^2$。仅指定实嵌入反设 $\xi_q=0$；不把这一关系传播到其他嵌入。实现采用 $1,\vartheta,\ldots,\vartheta^{r-1}$，其中 $\vartheta=\zeta_M+\zeta_M^{-1}$，这是最大实圆分域的整基。换成其他数域时必须提供真正整基，不能无条件复用幂基的理想公式。

第 2—5 节构造新的二维族，其解析界重新建立。第 6 节始终使用 MAIN 中原来的 Rodrigues 完整有限和，两者的误差与分母不交叉使用。

## 2. 原数域内、保持唯一目标周期的正则化

### 命题 2.1：一般偶分母的 Bézout 构造

约分写成 $G_q=R/D$，其中 $D$ 首一。记 $s_q=|\{a:q_a\ne0\}|$。则存在显式 $Z,S\in\mathcal O_K[t]$ 和正整数 $\lambda$，满足

$$
Z=RS,\qquad Z\equiv\lambda\pmod D,\qquad
\sigma S(t)\ge1\quad(0\le t\le1,\ \sigma:K\hookrightarrow\mathbb R),
\qquad \deg Z\le4s_q-2.
$$

因此对所有实嵌入，$\sigma(ZG_q)=\sigma R^2\sigma S/\sigma D\ge0$，且在某个开区间严格为正；同时

$$
ZG_q=\lambda G_q+H,\qquad H\in\mathcal O_K[t].
$$

**证明。** 由正弦生成函数，若 $c_a=\zeta_M^a+\zeta_M^{-a}$，有

$$
G_q(t)=\sum_{a\in I_M}\frac{q_au_a}{1-c_at+t^2}.
$$

不同 $a$ 的极点互异；$q_a\ne0$ 时该项留有非零极点。故 $D=\prod_{q_a\ne0}(1-c_at+t^2)$，$\deg D=2s_q$，$D\mid1+t^h$，且 $R,D\in\mathcal O_K[t]$、$\deg R\le2s_q-2$、$(R,D)=1$。在任一实嵌入中，每个二次因子在 $[0,1]$ 上至少为相应角的正弦平方。原根角与 $\pi\mathbb Z$ 的距离至少 $2\pi/M$，而 $\sin(2\pi/M)\ge4/M$。因此

$$
\sigma D(t)\ge\delta:=(16/M^2)^{s_q}>0.
$$

用扩展 Euclid 算法取 $RS_0+DT_0=1$，$\deg S_0<\deg D$。选正整数 $\lambda$ 清掉 $S_0$ 的整基坐标分母，令 $S_1=\lambda S_0$。如果 $S_1(t)=\sum_j\sum_{i=0}^{r-1}c_{ij}\vartheta^it^j$，可取显式有理上界 $B=\sum_{ij}|c_{ij}|2^i$。取

$$
c=\left\lceil\frac{B+1}{\delta}\right\rceil,\qquad
S=S_1+cD,\qquad Z=RS.
$$

则所有实嵌入中 $S\ge c\delta-B\ge1$，且 $RS\equiv\lambda\pmod D$。首一多项式除法保证 $(Z-\lambda)/D$ 仍在 $\mathcal O_K[t]$，故 $H=R(Z-\lambda)/D$ 整。次数界直接来自 $\deg R\le2s_q-2$、$\deg S\le2s_q$。证毕。

此命题覆盖每个固定偶分母和每个固定非零整数方向，完全在原数域 $K$ 内执行；不需要符号变化点的扩域。它不承诺正则化高度小。$c,\lambda$ 及 $Z$ 的全部嵌入高度必须计入后续证书。

例如 $M=8,q=(1,-2)$ 的精确输出为

$$
R=-1+3\sqrt2t-t^2,\quad D=1+t^4,\quad
\lambda=16,\quad c=144,\quad
S=145-t^2-3\sqrt2t^3+144t^4,\quad Z=RS.
$$

### 命题 2.2：滤波后保持同一周期

令 $p_0(x)=x^2(1-x)^2(1-2x)^2$，$F_m(t)=Z(t)p_0(t^h)^m$。因为 $D\mid1+t^h$，有

$$
F_mG_q=\lambda_mG_q+H_m,\qquad
\lambda_m=\lambda36^m,\quad H_m\in\mathcal O_K[t].
$$

**证明。** 模 $D$ 时 $t^h=-1$，$p_0(t^h)=36$，所以 $F_m\equiv\lambda36^m$。再次使用首一除法即可。证毕。

任意正则化多项式通常会引入其他周期；这里的同余恰好保留唯一原周期。把密度直接平方而不检查这一同余，不能得到本结论。

## 3. 新二维矩阵、非零性及自己的解析证书

写 $H_m(t)=\sum_jh_jt^j$。对 $u,v$ 为 $M$ 的非负整数倍，定义 $S_\ell(u)=\sum_{k=1}^uU_q(k)/k^\ell$。原密度的二维矩满足

$$
J_{u,u}=\xi_q-S_2(u),\qquad
J_{u,v}=\frac{S_1(v)-S_1(u)}{v-u}\quad(u\ne v).
$$

这由几何级数积分、部分分式及 $U_q(k+M)=U_q(k)$ 得出；非对角的 weight-one 周期相消。新矩为

$$
\int_0^1\!\int_0^1x^uy^v F_m(xy)G_q(xy)\,dx\,dy
=\lambda_mJ_{u,v}+\sum_j\frac{h_j}{(j+u+1)(j+v+1)}.
$$

对 $0\le i,j,k,l\le n$ 取 $(u,v)=(M(i+k),M(j+l))$，得到大小 $N=(n+1)^2$ 的矩阵 $A^0$ 与有限代数行列式 $\Gamma=\det A^0$；真实 Gram 矩阵是 $A^0+\lambda_m\xi_q E$，$E_{ij,kl}=1_{i+k=j+l}$。

**命题 3.1。** 对所有固定 $M,q,n\ge1,m\ge0$，$\operatorname{rank}E=2n+1=:s$。在指定关系 $\xi_q=0$ 下，$\Gamma>0$。在旧整可逆基

$$
1,X,\ldots,X^n,Y,\ldots,Y^n;\quad
(XY-1)X^iY^j\ (0\le i,j<n),\qquad X=x^M,Y=y^M
$$

中，全部周期位于 $s$ 阶边界块。$t_0=n^2$ 阶内部块的行列式 $\Delta$ 在所有实嵌入均严格为正，不依赖关系假设。

**证明。** 指标差 $i-j$ 有 $2n+1$ 个值；$E$ 通过这些差的指示矩阵和反序置换矩阵分解，后者可逆。双曲线基的内部向量处于其核，基变换行列式为 $\pm1$。命题 2.1 的密度非负且在开集上严格为正，任何非零二元多项式都不能在该开集恒为零。因此关系下的完整 Gram 以及无条件的内部 Gram 正定。证毕。

内部块有精确多项式表示。令

$$
W(t)=(t^M-1)^2F_m(t)R(t)/D(t)=\sum_{a=0}^d w_at^a\in\mathcal O_K[t].
$$

因 $D\mid t^M-1$，该式确为整系数多项式。内部块元素为

$$
D_{ij,kl}^{\rm int}
=\sum_{a=0}^d\frac{w_a}{(a+1+M(i+k))(a+1+M(j+l))},\qquad0\le i,j,k,l<n.
$$

### 全嵌入有理上界

取 $Z_*=\sum_{a,i}|z_{ia}|2^i$，即 $Z$ 的系数整基高度上界。令 $a_0=1,a_1=3,a_{n+1}=6a_n-a_{n-1}$，并设

$$
c_m=MQZ_*108^{-m},\qquad e_m=MQ\lambda36^m a_n^4,\qquad
f_n=\frac{\lceil\sqrt{N^N}\rceil}{2^{4n^2(n+1)}}.
$$

则同一新族的有理证书可以取

$$
\mathcal B=f_nc_m^N,\qquad
\mathcal C=f_n\sum_{j=0}^{s}\binom Nj c_m^{N-j}e_m^j.
$$

关系嵌入中 $|\Gamma|\le\mathcal B$，全部嵌入中 $|\sigma\Gamma|\le\mathcal C$。

**证明。** $\int\!\int|G_q|\le\sum_khQ/k^2<MQ$；滤波后真实矩的绝对质量不超过 $c_m$。换到 $T_i(2X-1)T_j(2Y-1)$ 基，基函数在正方形上绝对值至多一，系数绝对值和至多 $a_n^2$；周期残差矩阵元素绝对值至多 $e_m$，秩不超过 $s$。展开行列式时超过 $s$ 个残差列的项为零，Hadamard 不等式给上述和。每个单变量 Chebyshev 基的首项系数乘积为 $2^{n^2}$，二元基的 Gram 行列式缩放为 $2^{4n^2(n+1)}$。以整数上界代替 $\sqrt{N^N}$ 使证书完全有理。证毕。

$Z_*\ge\lambda$ 也成立：在 $D$ 任一单位圆根处 $Z=\lambda$，三角不等式给该界。代码使用实际 $\lambda$ 支付周期残差，未将其粗略替换成较大的 $Z_*$。这些界属于新族，不借用原 Rodrigues 的 $4096^{-m}$ 余项。

## 4. 共同分式理想与内部 Smith 因子的保留

### 命题 4.1：精确的共同理想成本

对任意数域 $L$ 的非零 $\gamma,\delta$，令 $I=\gamma\mathcal O_L+\delta\mathcal O_L$ 为共同分式理想。则

$$
\boxed{\frac{N\mathfrak d_L(\gamma/\delta)}{|N_{L/\mathbb Q}\delta|}=\frac1{NI}.}
$$

**证明。** 在素理想 $\mathfrak p$ 处写 $a=v_{\mathfrak p}\gamma,b=v_{\mathfrak p}\delta$。左侧指数为 $\max(0,b-a)-b=-\min(a,b)$，恰为右侧指数。逐处相乘即得。证毕。

因此原二维归一化证书可直接写为 $\mathcal B\mathcal C^{r-1}/N(\Gamma,\Delta)$。这避免显式求商和分解 $\Delta$ 的巨大分子；它是等价恒等式，本身没有产生额外收益。

若正整数 $D_0$ 同时清掉 $\gamma,\delta$ 的整基坐标分母，横拼整基乘法矩阵 $[M(D_0\gamma)\ M(D_0\delta)]$。其列格的 HNF 指数 $g$ 正是 $N(D_0\gamma,D_0\delta)$，所以成本为 $D_0^{[L:\mathbb Q]}/g$。分裂、惰性、分歧素数全部自动计入。

不能用有理范数的 gcd 代替理想和。例如在 $\mathbb Q(\sqrt2)$ 中，$3+\sqrt2$ 与 $3-\sqrt2$ 的范数同为 $7$，但生成的共同理想是单位理想，正确成本为 $1$。

### 命题 4.2：边界只能移除至多边界维数个局部内部因子

设局部 DVR 上的整矩阵 $\widehat A$ 按 $s+t_0$ 分块，内部块 $\widehat D$ 有 Smith 赋值 $0\le\alpha_1\le\cdots\le\alpha_{t_0}$。则

$$
v(\det\widehat A)\ge\sum_{j=1}^{\max(0,t_0-s)}\alpha_j.
$$

**证明。** 沿边界的前 $s$ 行展开，再沿剩余行中来自边界列的部分展开，每项包含内部块的一个至少 $t_0-s$ 阶子式。任意 $k$ 阶子式都被前 $k$ 个 Smith 因子的乘积整除。其余因子整，求和不会降低共同赋值。证毕。

同一右侧也不超过 $v(\det\widehat D)$。若 $p^\ell A^0$ 在所有 $p$ 上方素理想处整，$\widehat D=p^\ell D^{\rm int}$，则

$$
(\det\widehat A,p^{\ell s}\det\widehat D)
=p^{\ell N}(\Gamma,\Delta).
$$

因此内部较小的 $t_0-s=n^2-2n-1$ 个局部 Smith 因子给共同理想的可用下界；只有 $n\ge3$ 时这一计数才可能非空。不能只看 $\det\widehat D$ 的总赋值。

实现还给无需素理想分解的较弱统一界。取 $r t_0$ 阶有理整基正则表示的 $p$-Smith 赋值 $\nu_1\le\cdots\le\nu_{rt_0}$，则共同**整理想范数**的 $p$ 赋值至少为最小 $r\max(0,t_0-s)$ 个 $\nu_i$ 之和。理由是：在每个局部分支上选前 $t_0-s$ 个 $\alpha_j$，乘法正则表示产生合计 $r(t_0-s)$ 个有理 Smith 因子，其赋值和是各分支剩余次数加权之和；全体中最小的同样数量不会更大。分歧分支的乘法因子同样满足这一计数。将 $\nu_i$ 截断在给定精度只会进一步减小下界。

若记这个截断下界为 $L_p$，则新族的有效成本满足 $v_p(1/N(\Gamma,\Delta))\le r\ell N-L_p$。这是逐处结构界，未证明其求和能击败解析预算。$\begin{pmatrix}0&1\\1&p^a\end{pmatrix}$ 的完整行列式为 $-1$，而内部块为 $p^a$，直观说明“大内部行列式因子”不保证收益。

## 5. 二维首极点层精确拆成一维 Hankel 块

### 命题 5.1：单移动极点区间的分解

沿用第 3 节的 $W=\sum_{a=0}^d w_at^a$，令 $T=d+1+2M(n-1)$。若素数 $p$ 满足

$$
2p>T,\qquad p>2M(n-1),
$$

则

$$
p^2D_{ij,kl}^{\rm int}\equiv
w_{p-1-M(i+k)}\,1_{i+k=j+l}\pmod p,
$$

下标越界的系数视为零。在整基正则表示中，该矩阵的模 $p$ 秩等于

$$
\operatorname{rank}H_0+2\sum_{d_0=1}^{n-1}\operatorname{rank}H_{d_0},\qquad
(H_{d_0})_{ab}=w_{p-1-M(d_0+a+b)},\quad0\le a,b<n-d_0.
$$

**证明。** 所有分母整数都小于 $2p$。乘以 $p^2$ 后模 $p$ 只有两个分母同时等于 $p$ 的项存活。其差为 $M(i+k-j-l)$，绝对值小于 $p$，故同时整除只能在 $i+k=j+l$ 时发生。按行指标差 $i-j$、相反的列指标差分组，即得到上述 Hankel 块；差为零的块出现一次，正负差的块各出现一次。证毕。

这把单层稠密消元的维数从 $rn^2$ 拆成大小 $rn,r(n-1),\ldots,r$ 的块。按普通立方消元计数，运算量从 $O(r^3n^6)$ 降到 $O(r^3n^4)$。这是算法操作数的比较，未提供墙钟性能基准。

**仅首层可如此分解。** 模 $p^2$ 及以上，首层为零的跨块项会通过 Schur 补贡献下一层；不能逐块独立提升后相加。验证器使用完整多层消元作为高精度判据，保留这一限制。

## 6. 原 Rodrigues 的完整分子—归一化局部算法

本节没有改变 MAIN 的 $b_m(q)$。仍令

$$
a_j=\binom{3m}{j}\binom{4m+j}{3m},\quad A_m=\sum_ja_j,\quad
T=4hm+r,\quad W_k=\sum_{j:h(m+j)+r\ge k}a_j.
$$

固定素数 $p$，令 $e=\lfloor\log_pT\rfloor$、$a=v_p(A_m)$、$c=2e+a$。完整和给出局部整元 $B_{p,m}=p^{2e}A_mb_m$。对任意精度 $\ell$，有

$$
B_{p,m}\equiv\sum_{k=1}^{T}U_q(k)W_k\,
 p^{2(e-v_p(k))}\bigl(k/p^{v_p(k)}\bigr)^{-2}\pmod{p^\ell}.
$$

所有逆元的底数都是 $p$ 单位。这一式直接跟踪完整分子，包含求和约消和与归一化的重叠，不只跟踪 $A_m$。

### 命题 6.1：局部分母理想范数的精确恢复

令 $s_1,\ldots,s_r$ 是乘法矩阵 $M(B_{p,m})$ 的 $p$-Smith 赋值，则

$$
\boxed{v_pN\mathfrak d(b_m)=\sum_{i=1}^r\bigl(c-\min(c,s_i)\bigr).}
$$

**证明。** $A_m=p^a u$，$u\in\mathbb Z_p^\times$，所以 $b_m=B_{p,m}/(p^cu)$。单位 $u$ 不改变分母理想。分母理想是映射 $x\mapsto B_{p,m}x\bmod p^c$ 的核；在整基 Smith 坐标中其指数为 $p^{\sum_i\max(0,c-s_i)}$。证毕。

模 $p^c$ 已足以知道 $\min(c,s_i)$，不必求更高精度，也不必先分解圆分素理想。$c=0$ 时成本为零；矩阵在模 $p^c$ 下为零仅表示所有赋值至少为 $c$，不得登记为精确零代数数。

权重使用

$$
a_0=\binom{4m}{m},\qquad
\frac{a_{j+1}}{a_j}=\frac{(3m-j)(4m+j+1)}{(j+1)(m+j+1)}.
$$

每步剥离分子分母的 $p$ 次幂，分开更新整数赋值与单位部分，避免对非单位求逆。$v_pA_m$ 由精度 $1,2,4,\ldots$ 自适应提升取得；$A_m>0$ 保证过程终止。随后计算尾权重、整基分子和多层 Smith。

`smith_profile` 把旧两层算法推广到任意精度：在当前模数下消去单位主元，对完整 Schur 余块除以 $p$，进入下一层。零剩余类按精度封顶；保留跨块项。这是每个阶数、每个素数均有效的有限算法，**尚未构造成随 $m$ 变化的固定有限状态自动机**。更未证明移动素数的统一分布或高度估计。

全局分母复原必须计入所有 $p\le T$，以及 $A_m$ 的所有素因子，包括大于 $T$ 的素数。测试完整执行这一支持集；局部函数本身无需分解 $A_m$。

## 7. 实际复算范围与结果

环境：Python 3.13.5，SymPy 1.14.0；随机种子 20260930。代数、分母、矩阵、通过阈值判断均为精确算术；自然对数只作显示。冻结摘要为 `results.json`，完整整数记录可由 `--details` 重建，摘要保存各完整记录数组的 SHA-256。

| 检查 | 范围与结果 |
|---|---|
| 多层 Smith | 192 个随机整数矩阵与 SymPy 精确 SNF 一致；另有 2 个零矩阵/跨块退化回归 |
| 原域正则化 | 17 个偶分母、49 个非零方向配置；最高数域次数 8；检查精确 Bézout、整性与有理正性下界 |
| Rodrigues | 11 个偶分母、100 个完整配置，阶数 1—5；2,588 个素数处的完整分子及分母指数对拍，恢复全局真实分母理想范数 |
| 权重递推 | 2,088 个权重剩余类对照，含多个素数幂精度 |
| 高归一化层 | 额外 4 个配置，最高 $v_pA_m=5$、最高工作精度 $p^{17}$；完整分子也与有理 oracle 一致 |
| 旧二维共同理想 | 18 个原构造配置，与显式商的分母理想/范数完全一致；另有分裂素数范数 gcd 反例 |
| 新二维族 | 9 个分母、23 个配置；矩阵最高 25 阶，完整二维计算的数域次数最高 4；全部得到非零有限行列式 |
| 二维首层 | 335 个移动素数配置，元素级同余及 Hankel 秩分解全部一致 |
| 内部因子保留 | 30 个局部检查；7 个给出正的截断保留下界，全部不超过精确共同整理想赋值 |

高层例子：$M=16,m=37,p=3,q=(1,-2,3,-4)$，$v_3A_m=5$，工作精度 $3^{17}$，分子乘法矩阵的截断 Smith 赋值为 $(2,2,2,2)$，输出真实分母理想范数的 3-赋值为 $60$。

23 个新族净证书中，**0 个小于 1**。自然对数最小约为 $651.4486$，最大约为 $29749.6325$；当前显式高度和质量上界十分昂贵。不能据此声称新正则化提升了原有族的净预算，也不能从这些非已知关系方向推出无限阶失败。正的内部保留界仅说明该因子确实进入共同整理想，不表示所有有限处扣账后有正净收益。

## 8. 可直接继续的数学目标

新族的准确验收式是：对每个固定可能关系方向，沿同一无限子列证明

$$
\frac{\mathcal B_{n,m}\mathcal C_{n,m}^{r-1}}{N(\Gamma_{n,m},\Delta_{n,m})}\longrightarrow0.
$$

可将其写为 $W-G\to-\infty$，其中 $W=-\log N(\Gamma,\Delta)+r\log\mathcal C$、$G=\log(\mathcal C/\mathcal B)$。对非零 $\Gamma$，无条件范数下界给 $W\ge0$。原先共同衰减的教训仍适用。

下一项有效输入应控制内部**较小** Smith 因子的全阶分布，并与全部小素数、分歧素数及归一化成本联合求和。首极点 Hankel 化提供计算入口，不能越过更高层的耦合。Bézout 构造消除了扩域负担，但其高度仍需优化或证明可承担。

原 Rodrigues 的目标仍严格为 BLOCKER；第 6 节只把完整有限处估计变成了可精确计算的统一接口。尚缺对 $m\to\infty$、全部移动素数、同一固定 $q$ 的总成本估计。局部精度增加不能自动提供这一总量定理。

## 9. 来源、复用和审读范围

直接复用的仓库文件：

- `../2026-09-30-pascal-mellin/core.py`：实圆分整基、乘法矩阵、分母理想、双曲线基、解析界基础函数。Git blob `181f1486430594487b6a701b03030cbf928a2357`。
- `../2026-09-30-pascal-mellin/verify_mellin.py`：部分和、相位匹配矩、旧族对照。Git blob `0c708556df1c071070fd18d5f1bb6e3017a43d10`。
- `../2026-09-30-border-smith/verify.py` 的 `two_layers`：单位主元和完整 Schur 余块的思路，本文重新实现任意精度版本；未修改旧脚本。
- `../../../proof/MAIN.md`、`../../../proof/BLOCKER.md`：原 Rodrigues 对象和未证量词；本文保持二者原样。

外部查阅仅用于工具及边界核查：SymPy 官方 normalforms 文档（SNF/HNF 接口）；Rowland–Yassawi, *Automatic congruences for diagonals of rational functions*, arXiv:1310.8635v2（仅摘要与书目页）；Straub, *On congruence schemes for constant terms and their applications*, arXiv:2205.09902（仅摘要）。未审读这两篇全文，也未调用其定理来认定完整 Rodrigues 分子具有自动性。以上结构命题的论证均在本文展开。

本轮检查了文献索引与引用库入口；没有新增作为证明依赖的外部定理，因此不修改 `references.bib` 或扩大既有文献审读范围。旧原稿、冻结 JSON、MAIN、BLOCKER 均不覆盖。新材料只进入候选路线及自己的实验目录。
