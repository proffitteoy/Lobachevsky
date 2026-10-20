# 一般共同周期源的有限 cusp 修复、目标边界层与新增非零对数

日期：2026-10-18。范围：任意固定分母的一般周期函数，不限于十二分母。

本文证明三个相互配合的结论：任何有限组指定有理 cusp 都能以整数延迟算子无条件修复，并保留原点任意给定的有限 Taylor 前缀；这个修复在目标边界层具有可以明确计算的二次增长；若延迟尺度取充分大的奇素数，修复后的同一函数仍必有一个新的非零 cusp 对数。

这三个结论没有证明 Milnor 猜想。它们明确区分有限 Taylor 数据、指定 cusp 的全阶全纯性，以及全部解析延拓的全局控制。它们也不否定利用实际全局映射、精确周期余循环或复相位抵消取得新估计的可能性。

## 1. 对象与唯一的模性输入

令 \(U:\mathbb Z\to K\subset\mathbb C\) 为非零有界周期函数。在一般 Milnor 关系应用中，\(U\) 是奇的 \(N\)-周期函数，例如

\[
U(m)=\sum_{a\in I_N}q_a\sin(2\pi am/N),\qquad q_a\in\mathbb Q.
\]

定义

\[
g_U(q)=\sum_{m\ge1}\frac{U(m)q^m}{m^2(1+q^m)},\qquad
q=e^{2\pi i\tau},\qquad
F(\tau)=\vartheta_3(2\tau)^2,
\]

其中 \(\vartheta_3(w)=\sum_{n\in\mathbb Z}e^{\pi i n^2w}\)。于是 \(F(q)=(\sum_{n\in\mathbb Z}q^{n^2})^2\)，在原点的常数项为 \(1\)。令 \(H=Fg_U\)，并记 \(m_0=\operatorname{ord}_0g_U\ge1\)。

以下根单位渐近、有限前缀恒等式、边界层极限和素数 cusp 的非零性，仅使用 \(U\) 有界且非零。

把“趋于零”提升到 cusp 的全阶全纯性时，使用配套一般共同源定理的模性结论：当 \(U\) 为奇 \(N\)-周期函数时，\(D_q^2g_U\) 是 \(\Gamma_1(2N)\) 上的全纯权三模形式，其中 \(D_q=q\,d/dq\)。同时 \(F\) 为 \(\Gamma_0(4)\) 上的全纯权一模形式，其字符在 \(\Gamma_1(4)\) 上平凡。故可以统一在

\[
M_0=\operatorname{lcm}(2N,4)
\]

对应的 \(\Gamma_1(M_0)\) 上使用 Bol 恒等式。本文不把这一模性结论当作原周期关系的假设。

## 2. 根单位处的完整有限部：包括偶阶根

**引理 1。** 令 \(\zeta\) 为任意根单位，固定 \(0<\theta<\pi/2\)。当 \(t\to0\)、\(|\arg t|\le\theta\) 时，严格有

\[
g_U(\zeta e^{-t})=-\frac{A_U(\zeta)}{t}+B_U(\zeta)+o(1),
\]

其中

\[
A_U(\zeta)=\sum_{\zeta^m=-1}\frac{U(m)}{m^3},
\]

\[
B_U(\zeta)=
\sum_{\zeta^m\ne-1}\frac{U(m)\zeta^m}{m^2(1+\zeta^m)}
+\frac12\sum_{\zeta^m=-1}\frac{U(m)}{m^2}.
\]

两个级数绝对收敛。如果 \(\zeta\) 的阶为奇数，则第一组指标为空，因此没有极点。

**证明。** 置 \(f_\omega(s)=\omega e^{-s}/(1+\omega e^{-s})\)。相位 \(\omega=\zeta^m\) 只取有限个值。

对于 \(\omega\ne-1\)，函数 \(f_\omega\) 在 \(s=0\) 解析。在足够小的闭圆盘内，其分母统一远离零；在扇形内且 \(|s|\ge\varepsilon\) 时，由 \(\operatorname{Re}s\ge\varepsilon\cos\theta\) 得到统一有界性。

对于 \(\omega=-1\)，有

\[
f_{-1}(s)+\frac1s=-\frac1{e^s-1}+\frac1s\longrightarrow\frac12.
\]

