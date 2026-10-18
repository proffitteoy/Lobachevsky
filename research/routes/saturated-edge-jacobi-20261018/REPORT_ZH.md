# 线路③持续推进：原边界配对、半周期修正和完整 Jacobi 商

日期：2026-10-18。原主分支核查基线为 `c1415b65b05e3f5e670587fd0ad5226419b377ad`；本稿继承已提交的全有限处研究包 `9003d27e50f3a8f611720066e0a3f2f0afbcdc92`，继续处理其中没有完成的正 Smith 与真实共同理想。此前受控报告、程序和实验结果保持原字节。

**证明状态：Milnor 猜想 B 尚未在本稿中获得无条件证明。** 本次实际推导了清整最优性、素数幂 Smith 反射、原边界的一部分全阶 Fitting 控制、合法半周期修正，以及两类移动 Jacobi 商的完整算术和解析估计。其中指定 N12 旧权模型的新坐标商，明确全有限处上界已降至约 $226.961314n^2$，指定嵌入保证率为约 $5.683850n^2$。这些小数只针对下文写明的固定输入，不是全部关系方向的统一结论。这两个数仍不能产生整数范数矛盾，也不能因上界较大就反过来断言真实分母必然如此大。

各篇附录中的全阶结论来自写出的证明；精确程序用于独立检查恒等式、局部实例和清整步骤，没有用有限计算替代无限阶估计。所有新推导均按本地研究结果记录，不主张文献优先权或外部同行评审状态。

## 1. 仍然必须完成的量化终点

目标不变：对每个 $N\ge3$，排除每个非零有理方向在

$$
\sum_{a\in I_N}q_a\Lambda(\pi a/N)=0,
\qquad I_N=\{1\le a<N/2:(a,N)=1\}
$$

中成为实际关系。按既有有理约化固定偶分母 $M$，令

$$
K=\mathbb Q(\zeta_M+\zeta_M^{-1}),\quad
r=[K:\mathbb Q],\quad G_q=R/D,
$$

其中 $R,D$ 已约分。固定正 Bézout 数据

$$
RS\equiv\lambda\pmod D,\qquad
W=DS,\quad w=\deg W,\quad \rho=R^2S/D.
$$

原内部是 $(D/R)V_d$，原边界是 $(1,x^{Mj},y^{Mj})_{1\le j\le n}$。去掉原周期后的有限矩阵及其内部块分别给 $\Gamma_n,\Delta_n$，同一个辅助数为 $b_n=\Gamma_n/\Delta_n\in K$。仅在指定实嵌入假设 $\xi_q=0$；在那里 $b_n>0$，其他嵌入必须保留其真实周期项。

此前已证明的完整账本为

$$
\boxed{
H_{\mathrm{fin},n}+P_n+G_n-H_{\mathrm{small},n}
=\kappa_Wd_n^2+O_{K,W}(d_n^{3/2}\log d_n),
}
\tag{1.1}
$$

其中

$$
\kappa_W=4rw\log2+\sum_\sigma I(W_\sigma),
\qquad H_{\mathrm{fin},n}=\log N\mathfrak d_K(b_n).
$$

$P_n$ 是 cutoff 内正 Smith 长度的加权总和，$G_n$ 是 cutoff 外同一完整分子、分母的真实共同理想费用，$H_{\mathrm{small},n}$ 是 cutoff 内仍存留的实际标量分母。$I$ 是既有双 arcsine 实平均，未重新登记为本次首创。

令 $R_{\mathrm{net},n}=P_n+G_n-H_{\mathrm{small},n}$。一个足够且仍未证明的结论是：对每个固定可能关系方向，存在 $\eta>0$ 及同一无界子列 $n_j$，使

$$
\boxed{
R_{\mathrm{net},n_j}
\ge\kappa_Wd_{n_j}^2-(\mathscr C_M-2\eta)n_j^2.
}
\tag{1.2}
$$

原构造的指定率为 $\mathscr C_M$，其他嵌入只有 $o(n^2)$ 的费用。式 (1.2) 因而会将真实分母压到 $(\mathscr C_M-\eta)n_j^2$ 以下，最后与非零整数范数的下界 $1$ 冲突。本次下述定理没有证明 (1.2)，也没有把它改名后当作已证引理。

