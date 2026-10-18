# 原饱和内部的 D/S 联合极点：固定列数表示与次二次总质量

日期：2026-10-18。继承同一原饱和内部，不修改已提交包。本文是本次直接推导；尚未给出完成 Milnor 猜想所需的充分共同理想下界，也不把原 CRT 或公共行饱和结果重新登记为发现。

## 1. 实际对象与本次结论

令 $K$ 为固定原实数域，$D,S\in\mathcal O_K[t]$，
$a=\deg D\ge1$，$1\le b=\deg S\le a$，$W=DS$。
假定 $S$ 在至少一个实嵌入的 $[0,1]$ 上严格正。原 Bézout 规范的 $S=S_0+cD$、$\deg S_0<a$ 满足 $b=a$；原 $N=12$ 两个规范都属于这一情形。

取 $d\ge a$，并记

$$
V_d=K[x,y]_{\deg_x,\deg_y<d},\qquad
M_P=P_d\mu_{P(xy)}|_{V_d},\qquad
T_d=2d+a+b-1.
$$

$P_d$ 是原无权双变量积分内积下的矩形正交投影。$M_W$ 正是原 Hilbert 左归一化内部，$M_S$ 是同一矩形中压缩乘 $S$ 的算子。

以下大素理想均满足其下有理素数 $p>T_d$，且 $D_a,S_b$ 为单位。固定多项式的首系数坏集最终全被 $T_d$ 覆盖，所以没有丢掉随 $d$ 出现的新素数。

本次证明两个全阶结果。

**定理 A：固定秩联合正交余项。** 在上述局部整数环 $\mathcal O$，考虑

$$
\mathcal H_{d;a,b}
=\{h\in\mathcal O[x,y]_{\deg_x,\deg_y<d+b}:
P_dh=0,\ P_d(D(xy)h)=0\}.
$$

该模包含在一个通过局部整可逆消元明确构造的自由秩 $2ab$ 模内；余下条件由 $O_{a,b}(d)$ 行给出。当 $b=a$ 时没有余下条件，故

$$
\boxed{\mathcal H_{d;a,a}\simeq\mathcal O^{2a^2}.}
\tag{1.1}
$$

这个表示在每个 $\mathcal O/\mathfrak P^h$ 上保持有效，不能只理解为模 $\mathfrak P$ 的维数公式。

**定理 B：实际联合极点的全部大素数质量。** 定义

$$
\mathcal I_{S,d,\mathfrak P}
=\{v\in K_{\mathfrak P}^{d^2}:M_Sv\in\mathcal O^{d^2},\ M_Wv\in\mathcal O^{d^2}\}/\mathcal O^{d^2}.
$$

存在一个至多 $2ab$ 列、$O_{a,b}(d)$ 行的矩阵 $\mathcal R_d$，与原叠置矩阵
$\left(\begin{smallmatrix}M_S\\M_W\end{smallmatrix}\right)$
在全部上述素理想处具有相同的非单位 Smith 指数。它的清整费用只涉及原 cutoff 与固定首系数；固定嵌入下的清整后条目高度为 $O_{K,D,S}(d\log d)$。从而

$$
\boxed{
\sum_{p>T_d}\ \sum_{\mathfrak P\mid p}
f_{\mathfrak P}\ell_{\mathcal O}(\mathcal I_{S,d,\mathfrak P})\log p
=O_{K,D,S}(d\log d).
}
\tag{1.2}
$$

所有深层赋值均包含在 (1.2) 内；不是把模素数秩当作长度。这个模中的极点对原 $RSB$ 边界输出全部不可见。因此，“由乘 $S$ 后已经整来确保不可见”这一真实机制所能贡献的大素数质量为次二次量级。

此结论没有给原完整 $G_n$ 的上界。公共行不可达模、其他边界不可见模以及同一 Schur 矩阵的标量零点仍可能贡献抵扣。

## 2. 局部整基与精确外带

写 $L_j(x)=P_j(2x-1)$ 为移位 Legendre 多项式。其展开和递推为

$$
L_j(x)=\sum_{k=0}^j(-1)^{j-k}\binom jk\binom{j+k}k x^k,
\qquad
xL_j=\frac{j+1}{2(2j+1)}L_{j+1}+\frac12L_j+
\frac{j}{2(2j+1)}L_{j-1}.
\tag{2.1}
$$

同时 $\int_0^1L_iL_j=\delta_{ij}/(2i+1)$。这些恒等式亦可从 Rodrigues 公式分部积分证明。

对 $j<d+b$，首系数 $\binom{2j}{j}$ 的所有素因子不超过 $2d+2b-2<T_d$，因为 $b\le a$。范数分母 $2j+1$ 也不超过 $T_d$。故在本稿的大素理想处，$L_0,\ldots,L_{d+b-1}$ 是真正的局部整基，投影只是删除高次数坐标。

