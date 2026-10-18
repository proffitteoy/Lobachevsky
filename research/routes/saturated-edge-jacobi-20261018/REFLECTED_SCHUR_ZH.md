# 线路③：完整边界商的中央进位反射与实际局部剩项

日期：2026-10-18。本文沿用 `SMITH_REFLECTION_ZH.md` 已证的中央进位反射，继续处理同一个完整辅助数，而不只处理内部行列式的支撑。全部计算使用原 N12 数据 `q=(1,-2), S=S0+12D`。

**结果。** 局部可逆的 $d^2-t^2$ 维大块可以从分子、分母同时精确消去。剩下 $t^2$ 维内部核及其实际边界配对；进一步按 Smith 单位层消元后，只剩正层与边界。N12 第一进位带还给出同一标量的局部分母上界

$$
v_P\mathfrak d(b_n)\le E_{+,P}(d)+\operatorname{rank}\overline{\widehat E}.
$$

这个结论没有把模 p 支撑升级成长度相等，也没有证明足以闭合范数的总抵扣。精确的实际例子表明边界剩项可以留在最终标量中：n=2、p=47 的两个素理想处，内部正质量为零，但完整辅助数的真实分母赋值均恰为 2。

## 1. 同一原对象与归一化

用 $R(t)$ 专指原分子多项式，避免与以下内部比例算子混淆。令

$$
C_{d,a}=\left(\frac1{i+j+a+1}\right)_{i,j<d},\quad
H_d=C_{d,0}\otimes C_{d,0},\quad H_{d,w}=C_{d,w}\otimes C_{d,w}.
$$

原内部 Gram 与交叉矩阵分别为 G、$\mathsf C$，原边界的有限周期部分为 $E^0$。以内部在前的顺序写

$$
A^0=\begin{pmatrix}G&\mathsf C\\\mathsf C^{\mathsf T}&E^0\end{pmatrix},
\qquad b_n=\frac{\det A^0}{\det G}
=\det(E^0-\mathsf C^{\mathsf T}G^{-1}\mathsf C).
\tag{1.1}
$$

这里 $E^0$ 已减去指定周期项。它在所有实嵌入下都不是自动等于真实边界 Gram；只有在指定原关系成立的嵌入，完整有限矩阵才等于真实 Gram。本篇的有限处恒等式无须传播该关系。

令

$$
K_{a,d}=C_{d,0}^{-1}C_{d,a},\qquad
\mathcal T_{a,d}=K_{w,d}^{-1}K_{a,d}=C_{d,w}^{-1}C_{d,a},
$$

$$
\mathcal R_d(W)=H_{d,w}^{-1}G
=\sum_{a=0}^{w}W_a\mathcal T_{a,d}\otimes\mathcal T_{a,d}.
\tag{1.2}
$$

这是真正的归一化内部比例算子；$\mathcal R_t(W)$ 不表示原分子 R 的截断。设

$$
F=H_d^{-1}\mathsf C,\qquad
f=H_{d,w}^{-1}\mathsf C
=(K_{w,d}^{-1}\otimes K_{w,d}^{-1})F.
\tag{1.3}
$$

原方形内部取 $d=Mn+\deg(RS)+1$，所以 F 的每列正是多项式 $Z(xy)B_\ell(x,y)$ 的系数向量，且 F 整。由此

$$
G^{-1}\mathsf C=\mathcal R_d(W)^{-1}f.
\tag{1.4}
$$

## 2. 在完整边界中精确消去单位大块

设 P 在奇素数 p 上不分歧，$W_w$ 在 P 处为单位，且

$$
p>2w,\quad p^2>2(d+w),\quad
d=mp+a,\quad (p+1)/2\le a\le p-w.
$$

置 $t=mp+(p-a-w)$。`SMITH_REFLECTION_ZH.md` 第 8 节的反射给：

1. 所有 $\mathcal T_{a,d}$ 在 $\mathcal O=\mathcal O_{K,P}$ 中整；$K_{w,d}^{-1}$ 也整，所以 f 整。
2. 模 P 存在共同不变的前 t 维空间，其限制是同一个 $\mathcal T_{a,t}$，商上是向低次数移动 $w-a$ 的移位。
3. 对张量空间，前 $t^2$ 维核不变；其余 $d^2-t^2$ 维关联分次为三角矩阵，对角均为 $W_w$。

第三点可直接按至少一个商因子的次数排序；每个 a<w 的项在该商因子上严格后移，不需要假定不同小块算子相互交换。

将前 $t^2$ 维列为 c，其余列为 z，写

$$
\mathcal R_d=\begin{pmatrix}A&B\\ J&L\end{pmatrix},
\qquad J\equiv0\pmod P,\qquad L\in\mathrm{GL}_{d^2-t^2}(\mathcal O).
\tag{2.1}
$$