## 2. 固定内部清整的二次费用已经最优

详证：[SMITH_REFLECTION_ZH.md](SMITH_REFLECTION_ZH.md)。对同一个 Hilbert 归一化内部

$$
\mathscr A_d=\sum_{a=0}^wW_aK_{a,d}\otimes K_{a,d},
\qquad K_{a,d}=\pi_d\mu_{x^a}|_{K[x]_{<d}},
$$

此前得到

$$
E_-(d)=4rw\log2\,d^2+O_{K,W}(d^{3/2}\log d).
$$

现在可证明：对任意整矩阵 $R_d,T_d$，只要两行列式非零且 $R_d\mathscr A_dT_d$ 整，就有

$$
\log|N\det R_d|+\log|N\det T_d|\ge E_-(d).
\tag{2.1}
$$

证明并不依赖素数扫描。局部令 $L=\mathcal O_{K,\mathfrak p}^{d^2}$，则
$E_-(A)=\ell((L+AL)/L)$，而 $E_-(AB)\le E_-(A)+E_-(B)$。应用于
$A=R^{-1}(RAT)T^{-1}$ 即得局部不等式，再对全部有限处加权求和。

原尾列张量清整的指数正是

$$
4rw\log2\,d^2+O(d\log d).
$$

因此在固定算子和输入、输出整格时，进一步整行列饱和最多节省 $O(d^{3/2}\log d)$，不能降低二次主系数。这解释了为什么本次必须实际修改内部几何或研究标量的共同理想。

该结论不禁止标量约消。对已经清整的内部整数 $U$，只能推出 $\log|NU|\ge E_+(d)$；完整分子仍可能与它有很大的 gcd，而这个 gcd 需要单独证明。

## 3. 原边界直接保证不可见的 S 部分只有次二次总量

详证：[JOINT_BOUNDARY_ZH.md](JOINT_BOUNDARY_ZH.md)。令 $a=\deg D$、$b=\deg S\le a$，$d\ge a$，并取 $p>2d+a+b-1$、首系数为单位的有限处。记 $M_P=\Pi_d\mu_P|_{V_d}$。原源的精确形式是

$$
F=M_S(RB_n).
$$

因此同时被 $M_S$ 与 $M_{DS}$ 送到整格的分数内部方向，确实在原边界配对中不可见。这里研究的是真正同一个方向的联合核，不是把两个互不相干的行列式 gcd 当成边界约消。

在每个模 $\mathfrak p^k$ 层，先把 $S$ 倍的内部多项式写成至多 $b$ 层的高 Legendre 尾。条件

$$
\Pi_d h=0,\qquad\Pi_d(Dh)=0
$$

可以通过单位三角系统消去长行和长列的低系数，只留下至多 $2ab$ 个自由变量。当 $a=b$ 时，未施加 $S$ 整除前的尾模块准确自由秩为 $2a^2$。再按 $S$ 的单位首项长除，得到具有 $O(d)$ 行、至多 $2ab$ 列的统一关系矩阵。这个约化在全部 $\mathfrak p^k$ 层成立，不只是模 $p$ 的维数计数。

该矩阵的系数在清掉 cutoff 内和固定支持的分母后，高度为 $\exp(O(d\log d))$。一个固定阶非零 Fitting 子式于是控制所有 cutoff 外有限处的联合长度，得到

$$
\boxed{
\sum_{p>2d+a+b-1}\sum_{\mathfrak p\mid p}
f_{\mathfrak p}\ell(\mathcal I_{S,d,\mathfrak p})\log p
=O_{K,D,S}(d\log d).
}
\tag{3.1}
$$

所以仅由 $S$ 因子直接保证的这部分不可见性，不能提供 (1.2) 所需的二次抵扣。**这不是全部 $G_n$ 的上界。** 源可达而被输出消去的方向、标量零点，以及其他真正的边界约消仍必须进入完整账本。

原 N12 的 $n=1,d=19,p=3121$ 精确实例进一步核对了区别：$M_S$ 满秩，$M_{DS}$ 缺一秩，联合核为零。那个真实存留的标量极点不在上述 $S$ 不可见子模块中。

### 3.1 完整核上的边界配对等于真实截断剩项

