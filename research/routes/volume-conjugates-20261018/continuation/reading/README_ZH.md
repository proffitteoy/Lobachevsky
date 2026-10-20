# 线路⑤继续推进：同域整数、完整尺度纤维与实际范数

> 阅读维护：2026-10-20。来源：[逐字节原件](../README_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。基线为 `proffitteoy/Lobachevsky` 的提交
`c1415b65b05e3f5e670587fd0ad5226419b377ad`。

**证明状态：一般 Milnor 猜想 B 尚未证明。** 本包记录本次继续研究已经逐步证明并独立复核的数学结论、精确检错程序，以及仍未得到的最后不等式。相对范数收缩、单个或有限组共轭收缩，均未被登记为绝对整数范数收缩。

## 1. 本次推进的主要定理

固定偶数 $N\ge4$，固定整数方向 $0\ne q\in\mathbb Z^{I_N}$，并设

$$
e_a=aq_a,\quad S=\sum_a e_a,\quad A=\sum_a|e_a|,
\quad A_0=\operatorname{lcm}_{q_a\ne0}a,\quad
\Xi_b=\sum_aq_a\Lambda(\pi ab/N).
$$


原猜想要求排除每一个 $\Xi_1=0$ 的非零整数方向。若最大支持下标为 $1$，由 $\Lambda(\pi/N)>0$ 已直接排除；以下可取 $a_*:=\max\{a:q_a\ne0\}>1$。奇数分母仍由仓库原有的有理可逆约化转到偶数分母，本包没有重新声称一个未经证明的一般约化。

选择奇素数 $\ell>4N^2$、$\ell\equiv1\pmod{NA_0}$，以及固定整数 $J\ge1$。较强同余仅为统一选择方便；若只使用主纤维，若干定理实际只需要 $\ell\equiv1\pmod N$。记

$$
\begin{aligned}
C(X)&=(X-1)\prod_{r=1}^{J}(\ell^{2r-1}X-1)
=\sum_{j=0}^{J+1}c_jX^j,\qquad D=\ell^{J+1},\\
P_k(\theta)&=\prod_{r=1}^{k}2\sin\frac{(r-1/2)\theta}{k},\\
\alpha_k&=2^{-S}\prod_aP_k(\pi a/N)^{2e_a},\\
U_m&=\prod_{j=0}^{J+1}\alpha_{\ell^jm}^{c_j},\qquad
V_m=\prod_{j=0}^{J+1}\prod_aP_{\ell^jm}(\pi a/N)^{e_ac_j}.
\end{aligned}
$$


例如沿 $m=1+2NA_0Dk$、$k\to\infty$ 取样，全部互素条件和固定剩余类条件同时满足。定义

$$
E_m=\mathbb Q(\zeta_{2NDm})^+,
\qquad K_m=\mathbb Q(\zeta_{2Nm})^+,
\qquad h=[E_m:K_m]=(\ell-1)\ell^J,
\qquad s=2J+1.
$$


### 定理 A：同域单位根与真正的奇素数整除

$$
U_m\in\mathcal O_{E_m}^{\times},\qquad
V_m\in\mathcal O_{E_m}^{\times},\qquad V_m^2=U_m,
\qquad A_m:=\frac{V_m-1}{\ell}\in\mathcal O_{E_m}.
$$


$U_m$ 全正，$V_m$ 在指定嵌入为正；$V_m$ 的其他共轭可能为负。整除结论是在同一个数域的整个整数环中成立，不是仅在某个剩余域或某个指定素理想处成立。

**证明链。** 单个 $\alpha_k$ 的奇有限赋值均为零，$2$ 上归一化赋值与合法奇采样 $k$ 无关；$C(1)=0$ 因而精确消去全部有限赋值。实际正弦相位在总乘积中回到同一圆分域，给出上述 $V_m$。相邻奇素数层的弦乘积满足精确范数递推；有限自由代数在特征 $\ell$ 下的纯不可分范数恒等式给出基本单位块 $v\equiv1\pmod\ell$。将 $C$ 分解出 $(X-1)(\ell X-1)$，即可把 $V_m$ 写成这些基本块的整数幂乘积，得到 $V_m-1\in\ell\mathcal O_{E_m}$。

完整证明见 [算术审查](../route5-audit/reading/ARBITRARY_SAMPLING_AND_ROOT_DIVISIBILITY_ZH.md) §§2–5，以及 [奇素数层范数递推](../route5-conjugates/reading/ODD_SCALE_NORM_AND_DIVISIBILITY_ZH.md)。

### 定理 B：主纤维中的全部实际共轭及非主常数分类

在 $K_m$ 的指定嵌入上，相对共轭恰由

$$
\mathcal T=\{t\bmod D:\gcd(1+2Nt,D)=1\},
\qquad b_t=1+2Nm t
$$


给出。将每层的指标写为 $k=dh+r$，把增长标签转为有限组固定相位的长度 $m$ 求和，得到精确的内部根和端点常数。Gamma 反射及移位 Euler–Maclaurin 给出完整渐近式；原点节点形成完整中点网格，所以所有 $\log m$ 项精确抵消。

若 $\Xi_1=0$，则有明确的代数常数与稳定符号

$$
\begin{aligned}
\sigma_{b_t}(V_m)&\longrightarrow\lambda_t
=\eta_t\sqrt{\kappa_t},\qquad \eta_t\in\{1,-1\},\\
\lambda_0&=1,\qquad \kappa_t\ne1\quad(t\ne0),\\
V_m-1&\sim\frac F2m^{-s},\qquad F\ne0.
\end{aligned}
$$


这里 $F=T_{J+1,1}C(\ell^{-s})$，而

$$
T_{r,1}=\frac{2B_{2r}(1/2)}{(2r)!}
\left(\frac\pi N\right)^{2r-1}
\sum_a a^{2r}q_a\cot^{(2r-2)}(\pi a/N).
$$


$F\ne0$ 来自代数余切导数矩阵的奇字符分解与 $L(s,\chi)\ne0$、$s>1$。共轭的是明确的代数余切值，没有将未知的 $\Xi_1=0$ 作 Galois 运输。

非主 $\kappa_t\ne1$ 还有独立证明：先把常数升到整数幂，再取最高有效 $\ell$ 导子与最大支持下标 $a_*$ 的本原偶字符投影。一个明确的截断区间差分同时保证截断字符和非零及 $\chi(2)\ne1$。最高项的投影由经典 $L(1,\chi)\ne0$ 保证非零；其他支持和较低尺度全部因导子不匹配而消失。该论证包括 $a_*=3$ 和复合支持下标，也不要求各支持下标两两互素。

完整证明见 [多采样构造](route5-multisampling-small-conjugates.md)、[完整纤维展开](route5-multisampling-fiber-constants.md)、[非主常数分类](../route5-conjugates/reading/FIBER_CONSTANT_CLASSIFICATION_ZH.md)。独立复核见 [渐近与签名审查](../route5-audit/reading/FIBER_ASYMPTOTIC_REVIEW_ZH.md) 和 [分类审查](../route5-audit/reading/FIBER_CONSTANT_CLASSIFICATION_REVIEW_ZH.md)。

### 定理 C：真实差值的相对范数及其非零首项

对充分大的合法 $m$，在原关系假设下，

$$
\boxed{
R_m:=N_{E_m/K_m}(A_m)\in\mathcal O_{K_m}\setminus\{0\},
\qquad
R_m\sim c_{N,q,\ell,J}\,m^{-s},
}
$$


其中

$$
c_{N,q,\ell,J}=
\frac{F}{2\ell^h}\prod_{\substack{t\in\mathcal T\\t\ne0}}
(\lambda_t-1)\ne0.
$$


**证明。** 主共轭的差值具有上节非零首项；其余每一个差值共轭均趋于非零常数。相乘后即得准确首项。整性和非零性都来自同一个实际代数整数 $A_m$。因此这是已经成立的真实相对范数收缩，未用统一高度替代真实乘积。

### 定理 D：其他固定基域嵌入的实际正增长

固定 $b_0$ 与 $N$ 互素，若 $\Xi_{b_0}\ne0$，并加强到
$\ell>16N(a_*b_0+1)$，则沿相应固定剩余类可以证明

$$
\log|\sigma_{b_0}R_m|
=\frac{N P_J}{\pi b_0}|\Xi_{b_0}|m+O(1),
\qquad P_J\ge C(\ell)>0.
$$


$J=1$ 时 $P_J=(\ell-1)(\ell^2-1)$。这计算的是实际差值范数的增长；所有零指数通道的非零极限也得到单独证明。不能把此固定 $b_0$ 结论未经统一余项核算用于 $b_0$ 随 $m$ 增长的全体嵌入。

详见 [固定基域增长](../route5-conjugates/reading/FIXED_BASE_NORM_GROWTH_ZH.md) 及 [独立审查](../route5-audit/reading/FIXED_BASE_NORM_GROWTH_REVIEW_ZH.md)。

## 2. 又一个完整核算的尝试：同时消去全部代数极限

全部 $\lambda_t$ 是代数单位。可以取其不同最小多项式的平方自由乘积 $P\in\mathbb Z[X]$，使每个 $\lambda_t$ 都是根，且 $P(1)=0$、$P'(1)\ne0$。于是

$$
B_m=\frac{P(V_m)}\ell\in\mathcal O_{E_m},
\qquad
N_{E_m/K_m}(B_m)=O(m^{-s-h+1}).
$$


这在同域中让整个尺度纤维同时变小。然而，完整的绝对范数核算必须保留

$$
P(X)=(X-1)Q(X),\quad Q\in\mathbb Z[X],
\qquad B_m=A_mQ(V_m),
$$


从而在非零时有精确不等式

$$
\boxed{|N_{E_m/\mathbb Q}(B_m)|
=|N_{E_m/\mathbb Q}(A_m)|\,
|N_{E_m/\mathbb Q}(Q(V_m))|
\ge |N_{E_m/\mathbb Q}(A_m)|.}
$$


局部多出的 $h-1$ 个逆幂不能登记为绝对范数的净收益。$P$ 的次数、系数高度及这一整数因子都已在 [完整预算](route5-fiber-polynomial-budget.md) 和 [独立审查](../route5-audit/reading/FIBER_POLYNOMIAL_FILTER_REVIEW_ZH.md) 中核算。这项尝试没有闭合最终证明。

## 3. 原二次幂节点构造的整性推广

此外，本次把原二次幂节点构造的有限处定理推广到**任意采样长度 $m$**，不再只限于旧的素数同余子列。

写 $N=2^eu$、$n=2^s\ge2$、$m=2^vm_o$，其中 $u,m_o$ 奇。对原本原权 $w_r$，定义

$$
\begin{aligned}
C_{a,r}={}&\#\{0\le k<m:um_o\mid a(2nk+r)\}\\
&+\#\{0\le k<m:um_o\mid a(2nk+2n-r)\},\\
\beta={}&\sum_{a,r}e_aw_r2^{v_2(r)-s}
\bigl(2^{-e-v}C_{a,r}-1\bigr).
\end{aligned}
$$


所有奇有限赋值为零，所有 $2$ 上的归一化赋值均为 $\beta$。取 $\varepsilon\beta\ge0$，即可使原 $Z=\Gamma_{n-1,m}^{\varepsilon}$ 整化；$\beta=0$ 时为单位。这里保留重复中央节点和 $a,m$ 的公共因子。

完整证明及 1,824 组、61,920 个节点的精确检查见 [任意采样整性](../route5-continuation/reading/GENERAL_DYADIC_INTEGRALITY_ZH.md) 及其程序和 JSON 结果。有限检错不是一般定理的证明。

## 4. 尚未得到的最终命题

已经证明 $R_m$ 是 $K_m$ 中的非零代数整数，而且指定实嵌入趋于零。
但 $K_m$ 依然随 $m$ 变化；其余嵌入的值既没有同时小于 $1$，也没有得到足够强的联合上界。

真正需要的是在每个固定 $N,q\ne0$、$\Xi_1=0$ 的假设下，找到合法参数，使

$$
\boxed{
|N_{K_m/\mathbb Q}(R_m)|
=|R_m|\prod_{\tau\ne\mathrm{id}}|\tau R_m|<1.
}
$$


例如，若固定 $\ell,J$ 后能在无限子列证明
$\sum_{\tau\ne\mathrm{id}}\log|\tau R_m|\le(s-\epsilon)\log m$、$\epsilon>0$，则定理 C 会给出矛盾。本包没有证明此不等式。若让 $\ell,J$ 随 $m$ 增长，还必须同时支付首项乘积和全部余项的参数依赖；固定参数渐近式不允许直接代入。

不能由 $\Xi_1=0$ 推出 $\Xi_b=0$ 对所有 $b$ 成立；这正是不能绕过的一步。也不能把 $R_m\in\mathcal O_{K_m}$ 当作 $R_m\in\mathbb Z$。

## 5. 精确证据、环境及复算

使用 Python 3.12.12。精确检查主要使用整数和 `fractions.Fraction`；圆分多项式和有限环逆使用 SymPy 1.14.0；高精度实渐近核验使用 mpmath 1.3.0、100 位精度。另有 NumPy `longdouble` 的大采样诊断，其有效精度在对应 JSON 中单独记录，不能与 100 位核验混称。所用外部 Python 版本在 `requirements.txt` 中固定。

主要证据：

| 证据 | 作用 |
| --- | --- |
| `route5-continuation/general-integrality-results.json` | 任意采样赋值公式的精确节点核对 |
| `route5-audit/multisampling-root-exact-m1.json` | 真正合法的 $N=4,\ell=5,J=1,m=1$ 同域根、整除和完整整数范数 |
| `route5-conjugates/odd-scale-congruence-results.json` | 非约化模 $\ell^2$ 圆分环中，排除凭增加 $J$ 自动获得更高整除性的错误 |
| `route5-audit/primitive-interval-projection-results.json` | 本原字符投影的整数检错，包括奇字符配对和复合支持 |
| `route5-multisampling-fiber-results.json` | $N=4$ 全部 20 个相对共轭的代数常数证书、实际签名，以及 $N=12$ 渐近核验 |

例如，合法 $N=4,\ell=5,J=1,m=1,q=(1)$ 的实际代数整数 $A=(V-1)/5$ 有精确范数

$$
N(A)=15171197556246765308043083080345324600140385882059052909544945483776.
$$


该方向的真实周期不为零。它只用于验证算术实现，未被当作假定零关系的示例。

`recheck.py` 从已有脚本的函数接口执行关键精确复算，并把新结果写入 `recheck-results.json`；若已有同名文件，则自动另取带序号的名称，不覆盖原始证据。较长的完整纤维高精度检查也保留了原始脚本，可单独运行。所有数学命题的证明在相应正文中，运行成功不代替证明。

## 6. 来源与阅读层次

- 原仓库基线：[体积变换报告，固定提交](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/volume-transforms-20261013/REPORT_ZH.md)。锁定正文随包保存，未修改。
- 经典非消失：[NIST DLMF 25.15.9](https://dlmf.nist.gov/25.15.E9)；$\Re s>1$ 的 Euler 乘积见同页 25.15.2。本文新推导只使用这些已知的 Dirichlet $L$ 函数事实，不把它们误当成待证的偶权周期线性无关性。
- 主证明正文与独立审查分开保留；新的数学结论、有限精确检错和浮点渐近诊断分别标明。

**当前结果仍然是线路⑤的严格推进，不能作为一般 Milnor 猜想 B 的无条件证明。**
