# 奇圆分周期的模素数算术：关系传播审计、循环二重对数单位与精确实渐近

日期：2026-09-24。仓库基准：`proffitteoy/Lobachevsky@8360441f1ffcb57246ed3be1d27e77eb0335d445`。

**结论状态：没有证明 Milnor 猜想 B，也没有新增一个已证明的非平凡分母。** 本轮把 character/regulator 提案落实到显式单位、模素数类、有限域证书及实对数渐近；同时证明了若干不能被当成免费步骤的边界。文献定理、本文专门化推导、精确有限验证和数值诊断分别标明。本文推导尚未经过外部独立同行审稿，不主张文献优先权。远程仓库未修改。

## 0. 成果与未完成事项

此前把“知道待攻的接口”说成“清楚应该怎样完成”，强度过高，应予撤回。另外，有显式整数关系的对照不可能具有任意高的有效无关系高度证书；有效证书必须在该关系高度之前停止。本报告不继承那条错误描述。

本轮不再提高 Chebyshev 次数或扩大原实数格搜索。完成的对象如下。

- 在实际 Bloch 有理空间中，写明单嵌入关系与全 regulator 的区别；证明关系核的 Galois 稳定性与原猜想等价。
- 把 Calegari–Garoufalidis–Zagier 的模素数 regulator 专门化为显式奇循环二重对数单位。奇组合在几乎所有适合的素数下有满秩的模幂类；偶组合则有显式的幂根。
- 为这些具体单位推导实对数至常数项及误差的渐近，消掉已知线性增长后，把假设的实关系转成有界的、非幂 S-单位序列。
- 构造 15 组精确有限域检测矩阵；42 个分裂素数行全部复核。它们证明相应的模幂独立性，不证明实周期独立性。

**仍未完成的核心：** 对下面固定整数向量产生的标准代表，证明其实对数不能保持有界。仅知道该代表的模幂类非零，不足以完成这一步；本文给出同一单位子群中“非零模幂类可取任意接近 1 的代表”的严格说明。

## 1. 固定系数域与 regulator 基

令

$$
I_N=\{a:0<a<N/2,\ \gcd(a,N)=1\},\qquad r=\varphi(N)/2,
\qquad L_N(q)=\sum_{a\in I_N}q_a\Lambda(\pi a/N).
$$

取 $F=\mathbb Q(\zeta_N)$。采用 [S1] 的 Bloch 群约定；不同常见约定中的有限小挠差异不影响本节的有理空间，也在后面的素数条件中排除。

### 1.1 根单位符号给出整个 Bloch 有理空间的基

符号 $[\zeta_N^a]$ 属于 $B(F)_{\mathbb Q}$：其边界为 $\zeta_N^a\wedge(1-\zeta_N^a)$，第一因子是挠元素，张量 $\mathbb Q$ 后为零。

Bloch–Wigner regulator 满足 $D(\zeta_N^a)=2\Lambda(\pi a/N)$。这些符号的全部嵌入评价矩阵是 $2M_N$，其中

$$
M_N=(\Lambda(\pi ab/N))_{a,b\in I_N}.
$$

仓库第一轮圆分报告已给出其非退化证明。为明确使用范围，奇特征对应的乘子为

$$
P_\chi:=\sum_{a\in I_N}\chi(a)\Lambda(\pi a/N)
=\frac{f}{4iN}\tau(\chi^*)L(2,\overline{\chi^*})
\prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p)),
$$

其中 $\chi^*$ 是导子 $f$ 的本原诱导特征。Gauss 和非零，$L(2,\overline{\chi^*})$ 的绝对收敛 Euler 乘积非零，剩余因子也非零。因此 $M_N$ 可逆。这个公式包括非本原特征，不能遗漏 Euler 因子。

另一方面，Borel–Suslin 的秩结论给出 $\dim_{\mathbb Q}B(F)_{\mathbb Q}=r$，见 [S1] §1.2。故上述 $r$ 个符号组成整个 $B(F)_{\mathbb Q}$ 的基。