后续 [FULL_PAIRING_AND_HALF_COORDINATE_ZH.md](FULL_PAIRING_AND_HALF_COORDINATE_ZH.md) 没有只停在 $S$ 不可见部分，而是进一步处理整个内部局部核。置

$$
Q=M_{DS},\qquad E=\Pi_d\mu_D(I-\Pi_d)\mu_S|_{V_d},\qquad f=RB_n,\quad F=M_Sf.
$$

准确的乘法缺陷是 $Q=M_DM_S+E$。因为各真实压缩乘法对参考 $H$ 自伴，有全阶恒等式

$$
\boxed{
\det(M_D)F^{\mathsf T}H
=f^{\mathsf T}H\operatorname{adj}(M_D)(Q-E).
}
$$

在 $\det M_D$ 为局部单位的有限处，对整个 $Qv=0$ 核都得到

$$
F^{\mathsf T}Hv=-f^{\mathsf T}HM_D^{-1}Ev.
$$

因此整块边界配对被准确表达为实际截断尾的配对；它没有自动变成零。仍用旧 $S_3$ 模型的 $d=19,p=3121,\sqrt3\equiv2421$，直接计算 $E$ 的真实尾多项式与全部源行后得

$$
\det M_D\equiv2559\pmod p,\qquad
F^{\mathsf T}Hv=(438,3076,3076)^{\mathsf T}\ne0.
$$

在模 $p^2$ 上，程序还独立重建全部矩阵并验证完整 $3\times361$ 源行恒等式。所展示的核向量为 $p$ 乘一个剩余核向量的提升；它的约化模 $p$ 为零，**不是原 primitive 核向量的第二层提升**，因此不能据此多算一层正 Smith 质量。完整恒等式的模 $p^2$ 验证与这个核类的精确类型均在结果中明列。

## 4. 正 Smith 支撑可反射，长度不能直接照搬

同见 [SMITH_REFLECTION_ZH.md](SMITH_REFLECTION_ZH.md)。固定整数 $c\ge w$，$t=c-w$，令不分歧奇素数 $p>2c$，并假设 $W_w$ 及 $\det\mathscr A_t$ 在所选有限处为单位。对每个 $k\ge1$，在

$$
d=p^k-c
$$

处，原内部的完整 Smith 指数为

| 指数 | 重数 |
|---|---:|
| $-2k$ | $w^2$ |
| $-k$ | $2w(d-w)$ |
| $0$ | $(d-w)^2$ |

因此此有限处正长度准确为零，负长度为 $2dwk$。定理通过实际 Legendre 反射及同时保留全部 $K_a$ 的四块张量三角化证明；没有用 $K_a=K_1^a$ 这个错误替换。

在现行 N12 的 $q=(1,-2)$、$S=S_0+12D$ 规范中，可取 $p=37,c=18,w=8,t=10$。两个实数域有限处的反射阶为 $t=10$，对应 $100\times100$ 二维 Gram 行列式模 $37$ 分别为 $18,12$，均为单位。因此合法序列

$$
n_k=(37^k-25)/12,\qquad d_k=37^k-18
$$

确有上述完整局部谱。它是无限阶结论，但固定素数的加权总量只有 $O(d\log d)$，没有因此获得全素数二次下界。

一般中央进位带也存在支撑反射：若

$$
d=mp+a,\quad(p+1)/2\le a\le p-w,\quad p^2>2(d+w),
$$

则反射阶是 $t=mp+(p-a-w)<d$，正 Smith 支撑归约到 $\det\mathscr A_t$ 的可除性。**支撑相同不等于长度相同。** 实际投影族 $W=1+t+t^2,p=7,d=4,t=1$ 给出

$$
E_{+,7}(4)=1,\qquad E_{+,7}(1)=2.
$$

这阻止了把低阶估值直接复制到所有反射阶以制造足够抵扣的推论。含原边界的完整反射还需保留其真实配对和标量零点；相关续推记录在附录的最后部分。

### 4.1 反射后的完整标量商及原实例的精确赋值

[REFLECTED_SCHUR_ZH.md](REFLECTED_SCHUR_ZH.md) 继续把原边界一起反射，而非只比较内部行列式。消去 $d^2-t^2$ 个局部单位方向后，同一个原商有准确表示

