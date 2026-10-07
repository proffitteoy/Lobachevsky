# 一般分母的双曲体积变形、Bloch 补偿与非零性判据

> 维护说明（2026-10-07）：完整阅读副本保留全部提交正文，只补说明、稳定锚点与数学分隔符规范。原件为 [REPORT_ZH.md](REPORT_ZH.md)。原稿中的“已读取”和“上一条回复”表示提交者来源审读及提交过程，不自动代表维护者本机复算或当前排序；维护者正文、程序与选定一手来源核对见[统一接入记录](../../../history/docs/general-three-intake-2026-10-07.md)，指纹及实际执行见[统一收据](../general-regulator-20261007/INTAKE_REPLAY.json)。主猜想及 N12 完整无关性仍未证明；当前对象见[证明地图](../../structural-period/ACTIVE_PROOF_MAP_ZH.md)。


日期：2026-10-07。研究对象：所有 $N\ge3$ 的 Milnor–Lobachevsky 猜想 B。

**结论状态：一般主猜想未证明。** 本文不是一般猜想的证明稿。本轮真正完成的内容是：一般分母的径向体积变形、二阶观测的有理单射性及显式下界、同一变形的 Bloch 边界障碍，一个有精确证书的方向性非零判据，以及显式五项关系零边界补偿。全部理论量词覆盖任意固定 $N$；有限检验另列，不用有限检验代替一般论证。

本轮没有更改原 Rodrigues 辅助数，没有宣称改善其分母理想，也没有把别的辅助族的解析率和本族的费用拼在一起。关于严格凹性、Borel regulator、余切值无关性的既有结论明确注明出处；本文组织的推导未经过外部独立审定，不主张首创性。

## 1. 固定一般目标与系数域

令

$$
I_N=\{a:0<a<N/2,\ \gcd(a,N)=1\},\qquad r=\varphi(N)/2,
\qquad \zeta=e^{2\pi i/N}.
$$

固定任意 $q=(q_a)_{a\in I_N}\in\mathbb Z^r\setminus\{0\}$，且 $q$ 不随任何变形参数变化。目标是证明

$$
\Xi_N(q)=\sum_{a\in I_N}q_a\Lambda(\pi a/N)\ne0.
\tag{1}
$$

这与任意有理方向等价，因为可以先清掉有理系数的分母。目标数族不加入常数 $1$。原始出处是 Thurston 讲义第 7 章 §7.1、印刷页 159 的 Conjecture B [S1]。

记 $F=\mathbb Q(\zeta)$、$K=\mathbb Q(\zeta+\zeta^{-1})$。前者承载形状参数和 Bloch 类；后者用于后文的实代数多项式。两个域不能混用。

Bloch–Wigner 函数

$$
D(z)=\operatorname{Im}\operatorname{Li}_2(z)+\log|z|\arg(1-z)
$$

给出理想四面体的带定向体积 [S2, §2]。当 $a\in I_N$ 时，形状 $\zeta^a$ 在上半平面，对应正体积四面体，且

$$
D(\zeta^a)=2\Lambda(\pi a/N)>0.
\tag{2}
$$

下文始终研究这些原始数的同一个线性组合。

<a id="radial-volume"></a>

## 2. 一般分母的实际体积变形

### 命题 1：径向体积及精确微分

设 $\phi_a=2\pi a/N$。对实数 $u$，令

$$
V_a(u)=D(e^{-u+i\phi_a}),\qquad
\mathcal V_q(u)=\sum_{a\in I_N}q_aV_a(u).
\tag{3}
$$

这里的每一项都来自一个真实的非退化理想四面体；整个有符号和不预设已拼成流形。

对任意 $u\in\mathbb R$，$V_a(u)=V_a(-u)$。对 $u>0$ 有

$$
V_a(u)=\sum_{k\ge1}\frac{\sin(k\phi_a)}{k^2}e^{-ku}(1+ku),
\qquad
V_a'(u)=-\frac{u\sin\phi_a}{2\cosh u-2\cos\phi_a}.
\tag{4}
$$

从而

$$
\mathcal V_q(0)=2\Xi_N(q),\quad
\mathcal V_q'(0)=0,\quad
\mathcal V_q''(0)=-\frac12\sum_{a\in I_N}q_a\cot(\pi a/N).
\tag{5}
$$