乘 $x^\nu$ 的 Legendre 矩阵具有带宽 $\nu$。从 $L_k$ 到 $L_{k-\nu}$ 的极端系数只有一条路径，恰为

$$
\eta_{k,\nu}
=\prod_{j=0}^{\nu-1}\frac{k-j}{2(2(k-j)+1)}.
\tag{2.2}
$$

本文使用的这些 $k$ 均不超过 $d+b-1$，所有非零分子、分母的素因子均在 $T_d$ 内，所以 (2.2) 为局部单位。这里没有把一般非零代数系数当作单位；$D_a,S_b$ 的固定坏集另行保留。

## 3. 证明定理 A：整可逆地解掉全部增长方向

先用 $P_dh=0$。存在唯一表示

$$
\begin{aligned}
h={}&\sum_{i=0}^{b-1}L_{d+i}(x)A_i(y)
 +\sum_{j=0}^{b-1}B_j(x)L_{d+j}(y)\\
 &+\sum_{i,j=0}^{b-1}c_{ij}L_{d+i}(x)L_{d+j}(y),
\end{aligned}
\tag{3.1}
$$

其中 $A_i,B_j$ 的次数均小于 $d$。参数数为 $2bd+b^2$，每一步都在局部整基中完成。

### 3.1 先解两个长边

置 $m=d-a\ge0$，并对每个 $0\le i<b$ 取输出的 $x$ 次数
$r_i=d-a+i$，同时取全部 $y$ 次数 $<m$。

在这些行，第二项和双高次项完全不贡献：它们的 $y$ 次数至少为 $d$，而乘 $y^\nu$，$\nu\le a$，最多下降到 $d-a=m$。

对第一项，$L_{d+\ell}(x)$ 只能在 $\ell\le i$ 时贡献。若 $\ell=i$，恰需下降 $a$ 步，故只有最高项 $D_a$ 贡献。于是第 $i$ 组方程为

$$
D_a\eta_{d+i,a}\,\pi_m(y^aA_i)
 +\sum_{\ell<i}\sum_{\nu=0}^a
 D_\nu\,c_{\nu,r_i,d+\ell}\,\pi_m(y^\nu A_\ell)=0,
\tag{3.2}
$$

其中 $c_{\nu,r,k}$ 是乘 $x^\nu$ 的实际 Legendre 系数；带宽自动使不可能的项为零。

把每个 $A_i$ 分成次数 $<m$ 的部分与 $L_m,\ldots,L_{d-1}$ 的 $a$ 个自由系数。映射

$$
K_{m,a}=\pi_m\mu_{x^a}|_{K[x]_{<m}}
\tag{3.3}
$$

是局部整可逆的。其单项式矩阵为 $H_m^{-1}H_{m,a}$，这里

$$
(H_m)_{ij}=\frac1{i+j+1},\qquad
(H_{m,a})_{ij}=\frac1{i+j+a+1}.
$$

Cauchy 行列式公式直接给

$$
\det K_{m,a}
=\prod_{i,j=0}^{m-1}\frac{i+j+1}{i+j+a+1}.
\tag{3.4}
$$

全部整数因子不超过 $2m+a-1\le T_d$；矩阵和逆也只在这些素数处有极点。因此可按 $i=0,1,\ldots,b-1$，利用 (3.2) 逐次整可逆地解出所有 $A_i$ 的低次部分。

交换 $x,y$，同样解出全部 $B_j$ 的低次部分。两组所选输出行互不重合。至此仅剩 $2ab$ 个最高条带系数与 $b^2$ 个 $c_{ij}$。

### 3.2 再解有限角落

取输出次数对 $(r_i,r_j)$，$0\le i,j<b$。来自 $c_{\ell k}$ 的项只能满足 $\ell\le i,k\le j$。对角项 $c_{ij}$ 的系数恰为

$$
D_a\eta_{d+i,a}\eta_{d+j,a},
\tag{3.5}
$$

这是局部单位。因此按字典序解掉全部 $c_{ij}$；不存在对增长维矩阵进行未收费求逆的步骤。

这已在全部 $\mathcal O/\mathfrak P^h$ 上给出一个由 $2ab$ 个自由坐标参数化的饱和解模，满足所选的 $P_d(Dh)=0$ 方程。其余方程直接保留。

当 $a=b$ 时，$P_d(Dh)$ 的支撑只能在最高宽度 $a$ 的条带。所选两长边和角落恰覆盖这个条带的所有 $2ad-a^2$ 个坐标，因此没有其余方程。自由秩准确为

$$
(2ad+a^2)-(2a(d-a)+a^2)=2a^2.
$$