$$
\boxed{
 b_n=p^{-hs}\frac{
 \det\begin{pmatrix}Q_{\rm core}&\widehat F\\
 \widehat O&\widehat E\end{pmatrix}}
 {\det Q_{\rm core}},\qquad s=2n+1.
}
$$

$h$ 是这处真实边界所需的 $p$ 次清整指数。核心仍有 $t^2$ 维，两个边界配对块仍分别为 $t^2\times s$ 和 $s\times t^2$。在该文的好素数与完整负谱假设下，$v(\det Q_{\rm core})=E_{+,\mathfrak p}(d)$；这一等式没有越过它的假设范围。

N12 第一进位带中可以证明 $h=1$、$\widehat O\equiv0\pmod p$。令 $r_{\mathfrak p}=\operatorname{rank}(\widehat E\bmod\mathfrak p)$，对边界行作整可逆消元，则末尾 $s-r_{\mathfrak p}$ 行被 $p$ 整除，由此得到同一商的合法局部界

$$
 v_{\mathfrak p}\mathfrak d(b_n)
 \le E_{+,\mathfrak p}(d)+r_{\mathfrak p}.
$$

这个界确实约去了统一边界 $p^s$ 清整中多余的部分，但没有把它再计成内部 gcd。$\widehat E$ 必须实际计算。

现行 $S_{12}$、$q=(1,-2)$ 的 $n=2,d=31,p=47,t=8$ 原构造，在 $\sqrt3\equiv12,35$ 的两个素理想上，核心均为单位。完整模 $47^2$ 精算显示，$47$ 倍真实有限 Schur 补的 Smith 指数都是

$$
(0,0,1,1,1).
$$

所以 $v_{\mathfrak p}(b_2)=3-5=-2$，即

$$
\boxed{
E_{+,\mathfrak p}(31)=0,\qquad
v_{\mathfrak p}\mathfrak d(b_2)=2.
}
$$

两处 $r_{\mathfrak p}=2$，上界在这个准确原实例中达到等号。这个结论证明内部正层为零不能推出完整标量商整；它没有证明所有阶的约消都失败。

## 5. 真正合法的半周期边界改进

详证：[HALF_PERIOD_ZH.md](HALF_PERIOD_ZH.md)。半周期两个矩的原始公式沿用并核对既有 `HALF_STEP_PARITY_LEGALITY_ZH.md`；本次补上完整双轴第二周期型的秩与原关系方向的注入修正。

令 $h=M/2$，先允许全部奇指标 $J_M$。有

$$
\eta_q=\int_0^1G_q(t)\,dt
=\frac{\pi}{2M\sin(2\pi/M)}\ell_M(q),\qquad
\ell_M(q)=\sum_{a\in J_M}(M-2a)q_a.
$$

完整 $h$ 步边界一般同时含 $\xi_q$ 和 $\eta_q$。其中 $\eta_q$ 的有理系数型在 $2n+1$ 维双轴空间上秩为 $2n$、根维数为 $1$，最大全各向同性维数为 $n+1$。仅做有理奇偶混合，不能免费消去第二周期并将边界密度翻倍。

但可以使用已知的 Lobachevsky 分布恒等式先修正源。若奇素数 $p\mid M$ 且 $M>2p$，设

$$
v=p\sum_{k=0}^{p-1}e_{1+kM/p}-e_p,\qquad
c=(p-1)(M-2p)>0,
$$

指标按 $e_{M-a}=-e_a$ 折回。$v$ 是已知零 $\xi$ 方向，且 $\ell_M(v)=c$。因此

$$
\widetilde q=cq-\ell_M(q)v
$$

满足 $\eta_{\widetilde q}=0$、$\xi_{\widetilde q}=c\xi_q$。因 $v$ 在非 primitive 的 $p$ 坐标上非零，此映射在原 primitive 方向上单射。$M=2^k$ 与 $M=2p$ 的例外须改用 $3M$ 的注入，重新支付数域和极点费用。

N12 可明确写成

$$
\widetilde q=
\bigl(-3(3q_1+q_5),\;4(5q_1+q_5),\;3(q_5-5q_1)\bigr)
$$

的 $(1,3,5)$ 方向。它满足

$$
10\widetilde q_1+6\widetilde q_3+2\widetilde q_5=0,\qquad
\xi_{\widetilde q}=6\xi_q.
$$