**这已经用到实际的 Bloch 群，但仍只证明总评价可逆。** 单个实坐标是否在这个有理空间上单射仍是待证命题。

### 1.2 Galois 稳定性不是弱化的中间命题

记 $K_N=\ker(\operatorname{ev}_{\mathrm{id}})$，其中评价采用上节 regulator 的一个固定坐标。则

$$
\boxed{K_N\text{ 在 }\operatorname{Gal}(F/\mathbb Q)\text{ 下稳定}
\quad\Longleftrightarrow\quad K_N=0.}
$$

证明：若核稳定，对 $v\in K_N$ 和每个 $g$，都有 $\operatorname{ev}_{\mathrm{id}}(gv)=0$。这正是 $v$ 的全部共轭 regulator 坐标为零。由上节矩阵可逆，$v=0$。反向显然。

因此，不能把“一个有理关系自动传播到所有 Galois 共轭”列为已经掌握的结构性质。它在当前空间中与猜想完全等价。

同样，character Fourier 反演只给出

$$
L_N(q)=\frac1r\sum_{\chi(-1)=-1}\widehat q_\chi P_\chi,
\qquad \widehat q_\chi=\sum_{a\in I_N}q_a\overline{\chi(a)}.
$$

$q\in\mathbb Q^r$ 使代数系数 $\widehat q_\chi$ 具有 Galois 相容性；它不允许对含未知周期的等式逐项施加数域自同构，也不意味着每项分别为零。

### 1.3 连奇表示本身也不是充分条件

在本原奇符号的有理表示上，取有理评价向量 $c=(r+1,1,\ldots,1)$。全部评价矩阵由行 $c^T\rho(b)$ 组成。第一项 $(r+1)e_1$ 产生一个 $(r+1)$ 倍的带符号置换矩阵；其余部分每行的绝对值和不超过 $r-1$，故总矩阵可逆。

但固定评价有关系 $c^T(1,-(r+1),0,\ldots,0)=0$，且复共轭的表示确为 $-I$。这给出一个完全奇的抽象表示对照，而不是借用偶表示。它不是实际 Bloch regulator，也不是原猜想的反例；它只排除仅凭奇表示、总矩阵可逆和格结构得出指定评价单射的论证。

`ODD_MODULE_COUNTERMODELS.json` 保存 $5\le N\le40$ 中 $r\ge2$ 的 35 个精确例子。

## 2. 显式奇循环二重对数单位

固定素数 $p>3$，要求 $p\equiv1\pmod N$。置 $\eta=\zeta_p$、$E_p=F(\eta)$。对 $x=\zeta_N^a$ 定义

$$
D_p(x)=\prod_{k=1}^{p-1}(1-x\eta^k)^k,
\qquad U_{p,a}=\frac{D_p(x)}{D_p(x^{-1})},
\qquad U_p(q)=\prod_{a\in I_N}U_{p,a}^{q_a}.
$$

这是 [S1] 式 (8) 的循环二重对数，但下面的根单位专门化恒等式可直接逐项证明。

### 定理 2.1：整性、正性、范数和逆特征

$U_{p,a}$ 是 $E_p$ 中的全正单位，且

$$
N_{E_p/F}U_{p,a}=1,
\qquad
\sigma_c(U_p(q))\equiv U_p(q)^{c^{-1}}mod E_p^{\times p},
$$

其中 $\sigma_c(\eta)=\eta^c$、$\sigma_c|_F=\mathrm{id}$，逆元取模 $p$。

证明分四步。

首先，$x\eta^k$ 是本原 $Np$ 次根，而 $Np$ 不是素数幂。因此 $1-x\eta^k$ 的绝对范数是 $\Phi_{Np}(1)=1$，各因子均为单位。

其次，由 $x^p=x$，有