这个修正后的函数同样在整个闭扇形上统一有界：原点附近用可去奇点，远离原点时分别控制 \((e^s-1)^{-1}\) 与 \(s^{-1}\)。

因此，从每个 \(\zeta^m=-1\) 的积分项中减去 \(-U(m)/(m^3t)\) 后，余项的绝对值被 \(C\lVert U\rVert_\infty/m^2\) 控制。对余项使用支配收敛定理，得到所述有限部。证毕。

这一步排除了未提取的发散 \(\log t\) 项。它本身不排除属于 \(o(1)\) 的更高阶非解析项；后面的全阶结论还要使用 Bol 恒等式，不能仅由有限部等于零推出。

若 \(r=a/c\) 为既约有理数，写 \(\tau=r+\delta\)、\(t=-2\pi i\delta\)，则引理给出

\[
g_U(e^{2\pi i\tau})=
\frac{A_U(e^{2\pi ir})}{2\pi i\delta}
+B_U(e^{2\pi ir})+o(1).
\]

沿真实 cusp 路径 \(\tau=\gamma(iY)\)、\(Y\to\infty\)，有 \(\delta=i/(c^2Y)+O(Y^{-2})\)，所以对应的 \(t\) 最终位于上述任意固定小扇形内。该渐近并不限于形式径向极限。

## 3. 任意有限指定 cusp 的无条件全阶修复

令 \(\mathcal C\) 为一组固定的有理 cusp lifts；每个元素用从上半平面直接趋近的既约有理数 \(a/c\) 表示。取

\[
L_{\mathcal C}=\operatorname{lcm}\{c:a/c\in\mathcal C\}.
\]

给定 Taylor 窗口长度 \(J\)，选整数 \(d\ge2\)，满足

\[
d\equiv1\pmod{L_{\mathcal C}},\qquad m_0d>J.
\]

记 \(T_df(q)=f(q^d)\)，定义实际新源

\[
\widehat g_d=(1-T_d)(1-dT_d)g_U
=g_U(q)-(d+1)g_U(q^d)+d g_U(q^{d^2}),
\qquad \widehat H_d=F\widehat g_d.
\]

**定理 2。** 对每个 \(r\in\mathcal C\)，\(\widehat g_d\) 在该 cusp 的极点和有限部都严格为零。若使用第 1 节的模性输入，则 \(\widehat H_d\) 在一个真实有限 cusp 参数中全阶全纯。该结论不要求 \(g_U(1)=0\)，也不要求任何 Milnor 有理关系。

**证明。** 由 \(d\equiv1\pmod c\)，\(e^{2\pi ir d^j}=e^{2\pi ir}\)。引理 1 因而同时给出

\[
g_U(q^{d^j})=\frac{P_r}{d^j\delta}+B_r+o(1),\qquad j=0,1,2,
\]

其中 \(P_r=A_U(e^{2\pi ir})/(2\pi i)\)、\(B_r=B_U(e^{2\pi ir})\)。合并后的极点和有限部的系数分别为

\[
1-\frac{d+1}{d}+\frac{d}{d^2}=0,
\qquad 1-(d+1)+d=0.
\]

故 \(\widehat g_d(\gamma(iY))\to0\)。

现在证明全阶性。取 \(\gamma=\left(\begin{smallmatrix}a&b\\c&e\end{smallmatrix}\right)\)，定义

\[
u(z)=(cz+e)\widehat g_d(\gamma z).
\]

二阶链式法则严格给出

\[
u''(z)=(cz+e)^{-3}\widehat g_d''(\gamma z).
\]

右侧是全纯权三模形式的 cusp Fourier 级数。取一个合法共同 cusp width \(w\)，写 \(Q_c=e^{2\pi iz/w}\)。两次积分得到

\[
u(z)=\alpha z^2+\beta z+\gamma_0+\Phi(Q_c),
\qquad \Phi(0)=0,
\]

其中 \(\Phi\) 在原点解析。因为 \(\widehat g_d(\gamma(iY))\to0\)，所以 \(u(iY)=o(Y)\)，从而 \(\alpha=\beta=0\)。另一方面，\(F(\gamma z)/(cz+e)\) 在同一参数的一个有限细化中全纯。于是

\[
\widehat H_d(\gamma z)=
\frac{F(\gamma z)}{cz+e}\,[\gamma_0+\Phi(Q_c)]
\]