通常新 $D=1+t^6$、$\deg S=6$、$w=12$，而 $d=6n+O_q(1)$。于是完整负 Smith 的二次系数从原来的 $9216\log2$ 降到 $3456\log2$；相应原解析保证率也从 $\mathscr C_{12}$ 降为 $\mathscr C_{12}/2$。这两项之比改善 $25\%$，并不是完整预算已变负。

新的充分估计必须只对上述注入的实际像证明；全部奇指标零 $\eta$ 空间中可能有已知零 $\xi$ 关系，不能把目标错误地扩大成那个空间的线性无关性。半周期与移动新坐标相结合时，$D(1)=2$ 所带来的真实有限处分母也必须单独计算。

## 6. 改变内部几何与移动参考的完整处理

### 6.1 交叉形内部确实减少费用，但必须支付长内边

[CROSS_AND_COORDINATE_JACOBI_ZH.md](CROSS_AND_COORDINATE_JACOBI_ZH.md) 处理向下封闭的交叉形

$$
\mathcal I=\{(i,j):0\le i,j<h,\quad\min(i,j)<l\},\qquad h=Mn+l.
$$

维数为 $2hl-l^2$。其参考逆整，投影准确为

$$
\Pi_{\mathcal I}=\pi_h\otimes\pi_l+\pi_l\otimes\pi_h-\pi_l\otimes\pi_l.
$$

除了外边，还必须清除长内边中 $\pi_lx^i$ 的高次投影分母。全部截断列的数目为 $2wh-w^2$，其中两个外角和内凹角合计 $3w^2$ 列；其余 $O(n)$ 条长边分别计费。固定 $W$ 的实平均主项也在这个真实形状上证明，不能直接将矩形面积替换后省略边界误差。

这给出了比同外尺寸包含矩形更低的全有限处上界，但所写共同一变量逼近及清整证书仍无法闭合。移动 $T=t^2(1-t^2)$ 正则化的非张量 beta 参考另有完整矩公式，其逆会出现新的素数，不能把“beta 型”当作参考整逆的证明。

### 6.2 单项式移动权

[MOVING_JACOBI_ZH.md](MOVING_JACOBI_ZH.md) 固定 $R,D,S$，取 $a=2Mm$、$S_m=t^aS$。因为 $t^a\equiv1\pmod D$，唯一周期保持原来的固定 $\lambda\xi_q$。

正确参考是一维 $x^a dx$ 的 Jacobi Gram 的张量平方。其逆整；高次投影有准确的二项式分母公式，可据此清掉全部内部列、边界及交叉源。辅助数准确为

$$
b_{n,d,a}=\frac{V_{n,d,a}}{c_n^{2n+1}U_{d,a}},\qquad
V_{n,d,a},U_{d,a}\in\mathcal O_K.
$$

对应 Taylor 保证率、内部范数和边界费用均按相同参数重算。对 N12 全方向规范，该明确清整加 Taylor 证书在所有固定比例 $a/n\to\kappa\ge0$、$(d-Mn)/n\to\tau>0$ 下仍有严格正差。即使计入下一节的 $4\log2$ 边界形状收益，这个判断也保持成立。

## 7. 原域中一个完整的新坐标 Jacobi 商

详证同 [CROSS_AND_COORDINATE_JACOBI_ZH.md](CROSS_AND_COORDINATE_JACOBI_ZH.md) 后半部分及 [COORDINATE_ARITHMETIC_AUDIT_ZH.md](COORDINATE_ARITHMETIC_AUDIT_ZH.md)。这里给出可直接核查的核心构造与最终费用。

### 7.1 唯一原周期与关系下非零

令

$$
u=1-xy,\qquad v=\frac{1-x}{1-xy},\qquad
x=1-uv,\quad y=\frac{1-u}{1-uv},\quad
dx\,dy=\frac{u}{1-uv}\,du\,dv.
$$

在 $K[t]/(D)$ 中定义

$$
R_{b,m}=\operatorname{rem}_D\bigl(Rt^{-b}(1-t)^{-m}\bigr),\qquad
\rho_{b,m}=\frac{R_{b,m}^2S\,t^{2b}(1-t)^{2m}}D.
$$

