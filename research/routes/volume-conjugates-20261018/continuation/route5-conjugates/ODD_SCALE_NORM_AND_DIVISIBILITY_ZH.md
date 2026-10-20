# 奇素数尺度滤波：真实相对范数、差值结果式与共同整数因子

日期：2026-10-18。研究基线为 c1415b65b05e3f5e670587fd0ad5226419b377ad。本文研究多采样笔记中的**同一个实际辅助数**，不把其归一化高度当作差值范数，也不把体积关系作 Galois 共轭。

## 1. 参数和结论

固定偶数 \(N\ge4\)、非零整数方向 \(q\)，记
\[
e_a=aq_a,\qquad S=\sum_a e_a,\qquad
\alpha_m=2^{-S}\prod_a
\left(\prod_{k=1}^{m}2\sin\frac{\pi a(2k-1)}{2Nm}\right)^{2e_a}.
\]
取不同的奇素数 \(p,\ell\)，满足
\[
p>\max_{q_a\ne0}a,\qquad \ell>\max_{q_a\ne0}a,\qquad
p\nmid N,\quad \ell\equiv1\pmod N.
\tag{1.1}
\]
为了同时应用多小共轭定理，可以再要求
\(\ell\equiv1\pmod{A_0B_0}\)；这与 (1.1) 兼容。

写
\[
F_j=\mathbb Q(\zeta_{2N\ell^jp}),\quad E_j=F_j^+,\quad
\alpha_j=\alpha_{\ell^jp}.
\]
这里下标 \(j\) 表示尺度层，不能误读为原采样长度。

本文证明：

1. 对 \(j\ge2\)，真实相对范数满足
   \[
   \boxed{N_{E_j/E_{j-1}}(\alpha_j)
   =\frac{\alpha_{j-1}^{\ell+1}}{\alpha_{j-2}}.}
   \tag{1.2}
   \]
2. 记 \(\tau_\ell(\zeta_{2Np})=\zeta_{2Np}^{\ell}\)，则首层满足
   \[
   \boxed{N_{E_1/E_0}(\alpha_1)=
   \frac{\alpha_0^{\ell+1}}
   {(\tau_\ell\alpha_0)(\tau_{\ell^{-1}}\alpha_0)}.}
   \tag{1.3}
   \]
3. 若 \(J\ge1\) 且
   \[
   C(X)=(X-1)\prod_{k=1}^J(\ell^{2k-1}X-1)
   =\sum_{j=0}^{J+1}c_jX^j,\qquad
   U=\prod_{j=0}^{J+1}\alpha_j^{c_j},
   \]
   则
   \[
   \boxed{N_{E_{J+1}/E_1}(U)=1,\qquad
   \frac{U-1}{\ell}\in\mathcal O_{E_{J+1}}.}
   \tag{1.4}
   \]

最后一个结论提供了真实的共同整数因子 \(\ell\)。在原关系使 \(U\ne1\) 的充分大采样范围内，可以改用
\[
W=\frac{U-1}{\ell}
\]
作为非零代数整数；其精确收尾条件是
\[
|N_{E_{J+1}/\mathbb Q}(U-1)|
<\ell^{[E_{J+1}:\mathbb Q]}.
\tag{1.5}
\]
本文没有证明 (1.5)。

## 2. 单个弦的相对范数

定义
\[
D_R(t)=(1-\zeta_R^t)(1-\zeta_R^{-t})
=4\sin^2\frac{\pi t}{R},
\qquad
B_{m,a}=\prod_{\substack{1\le u<2m\\u\ {\rm odd}}}D_{2Nm}(au).
\]
于是 \(\alpha_m=2^{-S}\prod_a B_{m,a}^{e_a}\)。

