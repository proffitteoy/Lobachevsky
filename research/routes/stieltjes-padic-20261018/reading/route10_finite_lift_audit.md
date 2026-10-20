# 路线 10：三幂圆分塔的三阶桥梁与有限乘积 lift 的精确检验

> 阅读维护：2026-10-20。来源：[逐字节原件](../route10_finite_lift_audit.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。本文检验一个实际候选：用同一个量子乘积的有限截断、同时趋近复与 $5$ 进的有理 $q$，把复关系传到标准截面的 $5$ 整性。结论是：该候选提供共同点值极限，但其有限 jet 的 $5$ 进极限不是所需的标准截面。本文证明这一区别，不把尚缺的极限交换当作已知事实。

## 1. 三幂塔确实只需要三阶整性桥梁

令 $N=3^k$、$k\ge1$，$K=\mathbb Q(\zeta_N)$，

$$
L_N=\bigoplus_{a\in I_N}\mathbb Z\beta_{N,a},
\qquad \beta_{N,a}=N([\zeta_N^a]-[\zeta_N^{-a}]).
$$


配套的有理分离笔记证明 $D_5$ 在 $\mathbb Q$ 上单射。对此族还可加强为

$$
25^{-1}D_5:
L_N\otimes\mathbb Z_5
\overset{\sim}{\longrightarrow}
(\mathcal O_K\otimes\mathbb Z_5)^-.
\tag{1.1}
$$


这里 $5$ 在 $K$ 中完全惰性，右侧是唯一未分歧局部域的奇部分。

**独立审查 (1.1)。** $5^2-1=24$ 的 $3$ 赋值为 $1$，所以由提升指数公式

$$
\operatorname{ord}_{3^j}(5)=2\cdot3^{j-1}.
$$


奇正则表示的有理块阶为 $2\cdot3^j$，$0\le j\le k-1$；相应圆分多项式在 $\mathbb F_5$ 上都不可约（$j=0$ 的块为一次）。由于 $5\nmid|G_N|$，各旧部和新部投影在模 $5$ 时仍合法。配套笔记中 $R_5(z)=z(z+1)/(z-1)^3$ 不可能在一个三元 $\mu_3$ 陪集上恒定的论证，已经保证每层新块的首层映射非零；旧块通过
$\sum_{\tau\in H}\tau\beta_k=\operatorname{res}\beta_{k-1}$
及单位因子 $1/3$ 继承。每个模 $5$ 块不可约，故首层映射逐块单射，整体满秩。

两侧均为秩 $3^{k-1}$ 的自由 $\mathbb Z_5$ 模；模 $5$ 行列式为单位，所以得到 (1.1)。这一步只使用明确给出的格 $L_N$，不要求它是全 Bloch 群自由部分的最大整数格。

对任意整数方向

$$
\beta=N\sum_a c_a([\zeta_N^a]-[\zeta_N^{-a}]),
\quad(c_a)\notin5\mathbb Z^{I_N},
$$


(1.1) 给出

$$
v_5(D_5(\beta))=2.
$$


由精确首分母定理，写 $H_\beta(h)=1+\sum b_jh^j$，则

$$
b_1,b_2\in\mathcal O_{K,5},\qquad v_5(b_3)=-1.
\tag{1.2}
$$


所以若能证明“$D_\infty(\beta)=0$ 强迫 $b_3$ 在 $5$ 整”，就足以证明这个无限族的 Milnor 猜想：先把任何有理关系化为整数关系，再除掉系数的最大公共 $5$ 次幂，与 (1.2) 冲突。所需桥梁在这个族上已经缩到一个确定的三阶系数。

为便于人工核验，记

$$
A=\langle\operatorname{Li}_0,\beta\rangle,\qquad
B=\langle\operatorname{Li}_{-2},\beta\rangle.
$$


标准截面的三阶系数精确为

$$
\boxed{
b_3=-\frac A{72}-\frac{A^2}{1152}
+\frac{7B}{5760}-\frac{A^3}{82944}.
}
\tag{1.3}
$$


事实上 $\Gamma_\beta(t)=At/24-7Bt^3/5760+O(t^5)$，再指数化并代入 $t=-\log(1+h)$ 即得 (1.3)。其首层同余为

$$
5b_3\equiv B\equiv-\rho_5(\beta)\pmod5,
\tag{1.4}
$$


因为除 $7B/5760$ 以外的分母均为 $5$ 单位，且 $7/1152\equiv1\pmod5$。

## 2. 同一个乘积的有限截断

以下 $N$ 可以是任意不被 $5$ 整除的整数。固定整数方向 $\beta$，定义

$$
P_{n,\beta}(q)=
\prod_{j=0}^{n-1}\prod_{a\in I_N}
\left(
\frac{1-\zeta_N^a q^{j+1/2}}
{1-\zeta_N^{-a}q^{j+1/2}}
\right)^{Nc_a}.
\tag{2.1}
$$


$q^{1/2}$ 在 $q=1$ 附近取值 $1$ 的分支。由于

$$
\frac{1-\zeta_N^a}{1-\zeta_N^{-a}}=-\zeta_N^a,
$$


有

$$
P_{n,\beta}(1)=(-1)^{nN\sum_a c_a}.
\tag{2.2}
$$


因此取偶数 $n$ 时，常数项严格为 $1$。一般可令
$V_{n,\beta}(q)=P_{n,\beta}(q)/P_{n,\beta}(1)$。

设 $R=\mathcal O_K\otimes\mathbb Z_5$。每个 $1-\zeta_N^{\pm a}$ 都为 $5$ 单位，且 $(1+h)^{j+1/2}\in R[[h]]$，故

$$
V_{n,\beta}(1+h)\in1+hR[[h]]
\tag{2.3}
$$


对每个固定整数 $n$ 成立。

## 3. 有限 jet 的精确公式

令 $q=e^{-t}$。在原点的形式对数中，

$$
\boxed{
\log V_{n,\beta}(e^{-t})
=
\sum_{m\ge1}
\frac{(-1)^{m+1}}{m!}
\langle\operatorname{Li}_{1-m},\beta\rangle
S_m(n)t^m,
\quad
S_m(n)=\sum_{j=0}^{n-1}(j+\tfrac12)^m.
}
\tag{3.1}
$$


这是对每个有限乘积逐因子求导所得的普通 Taylor 等式，无渐近极限。

Faulhaber 公式给

$$
S_m(n)=
\frac{B_{m+1}(n+1/2)-B_{m+1}(1/2)}{m+1}.
\tag{3.2}
$$


偶数 $m\ge2$ 时，反对称求值
$\langle\operatorname{Li}_{1-m},\beta\rangle=0$。
奇数 $m$ 时，$S_m(n)$ 是含因子 $n^2$ 的有理系数偶多项式，因为 $B_{m+1}(1/2+x)$ 关于 $x$ 为偶函数。

特别地，

$$
[t]\log V_{n,\beta}(e^{-t})
=\frac{n^2}{2}\langle\operatorname{Li}_0,\beta\rangle,
\tag{3.3}
$$


$$
[t^3]\log V_{n,\beta}(e^{-t})
=
\left(\frac{n^4}{24}-\frac{n^2}{48}\right)
\langle\operatorname{Li}_{-2},\beta\rangle.
\tag{3.4}
$$


因此有限乘积的前三阶 $h=q-1$ jet 完全为

$$
\boxed{
\begin{aligned}
V_{n,\beta}(1+h)
={}&1-\frac{n^2 A}{2}h\\
&+\left(\frac{n^2 A}{4}+\frac{n^4A^2}{8}\right)h^2\\
&+\left[
-\frac{n^2 A}{6}
-\left(\frac{n^4}{24}-\frac{n^2}{48}\right)B
-\frac{n^4A^2}{8}
-\frac{n^6A^3}{48}
\right]h^3+O(h^4).
\end{aligned}
}
\tag{3.4a}
$$


它与标准截面 (1.3) 是不同的系数公式；这里的 $n^2,n^4,n^6$ 不能通过普通极限替换成 Bernoulli 正规化常数。

取 $n_r=2\cdot5^r$。对每个固定阶数 $J$，(3.1)、(3.2) 的系数关于 $n_r$ 为有理多项式，分母只依赖 $J$，所以

$$
V_{n_r,\beta}(1+h)\longrightarrow1
\quad\text{在每个固定有限 jet 的 }5\text{ 进拓扑中}.
\tag{3.5}
$$


前三阶还有明确估计：

$$
[h^j]V_{n_r,\beta}(1+h)\in5^{2r}R,
\qquad 1\le j\le3.
\tag{3.6}
$$


**(3.6) 的证明。** (3.3)、(3.4) 的系数都在 $5^{2r}R$；$\langle\operatorname{Li}_0,\beta\rangle$ 和 $\langle\operatorname{Li}_{-2},\beta\rangle$ 都 $5$ 整。到三阶为止，变量替换 $t=-\log(1+h)$ 只除以 $2,3$，指数化也只除以 $2,6$，均为 $5$ 单位。所以每个非常数系数仍在 $5^{2r}R$。证毕。

对于第 1 节的 $N=3^k$ 与 $5$-primitive 方向，(1.2) 和 (3.6) 给出：

$$
\boxed{
\lim_{r\to\infty}^{\,5\text{-adic}}
J_3P_{2\cdot5^r,\beta}(1+h)=1
\ne J_3H_\beta(h).
}
\tag{3.7}
$$


这里 $J_3$ 表示截断到三阶。也就是说，取这些合法的整有限乘积，再令截断长度在 $5$ 进趋于零，所得三阶极限恰好不是所需的标准截面。

### 3.1 不依赖截断长度选择的一阶障碍

上述失败不是仅因 $n_r=2\cdot5^r$ 选择不合适。标准截面与任意长度的有限乘积分别满足

$$
[h]H_\beta=-\frac A{24},\qquad
[h]V_{n,\beta}=-\frac{n^2 A}{2},
$$


故一阶系数之差为

$$
\boxed{\;
[h](V_{n,\beta}-H_\beta)
=\frac{1-12n^2}{24}\,A.
\;}
\tag{3.8}
$$


对每个整数 $n$，$1-12n^2$ 都是 $5$ 单位：否则
$n^2\equiv1/12\equiv3\pmod5$，而 $3$ 不是模 $5$ 平方。因此只要 $A\ne0$，其局部赋值满足

$$
v_5\bigl([h](V_{n,\beta}-H_\beta)\bigr)=v_5(A)
\tag{3.9}
$$


对每个 $n$ 不变。任何整数截断长度序列都不能使这一阶系数在 $5$ 进趋于标准截面的系数。

对于 $N=3^k$，还能证明每个 $5$-primitive 方向都有 $v_5(A)=0$，所以 (3.8) 的误差始终为单位。为自含起见，考虑 $G_N$-等变的明确代数映射

$$
\mathcal A_N:L_N\otimes\mathbb Z_5\longrightarrow
(\mathcal O_K\otimes\mathbb Z_5)^-,
\qquad
\mathcal A_N(\beta_{N,a})
=N\,\frac{\zeta_N^a+1}{1-\zeta_N^a}.
\tag{3.10}
$$


这只是以所给基定义的代数映射；不宣称它在任意 Bloch 符号表示下都不变。记
$f(z)=(z+1)/(1-z)$。在第 $k$ 层到第 $k-1$ 层的三元相对 Galois 群 $H$ 上，直接计算

$$
\sum_{\omega^3=1}f(z\omega)=3f(z^3),
$$


所以

$$
\sum_{\tau\in H}\tau\,\mathcal A_{3^k}(\beta_{3^k,1})
=9\,\mathcal A_{3^{k-1}}(\beta_{3^{k-1},1}).
\tag{3.11}
$$


因子 $9$ 是 $5$ 单位。具体地，平均投影
$e_{\rm old}=|H|^{-1}\sum_{\tau\in H}\tau$ 满足
$\mathcal A_{3^k}(e_{\rm old}\beta_{3^k,1}) =3\,\mathcal A_{3^{k-1}}(\beta_{3^{k-1},1})$；
这与 Bloch 群的原符号迹关系并不矛盾，因为 $\mathcal A_N$ 不是跨层自然调节子。由此，旧部的模 $5$ 单射性逐层继承。新部在模 $5$ 上是一个不可约块；若其映射为零，则 $f(\bar\zeta_{3^k})$ 被 $H$ 固定。可是 $f$ 在特征 $5$ 下是可逆 Möbius 函数，故
$f(\bar\zeta\omega)=f(\bar\zeta)$ 迫使 $\omega=1$，与 $H$ 中非恒等元矛盾。首层 $k=1$ 的映射非零，因为 $\bar\zeta_3\ne-1$。归纳得到 (3.10) 的模 $5$ 映射满秩，两侧秩相同，故 (3.10) 是 $\mathbb Z_5$ 模同构。

于是 $(c_a)\notin5\mathbb Z^{I_N}$ 时 $\mathcal A_N(\beta)=A$ 为单位。这证明了对三幂圆分塔所有原始方向、所有整数截断长度的一阶不匹配。

这个加强仍只针对原始有限乘积的系数极限。允许另行乘上依赖 $n$ 的正规化因子时，必须重新计算其输出；(3.8) 没有排除一切可能的正规化。

## 4. 同时趋近两种绝对值的有理 q 仍不能交换 jet 极限

本节回到主族 $N=3^k$。这个候选并非由于无法选择共同参数才失败。可以明确取

$$
\delta_r=(5/8)^r,\qquad q_r=1-\delta_r,\qquad n_r=2\cdot5^r.
$$


则在指定实嵌入与 $5$ 进绝对值下都有 $q_r\to1$，而且

$$
n_r(1-q_r)=2(25/8)^r\longrightarrow+\infty
$$


在实数意义下成立。

这些参数确实可以视为同一个全局代数对象的两种合法嵌入，而不只是两端分别选根。首先，$q_r$ 不是有理平方：若 $r$ 为奇数，则 $v_2(q_r)=-3r$ 为奇数；若 $r$ 为偶数，既约分母 $8^r$ 是平方，但分子 $8^r-5^r\equiv3\pmod4$ 不是平方。其次，$K=\mathbb Q(\zeta_{3^k})$ 的 Galois 群为阶 $2\cdot3^{k-1}$ 的循环群，唯一二次子域是已经包含其中的 $\mathbb Q(\sqrt{-3})$。所以正实二次域 $\mathbb Q(\sqrt{q_r})$ 不包含在 $K$ 中。

因此 $F_r=K(\alpha_r)$、$\alpha_r^2=q_r$ 是 $K$ 的真二次扩张。可以把同一全局 $\alpha_r$ 在指定复嵌入下送到正根，并在延伸既定 $5$ 进嵌入时送到 Hensel 根 $1+5^r\mathbb Z_5$。这与 (2.1) 的局部分支相符。一般 $N$ 的 jet 公式仍成立；本节的共同嵌入选择只在上述已核实的主族上使用。

设 $P_{\infty,\beta}$ 为同一个真正无限乘积。尾积的对数满足

$$
\left|
\log\frac{P_{\infty,\beta}(q_r)}{P_{n_r,\beta}(q_r)}
\right|
\le C_{N,c}\,\delta_r^{-1}
\exp(-n_r\delta_r)
\tag{4.1}
$$


对充分大的 $r$ 成立。证明只需对 $j\ge n_r$ 使用
$|\log(1-\zeta q^{j+1/2})|\le2q^{j+1/2}$，然后求几何级数。
(4.1) 小于每个固定次幂 $\delta_r^J$。

所以若假设 $D_\infty(\beta)=0$，则真实渐近展开确实给

$$
P_{n_r,\beta}(q_r)
=\sum_{j=0}^J b_j(-\delta_r)^j
+O_{N,c,J}(\delta_r^{J+1})
\tag{4.2}
$$


对每个固定 $J$ 成立。

另一方面，$P_{n_r,\beta}(1)=1$ 且有限乘积系数满足 (2.3)，所以其同一参数的 $5$ 进点值也趋于 $1$。这仍然只说明共同点值极限；(3.7) 已直接计算出，有限乘积的三阶 Taylor jet 没有趋于 $H_\beta$ 的三阶 jet。

因此从 (4.2) 的复渐近系数识别，跳到 (3.5) 的 $5$ 进系数极限，是一个实际错误的极限交换。共同有理参数、每个有限乘积的局部整性、以及零复 action 的点值极限，这三项事实尚不足以证明需要的三阶整性。

## 5. 对后续构造的具体要求

这个检验把桥梁问题缩小到一个可实际检查的位置：

- 对 $3^k$ 族，只需取得三阶 $5$ 整性，已有局部同构便可排除任何原关系。
- 直接使用长度 $2\cdot5^r$ 的有限截断，其三阶系数收敛到零；它不会产生所需的 $H_\beta$ 系数。
- 若使用插值、消去或重新正规化的有限乘积，必须证明其三阶输出在复侧确实趋于 $b_3$，同时其 $5$ 进整性对同一个输出成立。原始截断没有这项性质。

本文没有声称所有可能的有限乘积改造均失败；它排除了上述明确的共同参数 lift 作为“免费整性传播”的用法。一个成功的改造需要新的、可证明的三阶算术比较式，不能仅由两端点值都趋于 $1$ 得到。