取任一整数 h≥0，使 $p^h\mathsf C^{\mathsf T}$ 和 $p^hE^0$ 整。令

$$
o=p^h\mathsf C^{\mathsf T}=(o_c,o_z),\quad e=p^hE^0,
\quad f=\binom{f_c}{f_z}.
$$

于是

$$
\mathcal J=\begin{pmatrix}\mathcal R_d&f\\o&e\end{pmatrix}
\quad\text{整，且}\quad
b_n=p^{-hs}\frac{\det\mathcal J}{\det\mathcal R_d}.
\tag{2.2}
$$

定义完全精确的剩余块

$$
\begin{aligned}
Q&=A-BL^{-1}J,\qquad
\widehat f=f_c-BL^{-1}f_z,\\
\widehat o&=o_c-o_zL^{-1}J,\qquad
\widehat E=e-o_zL^{-1}f_z.
\end{aligned}
\tag{2.3}
$$

所有这些矩阵都在同一个局部整数环中。对单位块 L 作标准 Schur 消元给

$$
\det\mathcal R_d=\det L\det Q,
\qquad
\det\mathcal J=\det L
\det\begin{pmatrix}Q&\widehat f\\\widehat o&\widehat E\end{pmatrix}.
$$

因此得到同一完整辅助数的准确公式

$$
\boxed{
b_n=p^{-hs}
\frac{\det\begin{pmatrix}Q&\widehat f\\\widehat o&\widehat E\end{pmatrix}}
{\det Q}.}
\tag{2.4}
$$

这里没有丢掉任何边界列、分母素数或固定内容。约掉的 $\det L$ 是局部单位，不是新的正赋值共同因子。

反射仅保证

$$
Q\equiv\mathcal R_t(W)\pmod P.
\tag{2.5}
$$

它没有给出两个矩阵在 $\mathcal O$ 上相等。`SMITH_REFLECTION_ZH.md` 第 7.1 节已有 $W=\Phi_3,d=4,p=7,t=1$ 的精确例子：反射两侧正长度分别为 1 和 2，故不能由 (2.5) 转移全部长度。

### 2.1 正质量究竟留在哪里

还须使用已证完整负谱，而不能仅从整性推出结论。在以上好素数中央进位假设下，原算子 $\mathscr A_d=H_d^{-1}G$ 满足

$$
E_{-,P}(d)=2wd,\qquad
v_P\det(K_{w,d}\otimes K_{w,d})=-2wd.
$$

由 $\mathcal R_d=(K_{w,d}^{-1}\otimes K_{w,d}^{-1})\mathscr A_d$ 和 $\det L$ 为单位，得到

$$
\boxed{v_P\det Q=v_P\det\mathcal R_d=E_{+,P}(d).}
\tag{2.6}
$$

这是总正长度的等式；没有声称 Q 的每一条 Smith 指数逐条等于原算子的正指数。

令 $\widehat\Gamma$ 表示 (2.4) 的整分子。真实标量分母为

$$
\boxed{
v_P\mathfrak d(b_n)
=\max\{hs+E_{+,P}(d)-v_P\widehat\Gamma,\ 0\}.}
\tag{2.7}
$$

因此真正需要的抵扣仍是同一有边界分子 $\widehat\Gamma$ 的赋值，不能以 $\det\mathcal R_t$ 的支撑替代它。

### 2.2 所有 Smith 单位层也可以精确消去

在 $\mathcal O$ 上作 Smith 变换，将 Q 写成单位等价的

$$
\operatorname{diag}(I,\ p^{e_1},\ldots,p^{e_\nu}),\quad e_i>0,
\quad \sum_i e_i=E_{+,P}(d).
$$

对源、输出施加同一个实际换基，并消去单位层后，得到整矩阵

$$
\alpha\in M_{\nu\times s}(\mathcal O),\quad
\beta\in M_{s\times\nu}(\mathcal O),\quad
\varepsilon\in M_s(\mathcal O),
$$

且准确成立

$$
b_n=p^{-hs}
\det\left(\varepsilon-
\beta\operatorname{diag}(p^{-e_i})\alpha\right).
\tag{2.8}
$$

所以最终只剩正层和边界，维数为 $\nu+s$，源配对数为 $\nu\times s$，输出配对数为 $s\times\nu$。这些是 (1.3)、(2.3) 所定义的实际矩阵；没有把它们假设为任意独立参数，也没有忽略由 W、Z 和原边界带来的结构。

若 $D_+=\operatorname{diag}(p^{e_i})$，完整整分子还有有限展开

$$
\det\begin{pmatrix}D_+&\alpha\\\beta&\varepsilon\end{pmatrix}
=\sum_{I\subseteq\{1,\ldots,\nu\},\ |I|\le s}
p^{\sum_{i\notin I}e_i}
\det\begin{pmatrix}0_{|I|}&\alpha_I\\\beta_I&\varepsilon\end{pmatrix}.
\tag{2.9}
$$

