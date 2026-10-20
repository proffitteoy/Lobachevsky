# 完整奇素数尺度纤维：全部非主常数不等于 1

日期：2026-10-18。本文以配套的 route5-multisampling-fiber-constants.md 中已经推导的**实际共轭**分块公式为起点，给出一般参数的常数分类，并由此得到实际差值相对范数的非零首项。

## 1. 定理与范围

固定偶数 \(N\ge4\)、整数方向 \(0\ne q\)，置
\[
e_a=aq_a,\quad A_0=\operatorname{lcm}_{q_a\ne0}a,\quad
a_*=\max\{a:q_a\ne0\}.
\]
假设 \(a_*>1\)。取奇素数
\[
\boxed{\ell>4N^2,\qquad \ell\equiv1\pmod N.}
\tag{1.1}
\]
可以兼加其他多采样小标签所需的同余条件。固定 \(J\ge1\)，记
\[
D=\ell^{J+1},\qquad
C(X)=(X-1)\prod_{k=1}^{J}(\ell^{2k-1}X-1)
=\sum_{j=0}^{J+1}c_jX^j,
\]
\[
U_m=\prod_{j=0}^{J+1}\alpha_{\ell^jm}^{c_j},\qquad
E_D(m)=\mathbb Q(\zeta_{2NDm})^+,\quad
E_0(m)=\mathbb Q(\zeta_{2Nm})^+.
\]
令 \(m\) 为奇数，\(\gcd(m,\ell NA_0)=1\)，沿固定剩余类
\(m\equiv\mu\pmod{A_0D}\) 趋于无穷。
在 \(E_D(m)/E_0(m)\) 的主基准纤维中，实际标签是
\[
b_t=1+2Nm t,\qquad
t\in\mathcal T_\mu
=\{t\bmod D:\gcd(1+2N\mu t,D)=1\}.
\]
配套分块定理定义了精确常数 \(\kappa_t>0\)，使
\[
\log\sigma_{b_t}U_m
=-\frac{2Nm}{\pi}H_t\Xi_1+\log\kappa_t+O(m^{-1}).
\tag{1.2}
\]

**定理 1.1。** 在上述范围内，
\[
\boxed{\kappa_0=1,\qquad
\kappa_t\ne1\quad(t\in\mathcal T_\mu,\ t\ne0).}
\tag{1.3}
\]
结论不需要假设 \(\Xi_1=0\)。它分类的是 (1.2) 中精确中心化常数；只有在体积项为零时，这些常数才是实际 \(U_m\) 共轭的极限。

