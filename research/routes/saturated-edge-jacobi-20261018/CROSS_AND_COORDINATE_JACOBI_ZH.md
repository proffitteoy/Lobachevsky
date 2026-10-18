# 线路③续推：交叉形、移动权与双有理 Jacobi 内部的完整预算

日期：2026-10-18。沿用已经提交的 saturated-carry-20261018 中的原域、Bézout 数据及原周期身份。本稿只在当前工作目录中形成研究补充，未修改前次提交。

**状态：完成交叉形与双有理 Jacobi 两族新商的原域、原周期、关系下非零、全部共轭和完整有限处预算，并证明同尺寸费用的严格下降。移动 T 参考的精确 beta 核已算出，其真实投影出现新素数；新坐标改造则确实保留整 Jacobi 逆。所写完整证书尚未给出负范数预算；没有证明一般 N 的猜想。**

## 1. 固定输入与交叉形内部

固定偶 M≥4、实数域 K、r=[K:Q]，以及既有合法数据

$$
R,D,S\in\mathcal O_K[t],\quad RS\equiv\lambda\pmod D,\quad
Z=RS,\quad W=DS,\quad \rho=R^2S/D.
$$

D 首一，D|(t^M−1)，R,D 互素；D,S 在全部实嵌入的 [0,1] 严格正。记 w=deg W、z=deg Z。实际周期源还具有 a=deg D≥2。

为避免与分母多项式 D 混淆，用 h 表示较长截断，用 l 表示较短截断。取

$$
l=\tau n+O(1),\qquad h=Mn+l,\qquad \tau>0,
$$

并在 n 足够大时要求 l>max(w,z)。定义向下封闭指标集

$$
\mathcal I_{h,l}=\{(i,j):0\le i,j<h,\ \min(i,j)<l\},
\quad k_{h,l}=2hl-l^2.
$$

新内部为 (D/R)V_{\mathcal I}，边界仍为
B=(1,x^M,\ldots,x^{Mn},y^M,\ldots,y^{Mn})，s=2n+1。令完整有限部分矩阵为 A^0_{n,\mathcal I}、内部矩阵为 G_{\mathcal I}，定义新商

$$
b_{n,\mathcal I}
=\det A^0_{n,\mathcal I}/\det G_{\mathcal I}\in K.
$$

这是新的辅助数，不把原矩形商的分母移用于它。

### 1.1 原周期、全部嵌入与非零性

交叉权为 Z，内部权为 W，均为多项式；周期仅在原边界块。每个实嵌入具有与原构造相同的身份

$$
\sigma(b_{n,\mathcal I})
=\det(S_{n,\mathcal I,\sigma}-\lambda\xi_{q,\sigma}J).
$$

这里 S 为真实正 Schur 补；只在指定嵌入假定 ξ_q=0。

若边界组合 B_0 加一个内部组合为零，则 RB_0+Dp=0，故 D|B_0。代入 D 的任一根 ζ 和 y=ζ/x，利用 ζ^M=1，得到不同 Laurent 幂次的线性组合。所有边界系数只能为零，随后 p=0。于是完整真实 Gram 正定，内部 Gram 在全部实嵌入无条件正定，关系假设给 b_{n,\mathcal I}>0。

真实 Schur 补小于边界 Gram。原 Hilbert 算子界仍给边界 Gram 的算子范数 O_{q,\sigma}(1)，所以其他嵌入仍有

$$
|\sigma(b_{n,\mathcal I})|\le C_{q,\sigma}^{\,2n+1}.
$$

没有把指定关系传播到其他嵌入。

## 2. 向下封闭空间保留整 Hilbert 逆

令 \pi_d 为标准 L²[0,1] 到次数小于 d 的正交投影。交叉形的无权投影严格为

$$
P_{\mathcal I}
=\pi_h\otimes\pi_l+\pi_l\otimes\pi_h-\pi_l\otimes\pi_l.
\tag{2.1}
$$

证明只需在张量移位 Legendre 正交基上逐个检查指标是否属于 \mathcal I。

更一般地，对任意有限向下封闭指标集 \mathcal I，张量移位 Legendre 多项式 L_i(x)L_j(y)、(i,j)∈\mathcal I 构成该单项式空间的基。换基矩阵 A 的系数全整，范数平方为 1/[(2i+1)(2j+1)]，故其单项式 Gram 矩阵 H_{\mathcal I} 满足

$$
H_{\mathcal I}^{-1}
=A^{\mathsf T}
\operatorname{diag}_{(i,j)\in\mathcal I}((2i+1)(2j+1))A
\in M_{k_{h,l}}(\mathbb Z).
\tag{2.2}
$$

因此这族参考逆不会额外引入新素数。

真实归一化内部为 Q_{\mathcal I}=H_{\mathcal I}^{-1}G_{\mathcal I}
=P_{\mathcal I}\mu_W|V_{\mathcal I}。其原交叉列 Z(xy)B_j 已属于 V_{\mathcal I}，所以 H_{\mathcal I}^{-1}C 是整系数列。

未截断乘法列的数目为 k_{h-w,l-w}。因此截断列恰有

$$
k_{h,l}-k_{h-w,l-w}=2wh-w^2.
\tag{2.3}
$$

虽然内部维数显著缩小，截断列的数目仍由长边 h 决定。

## 3. 内角的真实二项式分母与完整整数化

记

$$
\ell_d=\binom{2d}{d}\prod_{a=1}^{w-1}2(2d+2a-1).
$$

继承的固定宽度投影引理说明，\ell_d 清掉所有 \pi_d x^{d},\ldots,\pi_d x^{d+w-1} 的系数分母。

对 i≥l，定义

$$
E_{i,l}=\binom{i+l}{l}\prod_{a=1}^{w}(i+l+a).
\tag{3.1}
$$

由已经证明的精确投影公式，E_{i,l} 同时清除
\pi_l x^{i},\ldots,\pi_l x^{i+w} 的全部系数分母。

下面给出实际列清整：

1. 未截断列乘 1。
2. 外端列 i≥h−w、j<l−w，及其对称列，乘 \ell_h。共 2w(l−w) 列。
3. 长内边列 l≤i<h−w、l−w≤j<l，及其对称列，乘 \ell_l E_{i,l}。共 2w(h−l−w) 列。
4. 剩余恰为 3w² 个角列。对每个角列，逐项按 (2.1) 取有限个二项式分母乘积的最小公倍数即可。每个角列的清整因子对数为 O_{M,q,\tau}(n)，故角列的全部费用为 O(n)。

第 3 类的收费不可省略。实际投影包含

$$
x^{i+a}\pi_l y^{j+a}
+\pi_l x^{i+a}\bigl(y^{j+a}-\pi_l y^{j+a}\bigr),
$$

因此即使单项式本身的 x 次数尚未达到 h，内角截断也会引入
\pi_l x^{i+a} 的二项式分母。

令 T_{\mathcal I} 为上述正整数对角清整矩阵。所有列均已逐项清整，故 Q_{\mathcal I}T_{\mathcal I} 整。

原交叉块的单变量次数至多 h+Mn+O_q(1)，边界有限部分至多 2Mn+O_q(1)。因此取固定 c_q 及更小的整数 cutoff h+Mn+O_q(1)，令

$$
a_n=c_q\operatorname{lcm}(1,\ldots,h+Mn+O_q(1))^2.
$$