$$
A(x):=\prod_{k=1}^{p-1}(1-x\eta^k)
=\frac{1-x^p}{1-x}=1.
$$

将 $k$ 换成 $p-k$ 得 $D_{\eta^{-1}}(x)=A(x)^p/D_p(x)=D_p(x)^{-1}$。复共轭同时把 $x,\eta$ 取逆，所以

$$
U_{p,a}=D_p(x)\overline{D_p(x)}>0.
$$

任意嵌入与复共轭交换，故每个实嵌入同样为正。

第三，每个 $1-x\eta^k$ 的 $E_p/F$ 范数等于 $A(x)=1$，故相应乘积和比值的相对范数也是 1。

最后，将 $j=ck\bmod p$ 重新编号。指数 $k$ 与 $c^{-1}j$ 相差 $p$ 的整数倍，因此乘积之商是 $p$ 次幂。对分子分母同时使用，即得逆特征公式。证毕。

### 定理 2.2：偶组合有显式 p 次幂根

同样条件下，

$$
\boxed{D_p(x)D_p(x^{-1})
=\left((-x^{-1})^{(p-1)/2}\right)^p.}
$$

证明：

$$
1-x^{-1}\eta^k=-x^{-1}\eta^k(1-x\eta^{-k}).
$$

乘上权重 $k$ 后，得到因子 $(-x^{-1})^{p(p-1)/2}$、$\eta^{p(p-1)(2p-1)/6}$，以及 $D_{\eta^{-1}}(x)$。第二项在 $p>3$ 时等于 1，第三项是 $D_p(x)^{-1}$，结论成立。

这是一条真正发生在有限代数对象上的奇偶区别：偶乘积类恒为零；奇比值类可以非零。它不依赖数值残差或预设原猜想。

## 3. 模 p 满维：文献定理的专门化

定义整 Bloch 类

$$
b_a=N\bigl([\zeta_N^a]-[\zeta_N^{-a}]\bigr),
\qquad b(q)=\sum_aq_ab_a.
$$

乘 $N$ 后边界在整外积中也为零，因此这些确为整 Bloch 类。有理化后 $b_a=2N[\zeta_N^a]$，它们生成 $B(F)$ 自由部分的一个有限指标子格。

[S1] Theorem 1.2 建立模幂 regulator

$$
R_\eta:B(F)/pB(F)\longrightarrow E_p^\times/E_p^{\times p},
$$

并在排除仅依赖 $F$ 的有限素数集合后证明其单射性。本文使用的是该论文的已有定理；没有独立重证一般 Chern class 理论。

这里 $\zeta_N^a$ 本身就是 $\zeta_N^a$ 的一个 $p$ 次根。将 $b(q)$ 代入 [S1] 式 (7)，正负系数之和为零，$D_p(1)$ 的归一化消去，得到精确识别

$$
R_\eta(b(q))=[U_p(q)^N].
$$

### 推论 3.1：奇单位类在几乎所有适合素数上满维

存在仅依赖 $N$ 的非零整数 $C_N^{\mathrm{bad}}$，使得只要 $p>3$、$p\equiv1\pmod N$ 且 $p\nmid C_N^{\mathrm{bad}}$，映射

$$
\mathbb F_p^r\longrightarrow E_p^\times/E_p^{\times p},
\qquad \bar q\longmapsto[U_p(q)]
$$

单射。

证明：排除 [S1] 的坏素数、Bloch 挠群阶数以及 $b_a$ 自由子格指标的素因子，$b_a$ 的模 $p$ 类构成 $B(F)/pB(F)$ 的基。$R_\eta$ 单射，且 $N$ 模 $p$ 可逆，故得到结论。

本轮没有计算 $C_N^{\mathrm{bad}}$。因此下面的小素数证书是直接检测，不是通过声称这些素数已满足未计算的坏素数条件来判断。