先设 \(\ell\mid m\)，并记 \(R=2Nm\)、\(\xi=\zeta_{\ell R}\)、\(\eta=\xi^\ell=\zeta_R\)。扩张 \(F(\xi)/F(\eta)\) 次数为 \(\ell\)，其自同构把 \(\xi\) 送到 \(\xi\zeta_\ell^h\)，\(0\le h<\ell\)。因此
\[
N(D_{\ell R}(t))=
\begin{cases}
D_R(t),&\ell\nmid t,\\
D_R(t/\ell)^\ell,&\ell\mid t.
\end{cases}
\tag{2.1}
\]
这是多项式恒等式
\(\prod_{h=0}^{\ell-1}(1-z\zeta_\ell^h)=1-z^\ell\)
的直接应用。

若 \(\ell\nmid m\)，次数改为 \(\ell-1\)。令 \(d\ell\equiv1\pmod R\)，则
\[
N(D_{\ell R}(t))=
\begin{cases}
D_R(t)/D_R(dt),&\ell\nmid t,\\
D_R(t/\ell)^{\ell-1},&\ell\mid t.
\end{cases}
\tag{2.2}
\]
证明可用 CRT 写 \(\xi=\eta^d\rho^v\)，其中 \(\rho=\zeta_\ell\)，再把所有非零 \(\ell\) 分量相乘。两条公式都没有遗漏绝对值、实嵌入符号或单位根相位：使用的是实际正弦平方弦。

在这些圆分域中，复域相对 Galois 群到实域相对 Galois 群的限制为同构，且被取范数的弦本来就在实域；故 (2.1)–(2.2) 同时就是实域公式。

## 3. 真实中点乘积的递推

写 \(\ell=1+hN\)。因为 \(\gcd(a,Nm)=1\)，完整奇数周期满足
\[
\prod_{\substack{1\le u<2Nm\\u\ {\rm odd}}}D_{2Nm}(au)=4.
\tag{3.1}
\]
这是 \(X^{Nm}+1\) 在 \(X=1\) 处的值的绝对值平方。
长度 \(\ell m=m+hNm\) 的奇数序列包含 \(h\) 个完整周期和长度 \(m\) 的开头，故
\[
\prod_{\substack{1\le u<2\ell m\\u\ {\rm odd}}}D_{2Nm}(au)
=4^hB_{m,a}.
\tag{3.2}
\]

### 3.1 已分歧层

若 \(\ell\mid m\)，从 (3.2) 去掉 \(\ell\mid u\) 的项。被去掉的积为
\[
\prod_{\substack{1\le v<2m\\v\ {\rm odd}}}D_{2Nm}(a\ell v)
=4^hB_{m/\ell,a}.
\]
其余项的相对范数由 (2.1) 给出，而 \(\ell\mid u\) 的项本身的范数合计为 \(B_{m,a}^{\ell}\)。所以
\[
N(B_{\ell m,a})=
B_{m,a}^{\ell}\frac{4^hB_{m,a}}{4^hB_{m/\ell,a}}
=\frac{B_{m,a}^{\ell+1}}{B_{m/\ell,a}}.
\]
再计入 \(2^{-S}\) 的范数：
\[
2^{-\ell S}=
2^{-(\ell+1)S}/2^{-S},
\]
即得 (1.2)。

### 3.2 首层

若 \(\ell\nmid m\)，令 \(\tau=\tau_\ell\) 作用在 \(\mathbb Q(\zeta_{2Nm})^+\)。对所有奇数 \(u\) 先取 (2.2) 分子与分母之比，完整周期抵消，得到
\[
\frac{B_{m,a}}{\tau^{-1}B_{m,a}}.
\]
从中去掉 \(\ell\mid u\) 的比值
\((\tau B_{m,a})/B_{m,a}\)，再放回这些基域项的真实范数 \(B_{m,a}^{\ell-1}\)，得到
\[
N(B_{\ell m,a})
=\frac{B_{m,a}^{\ell+1}}
{(\tau B_{m,a})(\tau^{-1}B_{m,a})}.
\]
同样计入 \(2^{-(\ell-1)S}\)，即得 (1.3)。

