# Lobachevsky 线路③：完整研究推导与验证说明

日期：2026-10-18。**未完成 Milnor 猜想 B 的证明。** 本文件完整收录本次得到的负 Smith 定理、分母账本、解析截断审查和实际边界共同理想证明。

研究提交：[9003d27](https://github.com/proffitteoy/Lobachevsky/commit/9003d27e50f3a8f611720066e0a3f2f0afbcdc92)。全部精确程序和冻结证据见[研究目录](https://github.com/proffitteoy/Lobachevsky/tree/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/saturated-carry-20261018)。

## 线路③研究补充：完整负 Smith 主项、边界约消与全参数证书限制

日期：2026-10-18。核查基线：`c1415b65b05e3f5e670587fd0ad5226419b377ad`。

**本次没有完成 Milnor 猜想 B 的无条件证明。** 本文完整证明的是饱和内部矩阵的全有限处负 Smith 质量主项，并将其接回原辅助数的精确分母账本；同时核查真正的边界共同理想和缩小内部空间的效果。尚缺的是足以使同一个非零辅助数通过整数范数判据的算术抵扣定理。本文没有把必要条件、有限计算或等价改写登记为猜想证明。

本次结果为本地数学推导，经并行交叉复核；不主张文献优先权，也不把内部复核称为外部同行审稿。

### 1. 结论、出处与准确范围

| 内容 | 本次处理 | 结论范围 |
|---|---|---|
| 全部中央进位带的完整负 Smith 谱 | 完整证明，附独立精确验算 | 固定任意合法原域与多项式权；所有满足显式条件的素理想 |
| 全有限处负质量主项 | 完整证明，计入全部小素数、分歧和端点 | 每个充分大整数阶，不依赖素数定理 |
| 双弧正弦实行列式主项 | 复核并使用仓库既有定理 | 原文末列证书 §9；不是本次新定理 |
| 精确算术账本与必要补偿系数 | 同一原商的组合推论 | 一般偶分母；N12 常数分别按规范核算 |
| 公共行因子、可见极点与标量零点 | 一般 DVR 恒等式及实际局部证书 | 不提供全阶共同理想质量下界 |
| 任意固定截断比例 | 新商的完整清整和解析审查 | 现有列清整与逐列 Chebyshev/Hadamard 证书对所有固定比例均不获胜 |
| Milnor 猜想 B | 未证明 | 一般 N 及 N12 的完整无关性均未由本次推出 |

详细证明按对象分为三份：[负 Smith 全证明](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/saturated-carry-20261018/LOCAL_SMITH_ZH.md)、[解析截断与源列清整](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/saturated-carry-20261018/ANALYTIC_RESIZING_ZH.md)、[实际边界共同理想](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/saturated-carry-20261018/BOUNDARY_VISIBILITY_ZH.md)。以下给出合并后的主要论证与最终验收式。

### 2. 保持原有理关系与原辅助数

沿用仓库 [MAIN §1](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/proof/MAIN.md) 的有理约化：奇数 N 的目标向量通过有理可逆矩阵约化到偶分母 M=2N；偶数情形取 M=N。该步骤需要有理可逆性，不能替换成任意代数系数可逆变换。

因此固定偶数 M≥4、原实圆分域

$$
K=\mathbb Q(\zeta_M+\zeta_M^{-1}),\qquad r=[K:\mathbb Q],
$$

以及固定非零整数方向 q。只在指定实嵌入反设原周期关系 $\xi_q=0$；其他嵌入的周期并未被假设为零。

采用原 Bézout 正则化

$$
G_q=R/D,\qquad RS\equiv\lambda\pmod D,
\qquad Z=RS,\quad W=DS,\quad \rho=R^2S/D.
$$

这里 R,D,S 在原整数环中，D 首一并整除 $t^M-1$，各实嵌入中的 D,S 在 [0,1] 严格正。实际源的 $\deg D=2s_q\ge2$。内部、边界取

$$
\frac{D(xy)}{R(xy)}K[x,y]_{\deg_x,\deg_y<d_n},\qquad
(1,x^M,\ldots,x^{Mn},y^M,\ldots,y^{Mn}),
$$

其中 $d_n=\max(Mn+\deg Z+1,w)$、$w=\deg W$、$s_n=2n+1$。令完整有限部分行列式为 $\Gamma_n$，内部行列式为 $\Delta_n$，原商仍为

$$
b_n=\Gamma_n/\Delta_n\in K.
$$

在原关系假设下，Gram 正定性给 $b_n>0$；因此非零性没有被省略。若边界组合 B 落入内部，则 D 整除 RB，Bézout 恒等式进一步给 D 整除 B。取 D 的根 z 并代入 y=z/x，边界成为互异幂次的 Laurent 多项式，其所有系数只能为零。这证明边界和内部独立，且适用于任意有限 d。

已有双变量界给出：每个固定 $\varepsilon>0$ 下，

$$
\log b_n\le-(\mathscr C_M-\varepsilon)n^2+O_{M,q,\varepsilon}(n),
\qquad
\log|\sigma b_n|\le c_{M,q,\sigma}n\quad(\sigma\ne\mathrm{id}),
$$

其中各 c 为固定正上界常数。常数为

$$
\gamma_M=1+2\sin\frac\pi{2M},\quad
\varrho_M=\gamma_M+\sqrt{\gamma_M^2-1},\quad
\alpha_M=(\gamma_M+1)/2,\quad
\mathscr C_M=2M\log(\varrho_M^2/\alpha_M).
$$

其他嵌入的估计保留原周期项。其边界 Gram 的算子范数由一变量 Hilbert 核的 Schur 检验控制，边界只有 2n+1 维，故对数费用为 O(n)。临界椭圆只能通过任意 ε 损失或 limsup 使用。

### 3. 全有限处负 Smith 质量定理

令

$$
C_d=(1/(i+j+1))_{0\le i,j<d},\quad H_d=C_d\otimes C_d,
$$

$$
(G_d)_{(i,j),(k,l)}=
\sum_{a=0}^{w}\frac{W_a}{(i+k+a+1)(j+l+a+1)},\qquad
\mathscr A_d=H_d^{-1}G_d.
$$

下文 d≥w。这只是原内部的 Hilbert 左归一化。若 $\pi_d$ 是标准积分内积的多项式正交投影，则

$$
\mathscr A_d=\sum_{a=0}^{w}W_aK_a\otimes K_a,
\qquad K_a=\pi_d\mu_{x^a}|_{K[x]_{<d}}.
$$

对素理想 $\mathfrak P$，把局部 Smith 指数记为 $e_{\mathfrak P,i}$，以局部素元赋值为 1。定义

$$
E_{-,\mathfrak P}(d)=\sum_i(-e_{\mathfrak P,i})_+,
\qquad
E_-(d)=\sum_p\sum_{\mathfrak P\mid p}
f_{\mathfrak P}E_{-,\mathfrak P}(d)\log p.
$$

#### 定理 3.1：进位区的完整负谱

设 p 为奇素数，避开 K 的分歧及 W 的首系数坏素理想，并满足

$$
p>2w,\qquad p^2>2(d+w),\qquad
\frac{p+1}{2}\le d\bmod p\le p-w.
$$

则每个所讨论的 $\mathfrak P\mid p$ 上，全部负指数恰为

| 指数 | 重数 |
|---|---:|
| −2 | $w^2$ |
| −1 | $2w(d-w)$ |

其余指数非负。因此 $E_{-,\mathfrak P}(d)=2wd$。若 $d\bmod p+w-1\le(p-1)/2$，则该处完全整。

**证明要点。** 移位 Legendre 多项式

$$
L_j(x)=\sum_{k=0}^{j}(-1)^{j-k}\binom jk\binom{j+k}k x^k
$$

与所有低于 j 次的多项式正交，这也由 Rodrigues 公式和分部积分直接证明。在进位区，$L_d,\ldots,L_{d+w-1}$ 的高次系数块等于 pU，U 局部整可逆，故
$\gamma_j=p\pi_dx^{d+j}$ 全部整。其前 w 个系数的子式是节点 $(d+j)(d+j+1)$ 的单位 Vandermonde，因为节点差
$(j-i)(2d+i+j+1)$ 在该区不被 p 整除。

于是得到真实的整格分解

$$
\mathcal O[x]_{<d}=
\operatorname{span}_{\mathcal O}(\gamma_0,\ldots,\gamma_{w-1})
\oplus x^w\mathcal O[x]_{<d-w}.
$$

输入则按最高 w 个单项式与剩余低次单项式分解。在这些整基中，一变量的极点首块是 $J^{w-a}$。二维唯一的二重极点首块为

$$
\sum_aW_aJ^{w-a}\otimes J^{w-a},
$$

它三角且对角元为单位 $W_w$。消去它后，两个一重极点首块也是三角单位块，因为未截断低次乘法满足 $R_w=I$。消元修正均整，余块无负层。详细整基与消元见 [LOCAL_SMITH §§3–4](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/saturated-carry-20261018/LOCAL_SMITH_ZH.md)。证毕。

#### 定理 3.2：全部有限处的精确二次主项

当固定 K,W 而 d 趋于无穷时，

$$
\boxed{E_-(d)=4rw\log2\;d^2+O_{K,W}(d^{3/2}\log d).}
$$

**证明。** 对任意有限处，令 $L=\mathcal O[x]_{<d}$、$E=\pi_d(\mathcal O[x]_{<d+w})$。高次 Legendre 三角块的行列式给

$$
\ell(E/L)\le\sum_{j=d}^{d+w-1}v_{\mathfrak P}\binom{2j}{j}.
$$

不需要假设 Legendre 核已饱和，因为进一步饱和只会降低该指数。二维张量格包含原投影乘法的像，所以

$$
E_{-,\mathfrak P}(d)
\le2d\sum_{j=d}^{d+w-1}v_{\mathfrak P}\binom{2j}{j}.
\tag{3.1}
$$

对 $p>\max(2w+1,\sqrt{2(d+w)})$，除了固定坏集及端点例外，定理 3.1 给

$$
E_{-,\mathfrak P}(d)=2wd\,v_p\binom{2d}{d}.
$$

全部端点例外素数均整除

$$
\prod_{j=1}^{w-1}(d+j)\prod_{j=1}^{2w-2}(2d+j).
$$

它们的 $\log p$ 总和是 $O_w(\log d)$，由 (3.1) 得全部端点误差 $O(d\log d)$。小素数使用

$$
v_p\binom{2j}{j}\le\frac{\log(2j)}{\log p}
$$

与粗计数 $\#\{p\le\sqrt{2(d+w)}\}=O(\sqrt d)$，总费用为 $O(d^{3/2}\log d)$。固定坏素数最终也包含在这一范围。求和时 $\sum_{\mathfrak P\mid p}e_{\mathfrak P}f_{\mathfrak P}=r$，因此

$$
E_-(d)=2rdw\log\binom{2d}{d}+O(d^{3/2}\log d).
$$

最后用中央二项式的 Stirling 估计即得结论。没有使用素数定理、短区间素数猜想或未收费素数。证毕。

### 4. 与既有实主项组合后的精确分母账本

记 $T_n=2d_n+w-1$。保留原定义：P_n 是 p≤T_n 的正 Smith 质量，G_n 是 p>T_n 的原完整行列式对 $(\Gamma_n,\Delta_n)$ 的共同理想对数质量。另记

$$
H_{\mathrm{fin},n}=\log N\mathfrak d_K(b_n),\qquad
H_{\mathrm{small},n}=\sum_{p\le T_n}\sum_{\mathfrak P\mid p}
f_{\mathfrak P}(-v_{\mathfrak P}b_n)_+\log p.
$$

P_n 不是小素数 gcd，G_n 不是两个有理范数的 gcd。充分大 n 后 cutoff 包含全部显示分母和固定费用素数。在 cutoff 外，H_d 与其逆整可逆，$\Gamma_n,\Delta_n$ 均整，因此逐处准确成立

$$
\boxed{
H_{\mathrm{fin},n}+P_n+G_n-H_{\mathrm{small},n}
=E_+(d_n)
=E_-(d_n)+\log|N_{K/\mathbb Q}\det\mathscr A_{d_n}|.
}
\tag{4.1}
$$

定义双弧正弦平均

$$
I(W_\sigma)=\frac1{\pi^2}\int_0^\pi\int_0^\pi
\log W_\sigma\!\left(\frac{(1+\cos\theta)(1+\cos\phi)}4\right)
\,d\theta\,d\phi.
$$

仓库 [末列整性证书 §9](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/parity-denominator-20261004/CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md) 已证明

$$
\log\det\sigma(\mathscr A_d)=d^2I(W_\sigma)+O_W(d).
$$

本次独立复核了其 Legendre Jacobi 系数、迹范数扰动和 Riemann 求和论证。这是继承定理。与本次负质量定理组合，令

$$
\kappa_W=4rw\log2+\sum_\sigma I(W_\sigma),
$$

得到

$$
\boxed{
H_{\mathrm{fin},n}+P_n+G_n-H_{\mathrm{small},n}
=\kappa_Wd_n^2+O_{K,W}(d_n^{3/2}\log d_n).
}
\tag{4.2}
$$

它精确说明负质量必须由哪里支付，却还没有说明多少正质量进入 P_n、多少进入 cutoff 外，以及其中多少被实际边界消成 G_n。

#### 4.1 N12 必要系数的更新

全方向规范 $S=S_0+4QD$、$Q=\|q\|_1$ 下，$r=2,w=8,d_n=12n+7$，可能关系满足 Q≥3，且两个嵌入都有 W≥Q/4。因此

$$
H_{\mathrm{fin},n}+P_n+G_n
\ge[9216\log2+288\log(Q/4)]n^2+o_q(n^2).
$$

若某一子列满足真实分母目标
$H_{\mathrm{fin},n_j}\le(\mathscr C_{12}-\eta)n_j^2$，$\eta>0$，则必要地

$$
\boxed{
P_{n_j}+G_{n_j}\ge
[9216\log2+288\log(3/4)-\mathscr C_{12}+\eta]n_j^2+o_q(n_j^2).
}
$$

其中质量责任系数约 6305.191979174343，扣除 $\mathscr C_{12}\approx31.0255170968143$ 后，必要补偿系数约 **6274.166462077529**。原来的约 4494.122046 只用了首个素数带，仍是成立的较弱下界。本次提高必要门槛，没有证明实际补偿达到门槛。

#### 4.2 旧固定模型的严格实平均证书

旧模型 $q=(1,-2),S=S_0+3D$ 与上述全方向规范不同，必须分别核算。令 t=XY；两个嵌入的 W 之积为

$$
F(t)=25-117t^2+309t^4-502t^6+570t^8-438t^{10}
+229t^{12}-69t^{14}+9t^{16}.
$$

精确有理 Bernstein 区间证明 $6\le F\le25$。展开
$\log F=\log25-\sum_{k\ge1}(1-F/25)^k/k$，使用
$\mathbb E[(XY)^{2j}]=\binom{4j}{2j}^2/256^j$，每一项积分均为有理数，余项由几何级数显式控制。128 项已认证

$$
2.851906940421560649
\le\sum_\sigma I(W_\sigma)
\le2.851906940421560664.
$$

由此 $144\kappa_W$ 严格位于 [6798.719015461160705161, 6798.719015461160707123]。脚本输出完整有理认证区间，未以浮点积分充当证明。此模型的数值不替代全方向下界。

### 5. 正 Smith 质量与真实共同理想还缺什么

#### 5.1 固定内容不能算成净抵扣

合法地把 S 换成 cS，会使 $\mathscr A_d$ 乘以 c，而原商只乘以 $c^{2n+1}$。对固定整数 c≥2，全部固定素数处的投影格估计给

$$
P_n(cW)-P_n(W)=rd_n^2\log c+O(d_n\log d_n).
$$

真实分母的变化只有 O(n)。所以 P_n 中可能有二次规模的规范内容，不能把它全部理解成最终标量商的净收益。现行全 N12 规范的原始方向 q=(1,−3) 已有 W=2W′，给出
$P_n(W)\ge288\log2\,n^2-O(n\log n)$。这不声称 q 是实际关系；它否定未经内容归一化的统一次二次 P_n 猜测。

若 W 在某处本原，正指数、负指数的个数分别至多 $2wd-w^2$。正层证明来自实际未截断的乘法子模 $W\mathcal O[x,y]_{<d-w}$，它模素理想列满秩，因此饱和。但 O(d) 个指数的个数界不约束其长度总和。

#### 5.2 公共行饱和已经计入原共同理想

对一个局部整块矩阵

$$
\mathcal M=\begin{pmatrix}A&F\\V&E\end{pmatrix},
\qquad S_{\mathrm{Sch}}=E-VA^{-1}F,
$$

内部挠模 $\operatorname{coker}A$ 分为源没有触及的部分、源触及但输出不可见的部分，以及可见极点部分，长度分别记为 u,o,w。再令 z 是同一 Schur 矩阵的局部零点长度。精确公式为

$$
v(\det A)=u+o+w,\qquad
v(\det\mathcal M)=u+o+z,
$$

$$
\boxed{v(\det A,\det\mathcal M)=u+o+\min(w,z),\qquad
v\mathfrak d(\det S_{\mathrm{Sch}})=(w-z)_+.}
$$

原公共行饱和因子恰对应第一项 u，已经在原共同理想中，不能重复抵扣。即使输入输出完全触及内部挠模，仍需控制 z。

例如取 $A=\operatorname{diag}(p^h,1)$、F=V=I₂。选择
$E=\operatorname{diag}(1,p^h+1)$ 时，Schur 行列式为整数 $p^h-1$；选择 E=diag(1,2) 时，其分母恰为 $p^h$。两组完整矩阵均对称正定，并有相同的内部和本原源。此反例只限制这些抽象条件，不是对实际 Lobachevsky 族的反例。

本次从原积分重建旧 N12 模型的 190 维对称内部，在
$\mathfrak P=(3121,\sqrt3-2421)$ 上认证一个实际存活的一重极点。内部亏秩为 1，剩余边界满足
$F_0\operatorname{adj}(E_0)F_0^{\mathsf T}\equiv608\ne0\pmod{3121}$，故该处没有共同约消。重建行列式与冻结来源在 $\mathfrak P^2$ 精确吻合。这是固定 n=1 的有限证书，不提供无限阶频率或总质量结论。

### 6. 缩小内部空间的完整审查

允许 $d=\tau n+O(1)$、任意固定 τ>0，保持原边界，仍有合法的新商 $b_{n,d}$、关系下正性和其他嵌入 O(n) 上界。但 d<Mn 时交叉源不再自动整，必须重新收费。

本次直接证明，对 m≥d，

$$
\pi_dx^m=\frac1{\binom{m+d}{d}}
\sum_{i=0}^{d-1}(-1)^{d-1-i}
\binom{d+i}{i}\binom mi\binom{m-i-1}{d-i-1}x^i.
$$

由此对每个实际交叉源给出整数对角因子 E，使新商准确写成

$$
b_{n,d}=\frac{V}{a_n^{2n+1}\det(E)U},\qquad U,V\in\mathcal O_K.
$$

完整分母仍是该分母与 V 的共同理想之商，未丢掉新增素数。现有解析率变为

$$
\mathcal C(\tau,\rho)=4\tau\log\rho-2M\log\alpha_\rho,
\quad
\alpha_\rho=(\rho+\rho^{-1}+2)/4,
\quad1<\rho<\varrho_M.
$$

设 a=deg D≥2。乘积弧正弦势下界给 $\kappa_W\ge2ra\log2$。即使把边界和新源列的清整费用全部删去，现有内部列清整证书仍满足

$$
\boxed{\kappa_W\tau^2-\mathcal C(\tau,\rho)>0}
$$

对所有固定 τ>0 和所有上述合法 ρ 成立。证明令 t=logρ、s=sinh²(t/2)，利用 $t^2\le4s$、$\log(1+s)\ge s/(1+s)$ 并完成平方，得到下界

$$
2s\left(\frac M{1+s}-\frac4{ra\log2}\right)>0.
$$

最后用 M≥4、ra≥2、$s<\sin(\pi/(2M))$ 和
$8\log2>4(1+\sin(\pi/8))$。常数有有理认证。

这严格排除的是“固定列清整加现有逐列解析估计”这张证书通过改截断比例获胜。它没有把上界证书的成本当成真实分母下界，也没有排除实际共同理想或更强解析机制。

### 7. 仍待证明的充分命题与整数范数终点

令净算术抵扣为

$$
R_n^{\mathrm{arith}}=P_n+G_n-H_{\mathrm{small},n}.
$$

由精确账本，

$$
H_{\mathrm{fin},n}=\kappa_Wd_n^2-R_n^{\mathrm{arith}}
+O_{K,W}(n^{3/2}\log n).
$$

因此，一个明确足够而尚未证明的全阶输入是：对于每个固定偶 M 及每个固定非零 q，在原关系假设下，存在 η>0 和同一无限子列，使

$$
\boxed{
R_{n_j}^{\mathrm{arith}}
\ge\kappa_Wd_{n_j}^2-(\mathscr C_M-2\eta)n_j^2.
}
\tag{7.1}
$$

若有此独立算术定理，取 j 充分大以吸收误差，得到
$H_{\mathrm{fin},n_j}\le(\mathscr C_M-\eta)n_j^2$。指定实处取 ε=η/2，并保留其他实嵌入 O(n) 费用，于是

$$
1\le N\mathfrak d_K(b_{n_j})\,|N_{K/\mathbb Q}b_{n_j}|
\le\exp(-\eta n_j^2/2+O(n_j))\longrightarrow0,
$$

矛盾。左端是非零整理想 $b_{n_j}\mathfrak d_K(b_{n_j})$ 的范数，不要求分母理想主化。按每个 q 排除关系后，再经有理约化才能推出所有 N 的目标维数。

**本次没有证明 (7.1)。** 全负质量定理给出了质量责任；局部三项分解说明需要控制哪些真实共同理想；二者均没有强迫足量抵扣出现。当前不能写出无条件的“故猜想成立”，也不能据此宣称路线③在所有可能改进下失败。

### 8. 复算与材料导航

全部程序在当前交付目录中以 Python 3 运行；除两个局部边界程序使用 NumPy 的精确整模矩阵运算外，其余只依赖标准库。证据均为精确有理数或整模运算；小数只是经认证区间的展示。

| 程序 | 验证内容 | 输出 |
|---|---|---|
| `check_smith.py` | 真实投影矩阵、独立 H A=G 恒等式、13 个进位与非进位局部谱 | `smith_checks.json` |
| `check_projection.py` | 精确投影正交矩、系数与实际高次源列清整、纯常数有理认证 | `projection_checks.json` |
| `check_actual_local.py` | 从积分定义重建实际190维内部与边界、模3121²核验冻结行列式 | `actual_local_certificate.json` |
| `check_local_criterion.py` | 一般剩余核判据及对称正定反例 | `local_criterion_checks.json` |
| `verify_spectral_mean.py` | 旧模型多项式范数重建、实平均和质量系数的严格有理区间 | `spectral_mean_result.json` |

运行 `python3 reproduce.py` 可按顺序重放上述五项；`MANIFEST.json` 记录本次文件及冻结 `plus.det` 的 SHA256。有限检查用于核验实现，任意阶量词来自本文与三个证明附件。

### 9. 来源与复核边界

- 本项目原对象与规范：[Mellin 路线](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/mellin-constructions.md#saturated-interior)、[双变量续推](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/continuation-20261005/REPORT_READABLE_ZH.md)、[核心算术](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md)、[公共行核格](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md)。基线均为页首固定提交。
- 已有实主项：[连续 Hilbert 末列证书 §9](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/parity-denominator-20261004/CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md)。该结果本次复核，不能重新登记为首次证明。
- 已有可达与可见模：[Joint Fitting §§1–3](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/signed-schur-20261004/quadratic-cancellation/JOINT_FITTING_AND_HALF_PERIOD_DEFECT_ZH.md)。本次三项长度分解保留其原定义，并补入标量零点费用。
- NIST DLMF [§18.5](https://dlmf.nist.gov/18.5) 与 [§18.9](https://dlmf.nist.gov/18.9)：核对经典正交多项式表示与递推规范。负 Smith 定理在附件中由显式系数、Rodrigues 分部积分和整格消元直接证明，不把该新论证归于 DLMF。
- 未新增外部论文全文审读或独立优先权调查；既有 `literature/references.bib` 的 NIST 项已核查，不需重复条目。主证明 MAIN 与其 BLOCKER 没有被本次补充替换。


---

## 线路③：全部中央进位带的负 Smith 谱与全阶负质量主项

日期：2026-10-18。本文为本次本地推导，经并行数学交叉复核；不主张文献优先权。

继承对象固定为仓库 `c1415b65b05e3f5e670587fd0ad5226419b377ad` 的饱和内部，不更换其代数商。已阅读 `AGENT.md` 规定入口，以及 `research/routes/mellin-constructions.md`、`core-arithmetic-20261005/REPORT_READABLE_ZH.md`、`continuation-20261005/REPORT_READABLE_ZH.md`、条带与核格报告。

**本稿没有证明 Milnor 猜想。新增可证明结果是同一实际内部的完整负 Smith 主项，及未归一化正质量不能为次二次量的严格障碍。**

### 1. 固定对象与结论

设 K 为原全实数域，r=[K:Q]，W(t)=Σ_{a=0}^w W_a t^a∈O_K[t] 固定，w≥1，W_w≠0；每个实嵌入中 W 在 [0,1] 严格正。d≥w。令 V_d=K[x]_{<d}，π_d 为标准积分内积下到 V_d 的正交投影，K_a=π_d μ_{x^a}|_{V_d}。

原二维内部与其 Hilbert 左归一化为

$$
G_{d;(i,j),(k,l)}=\sum_{a=0}^w\frac{W_a}{(i+k+a+1)(j+l+a+1)},\qquad
\mathscr A_d=(C_d\otimes C_d)^{-1}G_d
=\sum_{a=0}^w W_a K_a\otimes K_a.
$$

这是原报告的同一矩阵。令 e_{P,i} 为其局部 Smith 指数，允许负值；E_{-,P}=Σ_i max(−e_{P,i},0)，E_-(d)=Σ_p Σ_{P|p} f_P E_{-,P} log p。

#### 定理 A：局部完整负谱

设 p 为奇素数，不分歧于 K，W_w 在每个所讨论的 P|p 处为单位，p>2w，p²>2(d+w)。令 a=d mod p。

若

$$
\frac{p+1}{2}\le a\le p-w,
$$

则在 P 处，$\mathscr A_d$ 的全部负 Smith 指数恰为

$$
\boxed{ -2:\ w^2;\qquad -1:\ 2w(d-w). }
$$

其余指数非负，因此 E_{-,P}=2wd。若 a+w−1≤(p−1)/2，则 $\mathscr A_d$ 在 P 处整，E_{-,P}=0。

原报告的上半带 d+w<p<2d 是第一个情形的子带。因此原来的 E_{-,P}≥2wd 升级为等式及完整负谱，且覆盖全部中央进位带。

#### 定理 B：全阶完整负质量

当 d→∞、K 和 W 固定时，

$$
\boxed{ E_-(d)=4rw\log 2\;d^2+O_{K,W}(d^{3/2}\log d). }
$$

所有有限处均被计入，包括分歧素数、首系数坏素数、小素数、端点素数。证明不需要素数定理或素数短区间估计，只用中央二项式的阶乘公式。

正 Smith 指数没有在定理 A 中被设成零。定理 B 不提供原 标量商的分母上界。

### 2. 所有素数处的投影格上界

移位 Legendre 多项式取

$$
L_j(x)=\sum_{k=0}^j(-1)^{j-k}\binom jk\binom{j+k}k x^k,
\qquad \operatorname{lc}(L_j)=\binom{2j}{j}.
$$

这一公式也直接等于 (1/j!)(d/dx)^j[x^j(x−1)^j]。对次数小于 j 的多项式分部积分 j 次，端点项因 x^j(x−1)^j 的零点阶数而全部为零，最后导数也为零，所以 L_j 与所有低于 j 次的多项式正交。因此 π_d 的核在 K[x]_{<d+w} 中为 span_K(L_d,...,L_{d+w−1})；此处无需额外引用未审读的正交多项式定理。

在任一局部 DVR O=O_{K,P} 中，令 L=O[x]_{<d}，E=π_d(O[x]_{<d+w})。E 是包含 L 的秩 d 格。原整多项式格到 E/L 的满射，其核包含

$$
O[x]_{<d}+\sum_{j=d}^{d+w-1}O L_j.
$$

对高次系数行 d,...,d+w−1 取三角块，得到严格的有限指数上界

$$
\ell_O(E/L)\le\sum_{j=d}^{d+w-1}v_P\binom{2j}{j}.
\tag{2.1}
$$

这里没有假设 Legendre 多项式组成饱和核；核的进一步饱和只会缩小指数，所以方向正确。

写 E 在某个 O-基下为 ⊕_{i=1}^d π^{−a_i}O，a_i≥0。则 E⊗E 相对 L⊗L 的指数长度恰为 2d Σ_i a_i。W 的系数整，乘以 W(xy) 将 L⊗L 送入 O[x,y]_{deg_x,deg_y<d+w}，再分别投影。因此

$$
(L\otimes L)+\mathscr A_d(L\otimes L)\subseteq E\otimes E,
$$

从而在所有有限处都有

$$
\boxed{ E_{-,P}(\mathscr A_d)
\le 2d\sum_{j=d}^{d+w-1}v_P\binom{2j}{j}. }
\tag{2.2}
$$

求范数加权总和给全素数上界

$$
E_-(d)\le2rd\sum_{j=d}^{d+w-1}\log\binom{2j}{j}
=4rw\log2\;d^2+O_{r,w}(d\log d).
\tag{2.3}
$$

这也是后面小素数和固定坏素数的全部费用保证。

### 3. 中央进位带中构造整值域基

固定定理 A 的一个 P，因不分歧，可取 p 为局部素元。令高次 Legendre 块为

$$
T=( [x^{d+k}]L_{d+j})_{0\le k,j<w}.
$$

它是上三角矩阵。设 d=mp+a，(p+1)/2≤a≤p−w。对非零条目 k≤j，d+k,d+j 落在同一个长度 p 区间；它们的和小于 p²，且最低 p 进制位之和介于 p+1 与 2p−2。因此

$$
v_p\binom{d+j}{d+k}=0,\qquad
v_p\binom{2d+j+k}{d+k}=1.
$$

用阶乘赋值也可直接核对；p²>2(d+w) 排除了第二层贡献。所以 T=pU，其中 U∈GL_w(O)。

令低系数块 B=([x^k]L_{d+j})_{0≤k<d,0≤j<w}。由 π_d L_{d+j}=0，

$$
(\pi_d x^d,\ldots,\pi_d x^{d+w-1})=-B T^{-1}.
$$

定义 γ_j=pπ_d x^{d+j}。这些多项式均整，其系数矩阵为 −BU^{-1}。

还需证明 γ_j 给的是原整格中的直接因子，而不仅是域上独立列。取 B 的前 w 行。对 c=d+j，

$$
[x^k]L_c
=\frac{(-1)^{c-k}}{(k!)^2}
\prod_{\ell=0}^{k-1}\bigl(c(c+1)-\ell(\ell+1)\bigr).
\tag{3.1}
$$

故该 w×w 子式为单位因子乘节点 (d+j)(d+j+1) 的 Vandermonde。节点差为

$$
(j-i)(2d+i+j+1),\qquad 0\le i<j<w.
$$

第一因子小于 p。第二因子的模 p 代表 2a+i+j+1 介于 p+3 与 2p−2；w=1 时乘积为空。因此所有差均为单位；k! 也为单位。B 的前 w 行可逆，γ_j 的前 w 系数矩阵也可逆。

于是得到真正的 O-直和分解

$$
\boxed{
L=V\oplus M,
\quad V=\sum_{j=0}^{w-1}O\gamma_j,
\quad M=x^w O[x]_{<d-w}.
}
\tag{3.2}
$$

证明是用 γ 的前 w 个系数唯一消掉任意多项式的前 w 项，余项恰在 M。

同时在定义域采用单项式分解 L=T_0⊕U_0，其中 T_0 为 x^{d-w},...,x^{d−1} 的张成，U_0=O[x]_{<d-w}。定义域和值域用的是不同的整基，这允许进行 Smith 分解。

### 4. 二维两层首块的真实单位性

令 J 为 w 阶移位矩阵，取约定 J_{i,j}=1 当 i=j−1。相对于定义域 T_0 和值域 V，对 K_a 的 p^{-1} 首项恰为

$$
B_a=J^{w-a},\qquad 0\le a\le w,
\tag{4.1}
$$

其中 B_w=I，B_0=0。因为输入 x^{d-w+j} 乘 x^a 后，超过截断时恰投影为 p^{-1}γ_{j+a-w}；未超过截断时为整多项式。

对定义域 U_0，所有 K_a 都整。令 R_a 为 K_a|_{U_0} 在值域 M=L/V 上的坐标矩阵，则

$$
R_w=I_{d-w},
\tag{4.2}
$$

因为 x^w x^j 正是 M 的选定基。

二维定义域按 T_0⊗T_0；T_0⊗U_0、U_0⊗T_0；U_0⊗U_0 排列，值域按 V⊗V；V⊗M、M⊗V；M⊗M 排列。

唯一的 p^{-2} 首块为

$$
\sum_{a=0}^w W_a J^{w-a}\otimes J^{w-a}.
\tag{4.3}
$$

它是三角矩阵，对角元均为 W_w，所以模 P 可逆。该块阶数 w²。其余与它耦合的条目至多 p^{-1}，因此消去该块时所用行、列变换整可逆，且 Schur 修正为整：p^{-1}·p²·p^{-1}∈O。于是恰有 w² 个 Smith 指数 −2。

剩余的 p^{-1} 首块为两个互不耦合的块

$$
\sum_{a=0}^w W_a J^{w-a}\otimes R_a,
\qquad
\sum_{a=0}^w W_a R_a\otimes J^{w-a}.
\tag{4.4}
$$

每块维数 w(d−w)；按适当积基排列均为块三角矩阵，对角块 W_w I。因此模 P 可逆。两个块之间的交叉项整，因为一个变量的输入、输出同时位于各自的整部分。

再消去这两个块，剩余部分整；消元仍只使用整可逆变换。故全部负谱正是定理 A 所列。这一证明没有假定剩余整块的 determinant 为单位，所有正 Smith 层完整保留。

在非进位区 a+w−1≤(p−1)/2，高次 Legendre 三角块 T 的对角线全是单位，故 T∈GL_w(O)，π_d 在所需有限多项式空间上整，$\mathscr A_d$ 也整。

### 5. 从全部进位带到全局精确主项

令 b_d=binom(2d,d)。取

$$
p>R_d:=\max(2w+1,\sqrt{2(d+w)}),
$$

再排除固定的分歧素数和 W_w 范数素因子。此时

$$
v_p(b_d)=\left\lfloor\frac{2d}{p}\right\rfloor
-2\left\lfloor\frac d p\right\rfloor\in\{0,1\}.
$$

除以下端点集合之外，定理 A 给

$$
\boxed{E_{-,P}(\mathscr A_d)=2wd\,v_p(b_d).}
\tag{5.1}
$$

端点例外仅可能在 d mod p 落于：(i) (p+1)/2−w+1,...,(p−1)/2；(ii) p−w+1,...,p−1。因此每个这样的 p 都整除

$$
\boxed{
B_{d,w}=\prod_{j=1}^{w-1}(d+j)
\prod_{j=1}^{2w-2}(2d+j).
}
\tag{5.2}
$$

w=1 时乘积为空。故例外素数的 log p 总和至多 log B_{d,w}=O_w(log d)，没有隐藏的素数密度假设。

对于大于 R_d 的这些端点素数，(2.2) 给 E_- 的范数加权贡献至多 2rdw log p；参考项 2rdw v_p(b_d) log p 也服从同一上界。因此全部端点误差 O_{r,w}(d log d)。

对任一 j∈[d,d+w−1]，Legendre 阶乘公式给

$$
v_p\binom{2j}{j}
=\sum_{k\ge1}\left(\left\lfloor\frac{2j}{p^k}\right\rfloor
-2\left\lfloor\frac j{p^k}\right\rfloor\right)
\le\frac{\log(2j)}{\log p}.
\tag{5.3}
$$

每个小素数 p≤R_d 对 (2.2) 的范数对数贡献至多 2rdw log(2d+2w)。小素数个数用粗界 R_d 即可，得到全部小素数费用 O_{r,w}(d^{3/2}log d)。固定坏素数在充分大 d 时也都在这个范围内。参考项在小素数处有相同阶的上界。

所以

$$
E_-(d)=2rdw\log\binom{2d}{d}
+O_{K,W}(d^{3/2}\log d)
=4rw\log2\;d^2+O_{K,W}(d^{3/2}\log d).
$$

这证明定理 B，且显式说明了每类有限处的费用。

### 6. 如何接回原 P_n、G_n 和真实分母

仍取原 T_n=2d_n+w−1、P_n 为小素数正 Smith 质量、G_n 为原 (Γ_n,Δ_n) 的大素数共同理想质量，H_fin,n=log N d_K(b_n)。令 H_small,n 为 b_n 在 p≤T_n 的真实分母对数。

原报告已经证明 cutoff 外没有显示分母，且 Hilbert 矩阵及其逆均整可逆，因此

$$
E_+(d_n)=P_n+F_{>T_n}(\Delta_n),\qquad
H_{\mathrm{fin},n}=H_{\mathrm{small},n}+F_{>T_n}(\Delta_n)-G_n.
$$

所以得到同一对象的精确恒等式

$$
\boxed{
H_{\mathrm{fin},n}+P_n+G_n-H_{\mathrm{small},n}
=E_+(d_n)
=E_-(d_n)+\log|N\det\mathscr A_{d_n}|.
}
\tag{6.1}
$$

仓库已有 `research/routes/parity-denominator-20261004/CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md` §9 的完整实主项证明；此处使用其标量权特例，不登记为本次新结果。具体定义

$$
\mu(W_\sigma)=\frac1{\pi^2}\int_0^\pi\int_0^\pi
\log W_\sigma\!\left(\frac{(1+\cos\theta)(1+\cos\phi)}4\right)
\,d\theta\,d\phi.
$$

已有证明给 log|N det A_d|=d²Σ_σ μ(W_σ)+O_W(d)。因此本次可以严格组合为

$$
\boxed{
H_{\mathrm{fin},n}+P_n+G_n-H_{\mathrm{small},n}
=\left(4rw\log2+\sum_\sigma\mu(W_\sigma)\right)d_n^2
+O_{K,W}(d_n^{3/2}\log d_n).
}
\tag{6.2}
$$

这是一份同一对象、全部有限处都保留的精确二次账本。新结果是实际负 Smith 主项和该账本的等式化；实平均公式属于继承输入。

只使用仓库已有的 W_σ≥c_σ，也已严格得到改进的必要条件

$$
H_{\mathrm{fin},n}+P_n+G_n
\ge\left(4rw\log2+\sum_\sigma\log c_\sigma\right)d_n^2
-O_{K,W}(d_n^{3/2}\log d_n).
\tag{6.3}
$$

其中 O 项表示绝对值有界的误差费用。N12 全方向规范 r=2,w=8,d_n=12n+7,c_σ≥Q/4,Q≥3，二次责任至少为

$$
\bigl(9216\log2+288\log(3/4)\bigr)n^2.
$$

若沿子列 H_fin≤(31.0255170968143−η)n²，P_n+G_n 的必要二次补偿系数至少约 6274.166462+η。它仍然是必要责任，没有证明实际补偿存在或不存在。

### 7. 为什么不能直接期待 P_n=O(n log n)

#### 7.1 合法固定标量规范的精确影响

对固定整数 c≥2，把正则化 S 换为 cS，λ 换为 cλ。ρ、W、全部有限矩阵条目同时乘 c，故

$$
\mathscr A_d\mapsto c\mathscr A_d,
\qquad b_n\mapsto c^{s_n}b_n.
$$

对一个局部指数 e，令 a=v_P(c)≥0。由 max(e+a,0)−max(−e−a,0)=e+a，得到

$$
0\le d^2a-\bigl(E_{+,P}(c\mathscr A_d)-E_{+,P}(\mathscr A_d)\bigr)
=E_{-,P}(\mathscr A_d)-E_{-,P}(c\mathscr A_d)
\le E_{-,P}(\mathscr A_d).
$$

对固定 c 的素数支持，(2.2) 与 (5.3) 给右侧总质量 O_{K,W,c}(d log d)。因此当这些固定素数都已落入 cutoff 后，

$$
\boxed{
P_n(cW)-P_n(W)=r d_n^2\log c+O_{K,W,c}(d_n\log d_n).
}
\tag{7.1}
$$

另一方面真实分母对数的变化仅 O(s_n log c)=O(n)，G_n 的 cutoff 外部分最终完全不变，无穷处对数行列式 正好增加 r d_n² log c。

所以未消掉固定内容时，P_n 的二次质量部分具有规范依赖。它不能全部理解为可用于降低最终 scalar 分母的净约消。

#### 7.2 在现行 N12 全方向规范中的明确例子

取原始方向 q=(1,−3)，gcd(1,3)=1。它满足可能关系方向的初步条件 ab<0、u≠0。这里 u=−2,v=4,Q=4，

$$
S=S_0+16D
=2\bigl(2-t^2+2\sqrt3(t-t^3)+8D\bigr).
$$

于是 W=DS=2W′，W′∈O_K[t] 仍在所有实嵌入中严格正。两种规范都合法，S/2 对应 λ/2=18∈O_K。由 P_n(W′)≥0 与 (7.1)，

$$
\boxed{
P_n(W)\ge2d_n^2\log2-O(d_n\log d_n)
=288\log2\;n^2-O(n\log n).
}
$$

这已经严格排除了对现行全部原始方向规范统一宣称 P_n=O_q(n log n)。它没有证明该方向真的存在周期关系，也没有证明约消不足；它只说明应先精确处理固定内容，才有意义探索次二次正质量命题。

#### 7.3 消掉内容后能无条件控制的是正层个数

在任一 P 处，若 W 至少一个系数为单位，置 k_d=2wd−w²，则

$$
\boxed{\#\{i:e_{P,i}>0\}\le k_d,\qquad
\#\{i:e_{P,i}<0\}\le k_d.}
$$

负层个数的证明：一变量投影扩格 E/L 由最多 w 个高次投影列生成，故其 Smith 非零方向至多 w 个。E⊗E/(L⊗L) 至多有 k_d 个生成元；(L+A_dL)/L 是其子模，在 DVR 上生成元个数也不超过 k_d。

正层个数的证明：令 U=O[x,y]_{deg_x,deg_y<d−w}。乘法 WU 仍位于 L=O[x,y]_{deg_x,deg_y<d}，而 A_d|_U=μ_W。W 模 P 非零，所以在剩余域多项式环中乘以 W 是单射；WU 的 (d−w)² 个自然列模 P 满秩，故 WU 是 L 的饱和直接因子。又 WU⊂L∩A_dL。因此 L/(L∩A_dL) 是自由秩 k_d 模 L/WU 的商，最多有 k_d 个生成元；这些正好对应正 Smith 指数。

这说明原始内容消掉后，每处至少 d²−2k_d 个指数为零；但剩余 O(d) 个正指数的大小仍未受本论证控制。不能把“正层个数 O(d)”写成“正质量 O(d)”或 O(d log d)。

### 8. 独立精确验证

脚本 `check_smith.py` 只用 Python 标准库 `fractions`、整数和整模消元。

1. 从整系数移位 Legendre 多项式直接构造投影，形成 A=ΣW_a K_a⊗K_a。
2. 对 d=5,w=1 与 d=6,w=2，以完全独立的有理矩公式逐项验证 H A=G。
3. 对 13 个指定例子，以 p² 精度进行完整两层 DVR 消元，准确计算全部负层；p^{-2} 以上原整数层不作猜测。
4. 包括多个 p<d 的非首进位带，及一个非进位整性例子。

部分精确输出：

| d | w | p | d mod p | −2 重数 | −1 重数 |
|---:|---:|---:|---:|---:|---:|
| 11 | 2 | 7 | 4 | 4 | 36 |
| 11 | 3 | 7 | 4 | 9 | 48 |
| 12 | 2 | 7 | 5 | 4 | 40 |
| 15 | 2 | 11 | 4 | 0 | 0 |
| 17 | 2 | 11 | 6 | 4 | 60 |

全部结果保存在 `smith_checks.json`。有限检查仅验算公式；全阶量词来自 §§2–5 的证明。没有扫描实际 q 的高阶巨大数域 determinant，没有假称完成 P_n、G_n 的充分控制。

### 9. 尚未证明的决定性部分

本稿把“全部负 Smith 成本”推进到精确二次主项。原问题的剩余困难是这些被强制产生的正质量中，究竟多少进入小素数 P_n、多少进入截止外内部 determinant，后者又有多少通过原边界耦合成为共同理想 G_n。

目前没有 P_n+G_n 的充分下界达到所需门槛，也没有排除所有可能获胜的无限子列。不能将更强的必要责任登记为 Milnor 猜想证明，或登记为整条线路③失败。


---

## 线路③审查：任意线性截断的饱和商、投影源整性与全参数证书障碍

日期：2026-10-18。审查基线为 `c1415b65b05e3f5e670587fd0ad5226419b377ad`。本稿为本次本地推导，经数学交叉复核；不主张文献优先权。

**状态：没有完成 Milnor 猜想的证明。** 已核查固定饱和商的关系到范数链，并给出一族允许内部次数小于边界次数的新辅助数及其完整二次算术账本。一个显式投影公式避免把新交叉列错误地当作整列。对这族新商，任意固定正截断比例与现有双变量逐列近似证书仍有严格正预算；即使将内部实行列式换成精确的双弧正弦主项，结论也成立。

### 1. 已读取和核对的输入

- `AGENT.md`、`README.md`、`docs/problem.md`、`research/status.md`；
- `proof/MAIN.md`、`proof/BLOCKER.md`；
- `research/routes/mellin-constructions.md`；
- `research/routes/method-fusion-20261004/INTEGRATION_REPORT_ZH.md`；
- `research/routes/continuation-20261005/REPORT_READABLE_ZH.md`；
- `research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md`。

现有固定对象的身份没有发现错误：固定原实数域 K、偶分母 M、整数方向 q，以及 R,D,S∈O_K[t]，满足 D 首一、D|(t^M−1)、R 与 D 互素、RS≡λ mod D、λ>0，所有实嵌入的 D,S 在 [0,1] 严格正。令 Z=RS、W=DS、ρ=R²S/D。原商的边界固定为 B_n=(1,x^M,…,x^{Mn},y^M,…,y^{Mn})。

原来的 d_n=Mn+deg Z+1 保证交叉列的 Hilbert 投影整性。它不属于 Schur 非零性或周期保持所必需的条件。因此可以定义下面的新商，但必须重新计费。

### 2. 任意线性截断的新饱和商

固定 τ>0，令 d=d_n=τn+O(1) 为整数，最终满足 d≥max(deg W,deg Z+1)。令 V_d 为两个变量次数均小于 d 的完整矩形多项式空间。采用内部 (D/R)V_d 和原边界 B_n，构造其完整有限部分矩阵 A^0_{n,d}、内部矩阵 G_d，并定义

$$
b_{n,d}=\frac{\det A^0_{n,d}}{\det G_d}\in K.
$$

此商一般不同于旧 d=Mn+degZ+1 的商。

#### 2.1 周期身份和非零性

内部权为 W，交叉权为 Z；两者都是多项式权，故均无周期。边界未变，因此对每个实嵌入 σ，仍有

$$
\sigma b_{n,d}=\det(S_{n,d,\sigma}-\lambda\xi_{q,\sigma}J),
$$

其中 S 是真实 Schur 补，J 为原边界的对称置换矩阵。只在指定嵌入假定 ξ_q=0。

边界与内部的线性独立性不依赖 d 的大小。若 RB+Dp=0，则由 gcd(R,D)=1 得 D|B。取 D 的任意根 ζ 并代入 y=ζ/x，因为 ζ^M=1，B 变为系数互异的 Laurent 单项式 1,x^{Mj},x^{−Mj} 的线性组合，故所有边界系数为零，然后 p=0。于是所有实嵌入的完整真实 Gram 正定、内部 Gram 正定；关系假设给 b_{n,d}=det S>0。

#### 2.2 其他嵌入仍只支付 O(n)

固定 σ，ρ_σ 在 [0,1]² 有统一上界 C_σ。对边界多项式 f=c_0+u(x)+v(y)，由 (a+b+c)²≤3(a²+b²+c²) 得

$$
\int|f|^2\le3\left(|c_0|^2+\frac\pi M\|u\|_{\ell^2}^2+\frac\pi M\|v\|_{\ell^2}^2\right).
$$

这里一变量 Hilbert 核 1/(i+j)、i,j≥1 的算子范数至多 π：取 Schur 权重 i^{−1/2}，用递减函数的求和积分比较得到 ∑_{j≥1}[(i+j)√j]^{−1}≤π/√i。对 1/[M(i+j)+1] 用逐项绝对值比较即可。

因此边界 Gram 的算子范数被固定常数 T_σ 控制。S≤边界 Gram，且 ||J||=1，故 |σb_{n,d}|≤(T_σ+|λξ_{q,σ}|)^{2n+1}。该估计没有要求 d≥Mn，没有将关系传播至其他嵌入。

#### 2.3 指定嵌入的二次解析率

沿用已核对的乘积 Bernstein 椭圆。令

$$
\gamma_M=1+2\sin\frac{\pi}{2M},\quad
\varrho_M=\gamma_M+\sqrt{\gamma_M^2-1},\quad
1<\rho<\varrho_M,\quad
\alpha_\rho=\frac{1+(\rho+\rho^{-1})/2}{2}.
$$

R(xy)/D(xy) 在闭乘积椭圆附近解析。对每个边界项 x^{Mj}R/D，矩形 Chebyshev 截断到 V_d 的误差至多 C_ρ α_ρ^{Mj}ρ^{−d}。按原证明的 Schur 最小能量与 Hadamard 不等式，得到

$$
0<b_{n,d}\le K_\rho^{2n+1}\rho^{-2(2n+1)d}
\alpha_\rho^{2Mn(n+1)},
\qquad
\limsup\frac{\log b_{n,d}}{n^2}
\le-\mathcal C(\tau,\rho),
$$

其中 C(τ,ρ)=4τ logρ−2M logα_ρ。该式对所有 τ>0 成立；C>0 时才提供衰减。τ=M 时恢复旧商的保证率。临界椭圆只允许 limsup 或 ε 损失。

Chebyshev 试探系数只用于指定实 Hilbert 空间中的变分上界，不进入代数矩阵的定义，因此没有扩充 K 或改变辅助数。

### 3. 新的精确投影整性引理

令 P_d 为标准 L²[0,1] 到次数小于 d 的正交投影。若 m<d，P_dx^m=x^m。若 m≥d，则

$$
P_dx^m=
\frac1{\binom{m+d}{d}}
\sum_{i=0}^{d-1}(-1)^{d-1-i}
\binom{d+i}{i}\binom mi\binom{m-i-1}{d-i-1}x^i.
\tag{3.1}
$$

特别地，全部幂系数的分母整除 binom(m+d,d)。

**证明。** 设 P_dx^m=∑c_ix^i，正交条件等价于 1/(m+j+1)=∑c_i/(i+j+1)，j=0,…,d−1。取

$$
F(z)=\frac1{z+m+1}-\sum_{i=0}^{d-1}\frac{c_i}{z+i+1}.
$$

它在 z=0,…,d−1 为零，比较 z=−m−1 的留数给

$$
F(z)=\frac{\binom md}{\binom{m+d}d}
\frac{\prod_{j=0}^{d-1}(z-j)}{(z+m+1)\prod_{i=0}^{d-1}(z+i+1)}.
$$

再取 z=−i−1 的留数，并使用
d binom(d−1,i)binom(m,d)/(m−i)=binom(m,i)binom(m−i−1,d−i−1)，得到 (3.1)。

令 z_0=deg Z，并对 m≥0 定义

$$
e_{m,d}=\begin{cases}
1,&m+z_0<d,\\
\binom{m+d}{d}\prod_{a=1}^{z_0}(m+d+a),&m+z_0\ge d.
\end{cases}
$$

若 d>z_0，则二维 Hilbert 投影 P_d⊗P_d 将 Z(xy)x^m 投影为 ∑_a Z_a(P_dx^{m+a})y^a。上述 e_{m,d} 清掉它的全部系数分母，因为对 0≤a≤z_0，binom(m+a+d,d) 整除 e_{m,d}，直接由相邻二项式系数比值验证。y^m 的源列同理。该结论是逐个实际交叉列的整性，未假定未截断投影仍恒等。

### 4. 全部有限处的完整整数化

设 H=C_d⊗C_d 为连续 Hilbert 参考，Q=H^{-1}G_d。沿用已证末 w 列引理，w=deg W，令

$$
\ell_d=\binom{2d}{d}\prod_{j=1}^{w-1}2(2d+2j-1),
$$

并令 T 为每个张量因子的末 w 列乘 ℓ_d 的对角变换。则 QT 为整矩阵、detT=ℓ_d^{2wd}。

原边界有限部分的显示分母由固定整数乘 lcm(1,…,2Mn+O(1))² 清除；交叉矩的显示分母不超过 d+Mn+O(1)。取固定 c_q 和

$$
t_n=\max(2Mn,d+Mn)+O_{M,q}(1),\qquad
a_n=c_q\operatorname{lcm}(1,\ldots,t_n)^2.
$$

令 E 为边界列的整数对角变换：常数列乘1，每个 x^{Mj}、y^{Mj} 列乘 e_{Mj,d}。引理3保证 H^{-1}CE 整。于是

$$
U=\det(QT),\qquad
V=\det\left[\operatorname{diag}(a_nI_s,H^{-1})
A^0_{n,d}\operatorname{diag}(E,T)\right]
$$

均属于 O_K，并有严格恒等式

$$
b_{n,d}=\frac{V}{a_n^s\det(E)U},\qquad
\mathfrak d(b_{n,d})=
(a_n^s\det(E)U)
(V,a_n^s\det(E)U)^{-1}.
\tag{4.1}
$$

U 非零无条件成立；V 非零在原关系假设下成立。这里保留 U 的全部新素理想、交叉列新增分母以及所有小素数。没有把两个不同内部空间的分母混用。

令
F(u,τ)=(u+τ)log(u+τ)−u logu−τ logτ，并定义

$$
J_M(\tau)=\begin{cases}
2\displaystyle\int_{\tau/M}^1F(Mx,\tau)\,dx,&0<\tau<M,\\
0,&\tau\ge M.
\end{cases}
$$

Stirling 公式及 Riemann 求和给 logdetE=J_M(τ)n²+o(n²)。阈值附近仅 O(1) 个源列，额外固定次数乘积总共 O(n logn)；它们不改变二次主项。

若 0<W_σ≤B_σ，则完全粗分母上界的二次主系数为

$$
\mathcal A_B(\tau)=
4r\max(2M,M+\tau)+rJ_M(\tau)
+4rw\tau^2\log2+\tau^2\sum_\sigma\log B_\sigma.
\tag{4.2}
$$

τ=M 时恢复旧完整上界 8rM+4rwM²log2+M²∑logB_σ。τ<M 时新增 J_M 已完整计入；没有退回三次清分母。

### 5. 加入精确内部实主项后的全参数障碍

采用仓库既有 `research/routes/parity-denominator-20261004/CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md` §9 的双弧正弦实主项（本次独立复核，不列为新定理），设 X,Y 独立服从 [0,1] 的弧正弦分布，并记 I(W)=ElogW(XY)。对每个固定正多项式 W，

$$
\log\det Q=d^2I(W)+O_W(d).
$$

故 (4.2) 中 ∑logB_σ 可以换成 ∑I(W_σ)，记所得系数为 A_I(τ)。由于 (4.1) 的分母估计仍丢弃实际共同理想，此处准确讨论的是该整数化上界证书。

#### 5.1 乘积弧正弦对数势下界

单一弧正弦分布满足 Elog|X−z|≥−log4。可由 z−(1+cosθ)/2 对 e^{iθ} 的二次多项式和 Jensen 公式直接证明；等号在 z∈[0,1] 成立。条件于 Y 后，

$$
E\log|XY-z|=E\left[\log Y+E_X\log|X-z/Y|\right]
\ge-2\log4=-4\log2.
\tag{5.1}
$$

若 S 次数 b、最高系数 S_b 非零，则逐根分解给 ∑_σI(S_σ)≥log|N(S_b)|−4rb log2≥−4rb log2。

令 a=degD≥1。D 首一且全部根在单位圆，故对 0≤t≤1，|t−ζ|≥1−t。再由 1−XY≥1−X 得 I(D_σ)≥−2a log2。因而

$$
\kappa:=4rw\log2+\sum_\sigma I(W_\sigma)
\ge2ra\log2>0.
\tag{5.2}
$$

#### 5.2 任意 τ 的明确正差额

因为 J_M≥0，且 logα_ρ>0，

$$
\mathcal A_I(\tau)-\mathcal C(\tau,\rho)
\ge8rM+2ra\log2\,\tau^2-4\tau\log\varrho_M
\ge8rM-\frac{2(\log\varrho_M)^2}{ra\log2}>0.
\tag{5.3}
$$

最后的严格正性例如由 M≥4、r,a≥1 及 γ_M<2 得到：logϱ_M<arcosh2<√2，右端大于32−4/log2>0。该粗正下界已覆盖所有允许固定参数，不依赖数值搜索。

**因此，仅把内部改为 d≈τn，重新完整清整，并同时使用现有逐列 Chebyshev/Hadamard 解析界，即使算入精确内部实主项，也不能使所写范数上界趋零。** 结论只限制这张证书，没有断言实际分母满足同样下界，没有断言所有新商失败，也没有排除更强解析消去、完整共同理想抵扣或不同整数化。

#### 5.3 更强结论：假设边界与交叉源清整全部免费，仍然失败

本小节使用实际原周期源的额外输入：其约分分母 D 是不同的非实圆分二次因子的乘积，a=degD=2s_q≥2。这个条件由 `mellin-constructions.md` 的“新二维族：原域正则化”输入给出。仅凭“D 首一、D|(t^M−1)、D 在 [0,1] 正”不能推出 a≥2，例如 t+1 满足那三个较弱条件；因此这里明确写出所用实际源结构。

即使将 A_I 中的整项 4r max(2M,M+τ)+rJ_M(τ) 删去，只留下内部固定列清整及其精确实行列式项 κτ²，所得乐观差额仍严格为正。具体地，固定任意合法 ρ，令 t=logρ、s_ρ=sinh²(t/2)。有 α_ρ=1+s_ρ、0<s_ρ<sin(π/(2M))，并且 t²=4asinh²√s_ρ≤4s_ρ、logα_ρ≥s_ρ/(1+s_ρ)。因此

$$
\begin{aligned}
\kappa\tau^2-\mathcal C(\tau,\rho)
&\ge2M\log\alpha_\rho-\frac{4t^2}{\kappa}\\
&\ge2M\log\alpha_\rho-\frac{2t^2}{ra\log2}\\
&\ge2s_\rho\left[\frac M{1+s_\rho}-\frac4{ra\log2}\right]>0.
\end{aligned}
\tag{5.4}
$$

严格正性来自 raM log2≥8log2>4(1+sin(π/8))。最后一个纯常数不等式可以完全有理认证：sin(π/8)<383/1000，且 log2>693/1000，由 log2=2∑_{k≥0}[(2k+1)3^{2k+1}]^{−1} 的前四项已足够。于是 2log2−1>386/1000>sin(π/8)。

这一加强版本同时覆盖所有固定 τ>0 与全部合法 ρ，不只覆盖临界椭圆参数。它表明障碍已存在于此固定列清整的内部费用中。仍然不能将该上界证书的正费用当作真实分母的下界；只有实际共同理想、另一种清整方式或更强解析估计才能改变它。

### 6. 真正未完成的命题

对固定对象，在关系假设下已有非零 b_{n,d} 和全嵌入估计。整数范数矛盾需要同一无限子列满足

$$
\log N\mathfrak d(b_{n_j,d_j})
<\mathcal C(\tau,\rho)n_j^2-\varepsilon n_j^2.
$$

该实际分母估计仍未证明。现有材料没有从唯一指定实关系推出足够的有限处共同理想条件。第5节进一步说明缩小矩形内部这一具体参数自由度本身没有闭合现有证书。

### 7. 可审查的交付边界

公式 (3.1)、完整整数化 (4.1)、二次列源费用 (4.2) 及包含既有精确 I 的全参数障碍 (5.3)–(5.4) 是本次推导，未核查文献或仓库全部历史中的优先权。它们具有一般 M 的量词，未增加特例作为证明替代。本稿没有使用有限 n=1 的 6467 位分母来推断渐近失败。

`check_projection.py` 以标准库 Fraction 精确执行了 1476 个投影正交矩恒等式、1476 个投影系数清整检查及 30380 个实际高次源列系数清整检查，并以有理数认证 log2>693/1000、sin(π/8)<383/1000 等所用常数。结果保存为 `projection_checks.json`，全部通过。有限检查核对公式实现；任意阶结论的依据仍是正文证明。

### 8. 对并行 Smith 推导的独立审读

已完整审读同目录 `LOCAL_SMITH_ZH.md`。其 §§2–5 的所有素数投影格上界、中央进位带完整负谱以及全负质量主项推导通过独立数学检查：

- 高次 Legendre 块 T=pU 的全部条目赋值由 p²>2(d+w) 和进位区给出；U 的三角对角元为单位。
- 前 w 系数子式的节点差 (j−i)(2d+i+j+1) 在指定区间不被 p 整除，故值域分裂 V⊕x^wV_{d−w} 确为整直和。
- 输入和值域使用不同整基合法；R_w=I 保证两个 p^{−1} 混合首块为单位。p^{−2} 首块消元对其余部分只作整修正，完整负谱为 −2:w²、−1:2w(d−w)，没有丢掉其他负层或假定正层为零。
- 端点例外素数确实整除给出的固定宽度 B_{d,w}；所有小素数和固定坏素数均由投影格上界付费，故 E_−=4rwlog2·d²+O(d^{3/2}logd) 的全部有限处论证完整，不需要素数定理。
- §6 的精确质量恒等式和 §7 的固定标量规范变换亦一致。N12 粗统一责任系数 6305.191979174343 及其减去31.0255170968143后的6274.166462077529与计算一致；这些小数仅作展示。

该审读支持并行稿的实际数学推导。它没有将负质量定理改写成真实 标量分母下界或充分约消结果。


---

## 线路③：实际边界共同理想的三项精确分解与局部证书

日期：2026-10-18。核查基线：`c1415b65b05e3f5e670587fd0ad5226419b377ad`。

### 状态与适用范围

尚未获得对一般固定分母、所有可能关系方向的全阶充分 gcd 估计，故没有完成 Milnor 猜想。以下提供一般局部定理、对现有饱和商的准确接入、一个足以排除不合法充分条件的对称正定反例，以及一个从实际积分定义重建的素理想证书。

本稿不把已有的核格定理、可达模或可见模重新登记为新发现。已有 `JOINT_FITTING_AND_HALF_PERIOD_DEFECT_ZH.md` §§1–3 已提供这些模与分母上界。本稿补充的是：**标量行列式的真实约消还含同一 Schur 矩阵的局部零点；将三项分别列出可以精确定位“本原源、可控可观”仍不足以闭合原 标量 预算的原因。** 以下属于本轮本地推导，没有文献优先权主张。

### 1. 同一完整行列式对的精确分解

设 $\mathcal O$ 为离散赋值环，分式域为 $K$，且

$$
A\in\operatorname{Mat}_m(\mathcal O),\quad
F\in\operatorname{Mat}_{m,s}(\mathcal O),\quad
V\in\operatorname{Mat}_{s,m}(\mathcal O),\quad
E\in\operatorname{Mat}_s(\mathcal O).
$$

假定 $A$ 和 $S=E-VA^{-1}F$ 在 $K$ 上可逆。记
$\mathcal M=\left(\begin{smallmatrix}A&F\\V&E\end{smallmatrix}\right)$，故 $\det\mathcal M=\det A\det S$。

定义有限挠模

$$
\mathcal C=\operatorname{coker}A,\qquad
\mathcal V=\operatorname{im}(\mathcal O^s\overset F\longrightarrow\mathcal C),\qquad
\mathcal U=\mathcal C/\mathcal V.
$$

由于 $V$ 整，映射
$\psi:\mathcal C\to K^s/\mathcal O^s$，
$[x]\mapsto VA^{-1}x\bmod\mathcal O^s$ 良定义。置

$$
\mathcal O_{\rm inv}=\ker(\psi|_{\mathcal V}),\qquad
\mathcal W=\psi(\mathcal V),\qquad
\mathcal L=\mathcal O^s+S\mathcal O^s,\qquad
\mathcal Z=\mathcal L/S\mathcal O^s.
$$

这里 $\mathcal U$ 是未被源触及的内部挠模，$\mathcal O_{\rm inv}$ 是被源触及而在输出中消失的部分，$\mathcal W\simeq\mathcal L/\mathcal O^s$ 是矩阵的极点部分，$\mathcal Z$ 记录该矩阵同时具有的零点部分。

**定理 1。** 若 $I_X=\operatorname{Fitt}_0(X)$，则准确成立

$$
\begin{aligned}
(\det A)&=I_{\mathcal U}I_{\mathcal O_{\rm inv}}I_{\mathcal W},\\
(\det\mathcal M)&=I_{\mathcal U}I_{\mathcal O_{\rm inv}}I_{\mathcal Z},\\
(\det A,\det\mathcal M)&=
I_{\mathcal U}I_{\mathcal O_{\rm inv}}(I_{\mathcal W}+I_{\mathcal Z}).
\end{aligned}
$$

因此令 $u,o,w,z$ 分别为上述四个有限模的长度，就有

$$
v\,\mathfrak d(\det S)=\max(w-z,0),\qquad
v(\det A,\det\mathcal M)=u+o+\min(w,z).
$$

**证明。** 两个短正合列给
$\ell(\mathcal C)=u+o+w=v(\det A)$。
又因 $E$ 整，有
$\mathcal O^s+S\mathcal O^s=\mathcal O^s+VA^{-1}F\mathcal O^s$，故其模 $\mathcal O^s$ 的商正是 $\mathcal W$。
取格的行列式得到
$\det\mathcal L=\pi^{-w}\det(\mathcal O^s)$，
$\det(S\mathcal O^s)=\pi^z\det\mathcal L$，所以
$v\det S=z-w$。
乘 $\det A$ 后，$v\det\mathcal M=u+o+z$。取最小赋值即得第三式和分母式。逐处成立也给 Dedekind 整数环上的相同理想恒等式，不要求全局核格自由。□

#### 1.1 与已有公共行饱和核的精确对应

在当前饱和商的好素理想处，条带源 $F$ 具有单位子式 $F_I=\beta I_s$。因此 $\operatorname{im}F$ 是直接因子。将其整可逆变为首 $s$ 个坐标后，投影内部 $A$ 到其余坐标所得到的矩阵就是公共行矩阵 $C$，相差报告已保留的单位因子。

于是 $\operatorname{coker}[A,F]\simeq\operatorname{coker}C$，从而
$I_{\mathcal U}=\mathfrak i(C)$。现有公共行饱和核已准确约去了此项。剩余共同理想还需控制 $I_{\mathcal O_{\rm inv}}$ 与 $I_{\mathcal W}+I_{\mathcal Z}$。公共行因子不能重新加入这两项而重复抵扣。

#### 1.2 可完全整算的表示

取任意非零 $c\in\mathcal O$，使 $B_c=cS$ 整；例如可用 $c=\det A$。令 $J$ 为矩形矩阵 $[cI_s,B_c]$ 的最大子式理想，则

$$
I_{\mathcal W}=(c)^sJ^{-1},\qquad
I_{\mathcal Z}=(\det B_c)J^{-1}.
$$

证明是将 $\mathcal L$ 乘 $c$，得到格 $c\mathcal O^s+B_c\mathcal O^s$。此式允许用 HNF 或局部 Smith 求出两项；一般数域仍需真实理想，不能用有理范数的 gcd 替代。共同的 $J$ 从真实 标量 商中精确抵消，故这项整算表示本身没有产生新的算术节省。

#### 1.3 小素数与原清分母因子

在所有有限处，可先将原完整矩阵乘既有整数 $L$，对 $LA,LF,LV,LE$ 应用定理。此时 Schur 矩阵为 $LS$，原辅助数为 $L^{-s}\det(LS)$，故完整公式是

$$
v\,\mathfrak d(b_n)=\max\{sv(L)+w_L-z_L,0\}.
$$

不能在小素数处删除 $sv(L)$。在显示 cutoff 外，且避开固定首系数坏集时，$L$、Hilbert 变换、条带变换及源主元均为单位，直接使用第 1 节公式。

### 2. 任意内部亏秩的实际局部判据

设好素理想的剩余域为 $k$，$A\bmod\pi$ 的亏秩为 $t$。消去内部单位块，得到相同商的余块

$$
\begin{pmatrix}D&F_0\\V_0&E_0\end{pmatrix},\qquad
D\equiv0\pmod\pi,\quad D\in\operatorname{Mat}_t(\mathcal O).
$$

**定理 2。** 完整分子在此处为单位，当且仅当以下三个条件同时成立：

1. $\bar F_0:k^s\to k^t$ 满射；
2. $\bar V_0:k^t\to k^s$ 单射；
3. 诱导映射 $\bar E_0:\ker\bar F_0\to k^s/\operatorname{im}\bar V_0$ 是同构。

上述条件蕴含 $t\le s$。若条件成立，则原标量商在该处保留内部的全部极点：
$v\,\mathfrak d(\det S)=v\det A$。

**证明。** 模 $\pi$ 的核方程是
$\bar F_0y=0$，$\bar V_0x+\bar E_0y=0$。
若整块可逆，则 $\bar V_0$ 必单射；对左核作同样论证得 $\bar F_0$ 满射。此时核消失恰好等价于第三个方形映射可逆。反向由这两条核方程立即得到。最后整块 determinant 为单位，商分母即为内部 determinant 的正赋值。□

还有一个较强的解释：前两个条件本身已给 $\mathcal U=0$、$\mathcal O_{\rm inv}=0$ 和 $w=v\det A$。前者由 Nakayama 引理，后者由 $V_0$ 的整左逆。因此即使全部内部极点都在传递矩阵中可见，标量 determinant 仍可能因 $z>0$ 而约消。第三条件正是首层不存在这类局部零点的检验。

对当前对称 Gram 构造，$V_0=F_0^t$。第三条件可表述为 $E_0$ 限制到 $\ker\bar F_0$ 的双线性型非退化。若 $t=1,s=2$，写 $F_0=(a,b)$，则该条件恰为
$F_0\operatorname{adj}(E_0)F_0^t\ne0$。

本原源 $F_I=\beta I_s$ 只描述源在整个环境模中的原始性，既不证明第一条件，也不证明第三条件。Bézout 的 $RS\equiv\lambda\pmod D$ 只控制固定多项式 resultant；截断矩阵的 $F_0,E_0$ 仍需实际计算或全阶推导。

### 3. 对称正定、源为单位阵，仍不足以判定 标量 分母

任取素数 $p$、整数 $h\ge1$，记 $m=p^h$。取

$$
A=\operatorname{diag}(m,1),\qquad F=V=I_2.
$$

分别选择
$E_{\rm cancel}=\operatorname{diag}(1,m+1)$ 和
$E_{\rm survive}=\operatorname{diag}(1,2)$。

两组完整整数矩阵均对称正定，因为各自 Schur 补为

$$
S_{\rm cancel}=\operatorname{diag}((m-1)/m,m),\qquad
S_{\rm survive}=\operatorname{diag}((m-1)/m,1).
$$

两者具有完全相同的内部、原始源、输出和内部局部亏秩。源为单位阵，输入和输出均完全触及非单位内部模；两者 $u=o=0,w=h$。但是第一组 $z=h$，$\det S=m-1$ 为整数；第二组 $z=0$，$\det S=(m-1)/m$，真实分母为 $p^h$。

所以“源本原 + 全部内部局部模可见 + 实正定”无法给出 标量 共同理想的大小，误差可以达到任意预定的赋值 $h$。给它们添单位直和块便可扩大环境与边界尺寸。这是对这组抽象充分条件的反例，**没有断言它们就是 Lobachevsky 实际矩阵，也没有否定实际族可能具有其他特殊定理**。

### 4. 当前饱和商的实际大素数证书

固定报告原对象 $M=12,q=(1,-2),S=S_0+3D,n=1,d=19$，对称内部为 190 维，边界为 $1,x^{12}+y^{12}$。其多项式是

$$
\begin{aligned}
R&=-1+3\sqrt3\,t-t^2,\\
D&=1-t^2+t^4,\\
S&=5+3\sqrt3\,t-4t^2-3\sqrt3\,t^3+3t^4,\\
\frac{R^2S}{D}&=24\frac RD+29-99\sqrt3\,t+140t^2-21\sqrt3\,t^3+3t^4.
\end{aligned}
$$

全部内部、交叉和去周期边界均从这些多项式的积分定义重建。取
$\mathfrak P=(3121,\sqrt3-2421)$，其下素数大于原 cutoff 45。模 $3121^2$ 的平方根提升为 1968651。

实际内部模 $\mathfrak P$ 秩为 189。删去对应 $(18,18)$ 的一个坐标后，189 维主块可逆，其 determinant 模 $\mathfrak P$ 为 465。精确消元后的数据为

$$
D_0\equiv3121\cdot2220\pmod{3121^2},\qquad
F_0\equiv(438,3031),\qquad
E_0\equiv\begin{pmatrix}2406&639\\639&1649\end{pmatrix}
\pmod{\mathfrak P}.
$$

直接算得
$F_0\operatorname{adj}(E_0)F_0^t\equiv608\ne0\pmod{3121}$。所以完整分子为单位，内部 determinant 恰有一重零点，原商的真实分母指数恰为 1，并且
$3121b_+\equiv1698\pmod{\mathfrak P}$。

程序将重建的原内部 determinant 与冻结 `plus.det` 在 $\mathfrak P^2$ 上交叉核对，结果相同。矩阵中所有运算精确模整数进行；矩阵乘法的中间量低于 int64 上限，三次边界收缩采用 Python 任意精度整数。证据范围仅为此固定阶和此素理想；它不提供大素数分布定理。

### 5. 对一般 N 实际源检查后的停点

当前可以无条件证明的是：实际源的独立指数差给出 $F_I=\beta I_s$，CRT 将其模 $D,S$ 的像化为 $(\lambda B,0)$，上述整变换在好素理想处保持原辅助数和共同理想。这些输入没有给出 $F_0$ 在内部局部核上的统一秩，也没有给出 $E_0|_{\ker F_0}$ 的全阶零点长度估计。

因此尚未获得对原实际矩阵的 $\sum_{\mathfrak P>T}\bigl(u_{\mathfrak P}+o_{\mathfrak P}+\min(w_{\mathfrak P},z_{\mathfrak P})\bigr)\log N\mathfrak P$ 的足量下界，也未得到它的全阶小上界。该式只是把原大素数共同理想精确定位到三项，可接入同阶算术质量账本，不能把其中任何一项假定为二次规模。

### 6. 可复算证据与出处

- `check_actual_local.py`：从原积分定义重建190维内部、实际交叉与去周期边界，验算 $\mathfrak P^2$；结果为 `actual_local_certificate.json`。
- `check_local_criterion.py`：336个有限域矩阵核判据检查，以及18个精确有理反例；结果为 `local_criterion_checks.json`。这些计算只是检查正文证明，没有替代全阶论证。
- 冻结 determinant 来源：[core-arithmetic/plus.det](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/core-arithmetic-20261005/plus.det)。
- 已有核格恒等式：[kernel-lattice 报告 §§2–4](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md)。
- 实际条带和源主元：[strip-reduction 报告 §§2–5](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/strip-reduction-20261005/REPORT_READABLE_ZH.md)。
- 已有可达和可见模：[joint Fitting 报告 §§1–3](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/signed-schur-20261004/quadratic-cancellation/JOINT_FITTING_AND_HALF_PERIOD_DEFECT_ZH.md)。


---