**证明。** $D(1/\overline z)=D(z)$ 给偶性，也可由理想四面体形状对称性得到。对 $u>0$，将 $\operatorname{Li}_2(e^{-u+i\phi})$ 和 $\log(1-e^{-u+i\phi})$ 作绝对收敛展开，便得第一式。逐项求导后使用

$$
\sum_{k\ge1}e^{-ku}\sin(k\phi)=
\frac{\sin\phi}{2\cosh u-2\cos\phi}.
$$

由于 $0<\phi_a<\pi$，微分式在 $u=0$ 附近没有极点，且 $\sin\phi/(2-2\cos\phi)=\frac12\cot(\phi/2)$，得到 (5)。证明没有使用任何未知周期关系。$\square$

这个变形保持每个四面体的一个二面角 $\phi_a$，改变另外两个二面角；$u=0$ 是两者相等的位置。

<a id="curvature"></a>

## 3. 全分母二阶观测单射性

### 命题 2：任意非零有理方向都被二阶变形看见

对每个 $N\ge3$、每个非零 $q\in\mathbb Q^{I_N}$，均有

$$
\boxed{\mathcal V_q''(0)\ne0.}
\tag{6}
$$

这里的算术输入是余切值的有理无关性，即 Okada 定理的 $k=1$ 情形，见 [S3, Theorem 19]。以下给出适用于当前记号的群特征证明，避免把它误当成原体积值的无关性。

**证明。** 定义真正位于 $F$ 中的代数数

$$
C_a=\frac{1+\zeta^a}{1-\zeta^a}=i\cot(\pi a/N),\qquad C_{-a}=-C_a.
$$

若 $\sum q_a C_a=0$，由于这是代数数等式，可对每个 $b\in (\mathbb Z/N\mathbb Z)^*$ 合法施加 $\zeta\mapsto\zeta^b$，得到 $\sum q_a C_{ab}=0$。

将 $q$ 奇延拓到整个单位群。上述乘法卷积算子在奇特征 $\chi$ 上的特征值，除无关的重标号或非零常数外，是

$$
\sum_{a\in(\mathbb Z/N\mathbb Z)^*}\chi(a)C_a
=\frac{2iN}{\pi}L(1,\chi).
\tag{7}
$$

该公式由余切的部分分式展开与奇性配对得到。奇特征必非主特征，故 Dirichlet 的非零定理给出 $L(1,\chi)\ne0$。不要求特征是 primitive；由 primitive 特征诱导的缺失 Euler 因子 $1-\chi^*(p)/p$ 也非零。因此奇部分上的卷积算子可逆，所有 $q_a$ 必为零，矛盾。最后应用 (5)。$\square$

**证据范围。** 这是一个一般分母的二阶观测定理，采用的是已有余切无关性。它没有证明 $\mathcal V_q(0)\ne0$。本文绝不把原实周期关系施加 Galois 共轭；上面的 Galois 操作只针对已经属于 $F$ 的 $C_a$。

<a id="common-kernel"></a>

## 4. 将同一实际体积转为一个固定次数的代数核

设

$$
t_a=2\cos(2\pi a/N),\quad s=\sin(2\pi/N)>0,\quad
U_a=\frac{\sin(2\pi a/N)}s\in\mathcal O_K.
$$

$U_a$ 是 $t_1$ 的整系数 Chebyshev 多项式。令

$$
\Psi_N(Y)=\prod_{a\in I_N}(Y-t_a)\in\mathbb Z[Y].
$$

这是实圆分最小多项式，满足 $\Phi_N(Z)=Z^r\Psi_N(Z+Z^{-1})$、$\Psi_N(2)=\Phi_N(1)>0$。定义

$$
P_q(Y)=\sum_{a\in I_N}q_aU_a\frac{\Psi_N(Y)}{Y-t_a}
\in\mathcal O_K[Y],\qquad\deg P_q\le r-1.
\tag{8}
$$

不同 $t_a$ 对应互异简单极点，故对非零 $q$，$P_q\ne0$。进一步由 (6)，

$$
P_q(2)=\frac{\Psi_N(2)}{2s}\sum_aq_a\cot(\pi a/N)\ne0.
\tag{9}
$$