在该有限 cusp 参数中全阶全纯。证毕。

这项结论只涉及所列指定 lifts。它不把一个 lift 的性质传播到所有返回分支，也不把有限参数中的全纯性替换成原 \(x\) 平面上的单值性。

## 4. 同一 Taylor 前缀、实际辅助数及全部费用

### 4.1 精确前缀恒等式

由于 \(\operatorname{ord}_0g_U(q^d)=m_0d>J\)，有

\[
[q^j]\widehat H_d=[q^j]H,\qquad 0\le j\le J.
\]

若使用任何 \(x(q)=q+O(q^2)\) 的可逆形式坐标，这一等式也逐项成立于 \(x\) 系数。特别，它适用于一般共同源的 \(x=\lambda(2\tau)/16\)。

因此，对 \(2s-2\le J\)，\(s\) 阶实际 Hankel determinant、任意从该有限矩阵形成的固定行列式、Schur 补及有限通道都严格相同。这是同一个代数数，不涉及近似或另选辅助数。

### 4.2 原点算术不增加费用

若 \(C_J\) 已清除原 \(H\) 的前 \(J\) 个 \(x\) 系数，那么同一个 \(C_J\) 也清除 \(\widehat H_d\) 的同一前缀。所有关于原辅助数的非零性、各素理想赋值和整数范数证书均逐字保留。

对于 Lambert/Eichler 延迟组合本身，三个系数 \(1,-(d+1),d\) 是整数，其绝对值和为 \(2d+2\)。这项 \(O(d)\) 界的适用对象必须与二阶微分后的模源区别。若记 \(\mathcal E_U=D_q^2g_U\)，则链式法则给出

\[
D_q^2\widehat g_d
=\mathcal E_U(q)-d^2(d+1)\mathcal E_U(q^d)
+d^5\mathcal E_U(q^{d^2}).
\]

| 对象 | 尺度 \(1,d,d^2\) 的整数系数 | 系数绝对值和 |
|---|---|---|
| Lambert/Eichler 组合 \(\widehat g_d\) | \(1,-(d+1),d\) | \(2d+2=O(d)\) |
| 二阶微分模源 \(D_q^2\widehat g_d\) | \(1,-d^2(d+1),d^5\) | \(1+d^2(d+1)+d^5=O(d^5)\) |

因此二阶微分源的普通整数系数高度至多 \(d^5\)，对数高度为 \(O(\log d)\)。若进一步将 \(\mathcal E_U\) 展开为一般共同源中的 \(E_U(q)-8E_U(q^2)\)，还要保留该固定因子 \(8\)。两层均不引入新的系数分母；原源分解已有的分母仍须计算。任何后续微分规范化、覆盖或边界范数的费用也须按实际对象另计。这些整数系数界没有支付整体解析能量，更没有把全阶 Taylor 系数的积分分母变成有限源系数的分母。

原点系数域保持为原来的 \(K\)。这不意味着全局模曲线、所有分支或所有 cusp 展开可以无偿在 \(K\) 上同时实现；若后续判据需要扩大定义域，必须在该判据中另行计算。

### 4.3 共同 level 与覆盖次数

若 \(g_U''\) 的共同 level 为 \(M_0\)，则 \(\widehat g_d''\) 可放在 \(\Gamma_1(M_0d^2)\) 上。相对 level 至多乘 \(d^2\)。

不要把 level 比值当作覆盖次数。由 \([\operatorname{SL}_2(\mathbb Z):\Gamma_1(M)]=M^2\prod_{\ell\mid M}(1-\ell^{-2})\)，相对群指数至多为 \(d^4\)。本处采用的 level 至少为 \(4\)，故取射影群时共同中心因子抵消。

若取满足同余条件且 \(m_0d>J\) 的最小整数，则

\[
d\le J/m_0+L_{\mathcal C}+1.
\]

对固定的 \(\mathcal C,U\)，有 \(d=O(J)\)：level 增量为 \(O(J^2)\)，相对覆盖次数上界为 \(O(J^4)\)，Lambert/Eichler 延迟组合的系数绝对值和为 \(O(J)\)，二阶微分模源的系数绝对值和为 \(O(J^5)\)。这些多项式界不等于已经获得全局解析预算。

