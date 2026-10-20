# 路线 10 的局部算术接口：圆分 Pochhammer 渐近系数与 p 进调节子

日期：2026-10-18。独立推导笔记，供主报告审查。

**状态。** 本文证明一般分母 \(N\) 的首层分母公式，以及标准半移位 Pochhammer 截面的完整局部整性等价。它们不证明 Milnor 猜想。特别地，本文没有证明“指定复嵌入的调节子为零，推出下述形式级数在有限处整”。

## 1. 固定对象及正规化

固定 \(N\geq 3\)，\(\zeta=\exp(2\pi i/N)\)，\(K=\mathbb Q(\zeta)\)，

\[
I_N=\{1\leq a<N/2:\gcd(a,N)=1\},\qquad
\beta=N\sum_{a\in I_N}c_a\bigl([\zeta^a]-[\zeta^{-a}]\bigr),
\quad c_a\in\mathbb Z.
\]

这里 \(\beta\) 是 Bloch 群中的元素：乘 \(N\) 后，符号的边界
\(N\zeta^a\wedge(1-\zeta^a)=1\wedge(1-\zeta^a)=0\)。
对任意函数 \(F\) 定义本笔记中的符号求值

\[
\langle F,\beta\rangle=
N\sum_a c_a\bigl(F(\zeta^a)-F(\zeta^{-a})\bigr).
\]

设 \(D_\infty\) 为所选复嵌入的 Bloch–Wigner 调节子。则

\[
D_\infty(\beta)=4N\sum_a c_a\Lambda(\pi a/N),\qquad
\langle\operatorname{Li}_2,\beta\rangle=iD_\infty(\beta).
\]

因此原关系恰为 \(D_\infty(\beta)=0\)。

采用半移位乘积，令 \(w=e^{-t}\)，\(t>0\)：

\[
\mathcal P_{\beta,1/2}(e^{-t})=
\prod_{a\in I_N}
\left(
\frac{(e^{-t/2}\zeta^a;e^{-t})_\infty}
{(e^{-t/2}\zeta^{-a};e^{-t})_\infty}
\right)^{Nc_a}.
\]

这采用 GSWZ 的标准半移位。每个固定有限阶的 Euler–Maclaurin 展开给

\[
\log\mathcal P_{\beta,1/2}(e^{-t})
\sim-\frac{iD_\infty(\beta)}t+\Gamma_{\beta,1/2}(t),
\]

\[
\Gamma_{\beta,1/2}(t)=
-\sum_{j\geq1}
\frac{B_{2j}(1/2)}{(2j)!}
\langle\operatorname{Li}_{2-2j},\beta\rangle t^{2j-1},
\qquad
B_{2j}(1/2)=(2^{1-2j}-1)B_{2j}.
\]

半移位使常数项为零。定义代数系数形式级数

\[
F_\beta(t)=\exp\Gamma_{\beta,1/2}(t)\in1+tK[[t]],
\qquad
H_\beta(h)=F_\beta(-\log(1+h))\in1+hK[[h]].
\]

这里 \(h=w-1\)。如果原关系成立，真实乘积沿正实径向以 \(F_\beta(t)\) 为渐近级数，并趋于 \(1\)。这只涉及复渐近展开，不等于 \(p\) 进整性。

## 2. GSWZ 结果与本对象的精确对应

采用 Garoufalidis–Scholze–Wheeler–Zagier：