### 命题 3：共同正权的精确积分表示

对任意固定 $N,q$，

$$
\mathcal V_q'(u)=-us\frac{P_q(2\cosh u)}{\Psi_N(2\cosh u)},
\tag{10}
$$

且

$$
\boxed{
2\Xi_N(q)=s\int_2^\infty
\frac{P_q(Y)}{\Psi_N(Y)}
\frac{\operatorname{arcosh}(Y/2)}{\sqrt{Y^2-4}}\,dY.
}
\tag{11}
$$

**证明。** (10) 是 (4) 的直接通分。由 (4) 或 $D(z)$ 的边界值，$\mathcal V_q(u)\to0$ 当 $u\to+\infty$。从 $0$ 积到 $+\infty$ 后置 $Y=2\cosh u$，得到 (11)。在 $Y=2$，权重趋于 $1/2$ 且分母 $\Psi_N(2)>0$；在无穷远，被积函数是 $O_q(\log Y/Y^2)$，积分收敛。$\square$

这里没有把问题偷偷换成另一个周期。公式 (11) 的左边就是原指定嵌入的目标关系。

### 一个可证明的方向性非零判据

在 $Y\ge2$ 上 $\Psi_N(Y)>0$，其余权重也严格正。所以若 $P_q$ 在 $[2,\infty)$ 上不变号，就有 $\Xi_N(q)\ne0$。

附带程序给出一个容易严格认证的充分版本：精确计算 $P_q(2+X)$ 的全部代数系数；若它们均非负且至少一个为正，证明 $\Xi_N(q)>0$；全非正时同理。代数系数的符号由实圆分最大根的有理隔离区间和有理区间运算认证。程序不会用小数阈值判断非零。

这个条件不覆盖全部有理方向，且缺失部分不能靠增加根隔离精度消除。事实上，任取两个 primitive 下标 $a<b$，记 $s_a=\sin\phi_a$、$s_b=\sin\phi_b$，则 $t_a>t_b$ 且 $s_a,s_b>0$。定义

$$
R_\infty=\frac{s_a}{s_b},\qquad
R_2=\frac{s_a}{s_b}\frac{2-t_b}{2-t_a}>R_\infty.
$$

对每个有理数 $c\in(R_\infty,R_2)$，方向 $(q_a,q_b)=(1,-c)$ 的核

$$
\frac{s_a}{Y-t_a}-c\frac{s_b}{Y-t_b}
$$

在 $Y=2$ 为正，在充分大 $Y$ 为负。其一次分子有一个严格大于 $2$ 的根。其余共同分母因子在该区间为正，因此 $P_q$ 也变号。清分母给出无穷多个整数方向。

**由此严格排除了“对所有非零有理方向直接证明此核同号”的统一接法。** 这不排除利用额外的关系假设来限制方向。上述变号方向未被证明给出零体积，也未被证明都能排除；它们构成真实保留范围。

<a id="curvature-bound"></a>

## 5. 显式曲率下界与二阶隔离半径

令 $q\in\mathbb Z^r\setminus\{0\}$、$Q=\sum|q_a|$、$B=NQ4^{r-1}$。对 $K$ 的每个实嵌入，有 $|\sigma U_a|\le N/2$，且 $|2-\sigma t_a|\le4$，故

$$
|\sigma P_q(2)|\le B.
$$

$P_q(2)$ 是非零代数整数，故其范数绝对值至少为 $1$。于是指定嵌入中 $|P_q(2)|\ge B^{-(r-1)}$。利用 $s\ge2/N$、$\Psi_N(2)=\Phi_N(1)\le N$，得到

$$
|\mathcal V_q''(0)|\ge
h_{N,Q}:=\frac2{N^2}B^{-(r-1)}>0.
\tag{12}
$$

$\Phi_N(1)\le N$ 也可直接由 $\prod_{d\mid N,d>1}\Phi_d(1)=N$ 和各因子为正整数得到。

此外，对 $|u|\le1$，(10) 的分母至少有 $\delta=4\sin^2(\pi/N)\ge16/N^2$，并且 $2\cosh u-2\le2u^2$。积分微分式与其一次主项之差，给出

