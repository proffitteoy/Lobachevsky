# 线路③研究补充：完整负 Smith 主项、边界约消与全参数证书限制

> 阅读维护：2026-10-20。来源：[逐字节原件](../REPORT_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。核查基线：`c1415b65b05e3f5e670587fd0ad5226419b377ad`。

**本次没有完成 Milnor 猜想 B 的无条件证明。** 本文完整证明的是饱和内部矩阵的全有限处负 Smith 质量主项，并将其接回原辅助数的精确分母账本；同时核查真正的边界共同理想和缩小内部空间的效果。尚缺的是足以使同一个非零辅助数通过整数范数判据的算术抵扣定理。本文没有把必要条件、有限计算或等价改写登记为猜想证明。

本次结果为本地数学推导，经并行交叉复核；不主张文献优先权，也不把内部复核称为外部同行审稿。

## 1. 结论、出处与准确范围

| 内容 | 本次处理 | 结论范围 |
|---|---|---|
| 全部中央进位带的完整负 Smith 谱 | 完整证明，附独立精确验算 | 固定任意合法原域与多项式权；所有满足显式条件的素理想 |
| 全有限处负质量主项 | 完整证明，计入全部小素数、分歧和端点 | 每个充分大整数阶，不依赖素数定理 |
| 双弧正弦实行列式主项 | 复核并使用仓库既有定理 | 原文末列证书 §9；不是本次新定理 |
| 精确算术账本与必要补偿系数 | 同一原商的组合推论 | 一般偶分母；N12 常数分别按规范核算 |
| 公共行因子、可见极点与标量零点 | 一般 DVR 恒等式及实际局部证书 | 不提供全阶共同理想质量下界 |
| 任意固定截断比例 | 新商的完整清整和解析审查 | 现有列清整与逐列 Chebyshev/Hadamard 证书对所有固定比例均不获胜 |
| Milnor 猜想 B | 未证明 | 一般 N 及 N12 的完整无关性均未由本次推出 |

详细证明按对象分为三份：[负 Smith 全证明](../LOCAL_SMITH_ZH.md)、[解析截断与源列清整](../ANALYTIC_RESIZING_ZH.md)、[实际边界共同理想](../BOUNDARY_VISIBILITY_ZH.md)。以下给出合并后的主要论证与最终验收式。

## 2. 保持原有理关系与原辅助数

沿用仓库 [MAIN §1](../../../../proof/MAIN.md) 的有理约化：奇数 N 的目标向量通过有理可逆矩阵约化到偶分母 M=2N；偶数情形取 M=N。该步骤需要有理可逆性，不能替换成任意代数系数可逆变换。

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

## 3. 全有限处负 Smith 质量定理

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


### 定理 3.1：进位区的完整负谱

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


它三角且对角元为单位 $W_w$。消去它后，两个一重极点首块也是三角单位块，因为未截断低次乘法满足 $R_w=I$。消元修正均整，余块无负层。详细整基与消元见 [LOCAL_SMITH §§3–4](../LOCAL_SMITH_ZH.md)。证毕。

### 定理 3.2：全部有限处的精确二次主项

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

## 4. 与既有实主项组合后的精确分母账本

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


仓库 [末列整性证书 §9](../../parity-denominator-20261004/CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md) 已证明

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

### 4.1 N12 必要系数的更新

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

### 4.2 旧固定模型的严格实平均证书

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

## 5. 正 Smith 质量与真实共同理想还缺什么

### 5.1 固定内容不能算成净抵扣

合法地把 S 换成 cS，会使 $\mathscr A_d$ 乘以 c，而原商只乘以 $c^{2n+1}$。对固定整数 c≥2，全部固定素数处的投影格估计给

$$
P_n(cW)-P_n(W)=rd_n^2\log c+O(d_n\log d_n).
$$


真实分母的变化只有 O(n)。所以 P_n 中可能有二次规模的规范内容，不能把它全部理解成最终标量商的净收益。现行全 N12 规范的原始方向 q=(1,−3) 已有 W=2W′，给出
$P_n(W)\ge288\log2\,n^2-O(n\log n)$。这不声称 q 是实际关系；它否定未经内容归一化的统一次二次 P_n 猜测。

若 W 在某处本原，正指数、负指数的个数分别至多 $2wd-w^2$。正层证明来自实际未截断的乘法子模 $W\mathcal O[x,y]_{<d-w}$，它模素理想列满秩，因此饱和。但 O(d) 个指数的个数界不约束其长度总和。

### 5.2 公共行饱和已经计入原共同理想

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

## 6. 缩小内部空间的完整审查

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

## 7. 仍待证明的充分命题与整数范数终点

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

## 8. 复算与材料导航

全部程序在当前交付目录中以 Python 3 运行；除两个局部边界程序使用 NumPy 的精确整模矩阵运算外，其余只依赖标准库。证据均为精确有理数或整模运算；小数只是经认证区间的展示。

| 程序 | 验证内容 | 输出 |
|---|---|---|
| `check_smith.py` | 真实投影矩阵、独立 H A=G 恒等式、13 个进位与非进位局部谱 | `smith_checks.json` |
| `check_projection.py` | 精确投影正交矩、系数与实际高次源列清整、纯常数有理认证 | `projection_checks.json` |
| `check_actual_local.py` | 从积分定义重建实际190维内部与边界、模3121²核验冻结行列式 | `actual_local_certificate.json` |
| `check_local_criterion.py` | 一般剩余核判据及对称正定反例 | `local_criterion_checks.json` |
| `verify_spectral_mean.py` | 旧模型多项式范数重建、实平均和质量系数的严格有理区间 | `spectral_mean_result.json` |

运行 `python3 reproduce.py` 可按顺序重放上述五项；`MANIFEST.json` 记录本次文件及冻结 `plus.det` 的 SHA256。有限检查用于核验实现，任意阶量词来自本文与三个证明附件。

## 9. 来源与复核边界

- 本项目原对象与规范：[Mellin 路线](../../mellin-constructions.md#saturated-interior)、[双变量续推](../../continuation-20261005/REPORT_READABLE_ZH.md)、[核心算术](../../core-arithmetic-20261005/REPORT_READABLE_ZH.md)、[公共行核格](../../kernel-lattice-20261005/REPORT_READABLE_ZH.md)。基线均为页首固定提交。
- 已有实主项：[连续 Hilbert 末列证书 §9](../../parity-denominator-20261004/CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md)。该结果本次复核，不能重新登记为首次证明。
- 已有可达与可见模：[Joint Fitting §§1–3](../../signed-schur-20261004/quadratic-cancellation/JOINT_FITTING_AND_HALF_PERIOD_DEFECT_ZH.md)。本次三项长度分解保留其原定义，并补入标量零点费用。
- NIST DLMF [§18.5](https://dlmf.nist.gov/18.5) 与 [§18.9](https://dlmf.nist.gov/18.9)：核对经典正交多项式表示与递推规范。负 Smith 定理在附件中由显式系数、Rodrigues 分部积分和整格消元直接证明，不把该新论证归于 DLMF。
- 未新增外部论文全文审读或独立优先权调查；既有 `literature/references.bib` 的 NIST 项已核查，不需重复条目。主证明 MAIN 与其 BLOCKER 没有被本次补充替换。