这清除原完整矩阵顶部全部 s 行的显示分母。设置

$$
U=\det(Q_{\mathcal I}T_{\mathcal I}),\qquad
V=\det\left[
\operatorname{diag}(a_nI_s,H_{\mathcal I}^{-1})
A^0_{n,\mathcal I}
\operatorname{diag}(I_s,T_{\mathcal I})
\right].
$$

则 U,V∈\mathcal O_K，U 无条件非零，V 在关系假设下非零，并且严格有

$$
b_{n,\mathcal I}=\frac{V}{a_n^sU},\qquad
\mathfrak d(b_{n,\mathcal I})
=(a_n^sU)(V,a_n^sU)^{-1}.
\tag{3.2}
$$

全部内角素数、内部行列式新素数和全部小素数都保留在 (3.2) 中。

定义

$$
F(x,\tau)=(x+\tau)\log(x+\tau)-x\log x-\tau\log\tau.
$$

Stirling 与有限和的积分比较给

$$
\log\det T_{\mathcal I}
=
\left[
4w\tau(2M+\tau)\log2+
2w\int_\tau^{M+\tau}F(x,\tau)\,dx
\right]n^2+O(n\log n).
\tag{3.3}
$$

这已经从原大矩形的平方面积费用中除去大量不必要的列；二项式积分为内角仍需支付的真实投影费用。

## 4. 实主项对该形状的推广

设 W_\sigma 在 [0,1] 严格正，并采用前次报告既有的双弧正弦平均

$$
I(W_\sigma)=\frac1{\pi^2}\int_0^\pi\int_0^\pi
\log W_\sigma\left(\frac{(1+\cos\theta)(1+\cos\phi)}4\right)
\,d\theta\,d\phi.
$$

对每个固定 τ>0，新形状仍满足

$$
\log\det \sigma(Q_{\mathcal I})
=k_{h,l}I(W_\sigma)+O_{M,q,\tau}(n).
\tag{4.1}
$$

下面给出完整推广理由，避免仅凭矩形结果套用。

在正交移位 Legendre 基中，乘 x 的 Jacobi 矩阵 J 与常系数半线 Toeplitz 矩阵 T 之差具有有界迹范数，因为非对角系数
j/(2\sqrt{4j^2−1})=1/4+O(j^{-2})，对角系数均为 1/2。

W 次数固定，因此 J^a−T^a 也有界迹范数。在长度 h 的张量方形上压缩，Q_{\mathcal I} 与常系数双变量卷积的压缩之差迹范数为 O(h)。半线端点与双无限卷积的差仅影响固定宽度边界，同样为 O(h)。这些正矩阵的谱均落在固定区间 [c,C]，故 log determinant 的差为 O(h)。

设 B_{\mathcal I} 是平移不变卷积的压缩。取 c_0>C，则 R=I−B/c_0 的算子范数至多固定 q<1。对每个 k，只有到边界的距离至多 wk 的格点使压缩 R_{\mathcal I}^k 的对角元不同于双无限 R^k 的对角元。这些格点数为 O(kh+k²)，每个差的绝对值至多 2q^k。因此

$$
\left|\operatorname{tr}R_{\mathcal I}^k
-|\mathcal I|\,(R_\infty^k)_{0,0}\right|
\le C(kh+k^2)q^k.
$$

代入绝对收敛的 log 级数并求和，误差为 O(h)。双无限卷积的平均 log symbol 正是 I(W_\sigma)，得到 (4.1)。

## 5. 这族新商的明确二次预算

令

$$
\kappa_W=4rw\log2+\sum_\sigma I(W_\sigma).
$$

(3.2)–(4.1) 给出完整分母上界

$$
\limsup_{n\to\infty}
\frac{\log N\mathfrak d(b_{n,\mathcal I})}{n^2}
\le
\mathcal A_{\mathrm{cross}}(\tau),
$$

其中

$$
\boxed{
\mathcal A_{\mathrm{cross}}(\tau)
=4r(2M+\tau)+\kappa_W\tau(2M+\tau)
+2rw\int_\tau^{M+\tau}F(x,\tau)\,dx.
}
\tag{5.1}
$$

该式丢弃了实际共同理想，所以是充分整数化给出的上界证书，不能反读为真实分母下界。

指定嵌入取任意合法的一变量 Bernstein 参数 χ，使 R(t)/D(t) 在相应闭椭圆附近解析。存在次数小于 l 的多项式 p_l，使 sup_[0,1]|R/D−p_l|≤Cχ^{-l}。

对所有 0≤j≤n，x^{Mj}p_l(xy)、y^{Mj}p_l(xy) 都属于 V_{\mathcal I}，且 x,y∈[0,1] 时边界单项式的绝对值至多1。由 Schur 最小能量及 Hadamard，

$$
0<b_{n,\mathcal I}\le C^{2n+1}\chi^{-2l(2n+1)},
\qquad
\limsup\frac{\log b_{n,\mathcal I}}{n^2}\le-4\tau\log\chi.
\tag{5.2}
$$

没有增加边界高次幂在复域上的费用，因为这里先在 t 上逼近，再乘实区间上的边界单项式。

### 5.1 相对包含矩形的严格费用改进

同一长截断 h 的完整矩形，在相同列清整与相同实主项证书下具有系数
4r(2M+\tau)+\kappa_W(M+\tau)^2。它与 (5.1) 的差恰为

$$
\kappa_W M^2-
2rw\int_\tau^{M+\tau}F(x,\tau)\,dx.
\tag{5.3}
$$

当 τ→0^+ 时，积分趋零。因此只要 τ 是充分小的固定正数，该具体新商的证书费用严格下降，并保持相同的一变量保证率 (5.2)。

旧 N12 固定模型 q=(1,−2)、S=S_0+3D 的已认证实平均给，τ=1 时：

| 同一选定保证的证书 | 二次分母上界系数 |
|---|---:|
| h=13n 的完整矩形 | 约 8179.052178 |
| h=13n、l=n 的交叉形 | 约 2484.432466 |
| 降低量 | 约 5694.619712 |

取安全 χ=5/2，指定衰减率为 4log(5/2)≈3.665163；取允许椭圆的极限，limsup 保证约为3.912142。表中比较不声称完整矩形的最佳可能解析率相同，仅比较本文明写的同一保证。

### 5.2 当前证书仍不能闭合

既有根势下界给 \kappa_W≥2ra log2。D 的根位于单位圆，所以任意合法 χ 都小于3+2sqrt2。由于 M≥4、a≥2，

$$
2M\kappa_W\ge4raM\log2\ge32\log2>4\log(3+2\sqrt2).
$$

因此即使把顶部费用和内角二项式积分全部删去，仍有

$$
\kappa_W\tau(2M+\tau)-4\tau\log\chi>0
$$

对每个固定 τ>0 成立。这个具体几何改进已经有完整可用估计，也确实降低了同尺寸包含矩形的证书费用，但没有解决真实共同理想抵扣。

## 6. N12 的移动正则化：确实新增指定二次率

现在专门取 D=t^4−t²+1，并定义

$$
T(t)=t^2(1-t^2)=1-D(t).
$$

在 [0,1]，0≤T≤1/4；T≡1 modD。对任意整数 m≥0，

$$
S_m=S\,T^{2m},\quad W_m=W\,T^{2m},\quad
\rho_m=\rho\,T^{2m}
$$