若 \(a_*=1\)，方向只有 \(q_1\)。在 \(0<\theta<\pi/2\) 内 \(\Lambda(\theta)>0\)，故 \(q_1\Lambda(\pi/N)=0\) 已经不可能。可以直接由
\(\Lambda'(\theta)=-\log(2\sin\theta)\) 在 \(\pi/6\) 前后变号、以及
\(\Lambda(0)=\Lambda(\pi/2)=0\) 证明该正性。因此 \(a_*>1\) 覆盖了任何尚待反证的非零关系方向。

## 2. 有效相位导子的精确归并

单层先取 \(d=\ell^k\)、一个非零相位标签 \(t\)。设
\[
g=\gcd(d,t),\qquad v=d/g,\qquad t'=t/g,\qquad m'=gm.
\]
在分块公式中，奇数指标可写成
\[
u=2r-1=u_0+2vh,\quad 0\le h<g,\qquad
\tau_r=\frac{h+u_0/(2v)}g.
\]
由于相位仅取决于 \(u\bmod v\)，把长度 \(m\) 的求和与 \(h\) 合并，就得到长度 \(m'=gm\)、有效相位导子 \(v\)、标签 \(t'\) 的同一个正弦乘积。
因此不仅主项，而是精确常数本身满足
\[
\boxed{K_{d,t;1}(m)=K_{v,t';1}(gm).}
\tag{2.1}
\]
这里 \(K=\log k\) 采用配套报告的记号。
当 \(d\mid t\) 时，原共轭在该层就是主嵌入；因为 \(a/N<1/2\)，其内部根为空，常数为 \(1\)。

对固定非主 \(t\bmod D\)，令 \(\nu=v_\ell(t)<J+1\)。最高层的有效相位导子为
\[
v=\ell^{J+1-\nu}.
\tag{2.2}
\]
所有较低层的有效导子严格小于 \(v\)，或者常数为 \(1\)。这将允许用一个**本原**字符将最高层隔离。

## 3. 内部常数化为截断的加号圆分弦乘积

现在令 \(d=\ell^k\)、\(\ell\nmid t\)，并固定一个支持指标 \(a\)。
因为 \(a/N<1/2\)，内部根按相位离下一个整数的距离编号，恰为
\[
1\le h\le H_a,\qquad H_a=\left\lfloor\frac{ad}{N}\right\rfloor,
\qquad \rho_h=\frac{Nh}{ad}.
\tag{3.1}
\]
令 \(u_h\) 为区间 \(1\le u<2d\) 中唯一的奇数，满足
\[
at u_h\equiv-h\pmod d,\qquad \tau_h=u_h/(2d).
\]
则内部根贡献的实际弦为
\[
\left|2\sin\pi(\tau_h-m\rho_h)\right|
=\left|2\sin\frac{\pi(au_h-2mNh)}{2ad}\right|.
\]
因为 \(au_h-2mNh\) 为奇数，存在 \(\gamma\in(\mathbb Z/ad\mathbb Z)^\times\)，使
\[
\boxed{
\left|2\sin\pi(\tau_h-m\rho_h)\right|
=\left|1+\zeta_{ad}^{\gamma h}\right|.
}
\tag{3.2}
\]
其两个 CRT 分量明确为
\[
\gamma\equiv-\frac{1+2Nmt}{2t}\pmod d,\qquad
\gamma\equiv-mN\pmod a.
\tag{3.3}
\]
第一分量为单位是合法嵌入条件，第二分量为单位来自
\(\gcd(m,Na)=1\)。式 (3.2) 对有效参数 \((d,t,m)=(v,t',gm)\) 同样成立。

所以每个指标 \(a\) 的内部对数常数精确等于
\[
2e_a\sum_{h=1}^{H_a}\log|1+\zeta_{ad}^{\gamma h}|.
\tag{3.4}
\]
没有连续近似或未确定的相位。

端点常数则属于不同的域。将配套报告中
\[
2e_a\sum_{R_r\ne0}B_1(\tau_r)
\log\left|\frac{\sin\pi(\omega_r+a/N)}{\sin\pi\omega_r}\right|
\]
乘以 \(d\)，即可通过平方化写成 \(\mathbb Q(\zeta_{Nd})^+\) 中弦的整数幂乘积的对数。分母的对数也由 \(r\leftrightarrow d+1-r\) 成对消失。
因此端点部分的域包含 \(N,d\)，**不需要添入 \(a\)**。
内部部分则可能具有完整导子 \(ad\)。

## 4. 一个本原字符的存在引理

**引理 4.1。** 设 \(a\) 为奇数、\(1<a<N/2\)、\(\gcd(a,N)=1\)，
\(\ell>4N^2\) 为素数，\(d=\ell^k\)，\(k\ge1\)。
则存在导子恰为 \(ad\) 的本原偶字符 \(\chi\)，满足
\[
\boxed{\chi(2)\ne1,\qquad
\sum_{h=1}^{\lfloor ad/N\rfloor}\chi(h)\ne0.}
\tag{4.1}
\]

**证明。** 先任选一个导子恰为 \(a\) 的本原字符 \(\chi_a\)，不要求它为偶字符。每个奇数 \(a>1\) 都允许这样选择：在各奇素数幂上取单位群的本原生成字符，再作 CRT 乘积。
例如 \(a=3\) 时取的是奇字符；以下步骤会为它配上另一个奇字符。

置 \(H=\lfloor ad/N\rfloor<d/2\)。在 \(G=(\mathbb Z/d\mathbb Z)^\times\) 上定义
\[
F(x)=
\begin{cases}
\chi_a(h),&x=h,\quad1\le h\le H,\\
\chi_a(-1)\chi_a(h),&x=-h,\quad1\le h\le H,\\
0,&\text{其他情形},
\end{cases}
\]
其中只有属于 \(G\) 的整数才产生取值。两段支撑不相交。
再令
\[
\mathcal D(x)=F(2x)-\chi_a(2)F(x).
\tag{4.2}
\]
因为 \(H\ge2\)，有 \(\mathcal D(1)=0\)。

考察整数区间
\[
I=\left(H/2,\,
\min\{H,(d-H-1)/2\}\right].
\]
由 \(a\le N/2-1\) 与 \(H\ge ad/N-1\) 得到
\[
|I|\ge\frac{d}{2N}-\frac12.
\tag{4.3}
\]
置 \(r=\ell^{k-1}\)。因 \(\ell>4N^2\)，区间 \(I\) 中
\(j\equiv1\pmod r\) 的整数包含至少 \(a\) 个连续的相应参数值。
又 \(\gcd(a,r)=1\)，故可以选择其中一个满足 \(j\equiv1\pmod a\)。
若 \(k\ge2\)，此时 \(j\equiv1\pmod\ell\)；若 \(k=1\)，则
\(0<j<d\)，也自动与 \(d=\ell\) 互素。
于是 \(F(j)=1\)，但 \(2j\) 落在两段支撑之外，所以
\[
\mathcal D(j)=-\chi_a(2)\ne0.
\tag{4.4}
\]

当 \(k\ge2\)，点 \(1,j\) 属于约化
\(G\longrightarrow(\mathbb Z/\ell^{k-1}\mathbb Z)^\times\)
的同一个纤维，而 \(\mathcal D\) 在两点不同。因此 \(\mathcal D\) 不可能完全由模 \(\ell^{k-1}\) 的字符构成；它至少有一个导子恰为 \(d\) 的本原 Fourier 分量。
当 \(k=1\)，(4.4) 表明 \(\mathcal D\) 不恒定，所以至少有一个非主字符分量，而非主模 \(\ell\) 字符都是本原的。

于是存在本原模 \(d\) 字符 \(\psi\)，使
\[
0\ne\sum_{x\in G}\psi(x)\mathcal D(x)
=\{\psi(2)^{-1}-\chi_a(2)\}
\sum_{x\in G}\psi(x)F(x).
\tag{4.5}
\]
由于 \(F(-x)=\chi_a(-1)F(x)\)，非零性强制
\(\psi(-1)=\chi_a(-1)\)。
定义 \(\chi=\chi_a\psi\)，则它是导子 \(ad\) 的本原偶字符，而且
\[
\sum_{x\in G}\psi(x)F(x)
=2\sum_{h=1}^{H}\chi(h)\ne0.
\]
式 (4.5) 的另一个非零因子给出
\(\chi_a(2)\psi(2)=\chi(2)\ne1\)。证毕。

注意：引理没有假设 \(a\) 本身支持本原偶字符，也没有把“最大的支持下标”直接当成偶字符导子。

## 5. 圆分对数的本原 Fourier 分量

对导子 \(f>1\) 的本原偶字符 \(\chi\)，令
\[
\mathscr L_\chi
=\sum_{u\in(\mathbb Z/f\mathbb Z)^\times}
\overline{\chi(u)}\log|1-\zeta_f^u|.
\]
由 Abel 正则化的 Fourier 级数
\(\log|1-re^{i\theta}|=-\sum_{n\ge1}r^n\cos(n\theta)/n\)
和本原 Gauss 和公式，
\[
\mathscr L_\chi=-\tau(\overline\chi)L(1,\chi)\ne0.
\tag{5.1}
\]
这里使用的是经典 Dirichlet 非消失定理 \(L(1,\chi)\ne0\)，不是任何 Lobachevsky 线性无关性假设。可核查
[NIST DLMF 25.15.9](https://dlmf.nist.gov/25.15.E9)。

若 \(w\) 与 \(f\) 互素，换元给出
\[
\sum_u\overline{\chi(u)}
\log|1+\zeta_f^{uw}|
=\chi(w)\{\chi(2)-1\}\mathscr L_\chi,
\tag{5.2}
\]
因为 \(1+z=(1-z^2)/(1-z)\)。
若 \(w\) 与 \(f\) 不互素，左侧为零：该对数函数从真因子导子的圆分域诱导，而 \(\chi\) 本原。
因此对任意单位 \(\gamma\bmod f\)，
\[
\boxed{
\sum_u\overline{\chi(u)}
\sum_{h=1}^{H}\log|1+\zeta_f^{u\gamma h}|
=\chi(\gamma)\{\chi(2)-1\}\mathscr L_\chi
\sum_{h=1}^{H}\chi(h).
}
\tag{5.3}
\]
引理 4.1 保证此值非零。

## 6. 隔离最高层、最大支持下标

固定一个非主合法 \(t\)，令 \(v=\ell^{J+1-v_\ell(t)}\)，并取
\(a=a_*>1\)。对 (3.4) 的最高有效层应用引理 4.1，得到本原偶字符
\[
\operatorname{cond}\chi=av.
\]
将 \(\kappa_t\) 升到 \(D=\ell^{J+1}\) 次幂，所有端点有理指数都变为整数。故
\[
\kappa_t^D\in\mathbb Q(\zeta_{NA_0v})^+.
\]
在这个域的完整 Galois 群上作 \(\chi\) 的对数 Fourier 投影。

所有端点部分都消失，因为它们在导子 \(Nv'\) 的域中，
\(v'\mid v\)，而 \(\gcd(a,N)=1,\ a>1\)，所以本原导子 \(av\)
不可能从 \(Nv'\) 诱导。
所有较低尺度的内部部分也消失，因为其 \(\ell\) 导子严格小于 \(v\)。
最高尺度中 \(a'<a\) 的其他支持部分同样消失，因为
\[
av\nmid a'v
\quad\text{等价于}\quad a\nmid a',
\]
而正整数 \(a'<a\) 不可能被 \(a\) 除尽。这里**不需要**各个支持下标两两互素。

使用完整复圆分 Galois 群计算（被投影的元素本来为实，且字符为偶），剩下的最高层、下标 \(a\) 的分量是 (5.3) 的非零值乘以
\[
2D\,e_a\,c_{J+1}
\frac{\varphi(NA_0v)}{\varphi(av)}.
\]
所有因子均非零：
\(e_a=aq_a\ne0\)，且 \(c_{J+1}=\ell^{J^2}\ne0\)。
因此 \(\kappa_t^D\) 的某个对数 Fourier 分量非零，所以
\(\kappa_t^D\ne1\)，继而 \(\kappa_t\ne1\)。
主标签 \(t=0\) 的常数为 \(1\)，定理 1.1 得证。

## 7. 真实差值相对范数的精确首项

现在加入原关系 \(\Xi_1=0\)。配套多采样非零定理给出
\[
U_m-1\sim Fm^{-s},\qquad s=2J+1,\quad F\ne0.
\]
定理 1.1 保证其余每一个实际差值共轭都趋于非零常数。
所以令 \(h=[E_D(m):E_0(m)]=(\ell-1)\ell^J\)，有
\[
\boxed{
N_{E_D(m)/E_0(m)}\!\left(\frac{U_m-1}{\ell}\right)
\sim
\frac{F}{\ell^h}
\prod_{\substack{t\in\mathcal T_\mu\\t\ne0}}(\kappa_t-1)\,
m^{-2J-1}.
}
\tag{7.1}
\]
这是实际差值的相对范数，左侧是 \(E_0(m)\) 中的非零代数整数，右侧首项系数非零。

还可以使用已经审查通过的同域平方根 \(V_m\)，其中
\(V_m^2=U_m\)、主嵌入 \(V_m>0\)、\((V_m-1)/\ell\) 为代数整数。
固定剩余类后，每个实际符号稳定，记
\[
\lambda_t=\lim\sigma_{b_t}V_m
=\eta_t\sqrt{\kappa_t},\qquad \eta_t\in\{1,-1\}.
\]
这里不将根的其他共轭默认成正数。由 \(\kappa_t\ne1\)，自动有
\(\lambda_t\ne1\) 对全部非主标签成立；主标签 \(\lambda_0=1\)。
于是
\[
\boxed{
N_{E_D(m)/E_0(m)}\!\left(\frac{V_m-1}{\ell}\right)
\sim
\frac{F}{2\ell^h}
\prod_{\substack{t\in\mathcal T_\mu\\t\ne0}}(\lambda_t-1)\,
m^{-2J-1}.
}
\tag{7.2}
\]
混合符号被保留在首项乘积中。

## 8. 这一分类实际解决与尚未解决的部分

对固定 \(N,q,\ell,J,\mu\)，主基准纤维只有一个差值因子趋于零，其阶精确为 \(2J+1\)；其余因子均趋于非零代数常数。因而先取相对范数，确实把辅助整数降到导子没有 \(\ell^{J+1}\) 的 \(E_0(m)\)，同时完整保留该小量阶。

定理也限定了一个可能的额外收益：在这里的足够大奇素数尺度子族中，不能把非主纤维当作许多额外的趋零因子。实际剩余问题是 \(E_0(m)\) 其余嵌入的净乘积，以及在改变 \(\ell,J\) 时上述非零首项乘积与余项的统一费用。本文尚未给出让最终整数范数小于 \(1\) 的全局上界。

