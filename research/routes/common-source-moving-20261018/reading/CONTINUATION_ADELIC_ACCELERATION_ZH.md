# 路线七续推：实际 moving Hankel 的全处费用、逆周期截断与多零点留数

> 阅读维护：2026-10-20。来源：[逐字节原件](../CONTINUATION_ADELIC_ACCELERATION_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。

本稿继续使用原一般 N 共同源。第 13—15 节给出本轮的主要推进：通过有理 Gauss–Padé 逆周期、完整目标包留数消去和正 Jacobi resolvent，得到覆盖全部 N 的实际一重 LCM moving Hankel、合法有符号围道以及没有二次 moving 权重费用的全局表示；同一个非零对象的完整整数范数门槛也已明确写出。

前十二节提供所需算术与解析审计：任意不同 dilation 的三 LCM 前缀分母的精确一阶范数增长、阶数 O(p) 的实际非零 Hankel、普通 nome 的自然边界，以及 Taylor 逆周期截断的真实二次费用。它们与有理 Padé 构造使用同一共同源，所有限制均注明适用对象。

这些定理尚未给出 Milnor B 的最终反证。尤其，共形导数 R_M 不能直接当作 x 或 q Taylor 级数的欧氏收敛半径。本稿明确保留这一全局分析要求。

## 1. 原对象与记号

固定 N≥3、非零原整数关系方向 c。令

$$
K=\mathbb Q(\zeta_N+\zeta_N^{-1}),\qquad
U(m)=\sum_{a\in I_N}c_a
\frac{\zeta_N^{am}-\zeta_N^{-am}}{\zeta_N-\zeta_N^{-1}},
\qquad m_*=\min\{m\ge1:U(m)\ne0\}.
$$


已有 1≤m_*≤φ(N)/2≤(N−1)/2。令

$$
g(q)=\sum_{m\ge1}\frac{U(m)q^m}{m^2(1+q^m)},\quad
x=\lambda(2\tau)/16,\quad F=\vartheta_3(2\tau)^2,\quad D_q=q\frac d{dq}.
$$


固定任意不同正整数

$$
d_1<d_2<\cdots<d_r,\qquad r\ge2,
\quad D_0=\operatorname{lcm}(d_1,\ldots,d_r),
\quad t_j=m_*d_j,\quad A=\sum_jt_j,\quad T=t_1+t_2.
$$


定义未除去首系数的实际对象

$$
B_r(x)=F^{-r(r-2)}
\det\bigl(D_q^i g(q^{d_j})\bigr)_{0\le i<r,\ 1\le j\le r}
=\sum_{n\ge0}b_nx^n.
$$


记 ℓ_n=lcm(1,…,n)、ℓ_0=1。全部源和行列式系数均在同一个 K 内。

## 2. 第一非零指标可以改进全部好素数的 cutoff

### 引理 2.1：Frobenius 保持 U 的零指标

若 (a,N)=1，则

$$
U(am)=\alpha_a\sigma_a(U(m)),\qquad
\alpha_a=\frac{\zeta_N^a-\zeta_N^{-a}}{\zeta_N-\zeta_N^{-1}}
\in\mathcal O_K^\times.
$$


这里 σ_a 是实圆分域的相应自同构。公式由定义逐项得到。α_a 是代数整数，其范数是分子、分母共轭乘积的比，绝对值为 1，因此为单位；也可以使用 a 模 N 的逆元显式写出整数逆元。

所以 U(am)=0 当且仅当 U(m)=0。特别，对于 p∤N 和任意 v≥1，若 p^v|m 且 U(m)≠0，则

$$
m\ge m_*p^v.
$$


这一步允许将原来的 cutoff n/d 改成 n/(m_*d)。

### 定理 2.2：改进的三 LCM 全素数上界

设

$$
C_{N,m_*}=\prod_{p\mid N}p^{3\lceil\log_p m_*\rceil}.
$$


则对于全部 n≥0，

$$
\boxed{
C_{N,m_*}\,
\ell_{\lfloor n/t_1\rfloor}^{\,2}
\ell_{\lfloor n/T\rfloor}
b_n\in\mathcal O_K.
}
$$


常数与 n 无关；当 m_*=1 时它等于 1。无需 d_j 构成几何级数。

**证明。** 先在 q 坐标展开行列式。每列取一个 Lambert 项，其频率为 ν_j=d_jm_jk_j，分母为 m_j²，行列式分子为 Vandermonde ∏_{i<j}(ν_j−ν_i)。固定素数幂 p^v，令 h_v 为满足 p^v|m_j 的列数。Vandermonde 至少支付 binom(h_v,2) 个 p 层，故净费用满足

$$
2h_v-\binom{h_v}{2}
\le 2\mathbf1_{h_v\ge1}+\mathbf1_{h_v\ge2}.
$$


当 p∤N，第一命中列至少消耗 t_1p^v 次数，两个不同命中列至少消耗 Tp^v 次数，故所列三个 LCM 支付全部费用。

当 p|N，原来的 d_1 与 d_1+d_2 cutoff 仍有效。两个 cutoff 相差固定倍数 m_*，其每个 LCM 的 p 赋值差不超过 ceil(log_p m_*)；三个因子由 C_{N,m_*} 支付。n<A 时 b_n=0，不存在零 cutoff 的问题。

F 的任意整数次幂、F^{-1} 以及 q(x) 都是整数单位或整数三角坐标变换，保持所列逐次数清分母。证毕。

同样的证明给单个 H_j=Fg(q^{d_j}) 的二重 LCM 改进，只需将固定坏素数常数中的 3 改成 2。

## 3. 完整求和后，这个前缀分母率仍然 sharp

### 定理 3.1：两处真实的素数极点首指标

对于全部充分大的素数 p，排除仅由固定数据决定的有限集合，在每个素理想 𝔭|p 都有以下结论。

1. 第一处满足 v_𝔭(b_n)≤−2 的指标为
   $a_p=A+(p-1)t_1$，并且 v_𝔭(b_{a_p})=−2。
2. 第一处满足 v_𝔭(b_n)≤−3 的指标为
   $b_p=A+(p-1)T$，并且 v_𝔭(b_{b_p})=−3。

固定的例外包括整除 N、m_*、D_0、各 t_j 与其差，以及 N_{K/Q}(U(m_*)) 的素数；另要求 p 充分大以排除相关窗口中的 p² 分母指标。

**证明。** 令

$$
u=\frac{U(m_*)}{m_*^2},\qquad
u_p=\frac{U(pm_*)}{m_*^2}.
$$


先考察 q 行列式。在次数小于 m_*d_1p² 的范围，m_j 至多含一个 p 因子。若某列含 p，其最小频率是 pt_j；不含 p 的列最小频率是 t_j。

要产生 p^{-2}，至少有一列含 p。最早可能性唯一地由第一列取频率 pt_1、其余列取 t_j 给出，总次数是 a_p。该项完整的 Vandermonde 计算给

$$
p^2[q^{a_p}]\det(D_q^ig(q^{d_j}))
\equiv
u_pu^{r-1}
\prod_{j=2}^rt_j
\prod_{2\le i<j\le r}(t_j-t_i)
\pmod{\mathfrak p}.
$$


这是非零元。更早次数没有 p^{-2} 项。

要产生 p^{-3}，至少有两列含 p。最早可能性唯一地由前两列取频率 pt_1、pt_2，其余列取 t_j 给出，总次数是 b_p。两列之间的 Vandermonde 因子恰贡献 p(t_2−t_1)。因此

$$
p^3[q^{b_p}]\det(D_q^ig(q^{d_j}))
\equiv
u_p^2u^{r-2}(t_2-t_1)
\prod_{j=3}^rt_j^2
\prod_{3\le i<j\le r}(t_j-t_i)
\pmod{\mathfrak p}.
$$


三个含 p 的列虽也可能留下三层分母，但其最早次数严格大于 b_p。只含一个 p 列的项乘 p³ 后为零；其余两列选择的最小总次数也更大。所以此处不存在完成求和后的相消。

α_p 是单位，且已排除 U(m_*) 范数的素因子，故 u、u_p 在全部 𝔭|p 上都是单位。上述两个首项同时在所有这些素理想非零。

乘以 F^{-r(r-2)} 及改用 q(x)，都是常数项或一次项为 1 的 p 整三角操作，因此分别保留第一处 p^{-2}、第一处 p^{-3} 的指标与模 𝔭 首项。证毕。

### 推论 3.2：完整前缀分母理想的精确增长

令

$$
\mathfrak D_n=\bigcap_{j=0}^n\mathfrak d(b_j),
\qquad
\delta=\frac2{t_1}+\frac1T.
$$


则

$$
\boxed{
\log N_{K/\mathbb Q}\mathfrak D_n
=[K:\mathbb Q]\,\delta n+o(n).
}
$$


这里 𝔡(b_j)={a∈O_K:ab_j∈O_K}；𝔇_n 是同时整化全部前缀系数的实际整数理想。

**证明。** 设 k=[K:Q]，θ(y)=Σ_{p≤y}log p、ψ(y)=Σ_{p^a≤y}log p。定理 2.2 给

$$
\log N\mathfrak D_n
\le k\{2\psi(n/t_1)+\psi(n/T)\}+O(1).
$$


定理 3.1 同时作用于每个 𝔭|p，给

$$
\log N\mathfrak D_n
\ge k\left\{
2\theta\left(\frac{n-A}{t_1}+1\right)
+\theta\left(\frac{n-A}{T}+1\right)
\right\}-O(1).
$$


所有充分大的 p 在 K 中不分歧，故其全部素理想贡献的剩余次数之和为 k。由素数定理 θ(y)∼ψ(y)∼y 得结论。

这一定理只断言完整 Taylor 前缀的共同分母。它没有把单个行列式的共同理想约消预先排除；determinant-specific 的算术抵扣仍可能存在。

## 4. 一个真正的 O(p) moving Hankel

### 定理 4.1

对充分大的好素数 p，置

$$
b_p=A+(p-1)T,\qquad s_p=b_p+1,
\qquad
\Delta_p=\det(b_{i+j})_{0\le i,j<s_p}\in K.
$$


则

$$
\boxed{
\Delta_p\ne0,\qquad
v_{\mathfrak p}(\Delta_p)=-3s_p
\quad(\mathfrak p\mid p).
}
$$


因而 N𝔡(Δ_p)≥p^{3ks_p}，k=[K:Q]。矩阵阶数满足 s_p=Tp+O(1)，已经是线性素数阶；没有改变或归一化实际辅助数。

**证明。** 取 p 足够大，使 2b_p<t_1p²。对于 n≤2b_p，前述 Vandermonde 层数估计表明 p³b_n 在所有 𝔭|p 上整。定理 3.1 表明其模 𝔭 级数的第一非零系数恰在 b_p，记为 β_p。

所以矩阵 (p³b_{i+j}) 在 i+j<b_p 的区域全部为零，在反对角线上全部等于 β_p。反转列序后为三角矩阵，因此

$$
p^{3s_p}\Delta_p
\equiv(-1)^{s_p(s_p-1)/2}\beta_p^{s_p}\ne0
\pmod{\mathfrak p}.
$$


这既证明实际非零，也确定声明的局部赋值。证毕。

局部结论自身只提供 O(s_p log s_p) 的范数费用下界；不能把它当作完整有限处费用或二次负预算。其用途是消除“辅助数也许恒为零”这一问题，使后续分析必须针对同一个 Δ_p。

## 5. 同 level 的全部除子没有改变基本尺度竞争

令 D_0=lcm(d_j)。由于 d_j|D_0，所有共同源可放到 M=lcm(4,2ND_0) 上。

### 5.1 对 dilation 集合的精确比较

将互补除子 D_0/d_j 从小到大排列。r 个不同正整数的最大值至少为 r，第二大值至少为 r−1，因此

$$
d_1\le D_0/r,\qquad d_2\le D_0/(r-1),
$$


进而

$$
\boxed{
\delta\ge
\frac1{m_*D_0}
\left(2r+\frac{r(r-1)}{2r-1}\right).
}
$$


当 1,…,r 都整除 D_0，选择最大的 r 个除子，即 d_j 为 D_0,D_0/2,…,D_0/r 的升序排列，达到这个组合下界。

如果选择全部 d|D_0，那么 d_1=1，d_2 是 D_0 的最小素因子，所以完整前缀分母率至少为 2/m_*；增加除子数并不会使该率趋零。选择接近 D_0 的大除子能把率降为 O(r/(m_*D_0))，同时共同等级仍为 O(ND_0)。

### 5.2 与指定公共圆盘的严格比较

已证明的公共圆盘满足

$$
\log R_M<120/M^2\le30/(N^2D_0^2).
$$


由于 r≥2、D_0≥2、m_*≤(N−1)/2，得到两个对全部 N 有效的严格比较：

$$
\boxed{
\log R_M<\delta,\qquad
\log R_M<\frac2{m_*D_0}.
}
$$


第二个不等式甚至有统一裕度：右、左之比的估计给
log R_M<(5/6)·2/(m_*D_0)。第一条由 δ≥5/(2m_*D_0) 得出。

这些比较只关于共同曲面的共形导数。它们没有将 R_M 当作 Taylor 系数的普通收敛半径，因而本节未从中直接推出 Δ_p 的 Cauchy 衰减。

### 5.3 对指定两列纯 LCM 基的一般预算排除

设一个已核准的独立微分基有 m 行，其中 m−t 行整系数，余下 t≥1 行所指定类型的前两列均不小于 a=1/(m_*D_0)。假设仍使用上述公共圆盘及其逐嵌入缩圆。

纯 LCM 费用的单调性及 capped 两列公式给

$$
\tau\ge2a\left(1-\left(\frac{m-t}{m}\right)^2\right).
$$


在候选获胜条件 S>τ≥0 下，同图整系数子空间给 E≥(m−t)S。若完整判据 m(S−τ)>E 成立，则

$$
tS>m\tau\ge 2at\left(2-\frac tm\right),
\qquad S>2a.
$$


但 S≤log R_M<2a，矛盾。因此，这个明确定义的基与两列类型方案无法获胜。

该引理适用于由整源行、H_j、θH_j 与二次 Wronskian 行构成的指定环境阵列，只要相应独立性和逐嵌入域已另行核准。若实际子模有通过新相消得到的更低分母基，则不在本引理的排除范围内。

例如，若完整环境阵列具有 ν 个整行、总行数 m=ν binom(r+2,2)，则

$$
\tau\ge\frac2{m_*D_0}\left(1-\binom{r+2}{2}^{-2}\right)
\ge\frac{35}{18m_*D_0}.
$$


此时 log R_M<(6/7)τ，连 S>τ 也不能满足。这里将环境阵列作为明确的输入条件，没有将环境的失败自动推广到所有可能的实际最小基。

## 6. 普通 nome 的单位圆自然边界

下面的结论完全不使用 ξ_U≠0，因此在假设原关系 ξ_U=0 时仍然有效。

### 定理 6.1

设 U 为任意非零有界奇 P 周期复序列。则

$$
g_U(q)=\sum_{m\ge1}\frac{U(m)q^m}{m^2(1+q^m)}
$$


在 |q|<1 全纯，且单位圆是它的自然边界。

**证明第一步：总有一个非零径向极点系数。** 定义周期序列

$$
A(c)=\sum_{\substack{k\ge1\\2\nmid k}}\frac{U(ck)}{k^3}.
$$


在有限维 P 周期序列空间上，令 T_kU(c)=U(ck)，则 ||T_k||_∞≤1，而且

$$
A=(I+R)U,\qquad
\|R\|\le\sum_{\substack{k\ge3\\2\nmid k}}k^{-3}<\sum_{k\ge3}k^{-3}<1.
$$


所以 I+R 可逆。U≠0 蕴含存在 c_0≥1 使 A(c_0)≠0。

**第二步：原始偶阶根上的真实极点。** 令 ζ 为任意原始 2c 次根，q=ζe^{-t}、t>0。恰在 m≡c mod 2c 时 ζ^m=−1。这些项满足

$$
\frac{q^m}{1+q^m}=-\frac1{e^{mt}-1},
\qquad \frac{t}{e^{mt}-1}\le\frac1m.
$$


支配收敛给它们对 t g_U 的极限为 −A(c)/c³。其余有限种根单位相位一致远离分母零点，贡献为 O(t)。因此

$$
\boxed{
\lim_{t\downarrow0}t,g_U(\zeta e^{-t})=-A(c)/c^3.
}
$$


当 A(c)≠0 时，这是一个实际非零径向极点。

**第三步：这些极点稠密，不需使用素数分布。** 取

$$
c_j=c_0(P+1)^j.
$$


因为 c_j≡c_0 mod P，A(c_j)=A(c_0)≠0。所有 2c_j 的素因子来自一个固定有限集合。令 R_0 是这些素因子的乘积，取 a≡1 mod R_0 即保证 gcd(a,2c_j)=1。这样的分数 a/(2c_j) 间距为 R_0/(2c_j)→0。

所以具有非零径向极点的原始 2c_j 次根在单位圆上稠密。任何跨越单位圆一点的解析延拓邻域都会包含这些极点，与全纯性矛盾。证毕。

### 推论 6.2：有限 dilation 消去仍有自然边界

任取有限个不同正整数 d_j 与常数 λ_j，不全为零。其线性组合可精确重写为

$$
\sum_j\lambda_jg_U(q^{d_j})=g_V(q),
\qquad
V(m)=\sum_{d_j\mid m}\lambda_jd_j^2U(m/d_j).
$$


V 是奇的 P·lcm(d_j) 周期序列。取 λ_j≠0 的最小 d_j，则最早 q 项不可能被其余 dilation 相消，故 V≠0。因此该组合仍有单位圆自然边界。

这覆盖 g(q^{d_j})−g(q^{d_1})、有限尖点 completion 算子，以及任何有限的同源常数系数组合。它不排除在模曲面上通过真实 cusp 参数获得单值延拓；它排除的是把这种延拓直接解释为普通 q 收敛圆扩大。

非线性的 B_r 不由推论 6.2 自动覆盖。对它的移动 Hankel，仍须另证与相应曲面相容的全局积分或能量估计。

## 7. 真实的 Hankel 轮廓公式与容量障碍

本节把三个量严格分开：R_M 是曲面上选定局部坐标的共形导数；φ_M(ρS¹) 的倒数像有平面对数容量；算术 holonomy 使用同一参数映射的 Haar 双重能量。只有后两者通过下述精确公式相关，不能将它们直接用 R_M 替代。

### 7.1 在自交图像上仍然合法的 Heine 公式

令 ψ:𝔻→X_M 是既定曲面的均匀化，φ=x∘ψ。λ 在上半平面不取 0，因此 x 在 X_M 内只有原点 cusp 这一个简单零；另一个填入 cusp 的值是 1/16。故 φ 也仅在 0 有简单零。

设 f(x)=Σa_nx^n 的原点 germ 拉回后在 X_M 上全纯。固定 0<ρ<1，使轮廓不经过临界点。沿参数圆 z=ρe^{it}，定义有限复测度

$$
d\mu_\rho(z)=\frac{f(\phi(z))}{2\pi i}\frac{\phi'(z)}{\phi(z)}\,dz,
\qquad w(z)=\frac1{\phi(z)}.
$$


不同分支经过同一点时，权重按参数计入。由于 φ 只有一个简单零，留数定理严格给

$$
a_n=\oint_{|z|=\rho}w(z)^n\,d\mu_\rho(z).
$$


从行列式多线性直接展开得 Heine 恒等式

$$
\boxed{
\det(a_{i+j})_{0\le i,j<s}
=\frac1{s!}
\oint\cdots\oint
\prod_{i<j}(w_i-w_j)^2
\prod_{i=1}^s d\mu_\rho(z_i).
}
$$


自交图像不影响这个恒等式；必要条件是函数在曲面上单值且唯一被围住的 x 零点是原点。对关系下的 B_r，这些条件已经成立。

令

$$
K_\rho=\{1/\phi(\rho e^{it}):0\le t\le2\pi\}.
$$


固定函数与固定轮廓时，复测度总变差为一个与 s 无关的常数。由 transfinite diameter 的定义，得到

$$
\boxed{
\limsup_{s\to\infty}\frac1{s^2}
\log\left|\det(a_{i+j})_{0\le i,j<s}\right|
\le\log\operatorname{cap}(K_\rho).
}
$$


本稿的 Δ_p 正是固定 B_r 的这个首 Hankel 序列在 s=s_p 的子列，因此公式可以用于它。若同时令 r、d_j、函数或 Hankel 起始 shift 随 s 变化，则测度总变差或 w 的额外幂都可能产生二次费用，必须重新记账。

### 7.2 同一曲面上存在非有理的整数代数函数

令 e=M/4≥2，定义

$$
y(\tau)=\frac{F(e\tau)}{F(\tau)}.
$$


F(eτ) 和 F(τ) 在 Γ_0(M) 上具有相同权一字符，因此 y 是 Γ_0(M) 不变的代数模函数。原点展开属于 Z[[q]]，因为 F(q^e) 与 F(q)^{-1} 都整；改用整数 q(x) 后仍属于 Z[[x]]。

在 H 中 F 无零点，故 y 全纯。两个填入 cusp 处分别取 1 与 1/e。具体地，τ=−1/z、u=e^{2πiz/M} 时 theta 变换给

$$
y(-1/z)
=\frac1e\frac{\vartheta_3(z/(2e))^2}{\vartheta_3(z/2)^2}
=\frac1e+\frac4e u+O(u^2),
\qquad
x-\frac1{16}=-u^e+O(u^{2e}).
$$


因此 1,y,…,y^{e−1} 在 C(x) 上独立。一个直接证明是改用 (y−1/e)^j：其局部首赋值为 j，各有理函数系数在 u 中的赋值是 e 的倍数；j=0,…,e−1 的最低赋值不能相消。特别，y 不是有理函数。

这族函数不需要属于原共同源的微分模。它们是同一曲面上无条件存在的整系数解析函数，足以检验共同轮廓的容量。

### 7.3 任意可用轮廓的倒数像容量至少为 1

**定理。** 对任意上述合法闭轮廓 Γ⊂X_M，只围住原点简单零，令 K={1/x(P):P∈Γ}，则

$$
\boxed{\operatorname{cap}(K)\ge1.}
$$


**证明。** 将 7.1 节的公式用于 y。它的每个 Taylor 系数是整数，所以每个首 Hankel 行列式也是整数。若 cap(K)<1，Heine 上界使这些整数行列式对所有充分大的阶数绝对值小于 1，因而最终全为零。

Kronecker 的 Hankel 有理性准则断言：首 Hankel 行列式最终全为零当且仅当生成级数有理。为了明确无限量词，这里简述充分性证明。若 H_r 是最后一个可逆首 Hankel 块，用该块求出能匹配前 2r 项的 r 阶线性递推，生成一个有理序列。若原序列第一次偏离该递推发生在 2r+d，则对 H_{r+d+1} 作这条递推对应的列消去，剩余右下块在反对角线上全为该首次偏差、其前方全为零，故 H_{r+d+1} 的行列式非零，矛盾。若所有首块都为零，按第一非零系数的反对角线归纳可知原级数为零。

于是 y 必有理，与 7.2 节的局部分歧矛盾。证毕。

这一定理排除的是对该曲面使用整个轮廓绝对值与 Vandermonde 最大值来获得 cap(K)<1。它没有给实际 Δ_p 设下界；复测度中的相位相消仍可能使 Δ_p 比该绝对值上界小得多。

### 7.4 正共形收益时有更强的 Haar 能量下界

写

$$
S_\rho=\log(\rho R_M),\qquad
E_\rho=\iint\log|\phi(\rho z)-\phi(\rho w)|\,d\mu(z)d\mu(w),
$$


其中 μ 为单位圆的归一化 Haar 测度。φ 的唯一零点是原点，Jensen 公式给其圆周 log|φ| 平均为 S_ρ。因此 Haar 经 1/φ 推前后的能量恰为

$$
E_\rho-2S_\rho.
$$


容量能量变分原理给

$$
\log\operatorname{cap}(K_\rho)\ge E_\rho-2S_\rho.
$$


当 S_ρ>0，同图的 e 个独立整数代数函数 1,y,…,y^{e−1} 可应用零费用 holonomy 判据，得到 E_ρ≥eS_ρ，因而

$$
\boxed{
\log\operatorname{cap}(K_\rho)\ge(e-2)S_\rho.
}
$$


M>8 时右侧严格为正。由此可见，R_M>1 的指定局部增益没有转换成普通 Hankel 所需的倒数轮廓容量小于 1；同一曲面上的代数分歧需要支付额外全局能量。

要越过此处，必须使用实际相位相消、改变 Hankel/Padé 泛函，或证明 B_r 能下降到一个使上述 y 不再全局单值的更大函数专属域。单纯优化这张曲面内的绝对值围道不能越过容量界。

## 8. 实际核验和仍须闭合的量

`check_adelic_acceleration.py` 使用标准库 Fraction 与有限域消元，已经实际通过 7 组检查：普通与密集 dilation、同 level 除子、较大除子，以及 m_*=2、m_*=3 的周期样本。第一组还显式作 theta 坐标反演，直接验证 x 系数的实际 Hankel。

每组独立计算两处 p 负赋值首指标、首项 Vandermonde 同余、有限窗口三 LCM 清分母，并对整个 scaled Hankel 作有限域消元得到非零行列式。结果保存在 `ADELIC_ACCELERATION_CHECKS.json`。

这些有限检查没有代替本稿的全部素数及渐近证明。当前需要完成的同一对象任务是：对 Δ_p 或其经过精确记账的替代，证明原关系强制的合法全局小量，并将其与全部有限处的 determinant-specific 共同理想抵扣在同一无限素数子列合并。

仅改善 dilation 排列，或仅将前缀系数完整求和，不会减少定理 3.2 的一阶分母率。仅在普通 q 平面取消有限尖点，也不会扩大收敛圆。可继续争取的量必须是更大的合法公共曲面、新的低分母微分基，或实际 Hankel 的共同理想与复相位所提供的额外收益。

## 9. 引用与状态

- 共同源、圆盘及半径采用同目录 `GENERAL_N_SOURCE_ZH.md`、`GLOBAL_DISK_AND_WRONSKIAN_ZH.md` 与 `REPORT_ZH.md` 中已证明的对象。
- 纯 LCM 判据采用 Calegari–Dimitrov–Tang 原论文 Theorem 8.0.1 / Remark 8.0.6：<https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>。本稿只使用费用单调性、明确 capped 阵列及已经核准的同图整源基线。
- Heine 轮廓恒等式由行列式直接展开，Kronecker 准则的充分性证明已在 7.3 节给出。现代原始研究的精确表述见 Bell–Nguyen–Zannier, *D-finiteness, rationality, and height II*, Corollary 2.3：<https://arxiv.org/pdf/2205.02145>。该文 Theorem 2.6 的 Pólya 估计要求单叶平面域；本稿没有将这一假设未经说明地推广到多叶曲面。
- 原项目基线为 `proffitteoy/Lobachevsky` 的提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad`。

本稿没有完成 Milnor B，也没有声称路线七整体不可能。它把任意 dilation 的完整系数算术、一个真实线性素数阶 moving Hankel 和普通 nome 的全局边界同时确定下来。

## 10. 真正随阶数移动的逆周期截断

固定一个 dilation d，写 t=m_*d、H=Fg(q^d)，并令

$$
G(x)=\frac{H(x)}{F(x)}=g(q(x)^d),\qquad
a_L(x)=[F(x)^{-1}]_{\le L},\qquad f_L=a_LH.
$$


这里方括号表示 Taylor 截断。每个 a_L 都是整数多项式；在原关系假设 ξ=0 下，每个 f_L 都在同一 X_M 上全纯。这个对象随 L 改变，所以针对固定辅助函数的首个分母见证不能直接应用。

### 10.1 同一个实际 Hankel 与确实减少一层的导数窗口

由于 a_LF=1+O(x^{L+1})，

$$
f_L=G+O(x^{L+1+t}).
$$


特别，当 L≥2s−2 时，

$$
\boxed{
\det([x^{i+j}]f_L)_{0\le i,j<s}
=\det([x^{i+j}]G)_{0\le i,j<s}.
}
$$


这是 x-Hankel 的精确恒等式，不能改成 q-Hankel。原点的整数坐标变换虽然保持系数清分母，却一般不保持 Hankel 行列式。

单个 G 的全部系数由

$$
C^{(2)}_{N,m_*}\ell_{\lfloor n/t\rfloor}^{\,2},
\qquad
C^{(2)}_{N,m_*}=\prod_{p\mid N}p^{2\lceil\log_p m_*\rceil}
$$


逐次清分母，证明与定理 2.2 相同。对于充分大的好素数 p，p^{-2} 的第一处真实系数是 n=tp，且

$$
p^2[x^{tp}]G
\equiv\frac{U(pm_*)}{m_*^2}\pmod{\mathfrak p}
\quad(\mathfrak p\mid p).
$$


因此 s_p=tp+1 的实际首 Hankel 非零，且每个 𝔭|p 上赋值为 −2s_p。只需将其整个窗口乘 p²，再用第一非零系数的反对角线三角化；窗口 2tp<tp² 对 p>2 成立。

导数确有实质的有限窗口改善。令 θ=x d/dx，则

$$
(1-16x)\theta G=F^{-2}D_qg(q^d).
$$


右侧的整系数单位 F^{-2} 不改变 Lambert 导数的一重分母。故

$$
C^{(1)}_{N,m_*}\ell_{\lfloor n/t\rfloor}
[x^n]\bigl((1-16x)\theta G\bigr)\in\mathcal O_K.
$$


其第一处 p^{-1} 在 n=tp；相应阶数 tp+1 的首 Hankel 非零，全部 𝔭|p 上赋值为 −s_p。为了在共同叶上保持全纯，可以使用实际移动函数

$$
k_L=(1-16x)\theta(a_LH).
$$


在目标 cusp，x−1/16 的零阶为 e=M/4；对一个全纯 u 级数求 θ 导数至多引入 e−1 阶极点，前因子将它消去。因此 k_L 在 X_M 全纯，并在所需有限窗口与 (1−16x)θG 一致。

所以这个移动机制的分母收益是真的。接下来必须核算同一多项式 a_L 带来的全局增长。

### 10.2 逆周期系数的初等符号与指数率

写

$$
F(x)=\sum_{n\ge0}f_nx^n,\qquad
f_n=\binom{2n}{n}^{\!2},\qquad
F^{-1}=1-\sum_{n\ge1}b_nx^n.
$$


则 b_n 都是正整数，并且对 n≥2，

$$
\boxed{
\frac{16^{n-1}}{n(n-1)(2n-3)^2}
\le b_n\le16^n.
}
$$


特别 log b_n=n log16+O(log n)。

**证明。** 令 r_n=f_n/f_{n-1}=(4−2/n)^2，严格随 n 增加。乘法恒等式给

$$
f_n=\sum_{k=1}^{n}b_kf_{n-k}.
$$


b_1=4，而对 n≥2，

$$
b_n=
\sum_{k=1}^{n-1}b_k
\bigl(r_nf_{n-1-k}-f_{n-k}\bigr).
$$


括号是 (r_n−r_{n-k})f_{n-1-k}>0，故由归纳 b_n>0。又 b_n≤f_n≤16^n。只保留 k=1 项，并用

$$
r_n-r_{n-1}\ge\frac4{n(n-1)},\qquad
\binom{2m}{m}\ge\frac{4^m}{2m+1},
$$


得到所列下界。整性由 F∈1+xZ[[x]] 自动成立。证毕。

### 10.3 截断多项式的零点和实际平均增长

定义

$$
P_L(z)=a_L(z/16)
=1-\sum_{n=1}^{L}c_nz^n,\qquad c_n=b_n/16^n>0.
$$


有 Σ_{n≥1}c_n=1。事实上，F(r/16) 随 r↑1 发散：由
$\binom{2n}{n}/4^n\ge1/(2\sqrt n)$
可见其系数至少为 1/(4n)。因此 F(r/16)^{-1}→0，再对正系数应用单调收敛即可。

设 P_L 的 L 个零点为 ζ_{L,j}，按重数计。它们满足

$$
|\zeta_{L,j}|>1,\qquad
\sum_{j=1}^{L}\log|\zeta_{L,j}|=-\log c_L=O(\log L).
$$


第一式来自 |Σ_{n≤L}c_nz^n|<1（|z|≤1）；第二式来自常数项和首项之比。于是归一化零点计数测度趋于单位圆的 Haar 测度。

这里可以不援引零点分布定理。径向集中由上式直接得到。在 |z|<1 上，P_L 一致趋于非零函数 F(z/16)^{-1}，且取 log P_L(0)=0 后，

$$
\frac1L\log P_L(z)
=-\sum_{k\ge1}\frac{z^k}{k}
\left(\frac1L\sum_{j=1}^{L}\zeta_{L,j}^{-k}\right)
\longrightarrow0.
$$


所有非零 Fourier 矩因而趋于零；唯一具有这些矩的单位圆概率测度是 Haar 测度。

现在固定任意 0<ρ<1，令 φ=x∘ψ。则

$$
\boxed{
\lim_{L\to\infty}\frac1L
\int\log|a_L(\phi(\rho z))|\,d\mu(z)
=X_\rho:=
\int\log^+(16|\phi(\rho z)|)\,d\mu(z).
}
$$


为验证经过 log 奇点时的极限，将左侧写成首项加零点势的平均。解析参数曲线的对数势
$\int\log|16\phi(\rho z)-w|\,d\mu(z)$
连续：任一纤维在紧圆上只有有限个有限阶零点，局部 log 奇点可一致积分。它在 w→∞ 时等于 log|w|+o(1)，而上述零点总 log 半径为 O(log L)，所以逃向无穷远的零点不产生遗漏。最后使用

$$
\int\log|z-e^{i\theta}|\frac{d\theta}{2\pi}
=\log\max(1,|z|)
$$


即得结论。

### 10.4 完整绝对值 Heine 积分本身已有正二次率

这一步计算实际的多重积分，不预先将 Vandermonde 或函数替换成最大值。

固定 ρ。把 H 拉回参数圆，并记

$$
w(z)=\phi(\rho z)^{-1},\qquad
v(z)=H(\psi(\rho z))
\frac{\rho z\,\phi'(\rho z)}{\phi(\rho z)}.
$$


v 非恒零；其 log 绝对值可积。对 L=L_s≥2s−2，令

$$
J_{s,L}=\frac1{s!}\int\cdots\int
\prod_{i<j}|w_i-w_j|^2
\prod_{i=1}^{s}|a_L(\phi(\rho z_i))v(z_i)|
\prod_{i=1}^{s}d\mu(z_i).
$$


它是第 7.1 节针对同一个 f_L 的 Heine 积分取绝对值之后得到的量；实际非零 Hankel 的绝对值至多为 J_{s,L}。令

$$
S_\rho=\int\log|\phi(\rho z)|\,d\mu(z)
=\log(\rho R_M),\qquad
E_\rho=\iint\log|\phi(\rho z)-\phi(\rho w)|
\,d\mu(z)d\mu(w).
$$


对上述正多重积分应用 Jensen 不等式，精确得到

$$
\log J_{s,L}\ge-\log(s!)
+s(s-1)(E_\rho-2S_\rho)
+s\int\log|a_L(\phi(\rho z))|\,d\mu(z)
+s\int\log|v(z)|\,d\mu(z).
$$


最后两项不能按固定权重处理：其中 a_L 随 s 移动。由 10.3 节及 L_s≥2s−2，

$$
\liminf_{s\to\infty}s^{-2}\log J_{s,L_s}
\ge E_\rho-2S_\rho+2X_\rho.
$$


若 L_s/s 无上界，这一结论仍成立：X_ρ>0 时左侧相应项只会增大；X_ρ=0 时 Jensen 公式及 a_L(φ(0))=1 保证其 log 圆周平均非负。

另一次初等 Jensen 给 E_ρ≥S_ρ：固定 w 后，对 φ(ρz)−φ(ρw) 使用其原点值 −φ(ρw)，再对 w 积分。同时

$$
X_\rho\ge\max(0,\log16+S_\rho).
$$


于是对每张固定参数圆都有

$$
\boxed{
\liminf_{s\to\infty}s^{-2}\log J_{s,L_s}
\ge-\!S_\rho+2\max(0,\log16+S_\rho)
\ge\log16>0.
}
$$


这个结论甚至不依赖 S_ρ>0。它确定了一个具体边界：逆共同周期的高阶截断保留真实的系数消去和实际非零 Hankel，但在原共同圆盘上，任何将该 Heine 积分整体取绝对值的估计都不能给出所需小量。这里没有对 signed Hankel 作下界；其复相位若能产生二次量级的消去，仍需单独证明。

所有 a_L 都在 Z[x]，所以其整数系数和增长率在全部嵌入中相同。这里只对 ξ=0 保证全纯的指定嵌入证明共同叶积分；没有将原关系擅自传给其他嵌入。完整范数若要获胜，仍须逐一控制同一个 Hankel 的其余嵌入和真实分母理想。

## 11. 扩大共同叶之后，必须重新计算全部 x 零点的留数

### 11.1 加性共同周期分支的精确消去

设某条合法闭轮廓在其内围住有限个 x=0 点 P_j，局部阶数为正整数 w_j。假设原点分支为 H=Σh_nx^n，且每个新增点在相应局部 lift 上具有同源加性展开

$$
H_{P_j}(x)=H(x)+\beta_jF(x),\qquad
F(x)=\sum_{n\ge0}f_nx^n,\quad f_0=1,\quad h_0=0.
$$


这里 β_j 可以是任意实际复常数。用局部参数 u 写 x=u^{w_j}v(u)、v(0)≠0，则

$$
\operatorname{Res}_{P_j}
\frac{H\,dx}{x^{n+1}}
=w_j(h_n+\beta_jf_n).
$$


因此

$$
I_n:=\frac1{2\pi i}\oint\frac{H\,dx}{x^{n+1}}
=Wh_n+Bf_n,\qquad
W=\sum_jw_j>0,\quad B=\sum_jw_j\beta_j.
$$


由于 I_0=B，原点系数可以精确解出：

$$
\boxed{Wh_n=I_n-f_nI_0.}
$$


这没有使用 B 的代数性。关键限制是每个分支中 H 的系数都等于 +1；若返回包含非平凡字符，必须先算字符，不能沿用 W>0。

同一 s 阶实际行列式为

$$
\det(h_{i+j})_{0\le i,j<s}
=W^{-s}\det\bigl(I_{i+j}-I_0f_{i+j}\bigr)_{0\le i,j<s}.
$$


减去 F 的 Hankel 矩阵不是秩一修正。f_n 是 [0,16] 上一个正概率测度 ν_F 的矩：取两个独立的 [0,4] arcsine 变量 X,Y，则
$\mathbb E X^n=\binom{2n}{n}$，
故 $\mathbb E(XY)^n=f_n$。因此 F 的全部有限 Hankel 矩阵正定。

若 µ 是原扩大轮廓在 w=1/x 下的复矩测度，则

$$
\widetilde\mu=\mu-I_0\nu_F
$$


具有矩 Wh_n，给出完全合法的 Heine 表示。其明确的支持包络是 K∪[0,16]；当 I_0≠0 且没有测度层面的额外相消时，新增区间的容量为 4，已经不能提供容量小于 1 的收尾。即便 I_0=0 或发生进一步相消，也必须对实际剩余测度重新核算，不能将原 µ 的矩当成 h_n。

### 11.2 N=12 的实际反号分支：全围道留数恰为零

本例使用几何分项已推导的完整返回式。取 N=12 的方向 c=(1,−5)，并仍只在假设该方向的 ξ=0 时讨论共同全纯性。令

$$
A=U_{12}^{-1}=\begin{pmatrix}1&0\\-12&1\end{pmatrix}.
$$


A 属于 Γ_0(4)，但不属于 Γ_1(24)，所以不能直接套用上一小节的同源加性式。实际公式是

$$
H(A\tau)=-H(\tau)+F(\tau)
\left(\xi(1-6\tau)
+\frac{\kappa(5c_1+c_5)}{12}\tau\right).
$$


在所选方向和 ξ=0 下，它严格简化成 H(Aτ)=−H(τ)。因此 H 在

$$
K^*=\ker\left(
\langle T,U_{12}\rangle\longrightarrow\{\pm1\},
\quad T\mapsto1,\ U_{12}\mapsto-1
\right)
$$


上单值。两个 x=0 cusp 都宽 1，局部分支分别为 H 和 −H。一条同时围住两点的普通 Cauchy 围道给

$$
\boxed{I_n=h_n-h_n=0\quad(n\ge0).}
$$


扩大曲面在这里是真实的；零留数也是真实的。未加权的总迹不能恢复原点 jets。

### 11.3 整系数反号因子恢复有效迹

定义

$$
t(x)=\sqrt{1-16x}
=\frac{\vartheta_4(2\tau)^2}{\vartheta_3(2\tau)^2}.
$$


其原点 Taylor 系数是整数，逆元也整：

$$
[x^n]t=-2\cdot4^nC_{n-1}\quad(n\ge1),\qquad
t^{-1}=\sum_{n\ge0}\binom{2n}{n}4^nx^n.
$$


这里 C_j 为 Catalan 整数。t(Tτ)=t(τ)、t(U_{12}τ)=−t(τ)，故 tH 的两个分支同号。它下降到 G_{12}=⟨T,U_{12}⟩；在 K^* 上同时围住两原点 cusp 时，

$$
\frac1{2\pi i}\oint\frac{tH\,dx}{x^{n+1}}
=2[x^n](tH).
$$


必须明确目标 cusp 的参数。在 K^* 的目标 cusp，用
$u=e^{2\pi iz/24}$、τ=−1/z，则

$$
x-\frac1{16}=-u^6+O(u^{12}),\qquad
t=4u^3+O(u^9).
$$


U_{12} 对 u 作用为 u↦−u，H 为奇 u 级数。因此 tH 为偶 u 级数，并在 G_{12} 的参数 v=u² 中全纯。t 单独在 v 中是 4v^{3/2}+…，无须也不能声称它在 G_{12} 目标点独立全纯。

乘 t 保持全部逐次分母，并且其整系数单位逆元给反向保持；所以没有隐藏的有限处费用。它将有效对象放在真正更大的单原点零曲面上，可以再次使用第 7 节的 Heine 公式。然而在该曲面上，

$$
y=\frac{F(3\tau)}{F(\tau)}
$$


仍为全纯、非有理、整 Taylor 的代数函数，目标分歧阶为 3。因此同图整源基线仍给任何合法倒数围道的容量至少为 1；已有 log R_{12}<0.507 也没有超过直接 LCM 费用。

这给出了多零点修改必须完成的全部步骤：识别真实返回字符、计算全部留数、选择有明确全处费用的权重、恢复实际 jets，最后在得到的同一曲面重新计算积分与算术预算。

## 12. 自由移动的有理逆周期极点不能留在原共同叶内

本节只讨论固定单源 H 和旧 X_M 上的标量 R(x)H；不会据此排除更换叶、系统或辅助泛函。

在 ξ=0 下，共同源的完整返回式为

$$
H(\gamma\tau)=H(\tau)+\kappa F(\tau)P_\gamma(\tau),
\qquad
P_\gamma\in\mathbb Q[\tau]_{\le1},
\quad\gamma\in\Gamma_1(M).
$$


非零共同源的 Eichler 类注入说明至少有一个 P_γ 非零。也可直接用负权模形式说明：若所有返回均为零，则 g 是 Γ_1(M) 上的权 −1 模形式；Bol 恒等式和所有源 cusp 的全纯性使其自身在全部 cusp 全纯，负权模形式必须为零，与 U 非零矛盾。

由于 P_γ 是实系数的一次或常数多项式，非零 P_γ 在上半平面没有零点。同时 F 在上半平面无零点。因此对任意普通值 x_0≠0,1/16，H 不可能在 x^{-1}(x_0) 的全部点同时为零：取一个 lift τ_0，若 H(τ_0)=0，上式在 γτ_0 给非零值，而 x(γτ_0)=x(τ_0)=x_0。

由此得到：

$$
\boxed{
R(x)H\text{ 在整个 }X_M\text{ 全纯}
\ \Longrightarrow\
R\text{ 的有限极点只能位于 }0,\frac1{16}.
}
$$


这两点的允许极点阶数也由固定 H 的零阶限制。在原点，ord_x H=t；在目标，若 ord_u H=k、ord_u(x−1/16)=e，则 R 在 1/16 的极点阶数至多 floor(k/e)。二者均与移动阶数无关。

特别，对要求在原点近似 F^{-1} 的有理函数 R_s，原点本来就必须全纯，约分后的分母只能是固定有界次幂的 1−16x。一般 Padé 逆周期近似的移动自由极点不能保留在整个 X_M 内；若要继续使用这些极点，必须给出新的合法域和积分，或支付清除全部这些极点的实际辅助因子。

本节的完整 rational cocycle 来自同目录 CONTINUATION_MULTICUSP_GEOMETRY_ZH.md 第 5 节；非零 Eichler 类的逐项证明见 CONTINUATION_WRONSKIAN_RANK_ZH.md 第 3 节。上述极点限制由这两个已经明确的事实推出。

## 13. 关系专属的完整目标 trace：非齐次部分精确消失

### 13.1 消去源的有限 trace 恒等式

先设 4|N，U 是奇 N 周期序列，且

$$
U(m+N/2)=-U(m).
$$


这等价于 U 的离散 Fourier 变换只支撑奇频率。原 primitive 方向满足此条件；几何分项的同等级 neutral 修复虽然引入非 primitive 频率，仍满足此条件。

令 M 是 2N 的倍数、e=M/4，写

$$
v(z)=z\,g(-1/z)=A_1z+A_0+\Phi(z),\qquad
A_1=\frac{\xi}{2},
$$


其中 Φ 为目标 cusp 的无常数 Fourier 级数。记 E^\#=E_U|_3S。格点和的绝对收敛和对 n mod N 的有限 Fourier 变换给

$$
E^\#(z)=C_0+
C_N\sum_{m,k\ge1}k^2\widehat U(k)e^{2\pi i mkz/N}.
$$


常数 C_N 的具体归一化不影响以下逐项消去。Bol 恒等式是

$$
v''(z)=(2\pi i)^2\bigl(E^\#(z)-E^\#(z/2)\bigr).
$$


对奇 k，置 g_k=gcd(k,N)，也是奇数。完整平均 z↦z−4j、0≤j<e 中，第一项的存活指标为 m=Nℓ/(4g_k)，第二项为 m=Nℓ/(2g_k)。两者得到完全相同的频率 kℓ/(4g_k) 和系数 k²Û(k)，因此逐项相消。常数项也相消。故

$$
\left(\sum_{j=0}^{e-1}v(z-4j)\right)''=0.
$$


比较 z→i∞ 的多项式部分，得到精确恒等式

$$
\sum_{j=0}^{e-1}v(z-4j)
=eA_1z+eA_0-2e(e-1)A_1.
$$


由于 F(−1/z)/z 在 z↦z−4 下不变，τ=−1/z 给

$$
\boxed{
\sum_{j=0}^{e-1}H(U_4^j\tau)
=\frac{e\xi}{2}F(\tau)
+e\bigl((e-1)\xi-A_0\bigr)\tau F(\tau).
}
$$


这条恒等式本身无条件成立。原关系 ξ=0 恰消去右侧的 F 分量；显式的 A_0 若也被消去，则整个 trace 为零。几何分项以完整返回式核准

$$
A_0=-\frac{\kappa}{4N}\sum_a c_a(N-2a).
$$


因此 neutral 修复确实给出原关系下的 trace 零，并没有默认把全部非齐次函数变成零函数。

### 13.2 偶数 N 的通用双 dilation 零 trace 对象

对任意偶 N，取

$$
d_0=
\begin{cases}
1,&4\mid N,\\
2,&N\equiv2\pmod4,
\end{cases}
\qquad
J=H_{3d_0}-3H_{d_0},\qquad
M=\operatorname{lcm}(4,6Nd_0),\quad e=M/4.
$$


primitive U 的对偶 Fourier 频率都是奇数。对 g(q^d)，相同消去使用分母 Nd；4|Nd_0 保证两项存活指标仍相差精确倍数 2，所以 13.1 节的源 trace 消去同时用于 d=d_0、3d_0。

各 dilation 的 A_1 都为 ξ/2，而 A_{0,d}=dA_{0,1}。因此 J 的 A_1 为 −ξ、A_0 为 0，从而

$$
\boxed{
\sum_{j=0}^{e-1}J(U_4^j\tau)
=-e\xi\bigl(F(\tau)+2(e-1)\tau F(\tau)\bigr).
}
$$


在 ξ=0 下，J 在 X_M 上全纯、T 单值，并且完整目标包 trace 严格为零。J 不为零：其原点首项来自较小 dilation，系数为 −3U(m_*)/m_*²。这个消去保留了原点有理系数和非零 jets。

奇 N 向偶 primitive 源的有理转换由 rank 分项单独核算；本节的实际范数终点先对上述全部偶 N 对象完整列出。

## 14. 有理移动逆周期：合法极点包、无二次权重费用与实际 signed Hankel

以下先使用任意固定全纯函数 J，它在旧 X_M 上有原点 Taylor 系数，且满足第 13 节的完整目标包 trace 零。主要应用正是 J=H_{3d_0}−3H_{d_0}。

### 14.1 精确的 Gauss–Padé 逆周期

第 11.1 节已经给出正概率测度 ν_F，支撑为整个 [0,16]，矩为 f_n=binom(2n,n)²。在 L²(ν_F) 中，以 T 表示乘以变量的算子；压缩到次数小于 s 的正交多项式空间，得到正定 Jacobi 矩阵 T_s。

T_s 有 s 个不同特征值 0<t_{s,1}<…<t_{s,s}<16，常数向量的谱权重 w_{s,j} 都为正、总和为 1。其正交多项式递推的非对角项全非零，故特征值和权重均具有上述严格性。令

$$
F_s(x)=\langle1,(I-xT_s)^{-1}1\rangle
=\sum_{j=1}^{s}\frac{w_{s,j}}{1-t_{s,j}x},
\qquad R_s(x)=F_s(x)^{-1}.
$$


Jacobi 矩阵中的路径从索引 0 到索引 s 再返回至少需要 2s 步，因此

$$
F_s=F+O(x^{2s}),\qquad
R_s=F^{-1}+O(x^{2s}).
$$


全部原始矩是整数，有限线性方程表明 F_s、R_s 都属于 Q(x)。

将 T_s 沿常数方向作分块。因 f_1=4、f_2−f_1²=20，Schur 补给

$$
\boxed{
R_s(x)=1-4x-
x^2\langle v_s,(I-xA_s)^{-1}v_s\rangle,
\qquad \|v_s\|^2=20
}
$$


（s=1 时最后一项为零）。A_s 的全部特征值严格位于 (0,16)，且与 T_s 的特征值交错。故 R_s 的 s−1 个极点均简单且位于 (1/16,∞)，每个留数严格为正。

### 14.2 删除所有极点纤维会失去共同 cusp 的极限增益

这说明为什么下节要计算留数，不能直接删去全部极点。

Gauss 概率测度 Σ_jw_{s,j}δ_{t_{s,j}} 对每个固定多项式最终积分精确；多项式一致逼近连续函数，故这些测度弱收敛到具有完整支撑的 ν_F。任意开区间最终有节点；严格交错进一步说明 A_s 的特征值也在 [0,16] 上稠密。因此 R_s 的极点在 (1/16,∞) 的每个紧子区间上最终稠密，并趋近端点 1/16。

从 X_M 删除每个 R_s 普通极点的全部 x 纤维，所得曲面的原点通用覆盖共形导数记为 r_s。则

$$
\boxed{\lim_{s\to\infty}r_s=\frac14.}
$$


证明可直接用正规族。原 X_M 是圆盘，所以这些覆盖映射有收敛子列。对任意极点极限 p 及趋近 p 的被删点 p_s，Hurwitz 定理使非恒定的覆盖极限避开 p。其像因而避开 x^{-1}([1/16,\infty))，并落在包含原点的连通分支。

该分支经 x 双全纯映到 $\mathbb C\setminus[1/16,\infty)$：切平面中除原点外的唯一基本环绕由 T 给出，而原点 cusp 已填入。此切平面的原点共形半径是 1/4，映射

$$
z\longmapsto\frac{z}{4(1+z)^2}
$$


明确实现它。因此 Schwarz 引理给 limsup r_s≤1/4。反向不等式来自这张切平面分支对每个 s 都完全避开极点。证毕。

这里的 1/4 是删点通用覆盖的极限共形导数；本稿没有据此直接宣称某个普通 Hankel 的容量率为 log4。

### 14.3 一个保留原点 jets 的固定非对称围道

令 a=1/16。取目标点的小坐标 u，使 x−a=u^e，并取小盘

$$
V_\varepsilon=\{|u|<\varepsilon^{1/e}\}.
$$


它在 D(a,ε) 上是完整的 e 阶分歧盘。取从原点沿 τ 正虚轴到目标点的紧嵌入弧；其 x 值从 0 增加到 a。用原点小盘和一条足够窄的管道连接 V_ε。除 V_ε 内的附接部分外，管道可完全保持 Re x<a。

将左侧附接处平滑，得到 Jordan 域 Ω_ε，其边界 Γ_ε 位于 X_M 内，且

$$
\Omega_\varepsilon\setminus V_\varepsilon
\subset\{\operatorname{Re}x<a\}.
$$


所有 x=a+ε 的 e 个右侧边界交点保持不动，并在 x 平面横截正实轴。因此一个正实极点 r>a 在 Ω_ε 内要么没有原像，要么恰有 V_ε 内的完整 e 点目标包；后一种情况恰对应 a<r<a+ε。原点仍是唯一被围住的 x 零点。

取 ε 使边界不经过 R_s 的任何极点。对普通简单极点 r，若 r 位于目标盘像内，则

$$
\sum_{P\in V_\varepsilon,\ x(P)=r}
\operatorname{Res}_{P}
\frac{R_s(x)J\,dx}{x^{n+1}}
=\frac{\operatorname{Res}_{x=r}R_s}{r^{n+1}}
\sum_{P:x(P)=r}J(P)=0.
$$


最后一个等号是真实的完整目标包 trace 零。因此全部内部极点的总留数逐 n 消失；没有将 R_sJ 错写成全局全纯函数。实际留数定理给

$$
[x^n](R_sJ)
=\frac1{2\pi i}\oint_{\Gamma_\varepsilon}
\frac{R_sJ\,dx}{x^{n+1}}\qquad(n\ge0).
$$


又 R_sJ 与 J/F 在 2s jets 内一致，所以同一个 s 阶首 Hankel 有合法的 signed Heine 表示，权重为 R_sJ\,dx/x。这个围道在原关系成立时穿过已经填入的目标 cusp 邻域，确实使用了关系提供的全阶全纯性。

### 14.4 同一固定围道上的 moving 权重只有 o(s²) 总费用

可以一次选择 ε，同时控制全部阶数。每阶 R_s 只有 s−1 个正实极点，而

$$
\sum_{s\ge1}s\,e^{-\sqrt s}<\infty.
$$


故对几乎所有足够小的 b=a+ε，最终有

$$
\operatorname{dist}(b,\operatorname{Pole}(R_s))
\ge e^{-\sqrt s}.
$$


这是将每个极点周围长度 2e^{−√s} 的区间求和后的直接 Borel–Cantelli 结论。Γ_ε 在正实轴上的相关交点全部映到 b，并且横截；它的其余部分与极点支撑保持固定正距离。因此 Γ_ε 上到所有极点的距离也至少是固定常数乘 e^{−√s}。

Schur 公式及总谱质量 20 给

$$
\sup_{\Gamma_\varepsilon}|R_s|
\le C_\Gamma e^{C_\Gamma\sqrt s},\qquad
\sup_{\Gamma_\varepsilon}|R_s'|
\le C_\Gamma e^{C_\Gamma\sqrt s}.
$$


第二式只是对 resolvent 再求一次导数，其距离费用至多平方；常数与 s 无关。由此 moving 权重总变差的 log 为 O(√s)，在 s 重 Heine 积分中总计 O(s^{3/2})=o(s²)。

这条有理构造已经避开了第 10 节 Taylor 逆周期截断的正二次权重费用。它的 finite-jet 恒等式和极点包消去都对实际对象成立。

### 14.5 一重 LCM 对象也具有同一合法 signed 表达

令

$$
k(x)=(1-16x)\theta(J/F),\qquad
k_s(x)=(1-16x)\theta(R_sJ).
$$


在目标点，前因子清除 θ 可能引入的有限阶极点。普通 Padé 极点在 k_s 中至多变成二阶；在每个完整普通包，θ 与按 x 分支求和可交换，所以 trace k_s=0，所有这些极点的总留数仍然逐 n 为零。

因此

$$
[x^n]k_s=\frac1{2\pi i}\oint_{\Gamma_\varepsilon}
\frac{k_s\,dx}{x^{n+1}},
\qquad
[x^n]k_s=[x^n]k\quad(0\le n\le2s-2).
$$


令 K_Γ={1/x(P):P∈Γ_ε}，以此权重展开实际 s 阶 Heine 积分并使用 14.4 节的 o(s²) 费用，得到

$$
\boxed{
\limsup_{s\to\infty}\frac1{s^2}
\log\left|\det([x^{i+j}]k)_{0\le i,j<s}\right|
\le\log\operatorname{cap}(K_\Gamma).
}
$$


这条估计针对固定 k 的真实 Hankel；其合法 contour representation 由随 s 移动的 k_s 实现。它不要求 k 本身在 X_M 全纯，也没有漏掉 k_s 的内部极点。

### 14.6 trace 零仍存在精确的整数基线

在当前通用对象中 8|M、e 为偶数。函数

$$
a(x)=\sqrt{1-16x}
$$


在旧 X_M 上全纯、T 固定、U_4 反号，故完整 e 点目标包 trace 为零。其 Taylor 系数与 F^{-1} 都整，所以 a/F∈Z[[x]]。

a/F 非有理。若它有理，则 F 为代数函数；但 F 在 x=1/16 的非零对数局部项排除了代数性。因而将上面完全相同的 Padé 极点包方法用于 a 后，若 cap(K_Γ)<1，便会让 a/F 的整数首 Hankel 最终为零，与 Kronecker 准则矛盾。

所以仅凭 trace 零和统一的 R_s 权重界仍有 cap(K_Γ)≥1。这不撤销上述实际一重 LCM moving 构造；它把下一步需要的量限定为特定 J 的 signed Heine 消去，而不是任意零 trace 函数都会有的小量。

## 15. 同一实际一重 LCM Hankel 的完整整数范数终点

仍取第 13.2 节的全部偶 N 对象。令

$$
t=m_*d_0,\qquad
k=(1-16x)\theta\left(\frac{H_{3d_0}-3H_{d_0}}F\right)
=F^{-2}D_q\bigl(g(q^{3d_0})-3g(q^{d_0})\bigr)
=\sum_{n\ge0}k_nx^n.
$$


记 d_K=[K:Q]。这个对象的全部有限处由

$$
C\ell_{\lfloor n/t\rfloor}k_n\in\mathcal O_K,\qquad
C=\prod_{p\mid N}p^{\lceil\log_p m_*\rceil}
$$


支付。没有额外的 R_s 分母因子：上述实际矩阵只涉及 2s−2 阶 jets，它们与 k 精确相同，而 k 的清分母已经由原 Lambert 导数和整数 F^{-2} 直接证明。

对充分大的好素数 p，第一次 p^{-1} 来自较小 dilation 的 m=pm_* 项：

$$
\boxed{
p\,k_{tp}\equiv
-\frac{3d_0\,U(pm_*)}{m_*}\pmod{\mathfrak p}
\ne0\quad(\mathfrak p\mid p).
}
$$


只需排除 p|3d_0m_*N、U(m_*) 范数的素因子及有限个小素数。窗口到 2tp 不涉及 m 的 p² 因子；将整块乘 p 并作反对角线三角化，得到

$$
s_p=tp+1,\qquad
\Delta_p=\det(k_{i+j})_{0\le i,j<s_p}\ne0,\qquad
\boxed{v_{\mathfrak p}(\Delta_p)=-s_p
\quad(\mathfrak p\mid p).}
$$


这些是所有充分大好素数上的实际行列式，未经过可能破坏非零性的事后除因子。

对任意 s，按行清分母可取

$$
D_s=C^s\prod_{i=0}^{s-1}
\ell_{\lfloor(i+s-1)/t\rfloor},
\qquad
D_s\det(k_{i+j})\in\mathcal O_K.
$$


素数定理等价的 log ℓ_n=n+o(n) 给

$$
\boxed{\log D_s=\frac{3}{2t}s^2+o(s^2).}
$$


故所有有限处与所有无穷处相加后，完整充分收尾定理应是：同一无限好素数子列上存在 ε>0，使

$$
\boxed{
\frac1{s_p^2}\sum_{\sigma:K\hookrightarrow\mathbb C}
\log|\sigma(\Delta_p)|
\le-\frac{3d_K}{2t}-\varepsilon.
}
$$


若得到它，则

$$
0<
\left|N_{K/\mathbb Q}(D_{s_p}\Delta_p)\right|
\le\exp\bigl(-\varepsilon s_p^2+o(s_p^2)\bigr)<1
$$


对充分大的子列项成立，与非零整数范数矛盾。这就是当前新 moving 构造所需的精确终点。

其余嵌入至少已有无条件、统一量级的普通半径界。对任意 ρ<1/16，原点 q(x) 分支在 |x|≤ρ 中保持 |q|<1，故 k^σ 全纯且有固定 C_{σ,ρ}。Cauchy 界之后按行、列分别提出 ρ^{-i}、ρ^{-j}，再用 Hadamard 不等式，得到

$$
|\sigma(\Delta_p)|
\le s_p^{s_p/2}C_{\sigma,\rho}^{s_p}
\rho^{-s_p(s_p-1)}.
$$


令 ρ↑1/16，即

$$
\limsup_{p\to\infty}s_p^{-2}
\log|\sigma(\Delta_p)|\le\log16.
$$


因此，一个仅强化指定嵌入、同时支付上述其余嵌入界的充分目标是

$$
\boxed{
\liminf_{p\to\infty}\frac{\log|\Delta_p|}{s_p^2}
<-(d_K-1)\log16-\frac{3d_K}{2t}.
}
$$


第 14 节已经给出这个同一实际 Δ_p 的合法关系专属 signed 围道，并把 moving Padé 权重的二次费用消掉；它尚未证明上述严格负率。与精确有符号积分相关的下一条定理必须达到这里的数值门槛，或者在同一 Δ_p 上证明可核算的真实共同理想抵扣以降低门槛。

### 15.1 新 moving 构造的实际有限核验

脚本 check_moving_pade_hankel.py 已实际通过 3 组完全精确的检查：

| 周期 | d_0 | m_* | p | 实际 Hankel 阶数 | v_p(Δ_p) |
| --- | --- | --- | --- | --- | --- |
| 4 | 1 | 1 | 7 | 8 | −8 |
| 6 | 2 | 1 | 7 | 15 | −15 |
| 12 | 1 | 2 | 7 | 15 | −15 |

每组都以 Fraction 计算整数矩的正交多项式与 Gauss–Padé 函数，独立核对 Jacobi 继续分式、固定系数 α_0=4、β_1=20、严格正谱区间、全部 2s 逆周期 jets、q↔x 坐标反演、两种方式算得的一重 LCM 目标系数、实际有限域反对角线行列式，以及完整 Fraction Hankel 的 p 赋值和逐行清分母。

N=12 这一 Fraction 样本将原整数方向 (1,−1) 的 U 除以固定标量 2√3；恢复原方向时，实际 Hankel 乘 (2√3)^s。该标量在所用 p=7 的全部素理想上为单位，所以所列非零性及 p 赋值正是原对象的值；定理的数域清分母仍使用未归一化的原 U。

结果保存在 MOVING_PADE_HANKEL_CHECKS.json。此前的任意 dilation 三 LCM 检查仍保留在 check_adelic_acceleration.py 与 ADELIC_ACCELERATION_CHECKS.json。这些有限检查验证所写实际对象的一致性；无限 trace、极点包几何和全部阶数的范数阈值由本稿的证明承担。

### 15.2 奇数 N 的显式转换使终点覆盖全部 N

当原 N 为奇数时，令 P 为原 primitive 正半 sine 基上的带符号置换，由

$$
U_{Pc}(m)=U_c(2m)
$$


定义。取 ℓ=ord_N(2)、Q=2^ℓ−1，则 P^ℓ=I，且

$$
\left(\frac P2-I\right)^{-1}
=-\frac1{1-2^{-\ell}}
\sum_{j=0}^{\ell-1}2^{-j}P^j.
$$


I_N 到 I_{2N} 的映射 a↦N−2a 是双射。定义非零整数方向 c' 为

$$
c'_{N-2a}=
\sum_{j=0}^{\ell-1}2^{\ell-j}(P^jc)_a
\qquad(a\in I_N).
$$


令 V=(P/2−I)^{-1}U_c。正弦移位给

$$
U_{c'}^{(2N)}(m)
=Q\,\frac{s_N}{s_{2N}}(-1)^mV(m),
\qquad s_N=\sin(2\pi/N).
$$


按奇偶指标分组的绝对收敛恒等式为

$$
\sum_{m\ge1}\frac{(-1)^mV(m)}{m^2}
=\frac12\sum_{m\ge1}\frac{V(2m)}{m^2}
-\sum_{m\ge1}\frac{V(m)}{m^2}
=\xi_N(c).
$$


所以

$$
\boxed{
\xi_{2N}(c')=
Q\frac{s_N}{s_{2N}}\xi_N(c),
\qquad
c'\ne0.
}
$$


变换的非零性来自可逆矩阵 P/2−I 和上述指标双射。原关系成立当且仅当新偶模关系成立。对于奇 N，K_{2N}=K_N，因而没有新增数域次数；整数方向 c' 也没有移动分母。

对 N'=2N、c' 使用第 13.2 节的 d_0=2，再采用第 15 节全部定义即可。此时 t=2m_*'，C 按新的固定周期与首指标计算，完整范数门槛仍是

$$
\frac1{s_p^2}\sum_\sigma\log|\sigma(\Delta_p)|
<-\frac{3[K_N:\mathbb Q]}{2t}-\varepsilon.
$$


由此，实际对象、全部有限处、非零素数子列和合法关系专属围道都覆盖全部原 N≥3；尚缺的严格负率是一个明确的同一对象定理。该奇偶转换的独立 Fraction 回归见 rank 分项的 SIGNED_RETURN_CHECKS.json（其中 22 组奇模转换已经通过）。