$$
\left|\mathcal V_q(u)-\mathcal V_q(0)-\frac12\mathcal V_q''(0)u^2\right|
\le\frac{QN^4}{512}u^4.
\tag{13}
$$

因此，若假定原关系 $\Xi_N(q)=0$，则对

$$
0<|u|\le\min\left(1,\sqrt{\frac{128h_{N,Q}}{QN^4}}\right)
$$

成立

$$
|\mathcal V_q(u)|\ge\frac14h_{N,Q}u^2>0,
$$

其符号等于 $\mathcal V_q''(0)$ 的符号。

**准确含义：任何可能的原有理关系，在共同径向变形下都会成为一个孤立的非退化二重零点。** 这排除了把一个点的体积等式无损延续到一段径向形变的做法；它没有排除这个二重零点本身。

<a id="concavity-boundary"></a>

## 6. 严格凹性移植的实际结果

现在允许每个四面体独立径向变化：

$$
\mathscr V_q((u_a))=\sum_aq_aD(e^{-u_a+i\phi_a}).
$$

在原点，梯度为零，Hessian 为

$$
\operatorname{Hess}_0\mathscr V_q
=-\frac12\operatorname{diag}\bigl(q_a\cot(\pi a/N)\bigr).
\tag{14}
$$

所有余切均为正。若存在一个非零关系，因原四面体体积均为正，其 $q$ 必须同时含正、负系数。因此，在活跃坐标子空间中，(14) 同时有正、负特征值；它是鞍点，不能把正体积泛函的严格凹性直接套到这个有符号差上。

Casson–Rivin 的严格凹性用于一个已给定理想三角剖分的正角结构空间 [S4, Lemma 5.3]。这里尚未构造任何额外的共同角约束，使原关系变成两个内部极大点。不同对象的体积恰好相同，不提供这种共同约束。

这个结论只关闭直接移植，不声称否定所有可能的几何构造或所有可能的约束子空间。

<a id="bloch-boundary"></a>

## 7. 一般 Bloch 边界计算：径向形变不是免费的合法拼接

在 $F(t)$ 的预 Bloch 空间中考虑固定的同一形式链

$$
\mathscr B_q(t)=\sum_aq_a[t\zeta^a].
$$

令 $\delta[z]=z\wedge(1-z)$，值域为
$\bigwedge^2_\mathbb Q(F(t)^*\otimes_\mathbb Z\mathbb Q)$。
这里使用的是外平方中的 Bloch 边界，**没有再对 Steinberg 关系取商**。

由于单位根在有理化乘法群中为零，

$$
\delta\mathscr B_q(t)
=t\wedge\prod_a(1-t\zeta^a)^{q_a}.
\tag{15}
$$

在 $t=1$ 特殊化后，原始链的边界为零：每个 $\zeta^a\wedge(1-\zeta^a)$ 都被 $N$ 杀掉。然而 (15) 作为函数域中的恒等式并不为零。

### 命题 4：全分母无损径向拼接障碍

对任意非零 $q$，$\delta\mathscr B_q(t)\ne0$。

**证明。** 设 $v_0$ 为 $t=0$ 的赋值，$v_b$ 为 $t=\zeta^{-b}$ 的赋值。对外平方应用

$$
(v_0\wedge v_b)(f\wedge g)=v_0(f)v_b(g)-v_b(f)v_0(g).
$$

由于 $v_0(t)=1$、$v_b(t)=0$，而 $1-t\zeta^a$ 在 $\zeta^{-b}$ 的零点重数为 $[a=b]$，得到

$$
(v_0\wedge v_b)(\delta\mathscr B_q(t))=q_b.
\tag{16}
$$

取一个 $q_b\ne0$ 即得结论。$\square$

实际闭合的理想三角剖分给出零 Bloch 边界，这是一个必要条件，见 [S2, §1]。因此，不能不加修正就把这些径向变化的四面体视作仍满足完整粘合方程的一族流形。需要加入边界抵消项，并重新核算它们的体积；原关系的单点消失不消掉 (16)。

(16) 不排除某个特殊参数的边界抵消，不排除引入额外块的构造，也不声称边界为零已经足以保证所有几何粘合条件。

<a id="five-term-compensation"></a>

## 8. 实际构造零边界补偿，并核算其体积