特别地，对固定非零 $q\in\mathbb Z^r$，$U_p(q)$ 对所有充分大的适合素数都不是 $p$ 次幂。这个结论仅说明整 Bloch 类被有限处检测到了；没有说明它的指定实 regulator 不为零。

## 4. 固定嵌入上的精确渐近

### 定理 4.1

固定 $x=a/N\in(0,1/2)$，沿 $p\equiv1\pmod N$ 的素数趋于无穷，有

$$
\boxed{
\log U_{p,a}
=-\frac{2(p^2+1)}{\pi}\Lambda(\pi x)
+p(1-2x)\log(2\sin\pi x)
+\frac\pi6\cot\pi x
+O_N(p^{-2}).
}
$$

该公式是本文对显式乘积的推导。以下证明给出奇点如何处理；不能对含内点对数奇性的函数直接套光滑 Euler–Maclaurin 公式。

### 4.1 消掉零阶离散和

令 $c=1-x$，$g(t)=\log|2\sin\pi(t-c)|$，$f(t)=(t-c)g(t)$。由 $A(x)=1$，

$$
\sum_{k=1}^{p-1}g(k/p)=0,
\qquad
\log U_{p,a}=2p\sum_{k=1}^{p-1}f(k/p).
$$

取绝对收敛积分的 Fourier 展开，得到

$$
\int_0^1f(t)\,dt=-\frac1\pi\Lambda(\pi x).
$$

又有

$$
f(0)+f(1)=-(1-2x)\log(2\sin\pi x),
\qquad f'(1)-f'(0)=\pi\cot\pi x.
$$

### 4.2 内部奇点的准确修正

写 $f(t)=(t-c)\log|t-c|+H(t)$。函数 $H$ 在整个闭区间的邻域内光滑，事实上实解析：$\log|2\sin\pi y|-\log|y|$ 在 $y=0$ 的奇点可去。

由于 $p\equiv1\pmod N$，$pc=j+c$，其中 $j$ 是整数。记 $Z(u)=\zeta'(-1,u)$。从 Hurwitz zeta 有限移位式可直接得到

$$
\begin{aligned}
\sum_{k=1}^{p-1}(k/p-c)\log|k/p-c|
={}&\frac{Z(px)-Z(pc)+Z(c)-Z(x)}p\\
&-(p-1)(x-1/2)\log p.
\end{aligned}
$$

这里用到了有限恒等式 $\sum_{j=0}^{m-1}(j+u)\log(j+u)=Z(u+m)-Z(u)$。标准 Hurwitz 渐近 [S2] 给出

$$
Z(u)=\frac{u^2}{2}\log u-\frac{u^2}{4}
-\frac u2\log u+\frac{1+\log u}{12}
+\frac1{720u^2}+O(u^{-4}).
$$

将此式用于两个大参数，并对 $H$ 使用通常的 Euler–Maclaurin，得到

$$
\sum_{k=1}^{p-1}f(k/p)
=p\int_0^1f-rac{f(0)+f(1)}2
+\frac1p\left(\frac{f'(1)-f'(0)}{12}+Z(c)-Z(x)\right)
+O_N(p^{-3}).
$$

由 [S2] 25.11.9 在参数 $s=2$ 附近求导，奇部分给出

$$
Z(x)-Z(1-x)=\frac1\pi\Lambda(\pi x).
$$

乘回 $2p$，定理成立。这一步的 $-2\Lambda/\pi$ 常数项不能遗漏。

继续保留下一项可得

$$
\log U_{p,a}-\hbox{定理 4.1 中三个显式部分}
=-\frac{\pi^3}{180p^2}\csc^2(\pi x)\cot(\pi x)+O_N(p^{-4}).
$$

因为 $f'''(1)-f'''(0)=2\pi^3\csc^2(\pi x)\cot(\pi x)$。本包的数值诊断也单独检查了这一系数；诊断不代替上述证明。