### 4.4 固定 \(q\) 圆盘上的严格小量

对任何固定 \(0<r<1\)，\(g_U(w)\) 在 \(|w|\le r\) 满足 \(|g_U(w)|\le C_{r,U}|w|^{m_0}\)。由此

\[
\sup_{|q|\le r}|\widehat H_d-H|
\le C_{r,U}(2d+1)r^{m_0d}
=O_{r,U,\mathcal C}((J+1)r^J).
\]

各数域嵌入下的同类界也成立，只需将 \(U\) 换为该嵌入的周期函数。该估计的区域保持在固定 \(|q|<1\) 内。

## 5. 目标边界层上的二次变化：精确极限

**定理 3。** 取 \(a>0\)，使 \(g_U(e^{-a})\ne0\)，并置 \(q_d=e^{-a/d}\)。则

\[
\lim_{d\to\infty}
\frac{(\widehat H_d-H)(q_d)}{d^2}
=-\frac{\pi}{a}g_U(e^{-a})\ne0.
\]

这样的 \(a\) 总存在，因为 \(g_U(q)=U(m_0)q^{m_0}+O(q^{m_0+1})\) 且首项非零。

**证明。** 高斯和的 Riemann 和极限给

\[
\sqrt t\sum_{n\in\mathbb Z}e^{-tn^2}\longrightarrow\sqrt\pi,
\qquad t\downarrow0.
\]

所以对当前 theta 归一化，\(tF(e^{-t})\to\pi\)，进而 \(F(q_d)/d\to\pi/a\)。精确恒等式

\[
\frac{(\widehat H_d-H)(q_d)}{d^2}
=\frac{F(q_d)}d
\left[-\left(1+\frac1d\right)g_U(e^{-a})+g_U(e^{-ad})\right]
\]

立即给出结论，因为 \(g_U(e^{-ad})\to0\)。证毕。

因此，同一族同时具有原点长前缀完全相同、固定紧圆盘指数接近，以及目标边界层中 \(\asymp d^2\) 的真实差异。这个结论不自动阻止某个精细全局映射获胜，但明确禁止把固定紧圆盘的小量未经证明延伸到目标邻域。

## 6. 素数延迟必然留下新的非零 cusp

以下将延迟 \(d\) 取为奇素数。可以同时要求 \(d\equiv1\pmod{L_{\mathcal C}}\)。Dirichlet 定理保证这样的素数任意大；对固定 \(L_{\mathcal C}\)，若还需要 \(d=O(J)\) 与给定窗口配合，可使用固定模数的素数定理选择 \(J/m_0<d\le2J/m_0\)，适用于充分大的 \(J\)。非零性证明本身不依赖这项短区间选择。

**定理 4。** 固定非零有界函数 \(U\)。对所有充分大的奇素数 \(d\)，至少有一个 \(1\le a\le d-1\)，满足

\[
\widehat g_d(e^{2\pi ia/d})
=g_U(e^{2\pi ia/d})-g_U(1)\ne0.
\]

若 \(U\) 是一般共同源中的奇周期函数，则 \(\widehat H_d\) 在这个新增的指定 cusp 上含有非零对数项，任何有限分歧覆盖都不能消除该对数。

### 6.1 化为一个有限正切矩阵

由于 \(d\) 为奇数，所有根单位值的分母都远离零。又因为 \(q^d=q^{d^2}=1\)，有

\[
\widehat g_d(\zeta_d^a)=g_U(\zeta_d^a)-g_U(1).
\]

定义绝对收敛的分组和

\[
V_r=\sum_{\substack{m\ge1\\m\equiv r\pmod d}}\frac{U(m)}{m^2},
\qquad W_r=V_r-V_{d-r}.
\]

利用 \(z/(1+z)-1/2=(z-1)/(2(z+1))\)，配对 \(r,d-r\) 得到精确式

\[
g_U(\zeta_d^a)-g_U(1)
=\frac i2\sum_{r=1}^{(d-1)/2}W_r\tan(\pi ar/d).
\]

### 6.2 \(W\) 严格非零

固定一个 \(r_0\ge1\)，使 \(U(r_0)\ne0\)。当 \(d>2r_0\) 时，

\[
\left|W_{r_0}-\frac{U(r_0)}{r_0^2}\right|
\le\frac{5\pi^2}{6d^2}\lVert U\rVert_\infty.
\]