证明是对正层对角元逐项展开；同时删去相同指标的行和列不产生额外符号。$|I|>s$ 时，左上零块使相应行列式为零。(2.9) 精确显示：即使所有 $e_i$ 已知，实际配对子式与同赋值项间的约消仍是完整标量问题的一部分。

## 3. N12 第一进位带：边界清整与一个真实上界

现在固定

$$
\begin{aligned}
R(t)&=-1+3\sqrt3t-t^2,\\
D(t)&=1-t^2+t^4,\\
S(t)&=14+3\sqrt3t-13t^2-3\sqrt3t^3+12t^4,
\end{aligned}
$$

即 $S=S_0+12D$，$RS\equiv24\pmod D$。于是 w=8、z=6、d=12n+7、s=2n+1。

取 $d+8<p<2d$，则 $t=p-d-8$。这满足第 2 节全部好素数条件；此处 $W_w=12$ 为单位。

### 3.1 h=1 已清掉全部实际边界

交叉矩精确为

$$
\mathsf C_{(i,j),(u,v)}
=\sum_{a=0}^{6}\frac{Z_a}{(i+u+a+1)(j+v+a+1)},
\tag{3.1}
$$

其中边界只有 (0,0)、(12ℓ,0)、(0,12ℓ)。在两个矩分母中，未带边界幂的一个至多 d+6<p；另一个小于 2p。所以每项至多有一个简单 p 极点，$p\mathsf C$ 整。

又有

$$
Z=RS=24+D(-38+39\sqrt3t-12t^2),
$$

$$
\rho=\frac{R^2S}{D}=24\frac RD+
38-153\sqrt3t+401t^2-75\sqrt3t^3+12t^4.
\tag{3.2}
$$

边界多项式部分的一对矩分母至多一个含 p：两个边界在同一轴时，另一矩分母至多 5；在不同轴时，两分母各自至多 $12n+5<p$。周期有限部分的平方分母只出现在两个总幂相等时，此时总幂≤12n<p；非对角部分只有一个 k 型分母和 $12|j-k|$，后者的非固定因子≤2n<p。因此 $pE^0$ 也整。h=1 支付了全部边界，而不只内部多项式矩。

### 3.2 核输出消失，但有限边界不必消失

对核下标 i,j<t，若边界为 (12ℓ,0)，第一矩分母满足

$$
i+12\ell+a+1\le t+12n+6=t+d-1=p-9<p;
$$

第二分母更小。y 边界相同。因此

$$
(p\mathsf C^{\mathsf T})_c\equiv0\pmod P.
$$

结合 J≡0，(2.3) 给

$$
\boxed{\widehat o\in pM_{s\times t^2}(\mathcal O).}
\tag{3.3}
$$

然而 $\widehat E=pE^0-o_zL^{-1}f_z$ 是否被 p 整除，需要同时核算边界有限部分与单位大块的真实校正，不能从 (3.3) 推出。

记 $r_P=\operatorname{rank}\overline{\widehat E}$。在局部整数环上选边界行的单位变换，使最后 s−r_P 行的 $\widehat E$ 模 P 为零。由 (3.3)，同一行变换后的这些完整边界行都被 p 整除。因此

$$
v_P\widehat\Gamma\ge s-r_P,
\qquad
\boxed{v_P\mathfrak d(b_n)\le E_{+,P}(d)+r_P.}
\tag{3.4}
$$

这是同一完整标量的全阶局部上界。它约去统一边界清整 $p^s$ 中的冗余部分，不是从未知内部正质量中取得新的充分抵扣。若 $r_P=0$，仍须支付 $E_{+,P}(d)$；若内部正质量为零，边界的 $r_P$ 仍可留下真实分母。

## 4. 原对象 n=2、p=47 的完整精确证书

此时 d=31、w=8、t=8、s=5，单位大块维数为 961−64=897。47 在 $\mathbb Q(\sqrt3)$ 分裂，两个素理想对应 $\sqrt3\equiv12,35\pmod{47}$。反射核满足

$$
\det\overline Q=4,1,
$$

分别为单位，故由 (2.6)，两个素理想都有 $E_{+,P}(31)=0$。

按边界顺序 $(1,x^{12},x^{24},y^{12},y^{24})$，两个素理想的模 47 结果相同：

$$
pE^0\equiv\operatorname{diag}(0,0,24,0,24),
$$

$$
o_zL^{-1}f_z\equiv\operatorname{diag}(0,0,39,0,39),
$$

$$
\boxed{\widehat E\equiv\operatorname{diag}(0,0,32,0,32).}
\tag{4.1}
$$

特别地，$r_P=2$，不能把全部边界因子 $p^5$ 自动约去。