## 5. 一个假设的实关系究竟迫使什么

令

$$
B_a=(1-\zeta_N^a)(1-\zeta_N^{-a})=4\sin^2(\pi a/N),
\qquad
V_p(q)=U_p(q)^{2N}\prod_a B_a^{-(N-2a)pq_a}.
$$

$V_p(q)$ 是全正 S-单位，有限处的支持只可能在 $N$ 的素因子上。当 $N$ 不是素数幂时，各 $B_a$ 本身是单位，故 $V_p(q)$ 也是通常的单位。

修正因子是 $p$ 次幂，所以

$$
[V_p(q)]=[U_p(q)]^{2N}\quad\bmod E_p^{\times p}.
$$

因此第三节的模幂非零性没有被这次归一化破坏。定义已知代数线性形式

$$
C_N(q)=\sum_{a\in I_N}q_a\cot(\pi a/N).
$$

第四节给出

$$
\boxed{
\log V_p(q)
=-\frac{4N(p^2+1)}\pi L_N(q)
+\frac{N\pi}{3}C_N(q)+O_{N,q}(p^{-2}).
}
$$

### 5.1 余切系数不会对非零有理 q 消失

$\{\cot(\pi a/N):a\in I_N\}$ 在 $\mathbb Q$ 上线性无关。为避免把代数问题与周期问题混淆，给出经典证明。

对每个奇特征 $\chi$，配对收敛的 Dirichlet 级数给出

$$
\sum_{a\in I_N}\chi(a)\cot(\pi a/N)=\frac N\pi L(1,\chi)\ne0.
$$

最后的不消失性是经典 Dirichlet 定理，见 [S3] 25.15.9。故余切全评价矩阵由奇特征对角化后非退化。

如果 $\sum_aq_a\cot(\pi a/N)=0$，则

$$
\sum_aq_a\frac{1+\zeta_N^a}{1-\zeta_N^a}=0
$$

是 $F$ 内真正的代数等式，因为 $(1+\zeta_N^a)/(1-\zeta_N^a)=i\cot(\pi a/N)$。可以合法施加每个 $F$ 的自同构，得到全评价矩阵乘 $q$ 为零，因此 $q=0$。

这正好展示了原 Lobachevsky 问题没有的合法步骤：余切关系首先是一条数域内的等式。

### 推论 5.2：一个实零关系的明确算术后果

若存在固定非零整数 $q$，使 $L_N(q)=0$，那么沿所有充分大的适合素数：

$$
V_p(q)\notin E_p^{\times p},
\qquad
V_p(q)\longrightarrow
\exp\left(\frac{N\pi}{3}C_N(q)\right)\ne1.
$$

第一项来自第三节的模幂 regulator，第二项来自第四节的渐近和余切独立性。这给出了假设关系必须产生的具体代数序列。

反过来，若该标准代表的 $\log V_p(q)$ 在无限趋大的适合素数子列上有界，上述渐近迫使 $L_N(q)=0$。所以将“该标准代表的实对数无界”当作完成命题时，必须明确承认它与原来这个关系的不存在等价，并未自动弱化问题。

对 $N=12$，$I_N=\{1,5\}$，$C_{12}(q)=(2+\sqrt3)q_1+(2-\sqrt3)q_5$。因此假设的关系会产生通常单位而不只是 S-单位，并收敛到

$$
\exp\left(4\pi\bigl((2+\sqrt3)q_1+(2-\sqrt3)q_5\bigr)\right)\ne1.
$$

本轮没有证明这样的序列不可能存在。

## 6. 为什么模幂非零和实有界不能直接相撞

以下说明发生在本轮的实际单位子群内，无须退回抽象表示对照。

固定一个第三节适用的 $p$，并假设 $r\ge2$。$U_{p,1},U_{p,2}$ 乘法独立：若 $U_{p,1}^aU_{p,2}^b=1$，模 $p$ 单射性迫使 $p\mid a,b$。所有单位全正，除去 $p$ 次幂后等式仍成立；反复应用迫使 $a=b=0$。