保持 RS_m≡λ modD。在开区间 (0,1)，S_m 严格正，故所有真实 Gram 非零性仍成立，端点零点没有破坏正定性。

由于 T^{2m}−1 被 D 整除，\rho_m−\rho 是多项式。完整边界的周期系数因此准确保持为原 λξ_qJ，不产生额外周期。

对任何同一合法内部，真实 Schur 补不超过边界 Gram，故

$$
0<b_{n,m}\le C^{2n+1}16^{-m(2n+1)}
$$

在指定关系下成立。其他实嵌入仍满足 |σb_{n,m}|≤C_\sigma^{2n+1}，常数可选为与 m 无关。

取 m=ηn+O(1)，可得额外二次保证

$$
\limsup\frac{\log b_{n,m}}{n^2}\le-8η\log2.
\tag{6.1}
$$

这是一项真实解析收益。是否支付得起算术费用，取决于下面同一参考的真实投影分母。

## 7. 吸收移动权后的精确 beta 核

采用连续参考权 T(xy)^{2m}。对整数 p,q>0，设置

$$
P_m(z)=\prod_{a=0}^{2m}(z+2a),\qquad
c_m=2^{2m}(2m)!.
$$

其 Mellin 积分为

$$
M_m(p)=\int_0^1t^{p-1}(1-t^2)^{2m}\,dt
=\frac{c_m}{P_m(p)}.
$$

因此矩形单项式参考 Gram 条目，令 p=i+k+4m+1、q=j+l+4m+1，准确等于