上一节只说明原始径向链不闭合。本节继续加入修正项，完成一个对所有分母都有效的**形式 Bloch 类的零边界提升**。它不预设已经存在满足完整边配对与完备性条件的流形。

固定 $z=\zeta^a$，设

$$
c_z(t)=\frac{1-z}{1-tz},\qquad
\mathscr L_z(t)=[tz]-[t]+[t c_z(t)]-[c_z(t)].
\tag{17}
$$

对 [S2, §1] 中的五项关系取 $x=z,y=tz$，得到精确的预 Bloch 恒等式

$$
\boxed{\mathscr L_z(t)=[z].}
\tag{18}
$$

因此 $\sum q_a\mathscr L_{\zeta^a}(t)$ 的有理化 Bloch 边界确实恒为零。这个提升保留了同一个 $q$ 和同一个 $\sum q_a[\zeta^a]$，没有加入新的未知周期关系。

为了独立核对边界计算，记乘法群坐标为 $T=t,Z=z,A=1-z,W=1-tz,H=1-t$。有

$$
\begin{aligned}
\delta\mathscr L_z(t)
&=(T+Z)\wedge W-T\wedge H\\
&\quad +(T+A-W)\wedge(H-W)
-(A-W)\wedge(Z+H-W)\\
&=Z\wedge A.
\end{aligned}
$$

这在一般 $z$ 下已经成立；$z$ 为单位根时右端在有理化外平方中为零。程序 `five_term_closure.py` 逐项核对了这个符号恒等式的全部 25 个矩阵坐标。

当 $0<t<1$ 时 $D(t)=0$，于是 (18) 给出

$$
D(z)=D(tz)+D(t c_z(t))-D(c_z(t)).
\tag{19}
$$

把真正增加的体积记为

$$
\mathcal C_q(t)=\sum_aq_a\{D(t c_{\zeta^a}(t))-D(c_{\zeta^a}(t))\}.
$$

其精确成本为

$$
\boxed{\mathcal C_q(t)=2\Xi_N(q)-\mathcal V_q(-\log t).}
\tag{20}
$$

并且

$$
\lim_{t\to1^-}\mathcal C_q(t)=0,\qquad
\lim_{t\to0^+}\mathcal C_q(t)=2\Xi_N(q).
$$

因此补偿后确实成为同一个零边界类，但将原四面体缩向退化极限时，补偿块会完整带回原体积。若原关系为零，补偿项就精确等于原变形体积的相反数；二阶项也随之抵消。不能在使用闭合性之后，又丢弃这些补偿项而引用前面的非零二阶导数。

**本次完成了补偿的显式构造，未得到额外的体积不等式。** 这是一个具体成本恒等式，而非把“还需要补偿”留作泛泛要求。仅完成 Bloch 零边界还不足以声称得到完整、正定向、完备的双曲三维流形。

## 9. 与全 regulator 的关系：没有使用一个循环推论

在圆分域上，primitive 单位根类给出有理化 Bloch 群的一组基；其全嵌入 regulator 非退化，而指定嵌入的体积单射正是 Milnor 猜想的另一表述 [S2, §§2,4]。

本轮的 (6) 给出代数二阶观测单射，(16) 给出函数域中的边界观测单射；二者都是独立可证的。但没有证明

$$
\mathcal V_q(0)=0\Longrightarrow\mathcal V_q''(0)=0,
$$

也没有证明

$$
\mathcal V_q(0)=0\Longrightarrow\delta\mathscr B_q(t)=0.
$$

结合本轮已有结论，任意一条若对全部固定 $N,q$ 成立，都会推出目标猜想；目前没有独立证明它们，因此不把它们包装成已缩小的最后引理。

本轮真正保留下来的未解判断，是 (11) 中具有变号代数核的积分能否对某个非零有理方向精确为零。原关系只给定一个积分值，没有给出额外的局部变分、共轭或拼接关系。

<a id="finite-evidence"></a>

## 10. 实际运算与证据范围

运行环境：Python 3.13.5、SymPy 1.14.0、mpmath。程序位于 `volume_general.py`。