## 4. 全降基域的闭式

定义
\[
d_j=[E_j:E_0]=(\ell-1)\ell^{j-1}\quad(j\ge1),
\qquad s_j=1+\ell+\cdots+\ell^{j-1},
\]
\[
V=\frac{\alpha_0^2}
{(\tau_\ell\alpha_0)(\tau_{\ell^{-1}}\alpha_0)}.
\]
则
\[
\boxed{N_{E_j/E_0}(\alpha_j)=\alpha_0^{d_j}V^{s_j}
\quad(j\ge1).}
\tag{4.1}
\]
证明：\(j=1\) 是 (1.3)。\(j=2\) 要单独保留
\([E_1:E_0]=\ell-1\)，此时由 (1.2) 得到正确初值。其后递推为
\[
A_j=A_{j-1}^{\ell+1}/A_{j-2}^{\ell},
\]
其中 \(A_j=N_{E_j/E_0}\alpha_j\)；两组指数各满足特征根为 \(1,\ell\) 的递推。

更一般地，取任意整数多项式 \(C(X)=\sum_{j=0}^{d}c_jX^j\)，令
\(U_C=\prod_{j=0}^{d}\alpha_j^{c_j}\in E_d\)。由 (4.1) 得到
\[
\boxed{
N_{E_d/E_0}(U_C)
=\alpha_0^{d_d C(1)}
V^{\frac{\ell^d}{\ell-1}\{C(1)-C(\ell^{-1})\}}.
}
\tag{4.2}
\]
右侧第二个指数为整数，因为它等于
\(\sum_{j=1}^d c_j s_j\ell^{d-j}\)。
特别地，两个根 \(1,\ell^{-1}\) 恰好消掉这两种真实范数通道。

## 5. 基础相对单位及整除 \(\ell\)

定义
\[
\beta_j=\alpha_{j+2}^{\ell}\alpha_{j+1}^{-(\ell+1)}\alpha_j
=\frac{\alpha_{j+2}^{\ell}}
{N_{E_{j+2}/E_{j+1}}\alpha_{j+2}},
\qquad j\ge0.
\tag{5.1}
\]
原多采样有限处引理表明，各 \(\alpha_j\) 的归一化有限赋值与 \(j\) 无关，因此 \(\beta_j\) 是全正单位。此外
\[
N_{E_{j+2}/E_{j+1}}(\beta_j)=1.
\tag{5.2}
\]

### 引理 5.1：纯不可分结果式同余

令 \(R\) 为交换环，\(\ell\) 为素数，\(A=R[x]/(x^\ell-\eta)\) 为秩 \(\ell\) 的自由代数。对任意 \(u\in A\)，有
\[
N_{A/R}(u)\equiv u^\ell\pmod{\ell A}.
\tag{5.3}
\]

**证明。** 取 \(u=f(x)\)，\(\deg f<\ell\)。范数为
\(\operatorname{Res}_X(X^\ell-\eta,f(X))\)。
模 \(\ell\) 后，特征为 \(\ell\)，多项式 \(X^\ell-\eta\) 在任意含其根 \(x\) 的扩张中等于 \((X-x)^\ell\)。因此结果式为 \(f(x)^\ell\)。该等式是普遍多项式恒等式，所以不需要约化环、可分性或除去零因子。证毕。