确实，\(V_{r_0}\) 的 \(m=r_0\) 以外部分被 \(\lVert U\rVert_\infty\sum_{k\ge1}(kd)^{-2}\) 控制；\(V_{d-r_0}\) 被 \(4\lVert U\rVert_\infty\sum_{k\ge1}(kd)^{-2}\) 控制。故当

\[
d^2>\frac{5\pi^2\lVert U\rVert_\infty r_0^2}{3|U(r_0)|}
\]

且 \(d>2r_0\) 时，\(|W_{r_0}|\ge |U(r_0)|/(2r_0^2)>0\)。

### 6.3 正切矩阵可逆：全部常数与字符方向

令 \(K(a)=\frac i2\tan(\pi a/d)\)，\(a\in(\mathbb Z/d\mathbb Z)^\times\)。对任意奇 Dirichlet 字符 \(\chi\pmod d\)，即 \(\chi(-1)=-1\)，有

\[
\sum_{a=1}^{d-1}\chi(a)\cot(\pi a/d)
=\frac{2d}{\pi}L(1,\chi).
\]

证明采用余切的对称部分分式展开。把 \(\sum_{n\in\mathbb Z}(a+nd)^{-1}\) 与有限个 \(a\) 求和，得到双向字符级数；奇性使它等于 \(2L(1,\chi)\)。因非主字符的部分和有界，所用对称截断与 Dirichlet 收敛一致。

再由 \(\tan x=\cot x-2\cot(2x)\)，以及置换 \(b=2a\pmod d\)，严格得到

\[
\sum_{a=1}^{d-1}\chi(a)K(a)
=\frac{id}{\pi}\bigl(1-2\chi(2)^{-1}\bigr)L(1,\chi).
\]

这里是 \(\chi(2)^{-1}\)，由 \(\chi(a)=\chi(2)^{-1}\chi(b)\) 得到。由于 \(|\chi(2)|=1\)，第一因子不为零。奇字符不可能是主字符；在素数模数下，这些字符还全部是本原字符。标准非零定理给 \(L(1,\chi)\ne0\)。

最后将 \(W\) 延拓为乘法群上的奇函数 \(w\)，即 \(w(r)=W_r\)、\(w(-r)=-W_r\)。奇字符构成该空间的一组基。若 \(w=\sum_\chi b_\chi\chi\)，则

\[
\frac12\sum_r w(r)K(ar)
=\frac12\sum_\chi b_\chi\chi(a)^{-1}
\left[\sum_r\chi(r)K(r)\right].
\]

这个变换将 \(\chi\) 送到非零倍的 \(\chi^{-1}\)，因而可逆。上一小节已证 \(W\ne0\)，所以必有某个 \(a\) 使根单位值差非零。