- [The Habiro ring of a number field, arXiv:2412.04241v2](https://arxiv.org/html/2412.04241v2)。
- §3.1，Lemma 3.1：在未分歧 \(p>3\) 的单位剩余圆盘且远离 \(1\) 时，\(D_p(z)\in p^2R_p\)。
- §3.1，Proposition 3.2，公式 (178)：
  \(p^{-2}D_p(z^p)\equiv \operatorname{li}_{2,p}(z)/(z-1)^p\pmod p\)，其中 \(z\) 为未分歧局部域中非平凡单位根。
- §3.2，Definition 3.9，公式 (207)、(208)，及 Theorem 10：半移位 Pochhammer 的正规化给 \(L_p(\beta)\) 截面。
- §1.5，Definition 1.3，公式 (21)、(22)：明确给出完成项及 Frobenius 差分的允许分母。
- §3.2，Lemma 3.4：带一次项条件的 Dwork 整性判据。

固定素数 \(p\geq5\)、\(p\nmid N\)，令
\(R_p=\mathcal O_K\otimes_{\mathbb Z}\mathbb Z_p\)。
这是有限个未分歧整数环的乘积；\(\varphi_p\) 是其 Frobenius，限制在 \(K\) 上就是
\(\sigma_p(\zeta)=\zeta^p\)，作用在形式变量上保持变量不变。

圆分符号在局部 Bloch 群／\(K_3\) 的 \(p\) 完成中可按 GSWZ §3.1 使用。这里 \(p>3\)，相关小阶挠元不影响它们的 \(p\) 进实现。

在公式 (207) 取 \(m=1\) 时，根式常数为 \(1\)，有

\[
\Psi_{[z],p,1}(h)=
\exp\!\left(-\frac{\operatorname{Li}_2(z)}{\log(1+h)}\right)
\big((1+h)^{1/2}z;1+h\big)_\infty.
\]

右式在 GSWZ 中按形式渐近正规化解释。按 \(\beta\) 的整数系数相乘，所得形式级数正是 \(H_\beta(h)\)。因此 Theorem 10 确实适用于这里的同一个级数。

记 \(D=D_p(\beta)\in p^2R_p\)。其完成项的对数为

\[
\log\widehat H_\beta(h)=
\frac{D}{\log(1+h)}+\log H_\beta(h).
\]

由公式 (21)，在 \(q=1+h\) 的分量上，

\[
\frac{\varphi_p(D)-p^2D}{p\log(1+h)}
+\log\left(
\frac{\varphi_p(H_\beta)((1+h)^p-1)}
{H_\beta(h)^p}
\right)
\in\frac p h R_p[[h]].
\tag{2.1}
\]

核对尺度：分子的完成项含
\(\varphi_p(D)/\log((1+h)^p)=\varphi_p(D)/(p\log(1+h))\)；
分母的 \(p\) 次幂含 \(pD/\log(1+h)\)。因此确实出现
\((\varphi_p(D)-p^2D)/p\)，没有把 \(p\) 与 \(p^2\) 混用。

## 3. 首个可能出现 p 分母的阶数

令 \(d=p-2\)，并在 \(\mathcal O_K/p\mathcal O_K\) 中定义

\[
\rho_p(\beta)=p^{-2}D_p(\sigma_p\beta)\pmod p
=
\left\langle
\frac{\operatorname{li}_{2,p}(z)}{(z-1)^p},\beta
\right\rangle,
\quad
\operatorname{li}_{2,p}(z)=\sum_{k=1}^{p-1}\frac{z^k}{k^2}.
\]

所有本节等式均在半局部环中成立，**不要求 \(p\equiv1\pmod N\)**。
仅当 \(p\equiv1\pmod N\) 时，\(\sigma_p\) 才可以删去。

### 定理 3.1

写 \(F_\beta(t)=1+\sum_{n\geq1}f_nt^n\)，
\(H_\beta(h)=1+\sum_{n\geq1}b_nh^n\)。则

\[
f_n,b_n\in R_p\quad(0\leq n<p-2),
\]

\[
p[t^{p-2}]\Gamma_{\beta,1/2}\equiv pf_{p-2}
\equiv\rho_p(\beta)\pmod p,
\qquad
pb_{p-2}\equiv-\rho_p(\beta)\pmod p.
\tag{3.1}
\]

并且 \(f_{p-2},b_{p-2}\in p^{-1}R_p\)。

### 证明

**第一步：Bernoulli 系数。**
由递推
\(B_n=-(n+1)^{-1}\sum_{k<n}\binom{n+1}{k}B_k\)，
对 \(n\leq p-2\) 归纳得 \(B_n\in\mathbb Z_{(p)}\)。
同一递推在 \(n=p-1\) 给
\(pB_{p-1}\equiv-1\pmod p\)。
Wilson 定理给 \((p-1)!\equiv-1\pmod p\)，所以

\[
-\frac{pB_{p-1}}{(p-1)!}\equiv-1\pmod p.
\]

半移位因子满足
\(2^{2-p}-1\equiv1\pmod p\)，故

\[
-\frac{pB_{p-1}(1/2)}{(p-1)!}\equiv-1\pmod p.
\tag{3.2}
\]

**第二步：有限二对数。**
对 \(p\geq5\)，在 \(\mathbb F_p(z)\) 中有

\[
\operatorname{Li}_{3-p}(z)
=\sum_{n\geq1}n^{p-3}z^n
\equiv
\frac{\sum_{k=1}^{p-1}k^{-2}z^k}{1-z^p}
=\frac{\operatorname{li}_{2,p}(z)}{1-z^p}.
\tag{3.3}
\]

这是形式幂级数的系数按模 \(p\) 的周期分块；因为两边是有理函数，也给有理函数恒等式。代入 \(\zeta^{\pm a}\) 合法，因为 \(p\nmid N\) 时 \(1-\zeta^{\pm a}\) 是 \(p\) 进单位。

在特征 \(p\) 中，
\((z-1)^p=-(1-z^p)\)。结合 (3.2)、(3.3) 及 GSWZ Proposition 3.2，

\[
p[t^{p-2}]\Gamma_{\beta,1/2}
\equiv
-\langle\operatorname{Li}_{3-p},\beta\rangle
\equiv
\left\langle\frac{\operatorname{li}_{2,p}(z)}{(z-1)^p},\beta\right\rangle
=\rho_p(\beta).
\]

低于 \(p-2\) 的系数 \(p\) 整：对应的 Bernoulli 系数和阶乘均 \(p\) 整且其分母不含 \(p\)，负阶多对数在所用根单位处也 \(p\) 整。

**第三步：指数化。**
到 \(d=p-2<p\) 阶为止，指数展开中的 \(k!\) 均为 \(p\) 单位。
第 \(d\) 阶除线性项 \([t^d]\Gamma\) 外，其余都是较低阶的 \(p\) 整系数的多项式。所以 \(pf_d\equiv p[t^d]\Gamma\pmod p\)。

**第四步：变量变换。**
到 \(d<p\) 阶为止，
\(-\log(1+h)=-h+h^2/2-\cdots\) 的系数均 \(p\) 整。
低阶项的合成仍然 \(p\) 整，而 \(t^d\) 的首项是
\((-1)^dh^d=-h^d\)。因此 \(pb_d\equiv-pf_d\pmod p\)。
证毕。

### 推论 3.2：每一个有限处的精确费用

令 \(\mathfrak p\mid p\)。若 \(\rho_p(\beta)\) 在该剩余域的像非零，则
\(v_{\mathfrak p}(b_{p-2})=-1\)；
若该像为零，则 \(v_{\mathfrak p}(b_{p-2})\geq0\)。
因此第 \(p-2\) 阶系数分母理想的 \(p\) 部分精确为

\[
\prod_{\substack{\mathfrak p\mid p\\
\rho_p(\beta)\bmod\mathfrak p\ne0}}\mathfrak p.
\tag{3.4}
\]

相应范数费用为
\(\sum_{\rho_{\mathfrak p}\ne0}f_{\mathfrak p}\log p\)，其中
\(\mathrm N\mathfrak p=p^{f_{\mathfrak p}}\)。
这是逐有限处的等式，不是只控制一个复嵌入的高度估计。

若乘 \(U(h)\in R_p[[h]]^\times\)，则

\[
p[h^{p-2}](UH_\beta)
\equiv-U(0)\rho_p(\beta)\pmod p.
\tag{3.5}
\]

所以任何这样的整单位修正都不能消除一个非零首层障碍。取与 \(p\) 互素的固定整数次幂也只把该障碍乘一个非零常数。

## 4. 完整局部整性与 p 进调节子

### 引理 4.1

若 \(C\in K_p\) 且
\(C h/\log(1+h)\in R_p[[h]]\)，则 \(C=0\)。

**证明。**
若某个因子域中的 \(C\ne0\)，选该因子到 \(\mathbb C_p\) 的嵌入。设
\(G(h)=C h/\log(1+h)\) 的系数 \(p\) 整。
则 \(G(h)\) 在 \(|h|_p<1\) 收敛；\(\log(1+h)\) 也在此域收敛。
形式等式

\[
G(h)\log(1+h)=Ch
\]

因两边都收敛，在此开圆盘每一点都成立。取一个本原 \(p\) 次单位根
\(\xi_p\in\mathbb C_p\)，令 \(h_0=\xi_p-1\)。有
\(0<|h_0|_p=p^{-1/(p-1)}<1\) 且 \(\log(\xi_p)=0\)。
**先把等式乘上对数后再代入**，得到
\(0=Ch_0\)，矛盾。
这没有在 \(1/\log(1+h_0)\) 上直接代入，也不要求一个本来发散的级数作解析延拓。证毕。

### 定理 4.2

对标准半移位级数 \(H_\beta(h)\)，

\[
\boxed{H_\beta(h)\in R_p[[h]]
\quad\Longleftrightarrow\quad D_p(\beta)=0.}
\tag{4.1}
\]

### 证明

记 \(D=D_p(\beta)\)，
\(C=(\varphi_p(D)-p^2D)/p\)，以及

\[
Q(h)=
\frac{\varphi_p(H_\beta)((1+h)^p-1)}{H_\beta(h)^p}.
\]

**由整性推出调节子为零。**
若 \(H_\beta\in1+hR_p[[h]]\)，由 Frobenius 模 \(p\) 的性质，
\(Q(h)\in1+phR_p[[h]]\)，从而
\(\log Q(h)\in phR_p[[h]]\)。
将此代入 (2.1)，并乘 \(h\)，得到
\(C h/\log(1+h)\in pR_p[[h]]\)。
引理 4.1 给 \(C=0\)，即 \(\varphi_p(D)=p^2D\)。
圆分 Frobenius 具有有限阶 \(s\)，迭代得
\(D=p^{2s}D\)，故 \(D=0\)。

**由调节子为零推出整性。**
若 \(D=0\)，(2.1) 给
\(\log Q(h)\in(p/h)R_p[[h]]\)。
另一方面，因 \(H_\beta(0)=1\)，
\(\log Q(h)\in hK_p[[h]]\)。两者相交给
\(\log Q(h)\in phR_p[[h]]\)，因此
\(Q(h)\in1+phR_p[[h]]\)。

还需核对 GSWZ Lemma 3.4 的一次项条件。由于
\(B_2(1/2)=-1/12\)，有

\[
[h]H_\beta=
-\frac1{24}\langle\operatorname{Li}_0,\beta\rangle\in R_p,
\]

这里 \(p>3\)、\(p\nmid N\) 保证所有分母为 \(p\) 单位。
现在应用该 Dwork 引理即得 \(H_\beta\in R_p[[h]]\)。
证毕。

### 推论 4.3

若 \(D_p(\beta)\ne0\)，则 \(H_\beta\) 至少有一个系数在 \(p\) 处不整。
定理 3.1 进一步指出：当调节子的首层
\(p^{-2}D_p(\sigma_p\beta)\pmod p\) 非零时，第一个这样的系数精确位于第 \(p-2\) 阶。

如果首层为零，不能据此宣布全部系数整，也不能宣布 \(D_p(\beta)=0\)。
定理 4.2 描述的是完整局部调节子，定理 3.1 只描述其模 \(p\) 首层。

上述完整整性等价在乘任何 \(R_p[[h]]\) 中的单位后仍成立，因为该单位及其逆都 \(p\) 整。

## 4A. 调节子赋值决定第一个分母的精确位置

本节给比首层公式更强的逐素理想定理。不同 \(\mathfrak p\mid p\) 的调节子赋值可以不同，所以这里固定一个 \(\mathfrak p\)，在
\(S=\mathcal O_{K_{\mathfrak p}}\)、\(E=K_{\mathfrak p}\) 中工作。
规范赋值 \(v(p)=1\)。
未分歧 Frobenius 保持这个素理想，作用在 \(E\) 上为有限阶等距自同构 \(\varphi\)。
以下 \(D\) 是 \(D_p(\beta)\) 在该分量上的值。

### 引理 4A.1：对数倒数的分母

写

\[
g(h)=\frac{h}{\log(1+h)}=\sum_{n\geq0}g_nh^n.
\]

则

\[
v_p(g_n)\geq-\left\lfloor\frac n{p-1}\right\rfloor,
\qquad
p^m g_{m(p-1)}\equiv(-1)^m\pmod p
\quad(m\geq1).
\tag{4A.1}
\]

**证明。**
写
\(\log(1+h)/h=1+U(h)\)，其中
\(U(h)=\sum_{j\geq1}(-1)^j h^j/(j+1)\)。
对每个 \(j\geq1\)，

\[
v_p(j+1)\leq \frac{j}{p-1},
\]

等号只在 \(j=p-1\) 成立。事实上若 \(r=v_p(j+1)\geq1\)，则
\(j\geq p^r-1\geq r(p-1)\)，第二个不等式在 \(r>1\) 时严格；\(r=0\) 时也严格。

在 \(g=(1+U)^{-1}=\sum_{k\geq0}(-U)^k\) 的每个固定系数中，只有有限个有序分拆参与。由上述不等式，每一单项的赋值至少为
\(-n/(p-1)\)，故得到第一个界。
当 \(n=m(p-1)\) 时，赋值达到 \(-m\) 的唯一单项由 \(m\) 个
\(h^{p-1}/p\) 相乘构成，它的值是
\((-1)^m p^{-m}h^{m(p-1)}\)。
其余各项至少多一个 \(p\) 因子，得到同余。证毕。

### 引理 4A.2：截断 Dwork 归纳

令 \(H(h)=1+\sum_{n\geq1}b_nh^n\in E[[h]]\)，并设 \(b_1\in S\)。
记

\[
L(h)=\log
\frac{\varphi(H)((1+h)^p-1)}{H(h)^p}.
\]

若 \(b_1,\ldots,b_{n-1}\in S\)，则

\[
[h^n]L=p^n\varphi(b_n)-pb_n+\ell_n,\qquad \ell_n\in pS.
\tag{4A.2}
\]

特别地，当 \(n\geq2\) 且 \([h^n]L\in pS\) 时，\(b_n\in S\)。

**证明。**
以 \(H_0=1+\sum_{j<n}b_jh^j\) 替代 \(H\)。因 \(H_0\) 整且常数为 \(1\)，Frobenius 模 \(p\) 的性质给
\(\varphi(H_0)((1+h)^p-1)/H_0^p\in1+phS[[h]]\)，其对数的每个正次系数都属于 \(pS\)。
从 \(H_0\) 改回 \(H\)，第 \(n\) 阶对数系数仅多出
\(p^n\varphi(b_n)-pb_n\)：这里 \((1+h)^p-1\) 的一次项为 \(ph\)。
这证明 (4A.2)，也明确包含了所有低阶非线性项。

若 \([h^n]L\in pS\)，则
\((1-p^{n-1}\varphi)b_n\in S\)。
设 \(\varphi\) 的阶为 \(f\)。在 \(n\geq2\) 时，

\[
(1-p^{n-1}\varphi)^{-1}
=
\frac{\sum_{j=0}^{f-1}p^{j(n-1)}\varphi^j}
{1-p^{f(n-1)}}
\]

保持 \(S\)，故 \(b_n\in S\)。
一次项必须单独核对，因为 \(n=1\) 时这个逆算子论证不适用。证毕。

### 定理 4A.3：第一个非整系数

令
\(s=v(D)\in\{2,3,\ldots\}\cup\{\infty\}\)。
若 \(s=\infty\)，则 \(H_\beta(h)\in S[[h]]\)。
若 \(s<\infty\)，定义

\[
d=(s-1)(p-1)-1.
\]

则

\[
b_n\in S\quad(0\leq n<d),\qquad
v(b_d)=-1,
\]

\[
\boxed{
pb_d\equiv(-1)^{s-1}p^{-s}\varphi(D)\pmod{\mathfrak p}.
}
\tag{4A.3}
\]

特别地，\(d\) 是第一个在该素理想处不整的系数下标。

**证明。**
继续使用同一个 \(m=1\) 截面等式 (2.1)。置
\(C=(\varphi(D)-p^2D)/p\)。
若 \(D=0\)，(2.1) 给 \(L\in phS[[h]]\)，由一次项已整及引理 4A.2 逐阶推出 \(H_\beta\) 整。

现在设 \(s<\infty\)，令 \(c=s-1\geq1\)。因 Frobenius 等距，
\(v(\varphi(D))=s\)，而 \(v(p^2D)=s+2\)，所以
\(v(C)=c\)。
将 (2.1) 乘 \(h\)，得到

\[
Cg(h)+hL(h)\in pS[[h]].
\tag{4A.4}
\]

由引理 4A.1，当 \(n<c(p-1)\) 时，\(Cg_n\in pS\)；而

\[
Cg_{c(p-1)}
\equiv(-1)^c C/p^c
\equiv(-1)^c p^{-s}\varphi(D)
\not\equiv0\pmod{\mathfrak p}.
\tag{4A.5}
\]

于是 (4A.4) 给
\([h^n]L\in pS\) 对所有 \(n<d\) 成立。已知 \(b_1\in S\)，再用引理 4A.2 从 \(n=2\) 归纳，得到 \(b_n\in S\) 对所有 \(n<d\) 成立。
这里 \(d\geq p-2\geq3\)，所以一次项例外不会碰到第一个失败位置。

在第 \(d\) 阶，
\([h^d]L\equiv-Cg_{d+1}\not\equiv0\pmod{\mathfrak p}\)。
由 (4A.2)，

\[
pb_d=
-(1-p^{d-1}\varphi)^{-1}([h^d]L-\ell_d).
\]

右侧在 \(S\) 中，且逆算子模 \(p\) 为恒等。因此
\(pb_d\equiv-[h^d]L\equiv Cg_{d+1}\pmod{\mathfrak p}\)；
结合 (4A.5)，得到 (4A.3) 以及 \(v(b_d)=-1\)。
证毕。

这个完整赋值定理包括首层 \(s=2\)，此时 \(d=p-2\)、符号为负，正好恢复 (3.1) 的 \(h\) 变量公式。
它不把有限处非零性提升为无条件事实；如果某个局部调节子实际为零，对应分量就没有分母。
与第一层一样，乘 \(S[[h]]\) 中任一单位不能改变第一个非整阶数。

## 5. 精确计算与一项必要的限制

同目录的 route10_jet_checks.py 完全使用 Python 标准库与有理数：

- 在 \(\mathbb Q[X]/(\Phi_N)\) 中计算负阶多对数、Bernoulli 系数、形式指数与变量合成；
- 在 \(\mathcal O_K/p\) 中检验 (3.1)、(3.5)；
- 同时检查未移位及半移位，两者具有相同首层公式；
- 共 128 组检查，28 组分裂、100 组不分裂，全部通过。
- 另有 12 组高赋值检查：从已知首层非零的 \(\beta_0\) 取 \(\beta=p\beta_0\)、\(p^2\beta_0\)，因此其局部调节子的最小赋值严格为 \(3\)、\(4\)，验证首个非整阶数分别为 \(2(p-1)-1\)、\(3(p-1)-1\)，以及 (4A.3) 的符号与剩余类。

这些有限计算验证实现与符号，不代替一般参数证明。

另外精确验证了

\[
\operatorname{li}_{2,149}(X)
\equiv0\pmod{149,\ X^2+1}.
\]

所以 \(N=4\)、\(p=149\)、\(c_1=1\) 的首层
\(\rho_{149}(\beta)\) 为零。相应 \(\beta=4([i]-[-i])\) 在复调节子下的值为 \(8G\ne0\)，当然非挠。
这个例子只说明 \(D_{149}(\beta)\in149^3R_{149}\)，不说明该完整局部调节子为零。
它严格阻止把“Bloch 类非挠”或“有限 Kummer 类非零”未经证明地升级成“每个好素数的首层调节子非零”。

## 6. 路线 10 真正还缺什么

以上给出可逐有限处检查的新接口：标准量子截面在 \(p\) 处整，当且仅当 \(D_p(\beta)=0\)；

并明确量化最早的分母。
若希望通过它排除原复关系，仍须另证从
\(D_\infty(\beta)=0\) 到这些局部整性条件的合法桥梁，并证明足够的局部调节子能分离所需全局圆分类。
单嵌入的实等式不会自动传播到 \(p\) 进实现；根单位处具有真实复径向极限也不会自动给 Habiro 整性。

新文献 [Bouis–Gazda, The cyclosyntomic regulator of a number field, arXiv:2602.21894v1](https://arxiv.org/html/2602.21894v1) 的 Theorems A–C 提供权一的第一 Chern 类与第一 \(q\) 多对数，并在 Introduction 末明确把高阶 Chern 类／高阶 \(q\) 多对数列为尚待建立的理论。不能把它直接当作已经可用的权二跨实现单射性定理。

因此本次完成的是一般 \(N\) 的局部费用定理和局部整性等价；Milnor 猜想的无条件证明仍未完成。