在本问题取
\[
R=\mathcal O_{F_{j+1}}[1/2],\qquad
A=\mathcal O_{F_{j+2}}[1/2].
\]
确有 \(A=R[\xi]\)，\(\xi^\ell=\zeta_{2N\ell^{j+1}p}\)，且
\(1,\xi,\ldots,\xi^{\ell-1}\) 是自由基：圆分整数环由 \(\xi\) 生成，次数恰为 \(\ell\)。
每个 \(\alpha_j\) 及其倒数都在该环中，因其有限支撑仅在 \(2\)。
所以由 (5.3)
\[
\alpha_{j+2}^{\ell}
\equiv N(\alpha_{j+2})\pmod{\ell A}.
\]
范数是 \(A\) 中的单位，除以后得到
\[
\beta_j\equiv1\pmod{\ell A}.
\]
又 \(\beta_j\) 是全局整数，且 \(2,\ell\) 互素，故
\[
\ell A\cap\mathcal O_{F_{j+2}}
=\ell\mathcal O_{F_{j+2}}.
\]
这是 \(\ell\) 在 \(2\) 局部化下的理想缩回。实性再给出
\[
\boxed{\beta_j-1\in\ell\mathcal O_{E_{j+2}}.}
\tag{5.4}
\]

## 6. 应用于新的奇数阶滤波

写
\[
C(X)=(\ell X^2-(\ell+1)X+1)D(X),
\qquad
D(X)=\prod_{k=2}^J(\ell^{2k-1}X-1)
=\sum_{j=0}^{J-1}d_jX^j.
\]
当 \(J=1\) 时，空积 \(D=1\)。逐项比较整数指数即得
\[
\boxed{U=\prod_{j=0}^{J-1}\beta_j^{d_j}.}
\tag{6.1}
\]
由 (5.2)，每个 \(\beta_j\) 向 \(E_1\) 取范数为 \(1\)；嵌入共同顶层之后依然如此。
由 (5.4)，每个整数幂——包括负次幂——在模 \(\ell\) 下仍为 \(1\)。
这证明 (1.4)。

因此原关系假设下的有限族小共轭结论保留原衰减阶：
\[
\sigma_b W=(\sigma_bU-1)/\ell
=O(p^{-2J-1})/\ell.
\]
取出共同因子不会引入新的 \(p\) 次数损失。

还可以准确观察更高滤波阶对这一整除的影响。对 \(j\ge1\)，
\[
v_\ell(d_j)=3+5+\cdots+(2j+1)=j(j+2),
\qquad d_0=(-1)^{J-1}.
\tag{6.2}
\]
最小赋值项来自唯一的最小下标子集，其余项更高，所以没有最低阶抵消。
对奇素数 \(\ell\)，若 \(v\equiv1\pmod\ell\)，则
\(v^{\ell^r}\equiv1\pmod{\ell^{r+1}}\)，由二项式展开和负幂的单位性归纳即可。
于是 \(J\ge2\) 时
\[
\boxed{U\equiv\beta_0^{(-1)^{J-1}}\pmod{\ell^4\mathcal O_{E_{J+1}}}.}
\tag{6.3}
\]
它说明更高滤波因子的巨大 \(\ell\) 倍指数并不会自动使基础项消失。
本文没有据此声称任何参数上都只有一次 \(\ell\) 整除。

## 7. 真实差值的相对结果式

设 \(d=J+1\)、\(h=\ell^{d-1}\)，
\(\xi=\zeta_{2N\ell^dp}\)、\(\eta=\xi^h=\zeta_{2N\ell p}\)。
在 \(F_d/F_1\) 中，\(\xi\) 的最小多项式为 \(X^h-\eta\)。

为使有限处性质在表示中可见，先写
\[
v_j=\alpha_j/\alpha_0\quad(j\ge1).
\]
在 \(B_{\ell^jp,a}/B_{p,a}\) 中，分母恰好由那些
\(\ell^j\mid u\) 的中点项约去，故
\[
v_j=
\prod_a\prod_{\substack{1\le u<2\ell^jp\\u\ {\rm odd}\\
\ell^j\nmid u}}
D_{2N\ell^jp}(au)^{e_a}.
\tag{7.1}
\]
保留下来的每个弦都为单位：根阶同时具有非平凡 \(2\) 部分与非平凡 \(\ell\) 部分。因此 \(v_j\) 为实际单位。
又 \(C(1)=0\)，所以 \(U=\prod_{j=1}^d v_j^{c_j}\)。