当 $b<a$ 时，仍保留所有未选中的输出行，故只是嵌入秩 $2ab$ 模，不能把它们删掉后声称恰好 $2ab$ 维。定理 A 得证。

## 4. 从高尾多项式恢复实际联合内部核

对任意 $\mathcal O/\mathfrak P^h$ 上的 $u\in V_d$，令
$h=S(xy)u$。因为 $S_b$ 为单位，沿指数差的单项式除法证明乘 $S$ 为分裂单射，其像恰为所有在该商环上被 $S(xy)$ 整除的、次数界 $<d+b$ 的多项式。因此

$$
M_Su=0,\ M_Wu=0
\quad\Longleftrightarrow\quad
P_dh=0,\ P_d(Dh)=0,\ h\equiv0\pmod {S(xy)}.
\tag{4.1}
$$

以定理 A 的 $2ab$ 个自由系数为 $z$，写实际高尾多项式为 $h=H_dz$。定义 $\mathcal R_dz$ 为：

1. $b<a$ 时所有尚未使用的 $P_d(DH_dz)$ 坐标；
2. $H_dz$ 除以 $S(xy)$ 的全部正常余式坐标。

条目均通过已经显示的投影、固定深度消元及沿对角线除法得到。行数为 $O_{a,b}(d)$，列数为 $2ab$。它准确保留 $S$ 条件及所有有限角落。

由 (4.1)，对每个 $h\ge1$ 都有实际核的同构

$$
\ker\!\left(
\begin{pmatrix}M_S\\M_W\end{pmatrix}
\bmod\mathfrak P^h\right)
\simeq
\ker(\mathcal R_d\bmod\mathfrak P^h).
\tag{4.2}
$$

在特征零，$M_S$ 因正定性可逆，所以 $\mathcal R_d$ 具有满列秩。对任意满列秩整矩阵，模 $\mathfrak P^h$ 核的长度是 $\sum_i\min(h,e_i)$。全部 $h$ 的长度确定全部正 Smith 指数。因此 (4.2) 保留所有非单位 Smith 层，不只保留第一层秩。

特别，实际 $\ker M_S\cap\ker M_W$ 的每个剩余域维数至多 $2ab$；常规 $b=a$、$N=12$ 中此上限为 $32$。这并没有断言该交核一定达到 $32$。

## 5. 清整与固定列数的算术收益

这里必须计算小表示的系数高度，不能仅凭列数固定宣布线性费用。

### 5.1 一变量逆的精确费用

对 $m\ge1$，移位 Hilbert 逆有完全显式整数条目

$$
\begin{aligned}
(H_{m,a}^{-1})_{ij}
={}&(-1)^{i+j}(i+j+a+1)
\binom{m+i+a}{m-j-1}
\binom{m+j+a}{m-i-1}\\
&\hspace{12mm}\cdot
\binom{i+j+a}{i}\binom{i+j+a}{j}.
\end{aligned}
\tag{5.1}
$$

可把右端乘 Cauchy 矩阵逐项验证，或由 Cauchy 逆的插值证明导出。因所有二项式上标为 $O(d)$，条目绝对值为 $\exp(O_a(d))$。$K_{m,a}^{-1}=H_{m,a}^{-1}H_m$ 因而可用 $(2m-1)!$ 清整，条目和清整数的对数均为 $O_a(d\log d)$。

Legendre 系数本身为整数且大小 $\exp(O(d))$。反方向的变换可用

$$
x^k=\sum_{j=0}^k
(2j+1)\frac{(k!)^2}{(k-j)!(k+j+1)!}L_j(x).
\tag{5.2}
$$

对所用的 $k<d+b$，统一阶乘 $(2d+2b-1)!$ 清除这些分母，其素数均不超过 $T_d$，对数为 $O(d\log d)$。

原投影的矩分母至多 $T_d$，也可用 $T_d!$ 粗清整。式 (3.2) 的消元深度为固定 $b$，式 (3.5) 的深度为固定 $b^2$，所以只需上述清整数的固定次幂与固定首系数的固定次幂。单次矩阵求和最多引入 $O(\log d)$ 的附加高度。

最后除以固定 $S(xy)$：每条对角线至多进行 $d+b$ 步一变量长除法。其递推系数固定，逆首系数支持固定，系数大小至多再乘 $\exp(O_{K,S}(d))$。

因此存在正整数 $g_d$，全部素因子仅在 $p\le T_d$ 或固定首系数支撑内，使

$$
g_d\mathcal R_d\in\operatorname{Mat}_{O(d),\,2ab}(\mathcal O_K),
\qquad
\log g_d+max_{\sigma,i,j}
\log^+|\sigma((g_d\mathcal R_d)_{ij})|
=O_{K,D,S}(d\log d).
\tag{5.3}
$$

这个粗估计已是次二次，不需要调用素数定理或优良子列。

### 5.2 所有联合极点长度的总和