非零 Dirichlet 值的来源：[NIST DLMF 25.15.9](https://dlmf.nist.gov/25.15.E9)。余切部分分式可参见 [NIST DLMF 4.22.3](https://dlmf.nist.gov/4.22.E3)；本段的字符因子和归一化已在文内推导。

### 6.4 从非零有限部到真实非零对数

记选出的非零值为 \(C_a=g_U(\zeta_d^a)-g_U(1)\)。必须核对 \(F\) 在该 cusp 的权一常数确实非零，才能排除由 \(F\) 的零点遮盖对数。

定义二次 Gauss 和

\[
G(a,d)=\sum_{n=0}^{d-1}e^{2\pi ia n^2/d}.
\]

因为 \(d\) 为奇素数，\((n,m)\mapsto(n-m,n+m)\) 是模 \(d\) 的可逆变换，故

\[
|G(a,d)|^2
=\sum_{u,v\bmod d}e^{2\pi iauv/d}=d.
\]

因此 \(G(a,d)\ne0\)，不需要选择 Gauss 和平方根的符号。

把 theta 级数按 \(n\pmod d\) 分组，并对每组使用高斯 Riemann 和极限，得到当 \(\delta\to0\) 于 cusp 扇形时

\[
F(a/d+\delta)
\sim\frac{iG(a,d)^2}{2d^2\delta}.
\]

若 \(\gamma=\left(\begin{smallmatrix}a&b\\d&e\end{smallmatrix}\right)\)，则 \(\delta=-1/[d(dz+e)]\)，所以

\[
\frac{F(\gamma z)}{dz+e}\longrightarrow
c_F=-\frac{iG(a,d)^2}{2d}\ne0.
\]

与此同时，\(\widehat g_d(\gamma z)\to C_a\ne0\)。Bol 积分式中的二次项为零，线性系数为 \(dC_a\)。因此 \(\widehat H_d\) 的 cusp 展开含有

\[
c_FdC_a z,
\]

其系数非零。由于 \(z=(w/(2\pi i))\log Q_c\)，这是非零对数项。任何有限覆盖 \(Q_c=t^e\) 只会把 \(\log Q_c\) 变为 \(e\log t\)，不能消除它。定理得证。

## 7. 新坏 cusp 的有限代数公式

对应用中的奇 \(N\)-周期 \(U\)，上述 \(C_a\) 还可以完全写成 \(\pi^2\) 乘以明确代数数，不需计算未知的原周期。

令 \(\ell=\operatorname{lcm}(N,d)\)。函数

\[
v_a(m)=U(m)\tan(\pi am/d)
\]

为偶 \(\ell\)-周期函数，且 \(v_a(0)=0\)。利用 \(\sum_{k\in\mathbb Z}(r+k\ell)^{-2}=\pi^2\ell^{-2}\csc^2(\pi r/\ell)\)，对正负整数配对，得到

\[
C_a=\frac{i\pi^2}{4\ell^2}
\sum_{r=1}^{\ell-1}
U(r)\tan(\pi ar/d)\csc^2(\pi r/\ell).
\]

所有三角函数都取有理倍 \(\pi\)，因此括号内属于一个明确的有限圆分扩域。第 6 节证明这些有限表达式不可能对所有 \(a\) 同时为零。这里的非零性来自对完整有限正切变换的控制，没有使用待证的 \(L(2)\) 或 Lobachevsky 周期无关性。

本节使用的余割平方部分分式见 [NIST DLMF 4.22.4](https://dlmf.nist.gov/4.22.E4)。

## 8. 对路线 7 的准确含义

1. 一般 \(N\) 的共同模源一旦建立，指定有限 cusp 的全阶修复有统一而完全代数的操作，不必逐个猜测新的 period identity。
2. 原点有限辅助数严格不变，因而此前的非零性和完整有限处费用能够保留。
3. 这些局部性质本身没有传入原关系专属的信息：本文的修复对所有非零周期方向无条件成立。
4. 真正可利用原关系的证明，需要额外控制不被这个修复保留的全局量，例如一个实际映射上所有返回分支的继续值、边界范数、Green 能量或明确的多嵌入行列式相消。
5. 该族确实留下可证明非零的新对数，且目标边界层的差异可以精确计算。这是对当前修复机制的完整边界说明；它没有把全局映射不存在或最终范数预算不可能获胜当作结论。

## 9. 与已公开十二分母 moving Hankel 的对应

本节单独沿用旧十二分母模型的 \(F_{12}=\vartheta_3(6\tau)^2\) 及其原坐标，不把它们与前文一般共同源的归一化混同。2026-10-18 已重新读取下列两个来源；它们的 Git 文件 blob SHA 分别为 `627ace664901346bf9813ab6a17028ecc2771617` 与 `0716660af42142aacc96a743902b2fe8b535d0e0`。

### 9.1 原辅助数的清分母：直接使用来源中的完整公式

[one-witness 原稿](https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/moving-sieve/ONE_WITNESS_PRIME_AND_EXACT_HANKEL_COMPRESSION_ZH.md) 第 2 节明确给出：令 \(J=6p^2\)、\(s=3p^2+1\)、\(K=\mathbb Q(\sqrt3)\)，取固定正整数 \(B\) 清除 \(\kappa\) 的分母，则实际非零 \(x\)-Hankel \(\Delta_J^x\) 满足

\[
(Bp^4)^s\Delta_J^x\in\mathcal O_K\setminus\{0\},\qquad
2s(\log B+4\log p)=2J\log J+O_B(J).
\]

后一项是该明确清分母因子的范数费用，不声称实际辅助数的最小分母恰等于此值。

对该原稿的 one-witness 完整源 \(h_J\)，本轮同一延迟操作适用于其有限 Lambert 分解。若 \(d\equiv1\) 模所有指定 cusp 分母且 \(3d>J\)，则前 \(J\) 个系数完全不变，故原 \(\Delta_J^x\) 和上述完整整数证书均保持。原共同 level 至多再乘 \(d^2\)。Lambert/Eichler 组合的新增整数系数为 \(1,-(d+1),d\)，二阶微分源的新增整数系数为 \(1,-d^2(d+1),d^5\)，两者均不引入新的系数分母。

### 9.2 最大 target mode：从已核首系数逐步推出

[标准 cusp 修复原稿](https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/x-hankel/cusps/STANDARD_2364_AND_C5_TRIANGULAR_REPAIR_ZH.md) 第 8 节给出下面的确切输入：

- 筛素数乘积为 \(P\)，原 E-source 的最大尺度为 \(m_E=P/2\)，其 Lambert 系数为 \(c_E=\mu(m_E)\chi_{-4}(m_E)/m_E^2\ne0\)。原 C-source 的最大尺度为 \(P/3<m_E\)，原延迟修复尺度为 \(O(J)\)，故对充分大的窗口也小于 \(m_E\)。
- 在 \(z=-1/(24\tau)\)、\(Q=e^{2\pi iz}\)、\(A(Q)=\vartheta_3(4z)^2\) 的归一化中，有 \(R_E(z)=F_{12}(\tau)g_4(q^3)/A(Q)\)，其正 Fourier 首项为 \(Q\)，系数 \(e_1=1\)；它可以另含一次多项式。
- 对任意正整数尺度 \(m\)，严格有 \(F_{12}(\tau)g_4(q^{3m})/A(Q)=mR_E(z/m)\)，且 \(x-1/3=-(4/3)Q^2+O(Q^4)\)。

本轮修复后的唯一最大尺度为 \(m_*=d^2m_E\)：它来自第三项 \(d\,h_J(q^{d^2})\)，其 Lambert 系数为 \(d c_E\)。其余所有尺度都严格小于 \(m_*\)，故没有任何别项能贡献 \(Q^{1/m_*}\)。代入上述 Fricke 公式，得到该 Fourier mode 的系数

\[
(d c_E)m_*
=d\,\frac{\mu(m_E)\chi_{-4}(m_E)}{m_E^2}\,(d^2m_E)
=\frac{d^3\mu(m_E)\chi_{-4}(m_E)}{m_E}\ne0.
\]

原 target 的有限部由本轮延迟算子无条件消去，故一次 \(z\) 项的总和为零；乘回 \(A(Q)=1+O(Q^2)\) 不改变这个唯一最小正指数。由原坐标公式，其 \(x\)-Puiseux 指数为 \(1/(2m_*)=1/(Pd^2)\)，所以任何使该实际 scalar germ 全纯单值的有限覆盖，其分歧指数必须被 \(Pd^2\) 整除。这项 \(d^3\) 系数是本轮从已读取的三个明确输入推导出的结论，没有把它冒称为原稿已有公式，也不将旧模型坐标公式推广给一般 \(N\)。

对应已公开基础文件：

- [one-witness 实际辅助数与完整清分母](https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/moving-sieve/ONE_WITNESS_PRIME_AND_EXACT_HANKEL_COMPRESSION_ZH.md)。
- [此前的同一有限前缀 target completion](https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/x-hankel/channel-next/UNCONDITIONAL_SAME_JET_TARGET_COMPLETION_ZH.md)。
- [原模型的 Bol cusp 修复与最大 E-source 分歧证明](https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/x-hankel/cusps/STANDARD_2364_AND_C5_TRIANGULAR_REPAIR_ZH.md)。

第 2—7 节为本轮独立推导；标准模性输入和经典 \(L(1,\chi)\) 非零定理已分别标明。没有据此宣称 Milnor 猜想已获无条件证明。

## 10. 小规模复算

同目录 `check_finite_cusp_completion.py` 仅使用 Python 标准库，已运行通过：12 个有理数精确 Taylor 前缀检查、60 个有限字符归一化检查、44 个有限 Tate 公式检查，以及 4 个边界层尺度检查。

有理前缀比较使用 `Fraction` 精确完成；三角函数和边界层的回归使用浮点数，只核验常数与符号，不替代文中的无限量词证明，也不构成 Milnor 猜想的数值证书。