把 (7.1) 中每个弦替换为 Laurent 多项式
\[
D(X;t)=(1-X^t)(1-X^{-t}),
\qquad t=\ell^{d-j}au,
\]
按正负整数指数拆分，得到
\(A(X),B(X)\in\mathbb Z[X,X^{-1}]\)，使
\[
U=A(\xi)/B(\xi),
\]
且 \(A(\xi),B(\xi)\) 都为单位。对 Laurent 多项式，以下结果式定义为相应乘法矩阵的行列式；也可以用同一个单位幂 \(X^r\) 同时清除分子、分母的负指数，普通结果式中的该单位因子会约去。于是
\[
\boxed{
N_{E_d/E_1}(U-1)
=\frac{\operatorname{Res}_X(X^h-\eta,A(X)-B(X))}
{\operatorname{Res}_X(X^h-\eta,B(X))}.
}
\tag{7.2}
\]
分母是实际单位，(7.2) 的值是 \(E_1\) 中的代数整数。
进一步
\[
\boxed{
N_{E_d/E_1}(W)
=\ell^{-h}
\frac{\operatorname{Res}_X(X^h-\eta,A(X)-B(X))}
{\operatorname{Res}_X(X^h-\eta,B(X))}
\in\mathcal O_{E_1}.
}
\tag{7.3}
\]
因 (1.4)，还有
\[
\operatorname{Res}(X^h-\eta,A)
=\operatorname{Res}(X^h-\eta,B).
\tag{7.4}
\]
(7.4) 控制两个乘积的范数，但并不给出 (7.2) 中差多项式结果式的大小。

## 8. 精确的全共轭预算

令 \(t_\sigma=\log\sigma U\)，使用全正性与 \(N(U)=1\)：
\[
\sum_\sigma t_\sigma=0.
\]
只要 \(U\ne1\)，所有 \(\sigma U-1\) 均非零，并有精确恒等式
\[
\boxed{
\log|N(W)|
=\sum_\sigma\log\!\left(2\left|\sinh\frac{t_\sigma}{2}\right|\right)
-[E_d:\mathbb Q]\log\ell.
}
\tag{8.1}
\]
同样的恒等式在每个 \(E_1\) 嵌入的相对纤维中成立，因为该纤维的 \(t_\sigma\) 总和恰为零。
这把新构造的正面收益表述得完全精确：除了多个已证明的小 \(t_\sigma\)，还获得了每个共轭统一的 \(\log\ell\) 真实整数因子抵扣。

要闭合路线，仍需证明 (8.1) 右边为负。单独使用相对范数 \(1\)、多个固定小标签或规范化高度，都不能替代该最后一个不等式。

## 9. 依赖与适用范围

证明使用圆分整数环、圆分弦单位判据和有限自由代数的结果式；第 2–8 节均为精确代数证明，没有数值前提。多小共轭与原关系下的非零性来自同轮的 route5-multisampling-small-conjugates.md。本文新结论只需在那里选择合法子族 \(Q=\ell\) 为素数并增加 \(\ell\equiv1\pmod N\)。

这些定理没有声称一般 Milnor 猜想已被证明，也没有排除本辅助家族获得真正联合收缩的可能。

## 10. 精确算术复核与提升限制

同目录的 verify_odd_scale_congruence.py 在非约化商环
\((\mathbb Z/\ell^2\mathbb Z)[X]/\Phi_{2N\ell^{J+1}p}(X)\)
中直接计算真实 \(U\)。这里保留了模 \(\ell\) 圆分多项式的所有重根与幂零元；没有把它们错误地替换成有限域的不同点。
多项式逆先在 \(\mathbb F_\ell[X]\) 中作 Euclid，再由 Newton 公式升到模 \(\ell^2\)。结果记录于 odd-scale-congruence-results.json。

三组精确结果为：