取 $g_d\mathcal R_d$ 任一非零满列子式 $\delta_d$。存在性由满列秩保证；其阶数最多 $2ab$，所以 Hadamard 或 Leibniz 公式给

$$
\log|N_{K/\mathbb Q}(\delta_d)|=O_{K,D,S}(d\log d).
\tag{5.4}
$$

在讨论的大素理想处，$g_d$ 为单位；最大子式理想的赋值等于全部正 Smith 指数之和，并且不大于 $v_{\mathfrak P}(\delta_d)$。由 (4.2) 它就是原联合极点模的长度。对全部大素理想求和，得到 (1.2)。

这同时控制固定高阶赋值和随 $d$ 新出现的素数；没有把某一个素数的首层维数乘以假定的深度。

## 6. 原 $RSB$ 边界确实看不见这些联合极点

回到原边界 $B=(1,x^M,\ldots,x^{Mn},y^M,\ldots,y^{Mn})$。
原截断保证 $RB\in V_d$ 且 $RSB\in V_d$。设 $F=RSB$ 为 Hilbert 左归一化的源矩阵，$H_d$ 为原无权 Hilbert Gram。准确有

$$
F=M_S(RB),\qquad
M_S^{\mathsf T}H_d=H_dM_S.
\tag{6.1}
$$

任取 $[v]\in\mathcal I_{S,d,\mathfrak P}$，则

$$
F^{\mathsf T}H_dv
=(RB)^{\mathsf T}H_dM_Sv\in\mathcal O^s.
\tag{6.2}
$$

所以它在真实输出 $F^{\mathsf T}H_dv\bmod\mathcal O^s$ 中确实消失。在原可达极点模中，由这条机制保证消失的部分是 $\mathcal I_{S,d,\mathfrak P}$ 的子模，故其所有大素数总长度也是 $O(d\log d)$。

这个结论比“CRT 的 $S$ 源分量为零”更具体：它同时涉及原投影、真实 $D/S$ 耦合和高深度局部格。它只界定乘 $S$ 后整这一充分机制。仅由有限的 $2n+1$ 个输出为整，不能反推整个 $M_Sv$ 为整；也不能用本定理替代完整共同理想中的其他不可见项或标量零点项。

同样，叠置矩阵的最大子式理想通常不等于 $(\det M_S,\det M_W)$。两个内部行列式可能在同一素理想退化于不同的方向，叠置矩阵却满列秩。因此 (1.2) 也不能改写为这两个内部行列式的 gcd 上界。

## 7. 实际精算复核

脚本 `check_joint_boundary.py` 从矩积分定义构造叠置矩阵，未使用随机矩阵替代真实算子。

- 对 $a=b=1,2,3,4$ 的七组固定索引，联合正交余项维数和一般上限全部吻合；$b<a$ 时没有误报等号。
- 对原 $N=12$、$q=(1,-2)$、$S=S_0+3D$、$d=19$，在 $p=3121$、$\sqrt3\equiv2421$ 处，作用在 $V_{23}$ 上的 $(P_{19},P_{19}D)$ 恰有 $32$ 维核。
- 同一分支上重新形成 $361$ 维的 $M_S$ 与 $M_{DS}$ 等价 Gram 矩阵：前者满秩 $361$，后者秩 $360$，叠置后满列秩 $361$。此前真实存活的一重内部极点不属于本稿的 $S$ 联合极点模。

结果写入 `joint_boundary_checks.json`。这些是公式与实际对象核验；定理的全阶和高深度范围由 §§2–5 的整消元及高度证明给出。

## 8. 对下一步算术目标的准确影响

常规 $d_n=Mn+O(1)$ 下，本定理给出的真实 $S$ 联合极点机制只有 $O_{M,q}(n\log n)$ 大素数质量。它不能单独承担前稿精确账本中需要的二次抵扣。

本稿没有证明原 $G_n$ 的二次主项，也没有给 $P_n+G_n-H_{\mathrm{small},n}$ 的充分下界。仍需分析那些仅在原有限 $M$ 步边界上不可见、但 $M_Sv$ 本身并不整的极点，以及同一边界 Schur 矩阵的局部零点。不能由这里的固定秩表示直接声称 Milnor 猜想已闭合。

继承资料：

- 原完整饱和对象与周期：[mellin-constructions](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/mellin-constructions.md)。
- 原有限矩形 CRT 与全部 $S$ 条件：[strip-reduction 报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/strip-reduction-20261005/REPORT_READABLE_ZH.md)。
- 原共同理想三项分解与固定素理想：[已提交饱和补充](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/saturated-carry-20261018/BOUNDARY_VISIBILITY_ZH.md)。

本稿的联合外带核、固定列数高深度表示及次二次范数上界由本文推导，没有主张文献优先权。