$$
H_m(p,q)
=
\begin{cases}
\displaystyle
\frac{c_m[P_m(p)-P_m(q)]}{(p-q)P_m(p)P_m(q)},&p\ne q,\\[6pt]
\displaystyle
\frac{c_mP_m'(p)}{P_m(p)^2},&p=q.
\end{cases}
\tag{7.1}
$$

证明用 t=xy，先沿双曲线积分；非对角项为 [M_m(q)−M_m(p)]/(p−q)，对角取 −M_m'(p)。

这个公式避免展开二项式系数后的数值抵消，并给出全部参考条目的精确有理表达。它不是两个一维 Jacobi Gram 的张量积。

### 7.1 新参考的逆确实出现新素数

m=1,d=1 时，唯一参考矩为

$$
H_1(5,5)=\frac{1144}{99225}
=\frac{8\cdot11\cdot13}{3^4\,5^2\,7^2}.
$$

其展开积分的最大显示指标为9，而参考逆已包含11和13。这个费用不能靠把条目写成 beta 函数忽略。

更直接地，对同一一维内部 V_1，投影乘法 t 的系数为

$$
\frac{H_1(6,6)}{H_1(5,5)}
=\frac{20727}{36608}
=\frac{20727}{2^8\cdot11\cdot13}.
\tag{7.2}
$$

因此这些素数不仅来自参考的任意标量规范，它们已经进入实际投影乘法。

m=1,d=2 的完整4维参考 determinant 为

$$
\det H
=
\frac{293090394259}{34086412877897318400000000},
$$

分子分解为13·17·37·59·353·1721。全部素数均大于条目最大显示指标11。

这没有证明移动族渐近失败；它证明“吸收移动权后仍有整 Jacobi 逆”的捷径不成立。固定 W 仍保证只需处理固定宽度的真实投影边界列，但其 beta 参考逆产生的完整共同理想需要新的全阶估计。

## 8. 平方权的精确剪切身份

设 T≡1 modD，Q=(T−1)/D。对变权 \rho T²，若使用有理内部

$$
\frac{D}{RT}V
$$

而且 RQB_j∈V 对所有边界列成立，则在乘 T 的等距识别下，边界 TB_j=B_j+(D/R)RQB_j，只相差一个内部向量；内部则变为(D/R)V。

因此这两个完整 Schur 行列式准确相等，有限部分恒等式也相等。对应的标量辅助数和全部分母理想没有变化。

对于 T^m，此条件要求 V 包含 R(T^m−1)B_j/D。这说明：如果通过除去 T^m 来保留旧内部权，所需内部剪切也必须实际保留；不能同时声称分母仍是旧商、指定小量却无条件多得到一个独立因子。标准内部(D/R)V_d、变权 S T^{2m} 的新商仍然不同，本节没有排除它。

## 9. 移动纯边界的精确诊断

对旧 q=(1,−2) 模型，已有
\rho=24R/D+A_0，且

$$
A_0=29-99\sqrt3\,t+140t^2-21\sqrt3\,t^3+3t^4.
$$

令 \rho T^{2m}=24R/D+A_m。因为(T²−1)/D=D−2，得到无近似的整数多项式递推

$$
A_{m+1}=T^2A_m+24R(D-2).
\tag{9.1}
$$

纯常数边界的有限部分为 b_m=∑_k(A_m)_k/(k+1)²。若 b_m=(a+b√3)/c，其真实分母理想范数由

$$
N\mathfrak d(b_m)
=
\frac{c^2}
{\gcd(c^2,ca,cb,a^2-3b^2)}
\tag{9.2}
$$

精确计算。

m=200 时，log N d(b_m)/m≈31.985656，而指定实小量的保证为log16≈2.772589。这里只记录有限诊断，没有以它推出任何渐近下界。整个移动饱和商可能有纯边界不存在的约消，仍须在它自己的整数行列式对中证明。

## 10. 截至本节的推进与未解项

已给出：

- 新交叉形商的完整构造和关系下非零；
- 任意向下封闭参考的整逆，以及内角新增分母的精确清整；
- 新形状的实平均主项与完整二次算术上界；
- 同尺寸包含矩形相比的严格费用降低；
- N12 移动 T 正则化的原周期保持和额外二次衰减；
- beta 参考的完整精确矩公式，以及参考逆实际新素数证据；
- 平方权剪切的不变性，排除在同一商上重复计入权重收益。

尚未证明的仍是能在同一无限子列使实际分母小于指定解析率的充分估计。移动 beta 参考值得继续处理的具体对象为固定 W 的实际边界投影列，以及它们与完整分子共同理想的全阶局部结构；现有 beta 公式本身没有提供这个结论。

## 11. 把移动因子变成真正张量 Jacobi 参考的新坐标族

第 7 节的 beta 参考不是张量 Jacobi，整逆捷径已经被精确反例排除。下面改动内部的几何和移动分子，得到确实具有整参考逆的新族。这里先给一般偶 M 的代数构造，再对 N12 的一组明确参数算完全部费用。

本稿以下所有 N12 新坐标数值及第 17 节的显式谱隙，始终固定旧数据

$$
\begin{gathered}
K=\mathbb Q(\sqrt3),\quad M=12,\quad
D=t^4-t^2+1,\quad R=-1+3\sqrt3\,t-t^2,\\
S=S_3=5+3\sqrt3\,t-4t^2-3\sqrt3\,t^3+3t^4,
\quad W=DS_3,\quad\lambda=24.
\end{gathered}
\tag{11.0}
$$

这里 S_3=S_0+3D，不能把本稿的 W≤14 上界移用于另一个 S_0+12D 的正则化。随 n 变化的是 R_{b,m} 和 Jacobi 参考参数。

### 11.1 双有理坐标与移动分子

在开单位方形令

$$
t=xy,\qquad u=1-t,\qquad v=\frac{1-x}{1-t}.
$$

其逆变换及 Jacobian 为

$$
x=1-uv,\qquad y=\frac{1-u}{1-uv},\qquad
dx\,dy=\frac{u}{1-uv}\,du\,dv.
\tag{11.1}
$$

这把开单位方形双有理地映到自身。

因为 D 的根既非 0 也非 1，t 和 1−t 在 K[t]/(D) 中均为单位。对整数 b,m≥0，定义

$$
R_{b,m}=\operatorname{rem}_D
\left(R\,t^{-b}(1-t)^{-m}\right),
\qquad \deg R_{b,m}<a=\deg D.
\tag{11.2}
$$

它始终在原域 K[t]，并与 D 互素。若 D(0),D(1) 均为代数单位，则 R_{b,m} 的系数全整；一般情形只会在这些固定元素的素理想因子上产生分母。下文完整费用专取 N12 的 D(0)=D(1)=1，因而不会遗漏这项费用。

令

$$
\rho_{b,m}(t)=
\frac{R_{b,m}(t)^2S(t)t^{2b}(1-t)^{2m}}{D(t)}.
\tag{11.3}
$$

在商环中，

$$
R_{b,m}^2S\,t^{2b}(1-t)^{2m}
\equiv R^2S\equiv\lambda R\pmod D.
$$

所以

$$
\rho_{b,m}=\lambda R/D+A_{b,m}(t),
\qquad A_{b,m}\in K[t],
\tag{11.4}
$$

并且在单位情形 A_{b,m}∈O_K[t]，次数至多 2b+2m+w−2。原边界 B 的唯一周期仍精确为 λξ_qJ。这里没有把原关系替换成一个随 n 变化的新关系。

对 N12，两个逆元可以完全写出：

$$
t^{-1}\equiv t-t^3,\qquad
(1-t)^{-1}\equiv t^2+t^3\pmod{t^4-t^2+1}.
$$

特别地，b=m 时，

$$
R_{m,m}=\operatorname{rem}_D\bigl[R(t+t^2)^m\bigr]
\in\mathbb Z[\sqrt3][t].
\tag{11.5}
$$

### 11.2 新内部、原周期与关系下非零

取固定整数 c≥1、整数 d_u,d_v≥1 及 m≥d_v−1。新内部函数为

$$
f_{ij}=\frac{D(t)}{R_{b,m}(t)}
x^cu^iv^j,
\qquad 0\le i<d_u,\quad 0\le j<d_v.
\tag{11.6}
$$

这些函数在 R_{b,m} 的零点处按几乎处处等价类理解；所有 Gram 被积式中的分母都准确约消。

为核对没有新周期，直接回到原 x,y。内部 Gram 的被积式为

$$
W(t)t^{2b}x^{2c}
(1-t)^{2m+i+k-j-l}(1-x)^{j+l}.
\tag{11.7}
$$

交叉块的被积式为

$$
R_{b,m}(t)S(t)t^{2b}x^c
(1-t)^{2m+i-j}(1-x)^j B_\ell(x,y).
\tag{11.8}
$$

由 m≥d_v−1，两个 (1−t) 指数均非负，因此 (11.7)–(11.8) 都是多项式；内部和交叉块全部在 K。周期只留在 (11.4) 给出的原边界块。

若 B_0+\sum c_{ij}f_{ij}=0，乘 R_{b,m}(1-t)^{d_v-1} 清去全部有理分母，再模 D，得到

$$
R_{b,m}(1-t)^{d_v-1}B_0\equiv0\pmod D.
$$

前两个因子模 D 均可逆，故 D|B_0。代入 y=ζ/x 及 ζ^M=1，原 Laurent 单项式独立性迫使 B_0=0。新坐标的单项式 u^iv^j 也独立，故全部内部系数为零。

权 (11.3) 在全部实嵌入下几乎处处严格正，真实完整 Gram 因而正定。设其有限部分为 A^0、内部块为 G，定义

$$
b_{n;b,m,d_u,d_v}=\frac{\det A^0}{\det G}\in K.
\tag{11.9}
$$

对每个实嵌入，

$$
\sigma(b)=
\det\bigl(S_{n,\sigma}-\lambda\xi_{q,\sigma}J\bigr).
\tag{11.10}
$$

只有指定嵌入使用 ξ_q=0，于是 b=det S_n>0。这证明新族的原域和关系下非零，没有假定任何共轭周期关系。

## 12. 新参考确实有整逆，而且内部乘法带宽固定

将 (11.7) 用 (11.1) 变换，内部 Gram 的权准确变成

$$
u^{2m+1}(1-u)^{2b}
P(u,v)\,du\,dv,
\qquad
P(u,v)=W(1-u)(1-uv)^{2c-1}.
\tag{12.1}
$$

采用参考权 u^{2m+1}(1-u)^{2b}du\,dv。它是真正的一维 Jacobi 参考与一维无权参考的张量积，而 P 的次数与 b,m 完全无关：

$$
\deg_uP\le w+2c-1=:w_u,\qquad
\deg_vP\le 2c-1=:w_v.
\tag{12.2}
$$

这里不需要令 c=M/2；c=1 已足以使内部和交叉被积式全为多项式，同时给出最小的正整数带宽。前期核过的 c=M/2 仍是合法比较族，下文保留它的费用以明确本次改进。

### 12.1 两个非负整数参数的 Jacobi 整逆

对权 x^α(1−x)^β，α,β 为非负整数，取移位 Jacobi 多项式

$$
Q_j(x)=\sum_{k=0}^j q_{jk}x^k,\qquad
q_{jk}=(-1)^{j-k}
\binom{j+\alpha}{j-k}
\binom{j+\alpha+\beta+k}{k}.
\tag{12.3}
$$

其平方范数为

$$
h_j=
\frac{(j+\alpha)!(j+\beta)!}
{(2j+\alpha+\beta+1)j!(j+\alpha+\beta)!}.
\tag{12.4}
$$

虽然 h_j^{-1} 未必为整数，但真正需要的乘积满足

$$
h_j^{-1}q_{jk}
=(2j+\alpha+\beta+1)(-1)^{j-k}
\binom jk
\binom{j+\alpha+\beta+k}{\alpha+k}
\in\mathbb Z.
\tag{12.5}
$$

设 H_{d,\alpha,\beta} 是次数小于 d 的单项式参考 Gram，则

$$
H_{d,\alpha,\beta}^{-1}
=\sum_{j<d}h_j^{-1}q_jq_j^{\mathsf T}
\in M_d(\mathbb Z).
\tag{12.6}
$$

因此本族完整张量参考 H 的逆确实整。它与第 7 节的非张量 beta 参考有实质区别。

### 12.2 固定宽度投影的明确清整因子

设 A=α+β，d≥w_0≥1。记

$$
\begin{aligned}
L_{d,A,w_0}
={}&(w_0-1)!\binom{2d+A}{d}\\
&{}\times\prod_{h=1}^{2w_0-2}(2d+A+h)
\prod_{j=0}^{w_0-1}\prod_{q=0}^{w_0-2}(d+j+A-q).
\end{aligned}
\tag{12.7}
$$

空乘积按 1 处理。这个正整数同时清除所有
π_d^{\alpha,\beta}x^d,\ldots,π_d^{\alpha,\beta}x^{d+w_0-1}
的系数分母。

证明可以完全由 Rodrigues 分部积分给出。单项式 x^m 的 Jacobi 展开系数为

$$
c_{mk}=
\frac{(2k+A+1)m!(m+\alpha)!(k+A)!}
{(m-k)!(m+k+A+1)!(k+\alpha)!}.
\tag{12.8}
$$

令 LC_m=\binom{2m+A}{m}，k=m−r。r=0 时 LC_m c_{mm}=1；r≥1 时，LC_m c_{m,m-r} 的分母整除

$$
r!\prod_{q=0}^{r-1}(m+A-q).
$$

另一方面，对 m=d+j、0≤j<w_0，LC_m 整除

$$
LC_d\prod_{h=1}^{2w_0-2}(2d+A+h).
$$

于是 (12.7) 清掉尾展开的全部系数，也清掉
π_d x^m=x^m-\sum_{k=d}^m c_{mk}Q_k。对于固定 w_0，

$$
\log L_{d,A,w_0}
=\log\binom{2d+A}{d}+O_{w_0}(\log(d+A)).
\tag{12.9}
$$

这不是把增长带宽误当成固定带宽：本族 w_u,w_v 在 (12.2) 中已经独立于 n。

令 L_u=L_{d_u,\,2m+1+2b,\,w_u}、
L_v=L_{d_v,\,0,\,w_v}。对内部单项式列，若 i≥d_u−w_u 则乘 L_u；若 j≥d_v−w_v 则再乘 L_v。所得整数对角阵 T 满足

$$
QT:=H^{-1}GT\in M_{d_ud_v}(\mathcal O_K),
\qquad
\det T=L_u^{w_ud_v}L_v^{w_vd_u}.
\tag{12.10}
$$

在 N12 中，系数分母全已清掉。U=det(QT) 是在全部实嵌入下非零的代数整数；它的可能新素数不被删去。

## 13. 移动分子的高度和全部共轭

R_{b,m} 不能视作固定高度。设

$$
\delta_\sigma=
\min_{D_\sigma(\zeta)=0}|1-\zeta|.
$$

由 D 的固定根插值，且所有根满足 |ζ|=1，

$$
\|\sigma(R_{b,m})\|_{[0,1]}
\le C_{q,\sigma}\delta_\sigma^{-m}.
\tag{13.1}
$$

其中 t^{-b} 在根上的绝对值为 1，所以 b 不贡献指数高度。固定 R,D 的插值常数已纳入 C_{q,\sigma}。

令 b=βn+O(1)、m=μn+O(1)，并定义

$$
F(\beta,\mu)
=(\beta+\mu)\log(\beta+\mu)-\beta\log\beta-\mu\log\mu,
$$

端点采用 0log0=0。实区间上 t^{2b}(1-t)^{2m} 的精确最大值给

$$
\|\rho_{b,m,\sigma}\|_\infty
\le C_{q,\sigma}
\exp\left[-2\{F(\beta,\mu)+\mu\log\delta_\sigma\}n\right].
\tag{13.2}
$$

记 g_\sigma=F(\beta,\mu)+\mu\log\delta_\sigma。原边界单项式 Gram 的算子范数一致有界，真实 Schur 补不超过边界 Gram，所以在指定关系下，

$$
\limsup \frac{\log b}{n^2}\le-4g_{\rm id}.
\tag{13.3}
$$

对其他嵌入，必须使用 (11.10)，得到

$$
\log|\sigma(b)|
\le4(-g_\sigma)_+n^2+O_{q,\sigma}(n).
\tag{13.4}
$$

因此只有核实全部 g_\sigma≥0 后，才能把其他嵌入收费降为 O(n)。

N12 的 D 在两个实嵌入下相同，且

$$
\delta=\sqrt{2-\sqrt3},\qquad
\log\delta=-\frac12\log(2+\sqrt3).
$$

对明确参数

$$
\boxed{b=m=d_u=d_v=n,\qquad c=1}
\tag{13.5}
$$

有 g_\sigma=2log2+logδ>0 对全部嵌入成立。指定衰减率为

$$
\boxed{
C_{\rm coord}
=8\log2-2\log(2+\sqrt3)
\approx2.911261650630.
}
\tag{13.6}
$$

其他嵌入在这组参数下确为 exp(O(n))，这个结论已经支付 R_{n,n} 的指数增长。

## 14. 对同一商逐行、逐列支付全部有限处费用

本节继续固定 N12 及 (13.5)。记
$\mathcal L(T)=\operatorname{lcm}(1,\ldots,\lceil T\rceil)$。
所有 cutoff 的 O(1) 均可用只依赖固定 R,D,S,M 的同一正整数替代；把该整数和固定 M 的分母因素纳入 c_q。不会出现随 n 增长而未收费的常数。

### 14.1 直接由原 x,y 多项式度数清源列

(11.8) 对 x^{M\ell} 的最大两个单变量矩指数分别不超过

$$
2b+2m+d_u+M\ell+O_q(1),\qquad
2b+2m+d_u+O_q(1).
\tag{14.1}
$$

对 y^{M\ell} 只是交换高、低界。在 (13.5) 下，可以用

$$
c_\ell=
c_q\,\mathcal L(5n+12\ell+O_q(1))
\mathcal L(5n+O_q(1))
\tag{14.2}
$$

清除该列全部原交叉矩。因为 H^{-1} 整，它也清除归一化源列 H^{-1}C_\ell。

有一组源列实际无需任何清整。相对于 Jacobi 参考，x^{M\ell} 的源函数准确为

$$
R_{b,m}(1-u)S(1-u)
(1-uv)^{M\ell+c-1}.
\tag{14.3}
$$

它是整系数多项式。若

$$
M\ell+c-1+\deg(R_{b,m}S)<d_u,\qquad
M\ell+c-1<d_v,
\tag{14.4}
$$

则完整源函数已在内部空间，H^{-1}C_\ell 就是它的整系数向量。因此 (13.5) 下有 n/12+O(1) 个 x 侧源列，连同常数列在适用时，可令 c_\ell=1。

y 侧源函数为

$$
R_{b,m}(1-u)S(1-u)(1-u)^{M\ell}
(1-uv)^{c-1-M\ell}.
$$

它通常不是多项式，所以不能把 (14.4) 的减免复制到所有 y 侧列。

### 14.2 顶部行用两个不同的 LCM

对于 x^{12\ell} 或 y^{12\ell} 所在的顶部行，可取

$$
a_\ell=
c_q\,
\mathcal L(16n+12\ell+O_q(1))\,
\mathcal L(4n+\max(n,12\ell)+O_q(1)).
\tag{14.5}
$$

这个较小乘积已经覆盖同一行的全部有限部分。逐项核查如下。

边界多项式 A_{n,n} 的次数至多 4n+w−2。同轴边界乘积的两个矩分母分别不超过 4n+12(n+\ell)+O(1) 和 4n+O(1)。异轴边界乘积中，一个分母不超过 4n+12\ell+O(1)，另一个不超过 4n+12n+O(1)。交叉内部块则由 (14.1) 给出 5n+12\ell+O(1) 与 5n+O(1)。这些都被 (14.5) 的两个不同上界覆盖。

还须核查原 λR/D 的有限移位项，不能只核多项式 A_{n,n}。设

$$
U_0(t)=\frac{(1-t^M)R(t)}{D(t)}\in\mathcal O_K[t].
$$

对 p,q 为非负 M 的倍数且 p>q，原非对角矩准确等于

$$
\frac1{p-q}
\sum_{k=0}^{(p-q)/M-1}
\sum_a\frac{(U_0)_a}{q+Mk+a+1}.
\tag{14.6}
$$

固定因子 M 可收入 c_q，而 (p−q)/M≤2n，已被 (14.5) 的较小 LCM 覆盖。每个剩余矩分母被较大 LCM 覆盖。

对 p=q=M\ell，原对角周期的移位有限部分为

$$
-\sum_{k=0}^{\ell-1}\sum_a
\frac{(U_0)_a}{(Mk+a+1)^2}.
\tag{14.7}
$$

两个 LCM 都包含这些平方分母的一份，因而 (14.5) 同样有效。至此原边界的全部周期有限移位也已计入。

### 14.3 完整整数行列式对和共同理想

令 A_{\rm top} 是以 (14.5) 为对角的 s 阶矩阵，
C_{\rm src} 是以 (14.2) 及合法减免 1 为对角的 s 阶矩阵。设置

$$
U=\det(QT),
$$

$$
V=\det\left[
\operatorname{diag}(A_{\rm top},H^{-1})
A^0
\operatorname{diag}(C_{\rm src},T)
\right].
$$

(12.10)、(14.1)–(14.7) 给 U,V∈O_K，且 U 无条件非零、V 在关系假设下非零。严格的同一商身份为

$$
b=\frac{V}{\Gamma U},\qquad
\Gamma=\det A_{\rm top}\det C_{\rm src}\in\mathbb Z_{>0}.
\tag{14.8}
$$

因此真实分母理想为

$$
\boxed{
\mathfrak d(b)
=(\Gamma U)(V,\Gamma U)^{-1}.
}
\tag{14.9}
$$

没有删去任何小素数、内部 determinant 的新素数或分子和分母的共同理想。下面的费用只是不使用该共同理想的合法充分上界。

## 15. 这组明确参数的完整数值预算

本节保留顶部行独立清整时的合法完整比较值。第 19 节进一步利用已经支付的源列因子，给出同一商的最新较小上界；最终数值以 (19.4) 为准。

由 log \mathcal L(T)=T+o(T)，逐行求和 (14.5)，连同两个实嵌入，得到顶部费用

$$
\begin{aligned}
\lim\frac{\log N(\det A_{\rm top})}{n^2}
&=4\int_0^1
\{16+12t+4+\max(1,12t)\}\,dt\\
&=\frac{769}{6}.
\end{aligned}
\tag{15.1}
$$

源列若全部收费，系数为

$$
4\int_0^1(10+12t)\,dt=64.
$$

合法免费 x 源的节约为

$$
2\int_0^{1/12}(10+12t)\,dt=\frac74.
$$

所以源费用为 249/4，完整边界费用为

$$
\boxed{
\lim\frac{\log N\Gamma}{n^2}
=\frac{769}{6}+\frac{249}{4}
=\frac{2285}{12}.
}
\tag{15.2}
$$

它严格小于将全矩阵统一按两个 28n LCM 收费所得的 448；这项下降完全来自逐行、逐源的真实清整及已证整源列。

N12 的最小正整数选择 c=1 具有 w_u=9,w_v=1。对 (13.5)，(12.9)–(12.10) 给

$$
\lim\frac{\log N(\det T)}{n^2}
=2\{9F(1,5)+2\log2\}.
\tag{15.3}
$$

在两个嵌入下，0<P_\sigma(u,v)≤14 于开单位方形成立。因此 G_\sigma≤14H，Q_\sigma 的全部特征值至多14，从而

$$
\log|N(\det Q)|\le2n^2\log14.
\tag{15.4}
$$

这里不需要把端点有零的 P 套入一个未证明的移动参数强 Szegő 公式；所用只是正 Gram 的准确比较。

综合 (14.9)–(15.4)，

$$
\boxed{
\limsup\frac{\log N\mathfrak d(b)}{n^2}
\le
A_{\rm coord}
:=\frac{2285}{12}
+2\{9F(1,5)+2\log2\}
+2\log14
\approx247.1279806057.
}
\tag{15.5}
$$

较早的 c=6 选择，内部费用为 2{19F(1,5)+22log2}+2log14≈138.5045462254，总费用为 328.9212128921。合法地降到 c=1，恰好节约

$$
20F(1,5)+40\log2\approx81.7932322864.
\tag{15.5a}
$$

第 13 节的单纯权保证率为 C_coord≈2.9112616506。第 16 节的完整边界 Gram 还给出 4log2，所以本族已证明的联合指定率是 5.6838503729，其他共轭费用为 o(n²)。这一组已经完整核算的新商所写证书，净系数为

$$
A_{\rm coord}-C_{\rm coord}-4\log2
\approx241.4441302328>0.
\tag{15.6}
$$

这是一族新的、每个构件都已闭合的条件性整数范数构造；(15.6) 明确说明它尚未给出猜想所需的负预算。

### 15.1 所写简单估计的全参数限制

对于固定比例 b/n→β,m/n→μ，本节顶部两个 LCM 的高、低 cutoff 分别至少为
2(β+μ)n+M(n+\ell)+O(1) 和 2(β+μ)n+M\ell+O(1)。仅顶部行的范数费用就至少为

$$
\{8r(\beta+\mu)+4rM\}n^2+o(n^2).
$$

U 是非零代数整数，故 |NU|≥1；其实际范数和所有源清整因子不能提供负费用。另一方面，N12 的 δ<1，故 (13.2) 的权上界连同第 16 节的完整边界形状，得到的指定保证率至多

$$
4\{F(\beta,\mu)+\mu\log\delta\}+4\log2
\le4(\beta+\mu)\log2+4\log2.
$$

对 N12 的全部 β,μ≥0，顶部收费已经严格超过这个保证率。因此仅调节本节固定比例参数，不能使“顶部双 LCM 清整、权上确界与共同完整边界 Gram”这组特定证书获胜。若 g_\sigma<0，其他嵌入还会产生 (13.4) 的非负二次费用，更不会改善这个判断；没有把该区域误记成 O(n)。

此限制不排除更小的真实 scalar 分母、(14.9) 中的充分共同理想约消，也不排除在同一内部取得超过单纯权上界的新解析行列式收益。它准确标出新族接下来必须改变的量，而不是把未证明的约消当成已获收益。

## 16. 保留完整边界 Gram 的共同解析增益

本节把已核算的新坐标族与完整边界形状合并。令 H_B 是原边界
B=(1,x^M,\ldots,x^{Mn},y^M,\ldots,y^{Mn}) 在 dxdy 下的 Gram，令

$$
C_{n+1}^{(M)}
=\left(\frac1{M(i+j)+1}\right)_{0\le i,j\le n}.
$$

把每个 x 轴和 y 轴单项式减去它的均值后，两轴之间的中心化交叉块为0，两个对角块相同。因此

$$
\det H_B=(\det C_{n+1}^{(M)})^2.
\tag{16.1}
$$

Cauchy determinant 乘积公式及 Stirling 给

$$
\log\det H_B=-4\log2\,n^2+o(n^2).
\tag{16.2}
$$

详细独立推导和精确检查同时见 [BOUNDARY_DETERMINANT_ZH.md](BOUNDARY_DETERMINANT_ZH.md)。

对新坐标族，内部逼近全部选为0已经合法。由 (13.2)，指定关系下的真实 Schur 补满足完整矩阵不等式

$$
0<S_n\le C e^{-2gn}H_B.
$$

所以

$$
\log b_n
\le-\{4g+4\log2\}n^2+o(n^2).
\tag{16.3}
$$

这证明第 15 节使用的联合率，不改变任何分母或其他嵌入的处理。

交叉形也有共同候选 P_l(t)B_j，其残差密度至多 Cχ^{-2l}。因此 (5.2) 可以加强为

$$
\limsup\frac{\log b_{n,\mathcal I}}{n^2}
\le-\{4\tau\log\chi+4\log2\}.
\tag{16.4}
$$

这并未改变第 5 节的当前证书限制：重新保留必需的顶部费后，

$$
\begin{aligned}
\mathcal A_{\rm cross}(\tau)
-4\tau\log\chi-4\log2
\ge{}&
8rM-4\log2\\
&{}+\tau(2M\kappa_W-4\log\chi)
+\kappa_W\tau^2+4r\tau>0.
\end{aligned}
$$

这里用到 (5.2) 各列共享同一个残差因子；对逐列不同的内部逼近，不能未经证明另加 (16.2)。

## 17. 低 x 源的真实 Schur 尾式与严格指数收益

整源列不仅减少有限处费用。本节给出它们在新坐标内部产生的实际解析约消。结果使用 c=1、b=m=d_u=d_v=n，不改变第 14 节的同一个整数行列式商。

### 17.1 精确尾式

固定任一实嵌入，令 H 表示参考内积

$$
\langle f,g\rangle_H
=\int_0^1\int_0^1u^{2n+1}(1-u)^{2n}f(u,v)g(u,v)\,du\,dv.
$$

令 V 为两个次数均小于 n 的多项式空间，Π 为 H 正交投影，且

$$
P=W(1-u)(1-uv),\qquad
Q=\Pi P|_V,\qquad E=(I-\Pi)P|_V.
$$

用参考权 P\,dH 等距表示原边界，x^{M\ell} 对应

$$
g_\ell=\frac{R_{n,n}(1-u)}{D(1-u)}
(1-uv)^{M\ell-1}.
$$

其源函数为

$$
F_\ell=P g_\ell
=R_{n,n}(1-u)S(1-u)(1-uv)^{M\ell}.
\tag{17.1}
$$

若 (14.4) 成立，则 F_\ell∈V。真实加权正交投影准确为 c_\ell=Q^{-1}F_\ell。于是

$$
P(g_\ell-c_\ell)=-Ec_\ell,
$$

从而低 x 边界对应的真实 Schur 子块满足

$$
\boxed{
(S_n)_{\ell k}
=\left\langle E Q^{-1}F_\ell,\,
P^{-1}E Q^{-1}F_k\right\rangle_H.
}
\tag{17.2}
$$

它是实际残差的精确全局公式。对所有嵌入，此式陈述的都是真实 Gram 的 Schur 补；只有指定原关系成立时，才把其完整行列式等同于有限部分辅助数。

E 只依赖 P 的固定乘法带宽。在 Jacobi 张量正交基中，P 的带宽为 u 方向9、v 方向1。公式 (17.2) 不以这个带宽或秩本身推出小量；下面给出所需的统一谱隙。

### 17.2 移动 Jacobi 权使角点零不破坏统一谱隙

对一维权 w(u)=u^A(1-u)^B，A≥0、B>0，及次数至多 d 的实多项式 p，记

$$
I=\int w p^2,\qquad
J=\int w\frac{u}{1-u}p^2,\qquad
K=d(d+A+B+1).
$$

分部积分给

$$
BJ=(A+1)I+2\int w u p p'.
$$

Jacobi 微分方程和正交展开给导数能量不等式

$$
\int w u(1-u)(p')^2\le KI.
$$

因此

$$
\frac JI\le
\left[
\frac{\sqrt K+\sqrt{K+B(A+1)}}B
\right]^2.
\tag{17.3}
$$

再由 Cauchy 不等式，

$$
\int w(1-u)p^2
\ge\frac I{1+J/I}.
\tag{17.4}
$$

对 A=2n+1、B=2n、d=n−1，

$$
K=(n-1)(5n+1),\quad K+B(A+1)=9n^2-1,
$$

故

$$
\int w(1-u)p^2
\ge\frac{3-\sqrt5}{6}\,I.
\tag{17.5}
$$

对 v 积分后，(17.5) 同样适用于整个 V。

N12 的全部实嵌入满足 W≥3/4。该安全下界可以直接复核：D≥3/4，而 S≥1。后者令 z=t²，把
(4−4z+3z²)²−27z(1−z)²
写成四次 Bernstein 基，系数依次为
16,5/4,13/6,6,9，全部正，且 4−4z+3z²>0，即得。

由于 1−uv≥1−u，又有 P≤14，于是 Q 在 H 正交基中具有与 n 无关的谱区间

$$
\boxed{
a_0 I\le Q\le14I,\qquad
a_0=\frac{3-\sqrt5}{8}>0.
}
\tag{17.6}
$$

这没有错误地声称 P 在闭方形逐点有正下界；正下界来自移动 Jacobi 权和次数限制。

另外，对次数至多 n+8 的多项式，(17.3) 仍给统一常数。n≥19 时可取 K≤9n²、B(A+1)≤5n²，所以

$$
\int\frac{w}{1-u}p^2
\le \frac{27+6\sqrt{14}}4\int w p^2.
\tag{17.7}
$$

这准确控制了 (17.2) 的 P^{-1} 角点因子；E 输出的 u 次数至多 n+8。

### 17.3 固定带宽尾的指数衰减

定义

$$
\vartheta=
\frac{\sqrt{14}-\sqrt{a_0}}{\sqrt{14}+\sqrt{a_0}}
\in(0,1).
$$

函数 1/x 在 [a_0,14] 上的 Chebyshev 展开给次数不超过 k 的多项式 q_k，并有

$$
\sup_{[a_0,14]}|x^{-1}-q_k(x)|
\le C\vartheta^{k+1}.
\tag{17.8}
$$

源 F_\ell 在 Jacobi 张量基中的支持至多为
i≤M\ell+z_n、j≤M\ell，其中 z_n=deg(R_{n,n}S)≤7。由于 Q 的带宽为9/1，取

$$
k_\ell=
\max\left(0,\left\lfloor
\frac{n-10-z_n-M\ell}{9}
\right\rfloor\right)
$$

时，在 k_\ell≥1 的范围内有 E q_{k_\ell}(Q)F_\ell=0。因此 (17.8) 给

$$
\|E Q^{-1}F_\ell\|_H
\le C\vartheta^{k_\ell}\|F_\ell\|_H.
$$

结合 (17.2)、(17.7)、P≤14 以及
$\|F_\ell\|_H^2\le14\|g_\ell\|_{PH}^2$，得到

$$
\boxed{
\|(I-\Pi_{PH})g_\ell\|_{PH}^2
\le C e^{-2gn}\vartheta^{2k_\ell}.
}
\tag{17.9}
$$

对 k_\ell=0 的有限宽尾区直接用未逼近的边界范数，调整常数即可。所有常数均与 n,\ell 无关。这个估计是真实 Schur 残差的改进，而非仅仅源投影的系数界。

对 0≤\ell≤n/M+O(1) 求和，

$$
\sum_\ell k_\ell=\frac{n^2}{18M}+O(n).
$$

在全部其他边界列采用零内部候选，再用 Hadamard，得到同一辅助数的另一个严格二次率：

$$
\boxed{
\limsup\frac{\log b_n}{n^2}
\le-\left\{4g+\frac{\log(1/\vartheta)}{9M}\right\}.
}
\tag{17.10}
$$

因此这组整源列确实提供正的解析收益。这里的逐列残差因子并不共同，故不能把 (17.10) 的新增项自动叠加到第 16 节的 4log2。当前已证的最佳指定保证取两个合法界中较大的率；本稿第 15 节完整预算采用的是更强的 (16.3)。

## 18. 可复算入口与证据范围

运行：

    python3 check_coordinate_jacobi.py --output coordinate_jacobi_checks.json

只需 Python 3 标准库。程序使用整数、Fraction 及 Q(sqrt3) 的成对有理数运算，检查两参数 Jacobi 正交与整逆、固定宽投影、交叉形投影、非张量 beta 新素数、移动分子的余式身份、坐标前后内部和源矩的独立精确积分，以及二次域分母理想公式。它同时复算 c=6 与 c=1 的真实带宽，并记录两组完整系数的差。

共享清整补记之前的基线运行通过 5115 项精确检查，包含 144 个坐标前后内部矩、192 个坐标前后源矩、1062 个实际固定宽尾系数清整检查，以及 Jacobi 微分方程、Hardy 分部积分和 S_3≥1 的 Bernstein 证书。第 19 节另加203066项针对新分母分配的检查；当前完整入口共覆盖208181项。基线运行约8秒；速度只作复现参考。

JSON 中的有限诊断和小数用于复核等式、例子与已经证明公式的取值；全阶不等式依赖本稿的证明，不依赖有限实验外推。实际未解量仍是足以使同一商的整数范数矛盾闭合的新增全阶收益，尤其 (14.9) 的真实共同理想。

## 19. 最后一次确定改进：顶部与已清源列共享矩分母

本节改进第 14 节同一个辅助数的充分清整。内部 T、U=det(QT)、全部源列因子 C_src 及低 x 源的免费集合保持原定义，只把顶部第 i 行因子替换为

$$
a_i^{\rm sh}
=c_q\,\mathcal L(16n+12i+O_q(1))
\mathcal L(5n+O_q(1)).
\tag{19.1}
$$

这次必须核查整个左右清整后的矩阵；不要求顶部行在尚未乘源列因子时独立清掉所有边界条目。

### 19.1 每个分母因子的实际分配

对 A_{n,n}(t) 的一个单项式 t^k，k≤4n+w−2：

- 同轴边界 B_iB_j 的两个矩分母分别至多 4n+12(i+j)+O(1) 和 4n+O(1)，由 (19.1) 的高、低 LCM 分别支付。
- 异轴条目的两个分母为 k+12i+1、k+12j+1。行侧分母由 (19.1) 的高 LCM 支付。如果第 j 列不是免费源，其原源因子已经含有 $\mathcal L(5n+12j+O(1))$，足以支付列侧分母。
- 若该列是免费 x_j，则 12j≤n+O_q(1)，列侧分母至多 5n+O_q(1)，由 (19.1) 的低 LCM 支付。常数列属于这个情形。
- 上侧交叉块的两个分母仍分别至多 5n+12i+O(1)、5n+O(1)，由 (19.1) 本身清掉。

这里不存在共同素数的漏费：若 d_i|L_i、d_j|E_j，则严格有 d_i d_j|L_iE_j。即使两个分母共享同一个素数，各份 valuation 仍分别由两个因子累加支付；没有把两个分母的乘积错误地换成它们的最小公倍数。

原周期的非对角有限移位由 (14.6) 支付：矩指标由顶部高 LCM 支付，除去固定 M 后的指数差≤2n 由顶部低 LCM 支付。对角移位必须另外核对平方分母：非免费列用顶部高 LCM 与源高 LCM 各支付一份；免费列的指数≤n+O(1)，用顶部高、低 LCM 各支付一份。因此 (14.7) 也完整保留。

### 19.2 同一标量商与新的最终费用

令 $A_{\rm sh}=\operatorname{diag}(a_i^{\rm sh})$，设置

$$
V_{\rm sh}
=\det\left[
\operatorname{diag}(A_{\rm sh},H^{-1})
A^0\operatorname{diag}(C_{\rm src},T)
\right],\qquad
\Gamma_{\rm sh}=\det A_{\rm sh}\det C_{\rm src}.
$$

前述分配证明 $V_{\rm sh}\in\mathcal O_K$，并且对原先那个 b 准确有

$$
b=\frac{V_{\rm sh}}{\Gamma_{\rm sh}U},
\qquad
\mathfrak d(b)
=(\Gamma_{\rm sh}U)(V_{\rm sh},\Gamma_{\rm sh}U)^{-1}.
\tag{19.2}
$$

没有更换辅助数，也没有假定新的约消。

顶部范数费降为

$$
4\int_0^1(16+12t+5)\,dt=108.
$$

源费仍为249/4，故最终边界费为

$$
\boxed{
108+\frac{249}{4}
=\frac{681}{4}=170.25.
}
\tag{19.3}
$$

第 15 节的2285/12仍是合法但冗余的旧上界。新旧边界费严格相差121/6。对本稿固定 S_3、c=1 的数值族，新的最终完整系数为

$$
\boxed{
A_{\rm coord,sh}
=\frac{681}{4}
+2\{9F(1,5)+2\log2\}
+2\log14
=226.961313939031\ldots.
}
\tag{19.4}
$$

旧 c=1 的247.127980605698保留为比较。已证指定率仍为5.683850372870；新的净系数为

$$
221.277463566162\ldots>0.
$$

本节没有额外增加任何解析收益。

对于固定比例 b/n→β,m/n→μ，共享后的顶部高、低 cutoff 分别至少为
2(β+μ)n+M(n+i)+O(1) 和 2(β+μ)n+O(1)。因而仅顶部费仍至少为

$$
\{8r(\beta+\mu)+3rM\}n^2+o(n^2).
$$

这依旧严格超过 N12 当前权上界与完整边界 Gram 的保证
4(β+μ)log2+4log2，故无需重新启动比例参数扫描。

同样的分母分配也适用于已经另行完整构造的半周期坐标族：保留其源列的真实 2 幂和全部非免费源 LCM，顶部低 LCM 改为5n 后，顶部 LCM 费为72、源 LCM 费为97/2，总和241/2；联合清掉系数分母所需的4log2保持不变。半周期族使用自己的 $\widetilde R,\widetilde D,\widetilde S$，不把本稿 S_3 的14上界移过去。

共享清整最初只重放了有变化的验证：

    python3 check_coordinate_jacobi.py --shared-lcm-only --output coordinate_jacobi_checks.json

203066项新增精确检查全部通过，覆盖12步和6步边界、免费源临界两侧、有限多项式的每个可能单项式次数、共同素数的重复次数，以及周期对角平方分母。该针对性阶段没有重新运行基线。最终交付阶段已由 `reproduce.py` 在临时副本中执行全部九个程序；其中本脚本完整执行全部208181项，当前 JSON 是这次完整运行的结果。