| \(N,\ell,p,J\) | 实际圆分导子 | \(U-1\) 的一个模 \(25\) 非零整基系数 |
|---|---:|---|
| \(4,5,3,1\) | \(600\) | \(X\) 的系数为 \(15\) |
| \(4,5,7,1\) | \(1400\) | \(X\) 的系数为 \(20\) |
| \(4,5,3,2\) | \(3000\) | \(X^5\) 的系数为 \(10\) |

方向均为 \(q_1=1\)。所有系数都被 \(5\) 整除，但所列系数不被 \(25\) 整除。
因为圆分整数环的标准幂基是整数基，这严格证明该实际辅助家族没有无条件的统一 \(\ell^2\) 整除定理。
结合 (6.3)，固定前两层的同一反例也排除了仅靠提高 \(J\) 自动获得更高 \(\ell\) 整除的推论。
这些 \(q\) **没有**被假定为零体积关系；因此这不是针对“额外使用原关系后也许出现的新整除”的反例。

另一独立审查已逐式通过第 2–6 节的相对范数与整除 \(\ell\) 证明。

## 11. 与另一素数方向 CRT 同时兼容

以下用 \(r\) 表示新增的采样素数，避免和前文的底层采样 \(p\) 混淆。
固定合法奇种子 \(m_0\)，\(\gcd(m_0,\ell A_0)=1\)，记
\[
D=\ell^{J+1},\qquad K=\mathbb Q(\zeta_{2NDm_0})^+,\qquad
L_r=\mathbb Q(\zeta_{2NDm_0r})^+.
\]
取素数
\[
r\equiv1\pmod{2NDm_0}.
\tag{11.1}
\]
首层范数公式 (1.3) 的同一证明（此时新素数为 \(r\)，被作用的所有基域都被 \(r\) 固定）给出
\[
\boxed{N_{L_r/K}(U_{m_0r})=U_{m_0}^{\,r-1}.}
\tag{11.2}
\]
这里 \(U_m=\prod_j\alpha_{\ell^jm}^{c_j}\) 恢复原采样下标写法。

更强地，在 \(r\) 上的每个剩余域中，
\[
\boxed{U_{m_0r}\equiv U_{m_0}.}
\tag{11.3}
\]
证明：新增的 \(r\) 部分根归约为 \(1\)。因为 \(r\equiv1\pmod{2NDm_0}\)，旧根保持不变。对每个尺度 \(m=\ell^jm_0\)，长度 \(mr\) 的奇数序列比长度 \(m\) 多出 \((r-1)/N\) 个完整周期，因而
\[
\alpha_{mr}\equiv 4^{S(r-1)/N}\alpha_m.
\]
该额外因子与 \(j\) 无关，遂由 \(C(1)=0\) 精确抵消。所有除法均在 \(r\) 处单位上进行。

假设 \(U_{m_0}\ne1\)，并除去满足
\[
r\mid N_{K/\mathbb Q}(U_{m_0}-1)
\]
的有限多个素数。令
\[
W_{m_0r}=(U_{m_0r}-1)/\ell.
\]
由 (11.3)、完全分裂和特征 \(r\) 的 Frobenius，
\[
N_{L_r/K}(W_{m_0r})
\equiv\big((U_{m_0}-1)/\ell\big)^{r-1}\equiv1
\pmod{r\mathcal O_K}.
\]
因此真实的**有符号整数范数**满足
\[
\boxed{N_{L_r/\mathbb Q}(W_{m_0r})\equiv1\pmod r.}
\tag{11.4}
\]
这与 \(Q=\ell\) 方向的相对范数 \(1\) 同时成立，没有将两种下降混为一谈。
在原关系假设下，可以把 \(m_0\) 选在已经证明 \(U_m\ne1\) 的阈值以上；因此种子非零条件可合法安排。
如前面的 CRT 结论一样，(11.4) 是实际差值范数的约束，而非其收缩上界。
