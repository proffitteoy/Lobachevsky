# 线路③：实际边界共同理想的三项精确分解与局部证书

日期：2026-10-18。核查基线：`c1415b65b05e3f5e670587fd0ad5226419b377ad`。

## 状态与适用范围

尚未获得对一般固定分母、所有可能关系方向的全阶充分 gcd 估计，故没有完成 Milnor 猜想。以下提供一般局部定理、对现有饱和商的准确接入、一个足以排除不合法充分条件的对称正定反例，以及一个从实际积分定义重建的素理想证书。

本稿不把已有的核格定理、可达模或可见模重新登记为新发现。已有 `JOINT_FITTING_AND_HALF_PERIOD_DEFECT_ZH.md` §§1–3 已提供这些模与分母上界。本稿补充的是：**标量行列式的真实约消还含同一 Schur 矩阵的局部零点；将三项分别列出可以精确定位“本原源、可控可观”仍不足以闭合原 标量 预算的原因。** 以下属于本轮本地推导，没有文献优先权主张。

## 1. 同一完整行列式对的精确分解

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

### 1.1 与已有公共行饱和核的精确对应

在当前饱和商的好素理想处，条带源 $F$ 具有单位子式 $F_I=\beta I_s$。因此 $\operatorname{im}F$ 是直接因子。将其整可逆变为首 $s$ 个坐标后，投影内部 $A$ 到其余坐标所得到的矩阵就是公共行矩阵 $C$，相差报告已保留的单位因子。

于是 $\operatorname{coker}[A,F]\simeq\operatorname{coker}C$，从而
$I_{\mathcal U}=\mathfrak i(C)$。现有公共行饱和核已准确约去了此项。剩余共同理想还需控制 $I_{\mathcal O_{\rm inv}}$ 与 $I_{\mathcal W}+I_{\mathcal Z}$。公共行因子不能重新加入这两项而重复抵扣。

### 1.2 可完全整算的表示

取任意非零 $c\in\mathcal O$，使 $B_c=cS$ 整；例如可用 $c=\det A$。令 $J$ 为矩形矩阵 $[cI_s,B_c]$ 的最大子式理想，则

$$
I_{\mathcal W}=(c)^sJ^{-1},\qquad
I_{\mathcal Z}=(\det B_c)J^{-1}.
$$

证明是将 $\mathcal L$ 乘 $c$，得到格 $c\mathcal O^s+B_c\mathcal O^s$。此式允许用 HNF 或局部 Smith 求出两项；一般数域仍需真实理想，不能用有理范数的 gcd 替代。共同的 $J$ 从真实 标量 商中精确抵消，故这项整算表示本身没有产生新的算术节省。

### 1.3 小素数与原清分母因子

在所有有限处，可先将原完整矩阵乘既有整数 $L$，对 $LA,LF,LV,LE$ 应用定理。此时 Schur 矩阵为 $LS$，原辅助数为 $L^{-s}\det(LS)$，故完整公式是

$$
v\,\mathfrak d(b_n)=\max\{sv(L)+w_L-z_L,0\}.
$$

不能在小素数处删除 $sv(L)$。在显示 cutoff 外，且避开固定首系数坏集时，$L$、Hilbert 变换、条带变换及源主元均为单位，直接使用第 1 节公式。

## 2. 任意内部亏秩的实际局部判据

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

## 3. 对称正定、源为单位阵，仍不足以判定 标量 分母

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

## 4. 当前饱和商的实际大素数证书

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

## 5. 对一般 N 实际源检查后的停点

当前可以无条件证明的是：实际源的独立指数差给出 $F_I=\beta I_s$，CRT 将其模 $D,S$ 的像化为 $(\lambda B,0)$，上述整变换在好素理想处保持原辅助数和共同理想。这些输入没有给出 $F_0$ 在内部局部核上的统一秩，也没有给出 $E_0|_{\ker F_0}$ 的全阶零点长度估计。

因此尚未获得对原实际矩阵的 $\sum_{\mathfrak P>T}\bigl(u_{\mathfrak P}+o_{\mathfrak P}+\min(w_{\mathfrak P},z_{\mathfrak P})\bigr)\log N\mathfrak P$ 的足量下界，也未得到它的全阶小上界。该式只是把原大素数共同理想精确定位到三项，可接入同阶算术质量账本，不能把其中任何一项假定为二次规模。

## 6. 可复算证据与出处

- `check_actual_local.py`：从原积分定义重建190维内部、实际交叉与去周期边界，验算 $\mathfrak P^2$；结果为 `actual_local_certificate.json`。
- `check_local_criterion.py`：336个有限域矩阵核判据检查，以及18个精确有理反例；结果为 `local_criterion_checks.json`。这些计算只是检查正文证明，没有替代全阶论证。
- 冻结 determinant 来源：[core-arithmetic/plus.det](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/core-arithmetic-20261005/plus.det)。
- 已有核格恒等式：[kernel-lattice 报告 §§2–4](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md)。
- 实际条带和源主元：[strip-reduction 报告 §§2–5](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/strip-reduction-20261005/REPORT_READABLE_ZH.md)。
- 已有可达和可见模：[joint Fitting 报告 §§1–3](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/signed-schur-20261004/quadratic-cancellation/JOINT_FITTING_AND_HALF_PERIOD_DEFECT_ZH.md)。