于是

$$
R_{b,m}^2S\,t^{2b}(1-t)^{2m}\equiv\lambda R\pmod D.
$$

只有同一个固定原周期留在边界中。N12 原 $D=t^4-t^2+1$ 满足 $D(0)=D(1)=1$，所以所有 $R_{b,m}$ 的系数在原 $\mathbb Z[\sqrt3]$ 中整；一般 $D$ 不能省去这些固定素数上的随阶费用。

内部可取任意固定整数 $c\ge1$ 的

$$
\frac{D(t)}{R_{b,m}(t)}x^c u^iv^j,\qquad
0\le i<d_u,\quad0\le j<d_v,\quad m\ge d_v-1.
$$

在原 $x,y$ 坐标中，内部和交叉被积式均为多项式，故无新周期。清去 $(1-t)^{d_v-1}$ 后模 $D$，$R_{b,m}$ 和 $1-t$ 都可逆，仍迫使原双轴边界被 $D$ 整除。代入 $y=\zeta/x$ 的 Laurent 单项式独立性遂证明完整 Gram 列独立，原关系下 $b_n>0$。

### 7.2 真正的张量 Jacobi 参考

内部权在新坐标中准确为

$$
u^{2m+1}(1-u)^{2b}\,
W(1-u)(1-uv)^{2c-1}\,du\,dv.
$$

取前面的乘积 Jacobi 密度作参考，剩余乘法多项式的宽度是

$$
w_u=w+2c-1,\qquad w_v=2c-1.
$$

**$c=M/2$ 没有必要；$c=1$ 同样合法。** 对 N12，宽度因此从 $19,11$ 降到 $9,1$。这只改变固定次数的内部几何，不改变原数域或周期关系。

对非负整数 Jacobi 参数 $\alpha,\beta$，设 $q_{jk}$ 为移位多项式的系数、$h_j$ 为平方范数，则

$$
h_j^{-1}q_{jk}
=(2j+\alpha+\beta+1)(-1)^{j-k}
\binom jk\binom{j+\alpha+\beta+k}{\alpha+k}\in\mathbb Z.
$$

所以整个参考逆整，尽管单个 $h_j^{-1}$ 未必整。固定带宽高次投影另有完整整数清整因子，其主费用是
$\log\binom{2d+\alpha+\beta}{d}$，余项只有 $O(\log(d+\alpha+\beta))$。

### 7.3 同一个标量商的全部有限处费用

本节数值仅针对固定原输入 $q=(1,-2)$、

$$
R=-1+3\sqrt3t-t^2,\quad D=1-t^2+t^4,\quad
S_3=5+3\sqrt3t-4t^2-3\sqrt3t^3+3t^4,\quad\lambda=24.
$$

这里 $S_3=S_0+3D$，不是第 4 节反射实例的 $S_{12}=S_0+12D$。本节不假定该方向实际存在周期关系；它检验原范数机制在一个准确固定输入上的量化结论。对一般固定方向须使用其自己的 $S$、系数分母和范数界。取 $b=m=d_u=d_v=n,c=1$。记 $L(T)=\operatorname{lcm}(1,\ldots,\lceil T\rceil)$。保留底部源列因子

$$
e_\ell=L(5n+12\ell+O_q(1))L(5n+O_q(1)),
$$

顶部第 $\ell$ 条边界行的最终因子可取

$$
a_\ell=c_q L(16n+12\ell+O_q(1))L(5n+O_q(1)).
$$

这里的清整对整个左右相乘后的矩阵成立。异轴条目中的两个矩分母分别由顶部高 LCM 与该源列的高 LCM 支付；即使它们共享素数，$d_i\mid L_i$、$d_j\mid E_j$ 仍严格蕴含 $d_id_j\mid L_iE_j$，两份赋值没有被合并掉。同轴和上侧交叉矩由顶部两个 LCM 清整。周期非对角有限移位的指数差，除去固定 $M$ 后不超过 $2n$；对角平方分母则由两份实际因子各支付一次。

$x$ 侧前 $n/12+O_q(1)$ 个源多项式本来就在内部中，参考归一化后已经整，其 $e_\ell$ 可取 $1$。这些列满足 $12\ell\le n+O_q(1)$，所以其列侧矩分母由顶部低 LCM 支付，平方分母由顶部高、低 LCM 各支付一份。$y$ 侧不能照抄这一免除。所有固定系数及固定 $M$ 因子包含在 $c_q$ 内。