因此 $\log U_{p,1}/\log U_{p,2}$ 无理，$\mathbb Z\log U_{p,1}+\mathbb Z\log U_{p,2}$ 在 $\mathbb R$ 中稠密。对任一固定非零模幂类 $[U_p(e)]$，它的代表

$$
U_p(e)U_{p,1}^{pz_1}U_{p,2}^{pz_2},\qquad z_1,z_2\in\mathbb Z,
$$

在指定实嵌入上可以任意接近任何预设的正实数，同时保持：全正性、相对范数 1、相同的非零模幂类、相同的模幂逆特征。

**所以不存在仅由这些类性质推出的、对所有代表成立的 Archimedean 分离界。** 类的信息与代表的大小是不同对象。

此结论不排除利用 $V_p(q)$ 的特定标准代表、固定 $q$、所有嵌入和精确高度得到更强定理。上面的稠密近似通常需要很大的 $z_1,z_2$，且随 $p$ 改变，并不保持原来的固定 $q$。但它说明“取一个实值很小的非零模幂单位就矛盾”这条捷径严格无效。

此外，$[E_p:\mathbb Q]=\varphi(N)(p-1)$ 随 $p$ 增长；只控制一个实嵌入也不控制高度。因而固定数域单位的离散性、整数范数至少为 1、Northcott 有限性均不能在此未经新估计直接给出矛盾。

## 7. 精确有限域检测器

取分裂素数 $\ell\equiv1\pmod{Np}$ 和 $\mathbb F_\ell$ 的本原元 $g$，置

$$
\bar x=g^{(\ell-1)/N},\quad
\bar\eta=g^{(\ell-1)/p},\quad \rho=\bar\eta.
$$

它们给出 $E_p$ 在一个分裂素理想的约化。全部单位因子非零。定义 $e_{\ell,a}\in\mathbb F_p$ 满足

$$
\overline{U_{p,a}}^{(\ell-1)/p}=\rho^{e_{\ell,a}}.
$$

如果 $U_p(q)$ 在 $E_p$ 中为 $p$ 次幂，则所有检测行满足 $\sum_a e_{\ell,a}q_a=0\pmod p$。原因是 $p$ 次幂根在该素理想处也是单位，约化后属于有限域的 $p$ 次幂子群。

因此，一个 $r\times r$ 的非奇异检测矩阵严格证明

$$
U_p(q)\in E_p^{\times p}\quad\Longleftrightarrow\quad q\in p\mathbb Z^r.
$$

反向由定义显然。这不是对真实周期关系的同余约束；除非另外证明“实关系迫使模幂类为零”，否则不能把该矩阵直接乘到假设的实关系系数上。

### 7.1 N=12、p=13 的完整小证书

取 $(\ell,g)=(157,5),(313,10)$，得到

$$
H_{12,13}=\begin{pmatrix}11&0\\9&11\end{pmatrix},
\qquad \det H_{12,13}=4\pmod{13}\ne0.
$$

偶组合的两行都是 $(0,0)$。修正 $V$ 的检测矩阵是 $24H\bmod13$，同样非奇异。全部原始乘积残数保存在 JSON 中，可以不依赖高精度实数计算复核。

### 7.2 完成的 15 组检测

| N | p | 维数 | 检测矩阵行列式 mod p |
|---:|---:|---:|---:|
| 5 | 11 | 2 | 9 |
| 5 | 31 | 2 | 21 |
| 5 | 41 | 2 | 5 |
| 8 | 17 | 2 | 16 |
| 8 | 41 | 2 | 35 |
| 8 | 73 | 2 | 21 |
| 12 | 13 | 2 | 4 |
| 12 | 37 | 2 | 29 |
| 12 | 61 | 2 | 35 |
| 15 | 31 | 4 | 18 |
| 15 | 61 | 4 | 45 |
| 15 | 151 | 4 | 41 |
| 16 | 17 | 4 | 3 |
| 16 | 97 | 4 | 46 |
| 16 | 113 | 4 | 45 |