- 对 $3\le N\le160$ 的 158 个分母，重建 3902 列 $NC_a$ 的整数圆分坐标，逐列验证 $(1-\zeta^a)NC_a=N(1+\zeta^a)$。每个分母给出一个模 $1000000007$ 非零的最大秩子式证书，记录原始行指标与行列式余数。
- 对 72 个分母/方向，重建同一个 $P_q$，精确验证 $\Phi_N(Z)=Z^r\Psi_N(Z+Z^{-1})$、综合除法余数为零，以及 $N(\zeta-\zeta^{-1})P_q(2)=\Psi_N(2)\sum_aq_a NC_a$。这些均为整数或有理算术等式。
- 完成 10 份混合正负系数方向的严格正体积证书，以及 10 份区间起点为正、最高次系数为负的变号核证书。后者明确输出 `inconclusive`，没有误报关系不存在。
- 对五项关系补偿逐项验算 25 个外平方矩阵坐标；另在 7 个分母、3 个参数点上进行 21 次 80 位体积恒等式数值诊断。符号边界恒等式的一般证明见 (17)—(20)，数值部分不是证明。
- 80 位数值设置下，用步长 $10^{-18}$ 的中心差分核对 4 个方向的一、二阶微分与偶性；另有 4 个积分恒等式的数值诊断。二阶差分差异最大约 $1.58\times10^{-33}$。这些小数仅是数值一致性，不是严格误差界。

精确输出为 `rank_certificates.json`、`kernel_certificates.json`；数值输出单列在 `numerical_diagnostics.json`。五项关系补偿输出为 `five_term_closure_certificate.json`。`verify_evidence.py` 还独立重建平移多项式并复核 298 个代数系数符号证书、10 个最大实根隔离区间。一般数学证明依赖正文论证与明确的文献定理，不依赖上述有限范围。

## 11. 本轮终点

本轮已经以任意 $N$ 为对象实际计算和证明，没有将少数分母的现象外推成一般结论。得到的全分母结果是一个忠实的代数二阶观测、一个忠实的函数域边界观测，一个严格可执行但不完备的积分符号判据，以及显式零边界补偿与其完整体积成本。

**一般体积值的有理线性无关性尚未得到。** 直接的“共同径向形变 + 严格凹性”没有完成反证：关系差的势函数具有鞍点结构，未修正形变也不满足 Bloch 边界闭合条件；五项关系补偿虽然恢复闭合，却精确带回原体积。这些明确障碍是本轮的研究结果，不是原猜想的反例。

## 引用与实际阅读范围

[S1] W. P. Thurston, *The Geometry and Topology of Three-Manifolds*, Chapter 7, §7.1–7.2；Milnor 对 Lobachevsky 函数的讨论，印刷页 157–162，猜想位于 159。已核对相应文本与第 5 个 PDF 页的页面图像。来源：https://library.slmath.org/books/gt3m/PDF/7.pdf

[S2] W. D. Neumann and J. Yang, *Rationality problems for K-theory and Chern–Simons invariants of hyperbolic 3-manifolds*, arXiv:math/9712225v1 (1997), §§1–2、§4。已阅读所引 Bloch 边界、Borel regulator、单嵌入猜想段落。来源：https://arxiv.org/abs/math/9712225

[S3] S. Gun, N. Kandhil and P. Philippon, *On linear independence of Dirichlet L values*, arXiv:2212.00366v1 (2022), Theorem 19；正式发表 J. Number Theory 244 (2023), 63–83。此处只使用该文转述的 Okada 余切定理；正文另给特征分解证明，不使用其 Chowla–Milnor 猜想作为已证结果。来源：https://arxiv.org/abs/2212.00366

[S4] D. Futer and F. Guéritaud, *From angled triangulations to hyperbolic structures*, arXiv:1004.0440v2 (2010), Lemmas 5.1、5.3；正式发表 Contemporary Mathematics 541 (2011), 159–182。已核对严格凹性的条件及局部证明。来源：https://arxiv.org/abs/1004.0440

仓库背景输入：2026-10-07 读取 `proffitteoy/Lobachevsky` 的 `research/status.md`（blob `3823b5f4989fa8a46cf4fe456bd72288fa4946c8`）与 `proof/MAIN.md`（blob `dd9c4dbd1954a7a1de4d0688f89410a25227da6f`）。本轮没有修改远端仓库。