为了判断这两个方向是否留在最终标量中，而不只停留于矩阵极点，继续精确计算模 $47^2=2209$。两个 Hensel 根取

$$
\sqrt3\equiv1939,270\pmod{2209}.
$$

令完整有限 Schur 矩阵为

$$
T=E^0-\mathsf C^{\mathsf T}G^{-1}\mathsf C.
$$

注意它是定义原辅助数的有限 Schur 矩阵，不在无关系假设时称为真实正 Gram 的 Schur 补。两处精确证书分别给

$$
47T\equiv
\begin{pmatrix}
1598&235&1316&235&1316\\
235&1598&1692&752&1457\\
1316&1692&1865&1457&188\\
235&752&1457&1598&1692\\
1316&1457&188&1692&1865
\end{pmatrix}\pmod{2209},
\tag{4.2}
$$

以及

$$
47T\equiv
\begin{pmatrix}
1927&658&0&658&0\\
658&1880&2115&799&658\\
0&2115&502&658&564\\
658&799&658&1880&2115\\
0&658&564&2115&502
\end{pmatrix}\pmod{2209}.
\tag{4.3}
$$

最高 x、y 两方向构成模 p 单位块。它们与其余三方向的交叉项均被 p 整除，所以消去这个单位块对剩余三块的校正在模 p² 下为零。剩余三块除 p 后模 p 分别为

$$
\begin{pmatrix}34&5&5\\5&34&16\\5&16&34\end{pmatrix},
\quad \det\equiv43\ne0,
$$

$$
\begin{pmatrix}41&14&14\\14&40&17\\14&17&40\end{pmatrix},
\quad \det\equiv38\ne0.
\tag{4.4}
$$

因此 $47T$ 在两个素理想处的完整 Smith 赋值都为

$$
(0,0,1,1,1).
$$

所以 $v_P\det(47T)=3$，而 s=5，最终得到同一个完整标量的准确结论

$$
\boxed{v_P(b_2)=-2,\qquad v_P\mathfrak d(b_2)=2}
\tag{4.5}
$$

对 47 上两个素理想均成立。这达到 (3.4) 的上界，且证明残余极点没有在最终边界行列式中继续约去。它是一个实际固定阶的精确结果，不推论全阶失败，也不是原周期关系的反例。

## 5. 可核查计算与依赖范围

入口：

    python check_reflected_schur.py

输出：`reflected_schur_checks.json`。

程序不调用旧内部投影实现。它用移位 Cauchy 逆的整数公式

$$
(C_{d,w}^{-1})_{ij}
=(-1)^{i+j}
\frac{\prod_{r=0}^{d-1}(i+w+1+r)\prod_{r=0}^{d-1}(j+w+1+r)}
{(i+j+w+1)i!(d-i-1)!j!(d-j-1)!}
$$

逐项构造全部 $\mathcal T_{a,d}$，先检查整除，再在 p、p² 下准确约分。源来自 Z 的实际系数；边界来自 (3.2) 和以下有限周期公式。令

$$
(u_0,\ldots,u_{11})=(0,1,\sqrt3,2,\sqrt3,1,0,-1,-\sqrt3,-2,-\sqrt3,-1),
\quad u_q(k)=u_k-2u_{5k}
$$

按 12 周期延拓。$R/D=\sum_{k\ge1}u_q(k)t^{k-1}$，故在 u,v 为 12 的倍数时，周期已减去的部分准确为

$$
g_0(u,u)=-\sum_{k=1}^{u}\frac{u_q(k)}{k^2},
\qquad
g_0(u,v)=\frac1{v-u}\sum_{k=u+1}^{v}\frac{u_q(k)}k\quad(u<v).
$$

这支付原有限边界全部内容。完整源解模 p² 由模 p 解和一次精确提升构造，并直接复核
$\mathcal R_d x=f\pmod{p^2}$。输出的有限 Schur 矩阵也检查了对称性。因此 (4.5) 不是从正质量支撑或有限若干小数推测得到的。

依赖只包括：原项目的周期/Gram 恒等式和合法整数数据；`SMITH_REFLECTION_ZH.md` 的中央进位整格、完整负谱及关联分次反射；本篇列出的标准整矩阵 Schur/Smith 消元。脚本依赖 Python 3 和 NumPy；所有环运算使用整数，没有浮点数判定。

## 6. 对收尾的准确影响

完整反射已经把大维单位部分严格消去，并把真实分母问题落到 (2.4)、(2.8) 的有限边界配对与正层长度。它没有留下一个未说明的 d² 维求逆黑箱。

目前没有证明这些实际配对子式在可选无限阶上产生足够的共同理想抵扣。所欠的不是 (2.5) 的进一步支撑描述，而是 (2.7) 或 (2.9) 中同一完整分子的全素理想定量赋值。单个固定例子的非整性也没有排除这种全局净抵扣可能性。