若 $A,E$ 分别为这些顶行和源列清整阵，$T$ 为实际内部清整阵、$H$ 为新参考，定义

$$
V=\det\left[\operatorname{diag}(A,H^{-1})A^0
\operatorname{diag}(E,T)\right],\qquad
U=\det(H^{-1}GT).
$$

则 $U,V\in\mathcal O_K$，且准确有

$$
\boxed{b_n=\frac{V}{\det A\det E\,U}.}
\tag{7.1}
$$

所有新素数仍在 $U$ 中，没有删去。对 $r=2$，最终顶部费用为 $108$，源列费用为 $249/4$，合计

$$
108+\frac{249}{4}=\frac{681}{4}=170.25.
$$

设 $F(u,v)=(u+v)\log(u+v)-u\log u-v\log v$。固定正权的两个实嵌入均有 $W_\sigma\le14$，所以在 $c=1$ 下，内部清整与真实内部行列式范数的明确上界系数为

$$
2\bigl[9F(1,5)+2\log2\bigr]+2\log14
=56.711313939031\ldots.
$$

于是完整的同一个新商满足

$$
\boxed{
\log N\mathfrak d_K(b_n)
\le A_{\rm coord}n^2+o_q(n^2),\qquad
A_{\rm coord}=\frac{681}{4}
+2\bigl[9F(1,5)+2\log2\bigr]+2\log14
=226.961313939031\ldots .
}
\tag{7.2}
$$

前一版逐行独立清整给边界费 $2285/12$，相应 $c=1$ 完整上界为 $247.127980605698\ldots$。本次行列共享确定节省 $121/6$，保持同一个辅助数。进一步比较内部因子时，在前一版相同边界清整下，$c=6$ 的完整上界是 $328.921212892052\ldots$，改为 $c=1$ 节省 $81.793232286354\ldots$。更早两次统一 LCM 的 $586.504546\ldots$ 也只用于记录明确上界的改进，不作为真实分母的测量值。

半周期与坐标族还可以合法合并，详见 [FULL_PAIRING_AND_HALF_COORDINATE_ZH.md](FULL_PAIRING_AND_HALF_COORDINATE_ZH.md) §4。此时 $D=1+t^6$，必须支付 $(1-t)^{-m}$ 新增的真实 $2$ 进分母。若 $k=\lceil m/2\rceil$，行和源列各乘 $2^k$ 即可共同清整，新增二次范数费为 $4\log2$。对应共享后的完整系数为

$$
A_{\rm half,coord}^{\rm sh}
=\frac{241}{2}+26F(1,5)+8\log2+\sum_\sigma\log C_\sigma,
$$

其中 $C_\sigma\ge1$ 是新固定 $\widetilde W_\sigma$ 的明定上界，不能套用上述旧 $S_3$ 的 $14$。新坐标族与这个半周期组合的分子、分母、内部宽度均各自保留。

### 7.4 移动分子的高度与指定解析率

固定根插值给

$$
\|\sigma R_{b,m}\|_{[0,1]}\le C_{q,\sigma}\delta_\sigma^{-m},\qquad
\delta_\sigma=\min_{D_\sigma(\zeta)=0}|1-\zeta|.
$$

N12 两个嵌入的 $\delta=\sqrt{2-\sqrt3}$ 相同。取 $b=m=n$ 后，$t^{2n}(1-t)^{2n}\le16^{-n}$，因此

$$
\|\rho_{n,n,\sigma}\|_\infty
\le C_{q,\sigma}\exp\{-\bigl[4\log2-\log(2+\sqrt3)\bigr]n\}.
$$

移动 $R$ 的增长已完整计入；它没有被当成固定常数。其他嵌入保留固定周期后只有 $o(n^2)$ 的总费用。

## 8. 同一边界行列式的严格 $4\log2$ 增益

详证：[BOUNDARY_DETERMINANT_ZH.md](BOUNDARY_DETERMINANT_ZH.md)。对任意固定步长 $h>0$，在均匀乘积测度下，双轴边界 Gram 满足