总计 42 个分裂素数行、132 个坐标单位残数。独立重读程序还复核了 264 次逆特征恒等式、全部偶组合的显式幂根，以及 5 组余切代数秩。

## 8. 数值诊断与证据等级

`ASYMPTOTIC_DIAGNOSTICS.json` 对 $N=5,8,12,15,16$ 的全部本原目标，分别取前两个大于 $100N$ 的适合素数，共 28 组，使用 85 位 mpmath 计算实对数。它记录 $p^2$ 缩放后的余项与理论下一系数，以及再扣除该项后的 $p^4$ 缩放量。

例如 $N=12,a=1$，理论 $p^{-2}$ 系数约为 $-9.59692717816$；$p=1201,1213$ 时观察到的 $p^2$ 余项约为 $-9.59665337050,-9.59665876077$。这些是数值诊断，不是严格区间证书，更不是 regulator 非零性证明。

`verify.py` 不借用生成器的模秩或循环乘积函数，而是从磁盘重读数据，直接重算乘积、本原元阶数、模幂符号、整行列式和奇表示。其“ALL EXACT CHECKS PASSED”只覆盖这些有限精确断言；不表示外部数学审稿。

## 9. 完成接口的准确表述

已经建立了一条有效的算术链：

本原整 Bloch 类 → 显式奇循环单位 → 几乎所有适合素数上的模幂满维 → 可复核的有限域检测。

也建立了标准代表与真实周期之间的定量联系：第四、五节的实对数渐近。

但这两条链目前没有形成矛盾。假设一个非零有理实关系，所得对象是标准的非幂 S-单位序列，在一个实嵌入上趋于一个明确的非 1 正实数。本文没有一个定理禁止这种现象。

因此不能写成已经完成的论证是：

“实关系为零 → Bloch 类为零”，或“实关系为零 → 模 p regulator 为零”。

前者就是指定 regulator 的单射性；后者结合第三节会证明原猜想，但其关键蕴含未获证明。下一项真正新增的定理必须约束这个固定 q、特定标准代表的全嵌入高度或与有限处的相容性，不能只重新陈述模幂单射或再证明总 regulator 非退化。

## 10. 来源、版本与使用范围

[S0] 仓库 `proffitteoy/Lobachevsky`，提交 `8360441f1ffcb57246ed3be1d27e77eb0335d445`。读取 README、AGENT、docs/problem.md、docs/research-status.md、docs/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md。用于固定原问题、证据等级及已有全圆分评价矩阵。

https://github.com/proffitteoy/Lobachevsky/tree/8360441f1ffcb57246ed3be1d27e77eb0335d445

[S1] Frank Calegari, Stavros Garoufalidis, Don Zagier, *Bloch groups, algebraic K-theory, units, and Nahm's conjecture*, arXiv:1712.04887v3, 2021-04-06。核对 Theorem 1.2、Remark 1.4、公式 (7)–(8)、§1.2，打印页 3–4，并检查后续构造说明。本报告没有把该文的 Nahm 模性定理用于当前周期的独立性。

https://arxiv.org/abs/1712.04887

[S2] NIST DLMF §25.11，Hurwitz zeta：有限移位关系、25.11.9 Fourier 公式，以及 §25.11(xii) 参数渐近。本文给出所需奇点修正的具体推导。

https://dlmf.nist.gov/25.11

[S3] NIST DLMF §25.15，特别是 25.15.9，非主特征的 $L(1,\chi)\ne0$。仅用于第五节余切代数独立性的经典论证，不能把同一 Galois 步骤移植到未知周期。

https://dlmf.nist.gov/25.15

所有在线资料访问日期：2026-09-24。