$$
\det\operatorname{Gram}(1,x^{hj},y^{hj})
=\det\left(\frac1{h(i+j)+1}\right)_{0\le i,j\le n}^{2},
$$

从精确 Cauchy 行列式和 Stirling 公式得到

$$
\log\det\operatorname{Gram}(1,x^{hj},y^{hj})
=-4\log2\,n^2+o(n^2).
$$

若实际密度被 $c_n$ 逐点控制，则完整边界 Gram 在二次型意义上不超过上述矩阵的 $c_n$ 倍。指定关系下，真实 Schur 补又不超过完整边界 Gram，所以

$$
b_n\le c_n^{2n+1}
\det\operatorname{Gram}(1,x^{hj},y^{hj}).
$$

这给新坐标同一个辅助数的保证率

$$
\boxed{
\log b_n\le-
\bigl[12\log2-2\log(2+\sqrt3)\bigr]n^2+o_q(n^2)
=-5.683850372870\ldots\,n^2+o_q(n^2).
}
\tag{8.1}
$$

相较只对每列用密度 supremum 的 $2.911261650630\ldots$，这项改进是真实解析收益。对于共同残差为 $e(xy)B_j$ 的交叉形或 Taylor 试探，也可应用同一证明。原双变量逐列 Chebyshev 试探如果残差不共用同一函数，则不能未经证明把 $4\log2$ 自动加到原 $\mathscr C_M$ 上。

低 $x$ 源另有完整的固定宽 Schur 尾表达和 Jacobi 能量估计，见新坐标附录。那项逐列收益与这里的完整边界形状收益不能在没有矩阵比较的情况下直接相加。

## 9. 验证、来源与准确的未完成项

交付目录中的 `reproduce.py` 已在临时副本中重放全部九个精确程序，合计用时约13.3秒；`VALIDATION.json` 汇总实际运行结果，`MANIFEST.json` 记录交付文件的 SHA256。默认复跑不会改写交付结果。需要 Python 3.10 以上与 NumPy，并保留相邻的 `saturated-carry-20261018/check_actual_local.py`；程序先核对该依赖的冻结 SHA256，只导入其 `rank_null`，不读取预计算核向量。运行命令为 `python3 reproduce.py`。新坐标脚本的完整运行覆盖 $208181$ 项精确检查，其中 $203066$ 项专门核对最终行列共享的实际分母分配。验证采用 Python 整数、`fractions.Fraction` 和有范围保证的有限域整数消元；所有用于数值展示的浮点常数与精确恒等式检查分开记录。

标准 Jacobi 规范与最小公倍数渐近使用 NIST DLMF [§18.5](https://dlmf.nist.gov/18.5)、[§18.9](https://dlmf.nist.gov/18.9)、[§27.12](https://dlmf.nist.gov/27.12)。文献数据库已有 `nistDlmfJacobiR30` 与 `dlmfBinomialPrimeCounting`，已检查并沿用，不重复新增条目。另核对了仓库既有的齐次 Jacobi Schur 增益及整数小内部报告；它们处理不同辅助数，其率和分母没有移植到本稿的新坐标商上。

本次获得的式 (7.2) 与 (8.1) 仍相差约 $221.277464n^2$。这只是当前完整证书未闭合的差值；并不证明真实分母具有正差，也没有产生一个新的不可能性猜想。

若继续使用此新坐标族，必须证明同一个 $V_n$ 与 $D_n=\det A_n\det E_nU_n$ 的真实共同理想有足够增长，或进一步获得可以同时支付全部有限处和其他嵌入的解析改进。例如，若能在同一无限子列证明

$$
\log N(V_{n_j},D_{n_j})
\ge\log|ND_{n_j}|-(C_{\rm coord}^{*}-\varepsilon)n_j^2,\qquad
C_{\rm coord}^{*}=12\log2-2\log(2+\sqrt3)
$$

就会得到所需真实分母上界。**本稿没有证明这条估计。** 对原固定内部，相应未完成项仍是 (1.2) 的全方向充分净抵扣。两者不能混用分子、分母、实平均或关系方向的量词。

主猜想不能从已经核完的有限计算、几个合法改动或新的条件终点自动推出。这里保存的是实际完成并能逐式审查的推进，以及它们尚未覆盖的确切数学责任。
