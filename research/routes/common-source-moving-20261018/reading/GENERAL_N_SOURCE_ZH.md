# 一般 N 的共同 Apéry 源、精确尖点判据与两慢行预算门槛

> 阅读维护：2026-10-20。来源：[逐字节原件](../GENERAL_N_SOURCE_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。

本文给出适用于全部 N≥3 的统一构造及完整证明。结果包括系数域、全素数分母上界、共同二阶周期方程、有限代数源、显式微分阶数上界，以及“原关系成立”与一个指定尖点全阶全纯的严格等价。最后计算该构造在指定纯 LCM 预算中的必要门槛。本文没有得到使 Milnor 猜想 B 成立的严格负预算，不把这些结构定理称为原猜想的证明。

## 1. 统一系数域与原关系

固定 N≥3，令 I_N={1≤a<N/2 : gcd(a,N)=1}。清除固定分母后，将待排除的关系写为整数向量 c=(c_a)_{a∈I_N} 所给的

$$
\ell_N(c)=\sum_{a\in I_N}c_a\Lambda(\pi a/N)=0.
$$


设 ζ=e^{2πi/N}、s_N=sin(2π/N)，并取实圆分域 K=Q(ζ+ζ^{-1})。定义

$$
U_c(m)=\sum_{a\in I_N}c_a\frac{\zeta^{am}-\zeta^{-am}}{\zeta-\zeta^{-1}},\qquad
\xi_c=\sum_{m\ge1}\frac{U_c(m)}{m^2}.
$$


则 U_c 是奇的 N 周期序列，U_c(0)=0，而且 U_c(m)∈O_K。整性来自递推 P_0(X)=0、P_1(X)=1、P_{j+1}(X)=X P_j(X)−P_{j−1}(X)：P_j(ζ+ζ^{-1})=(ζ^j−ζ^{-j})/(ζ−ζ^{-1})。其系数为整数。

Lobachevsky 函数的绝对收敛 Fourier 级数给出精确归一化

$$
\xi_c=\frac{2\ell_N(c)}{s_N}.
$$


因此 ξ_c=0 与原关系严格等价。这里不要求 ξ_c 属于任何数域；它是指定实嵌入下的周期。

若 c≠0，则 U_c 不是零序列。事实上，将 U_c(m)=0 乘以 ζ−ζ^{-1} 后，对 m=0,…,N−1 作离散 Fourier 变换；频率 a 和 −a 两两不同，便得到所有 c_a=0，矛盾。

## 2. 任意奇周期序列的权三 Eisenstein 源

以下暂以任意奇的 N 周期序列 U 代替 U_c。记 q=e^{2πiτ}、D=q d/dq，定义

$$
g_U(\tau)=\sum_{m\ge1}\frac{U(m)}{m^2}\frac{q^m}{1+q^m},\qquad
E_U(\tau)=\sum_{m,k\ge1}U(m)k^2q^{mk}.
$$


两式在上半平面局部一致收敛。直接按 k 的奇偶分组，有

$$
D^2g_U=E_U(\tau)-8E_U(2\tau).
$$


系数 8 来自偶数 k=2j 的 k²=4j²，再将原来的正号改为负号所需的因子 2。

### 2.1 自足的模性证明

考虑绝对收敛格点和

$$
G_U(\tau)=\sum_{(m,n)\in\mathbb Z^2\setminus\{(0,0)\}}
\frac{U(m)}{(m\tau+n)^3}.
$$


若 γ=(a b;c d)∈Γ_1(N)，则置换 (m,n)↦(ma+nc,mb+nd) 保持 Z²，且 ma+nc≡m mod N。因此 G_U(γτ)=(cτ+d)^3G_U(τ)。

它在每个尖点全纯。对任意 γ∈SL_2(Z)，变换后的系数是一个有界的、模 N 周期的二变量函数。m=0 的部分为有限常数；m≠0 的绝对值之和在 Im τ=y→∞ 时为 O(y^{-2})。由于变换后的函数具有某个整数周期，有界性排除了负 Fourier 次数。

对 Im z>0，有

$$
\sum_{n\in\mathbb Z}(z+n)^{-3}
=-\frac{(2\pi i)^3}{2}\sum_{k\ge1}k^2e^{2\pi i k z}.
$$


将 m 和 −m 配对并使用 U(−m)=−U(m)，得到 G_U=−(2πi)^3E_U。因此 E_U∈M_3(Γ_1(N))。特别地，其在 ∞ 的常数项确实为零：m=0 的格点项因 U(0)=0 消失。

这同时消除了将字符放在错误除子位置而补错 Eisenstein 常数项的问题。字符分解时，本构造对应 Fourier 系数 Σ_{k|n}χ(n/k)k²，即 E_3(χ,1)；所有参与字符都是奇字符，第一字符不可能是主字符。

### 2.2 固定整数膨胀

对任意正整数 d，设 g_{U,d}(τ)=g_U(dτ)。则

$$
\mathcal E_{U,d}(\tau):=D^2g_{U,d}(\tau)
=d^2\bigl(E_U(d\tau)-8E_U(2d\tau)\bigr)
\in M_3(\Gamma_1(2Nd)).
$$


下文 d=1 已经覆盖全部 N；保留 d 是为了明确低 type 膨胀的实际等级成本。

## 3. 共同 Legendre 周期与整坐标

采用统一归一化

$$
x(\tau)=\frac{\lambda(2\tau)}{16}
=q\prod_{n\ge1}\left(\frac{1+q^{2n}}{1+q^{2n-1}}\right)^8
=q-8q^2+44q^3-192q^4+\cdots,
$$


以及

$$
F(\tau)=\vartheta_3(2\tau)^2
={}_2F_1(1/2,1/2;1;16x)
=\sum_{n\ge0}\binom{2n}{n}^{\!2}x^n.
$$


此处 θ_3(τ)=Σ_{n∈Z}e^{πin²τ}。x 是 X_0(4) 的 Hauptmodul；F 是 Γ_0(4) 上字符 χ_{−4} 的权一形式，且在上半平面没有零点。标准 θ/λ 恒等式可参照 NIST DLMF §§20.7、20.9、23.15。

无穷乘积显示 x(q)∈q+q²Z[[q]]，逐系数反演给 q(x)∈x+x²Z[[x]]。由上述超几何展开，F(x)∈1+xZ[[x]]，其倒数也有整数系数。

记 A(x)=x(1−16x)。基本微分恒等式是

$$
Dx=A F^2,
\qquad
\mathcal L=A\frac{d^2}{dx^2}+(1-32x)\frac d{dx}-4,
\qquad \mathcal L F=0.
$$


定义真正共同周期函数

$$
H_{c,d}(x)=F(x)\,g_{U_c,d}(\tau(x)).
$$


若 c≠0，则 H_{c,d}≠0：U_c 的第一个非零项也是 g_U 的第一个非零项，再经整数切向恒等复合与单位 F 相乘不会消失。

## 4. 全素数系数分母与共同非齐次方程

令 D_n=lcm(1,…,n)，D_0=1。g_U 的 q^n 系数为

$$
\sum_{m\mid n}\frac{U(m)}{m^2}(-1)^{n/m-1}.
$$


所以其前 n 个系数均由 D_n² 清入 O_K。对于膨胀 d，只有 q^{dm} 出现；代入 q(x) 后，第 n 个 x 系数只涉及 m≤⌊n/d⌋。再乘整数单位 F 不增加分母。因此，全 n 有

$$
D_{\lfloor n/d\rfloor}^{\,2}[x^n]H_{c,d}\in\mathcal O_K,
\qquad
D_{\lfloor n/d\rfloor}^{\,2}[x^n](xH_{c,d}')\in\mathcal O_K.
$$


这同时控制所有有限处，包括圆分域的分歧素数。这里只主张显式分母上界，没有宣称这个上界是每个最终辅助数的最小分母。

定义源

$$
S_{c,d}(x)=\frac{\mathcal E_{U_c,d}(\tau(x))}{F(x)^3}.
$$


由于分子在 q 中无常数项且系数属于 O_K，q(x) 和 F^{-3} 均整，故 S_{c,d}∈xO_K[[x]]。

由 Dx=A F² 及乘积微分可直接计算

$$
\boxed{\mathcal L H_{c,d}=\frac{S_{c,d}}{x(1-16x)}.}
$$


一种避免遗漏交叉项的推导是：把 τ 视为齐次二阶方程两解之比，便有 τ''+(2F'/F+A'/A)τ'=0，故 L(Fg)=AF(τ')²g_{ττ}。再用 τ'=1/(2πiAF²)，即得该式。

亦可用 θ=x d/dx 写成

$$
(1-16x)\theta^2 H_{c,d}-16x\theta H_{c,d}-4xH_{c,d}
=\frac{S_{c,d}}{1-16x}.
$$


## 5. 显式等级、代数次数和微分阶数上界

令 M=lcm(4,2Nd)。在 Γ_1(M) 上，E 源为权三、F 为无字符的权一，故 S_{c,d} 为权零模函数。它在所有尖点至多有有限阶极点，因此属于紧化模曲线 X_1(M) 的函数域。

X_1(M)→X_0(4) 的次数为

$$
\mu(M)=\frac{M^2}{12}\prod_{p\mid M}(1-p^{-2}).
$$


证明：Γ_0(4) 在 SL_2(Z) 中的指数是 6，Γ_1(M) 的指数是 M²Π(1−p^{-2})，而 M≥8 时 −I 不在 Γ_1(M)。在有效 PSL 群中需再除以 2，得到分母 12。

因而 S_{c,d} 在 C(x) 上代数次数至多 µ(M)，并且它在 K(x) 上也有次数不超过 µ(M) 的代数关系。后一个下降结论可纯粹由线性代数得到：取一个已知 C(x) 关系的有限 x 次数上界，展开后的无限齐次方程组系数属于 K，其秩由有限行见证，常数域扩张不改变秩；因此可在 K 上选到同一次数上界的非零关系。

设 r=dim_{K(x)}span{θ^jS_{c,d}:j≥0}，则 1≤r≤µ(M)。从这些导数中选出 r 个独立者，它们的 Taylor 系数全部属于 O_K。共同方程说明

$$
\operatorname{rank}_{K(x)} H_{c,d}\le r+2\le\mu(M)+2.
$$


这里的 rank 是由 H 的所有导数生成的微分空间维数。一个基可以从上述 r 个整源导数和 H、θH 中选取：源行 type 为零，至多两行 type 为 (1/d,1/d)。不能未经独立性证明便将此上界写成等号。

若同时使用 d_1,…,d_t，公共等级应取 lcm(4,2Nd_1,…,2Nd_t)。只有每个 d_j 都整除最大的 d_j 时，才可将其简写为 lcm(4,2Nd_max)。

## 6. 关系与指定尖点全阶全纯的精确等价

取尖点 τ=0 的指定上半平面分支，记其点为 P_0，并置 τ=−1/z、Im z→∞，局部参数 v=e^{2πiz/M}。Γ_1(M) 在该尖点的宽度为 M。θ 的 S 变换给

$$
\frac{F(-1/z)}z=-\frac i2\vartheta_3(z/2)^2=-\frac i2+O(v^{M/4}),
\qquad
x(-1/z)-\frac1{16}=-v^{M/4}+O(v^{M/2}).
$$


因此 x 的分歧阶恰为 e=M/4。

设 b(τ)=g_{U_c,d}(τ)，u(z)=z b(-1/z)。直接两次微分给 Bol 恒等式

$$
u''(z)=z^{-3}b''(-1/z)=(2\pi i)^2(\mathcal E_{U_c,d}|_3S)(z).
$$


右侧在 v 中有收敛的非负次数展开。积分两次得到

$$
u(z)=A_2z^2+A_1z+A_0+\sum_{n\ge1}a_nv^n.
$$


另一方面，沿 τ=it→0，正实 q 的支配收敛给 b(it)→ξ_c/2，因为 q^{dm}/(1+q^{dm})→1/2 且其绝对值不超过 1/2。因此 u(iy)/(iy)→ξ_c/2，迫使 A_2=0、A_1=ξ_c/2。

结合 F 的 S 变换，有

$$
H_{c,d}(-1/z)=\left(-\frac i2+O(v^{M/4})\right)
\left(\frac{\xi_c}{2}z+A_0+\sum_{n\ge1}a_nv^n\right).
$$


由于前一个因子的常数项非零，最终得到严格等价

$$
\boxed{H_{c,d}\in\mathcal O^{\mathrm{an}}_{P_0}\iff\xi_c=0\iff\ell_N(c)=0.}
$$


若 ξ_c≠0，非零的 log v 项不会被任何有限分歧消除。若 ξ_c=0，则整条收敛局部展开均无对数项。这超出了有限 jet 消 log，也没有将有限极限直接冒充全阶全纯。

此处全纯是相对于真实参数 v 的全纯；一般只得到 x−1/16 的 1/e 次幂展开。它本身不声称 x 平面全局单值。

### 6.1 将整个候选基变成全纯

S_{c,d} 在该尖点也全纯：E 源的 S 展开因 A_2=0 而无常数项，F|_1S 的常数项非零。θ_x 作用于 v 展开最多降低 e 阶。故选定的有限组源导数及 θH 至多有有限阶极点。

当源基选取前 r 个连续 θ 导数时，P(x)=(1−16x)^r 足以清掉这些极点；若用其他导数下标，取超过最大下标的整数幂即可。P∈Z[x] 且 P(0)=1，乘 P 保持前述 LCM 分母上界和函数域线性独立性。

这种清极点仅在已排除对数项的嵌入有效；把 log v 乘 v 的有限次幂不会使其全纯。

### 6.2 可选的尖点值公式

令 C_c=Σ_{a∈I_N}c_a(N−2a)。Dirichlet 判别法与 Fourier 锯齿公式给

$$
\sum_{m\ge1}\frac{U_c(m)}m=\frac{\pi C_c}{2Ns_N}.
$$


对 g_U(it) 求导，并对收敛级数 ΣU(m)/m 作分部求和，可令 t→0，得

$$
g_{U_c}(it)=\frac{\xi_c}{2}-\frac{\pi^2C_c}{4Ns_N}t+o(t).
$$


由于 F(it)∼1/(2t)，在关系假设下，修好的尖点值为

$$
H_{c,d}(P_0)=-\frac{d\pi^2C_c}{8Ns_N}.
$$


这里的 π² 值是明确的 Tate 周期；它不提供原关系的反证。

## 7. 全部嵌入的精确边界，以及 Galois 传递不能免费使用

K 的嵌入由 b∈(Z/NZ)^×/{±1} 标记。系数共轭满足

$$
U_c^{\sigma_b}(m)=\sum_ac_a\frac{\sin(2\pi abm/N)}{\sin(2\pi b/N)},\qquad
\xi_{c,b}=\frac{2}{\sin(2\pi b/N)}\sum_ac_a\Lambda(\pi ab/N).
$$


因此 σ_b(H_{c,d}) 在同一指定尖点全纯，当且仅当 ξ_{c,b}=0。这里 σ_b(H) 的含义是逐系数作用，再作解析延拓；没有对超越实周期 ξ_c 本身擅自定义数域嵌入。

下面给出全部 N 的无条件非退化结论。

**命题。** 方阵 (Λ(πab/N))_{a,b∈I_N} 可逆。因此非零 c 至少有一个 ξ_{c,b}≠0。

**证明。** 设 χ 是模 N 的奇 Dirichlet 字符，由本原 χ*（导子 f）诱导，令 h=N/f，R=Π_{p|N,p∤f}p。单位筛和本原 Gauss 和给

$$
\sum_{a\in(\mathbb Z/N)^\times}\chi(a)e^{2\pi i an/N}
=\tau(\chi^*)\sum_{\substack{e\mid R\\h/e\mid n}}
\mu(e)\chi^*(e)\frac he\overline{\chi^*}(ne/h).
$$


将其乘 n^{-2} 并对 n≥1 求和，绝对收敛允许换序；每个 e 项令 n=(h/e)k，得到

$$
\sum_{a\in(\mathbb Z/N)^\times}\chi(a)\Lambda(\pi a/N)
=\frac{\tau(\chi^*)}{2ih}L(2,\overline{\chi^*})
\prod_{p\mid N,\ p\nmid f}(1-p\chi^*(p)).
$$


右侧非零：本原 Gauss 和非零，Re s=2 的 Euler 乘积非零，每个额外局部因子亦非零。奇字符构成单位群奇函数空间的复基，上述乘法卷积在字符基中为非零对角因子与字符取逆置换的乘积，故可逆。选取 ± 代表后即得所述方阵可逆。证毕。

这一命题只排除了所有嵌入对应的关系同时为零；它没有排除某一个指定实嵌入的关系。

更精确地，令 W_N 为原实周期求值的 Q 关系核。则 Milnor 猜想 B 等价于 W_N 在单位群的自然作用下稳定：若稳定，则一个关系的所有置换也是关系，前述可逆性迫使该关系为零；反方向由 W_N=0 立即成立。因此将“关系核具有 Galois 稳定性”作为免费中间引理，会把原难题直接藏进该引理。

### 7.1 本构造实际微分 rank 恰为 r+2

上述无条件非退化性还补全了第 5 节的 rank。

**命题。** 当 c≠0 时，设 r 是代数源 S_{c,d} 的微分 rank，则 H_{c,d} 的微分 rank 恰为 r+2；r 个独立源导数加上 H、θH 构成一个基。

**证明。** 原共同方程说明源及其导数均属于 H 的微分空间。假设在 K(x) 上有 aH+bθH+Σ_jc_jS_j=0，其中 S_j 为一组源基。选取 ξ_{c,b_0}≠0 的系数嵌入 σ_{b_0} 并作用于整个函数关系。

在该嵌入，取绕目标尖点 z↦z+M 的方向，它对应 U_M^{-1}=(1 0;−M 1)。第 6 节的精确展开给

$$
\Delta H=-\frac{M\xi_{c,b_0}}2\,\tau F\ne0.
$$


该闭路属于 Γ_1(M)，所以所有源函数及其 θ 导数不变。将继续后的函数关系减去原关系，除去非零常数，得到 a^{σ}τF+b^{σ}θ(τF)=0。再沿原点的 T:τ↦τ+1 继续；因为 x 与 F 在 T 下不变，两式相减给 a^{σ}F+b^{σ}θF=0。

两方程的行列式为

$$
F\,\theta(\tau F)-\tau F\,\theta F
=x\tau'F^2=\frac1{2\pi i(1-16x)}\ne0.
$$


故 a=b=0，继而所有 c_j=0。结合第 5 节的上界，rank 恰为 r+2。证明只对 K 中的系数施加嵌入；没有假定某个周期关系在其他嵌入仍成立。证毕。

## 8. 两慢行纯 LCM 阵列的精确费用和必要门槛

本节限定于 CDT 的一个明确预算证书：同一个坐标及同一组嵌入解析映射，m_0 行整系数函数，另有两行 type (1/d,1/d)，并且这 m=m_0+2 行已经证明在 K(x) 上独立。没有使用不同积分型分母、不同坐标、moving Wronskian 或额外凸性改进。

CDT 主论文 Theorem 8.0.1、Remark 8.0.6，以及 ICM 综述 Theorem 2.1，对这种每列先零、后同一常数的阵列给出

$$
\tau^{\flat\flat}(\mathbf b)
=\frac1{m^2}\sum_{i=1}^m(2i-1)\sum_jb_{ij}
=\frac{8m-8}{d m^2}.
$$


这对所指定的 capping 阵列是精确值：将两个非零行与最大的均匀分布指标配对，同时达到两列的上界。它不表示 H 的实际最小分母具有该费用。

令

$$
S=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,\qquad
E=\frac1{[K:\mathbb Q]}\sum_\sigma\iint\log|\phi_\sigma(z)-\phi_\sigma(w)|\,d\mu(z)d\mu(w).
$$


对已先验 holonomic 的函数，纯 LCM 的数域版本在 S>τ 时给 m(S−τ)≤E。数域平均的严格扩展及其有限处归一化，见仓库 `common-apery/new-budget/NUMBER_FIELD_RELAXED_CDT_ZH.md`；不能仅靠主论文 Remark 8.2.42 的字面 strong-σ 条件就略去这一步。

同一组 maps 对 m_0 个整系数函数单独适用零 type 判据，得到 E≥m_0S。因此若要以该阵列制造 m(S−τ)>E 的矛盾，就必须有

$$
2S\ge mS-E>m\tau=\frac{8m-8}{dm},
\qquad\boxed{S>\frac4d-\frac4{dm}.}
$$


这是该预算证书成功的必要条件。故全局共同叶若只证明某个 conformal radius R(M)>1，仅提供严格正的解析收益；它尚未证明越过上述定量门槛。将 µ(M) 个代数源方向写为零 type 行，也无法绕开基线 E≥m_0S。

若实际只有 t∈{1,2} 个独立的慢行，m=m_0+t，则同样的精确计算给

$$
\tau=\frac2d\left(1-\frac{m_0^2}{m^2}\right),\qquad
S>\frac4d-\frac{2t}{dm}.
$$


所以必须先确定实际 rank，不能将 rank 上界当成已知 rank。边界积分若发散，还必须缩小 maps 后重新核算 S 和 E；仅列出导数大于一不构成可用预算。

### 8.1 原始共同源与指定双抛物群映射的完整失败命题

下面只讨论这一组固定选择：原始 H_{c,d} 模块；上述纯 LCM 阵列；在周期为零的嵌入采用 G_M=〈T,U_M〉的共同叶映射，在其他嵌入采用原 q 圆盘映射或其缩圆，其中 U_M=(1 0;M 1)。不同共同叶、不同坐标、其他分母型、额外凸性修正及 moving Wronskian 不属于本命题范围。

共同叶的全局证明见 [GLOBAL_DISK_AND_WRONSKIAN_ZH.md](../GLOBAL_DISK_AND_WRONSKIAN_ZH.md) 第 3–5 节。它给出 conformal radius R_M=|φ_M'(0)|，以及有效上界

$$
\log R_M\le
\frac{2\pi^4}{3M^2}\frac1{1-(\pi^2/(3\lambda_M))^2},
\qquad
\lambda_M=\frac{M-2+\sqrt{M(M-4)}}2.
$$


其核心精确式为 log R_M=2π²Σ_{Γ_∞\G_M/Γ_∞, c≠0}c^{-2}；全局证明以正调和 Eisenstein 和构造 Green 函数，再用 continuant 控制双陪集和。本小节以该已另证的全局界为输入，独立闭合预算；不以有限数值拟合替代它。

M≥8 时 λ_M≥M−3≥5。使用 π²<10，有 1−(π²/(3λ_M))²>5/9，所以

$$
\log R_M<\frac{120}{M^2}.
$$


当 d=1 时，M≥8，故 log R_M<15/8<2。当 d≥2 时，M≥2Nd≥6d，故 log R_M<10/(3d²)≤5/(3d)<2/d。因此对全部 N≥3、d≥1，均有 log R_M<2/d。

在所有允许的嵌入映射中，目标修好者的导数不超过 R_M；其余原 q 映射的导数至多 1，缩圆后严格小于 1。因此其数域平均满足 S≤log R_M<2/d。

另一方面，第 8 节证明，任何有 t∈{1,2} 个慢行、m≥t 的这种阵列若要赢，必须满足 S>4/d−2t/(dm)≥2/d，矛盾。实际原始模块由第 7.1 节知 t=2、m=r+2；较一般的 t 表述也覆盖删行操作。

**结论：这份原始共同源、上述双抛物群 maps 与这一纯 LCM 阵列的组合，在全部 N、全部 d 上都不能闭合 CDT 反证。** 该结论完整支付了同一组整系数源行的几何基线；它没有排除本文构造产生的新全局单值叶，也没有排除多周期 Wronskian、真实相位抵消、其他坐标或更精细 holonomy 证书。

## 9. 本文完成与尚未完成的部分

已经完成：全部 N 的原关系系数编码；无隐藏常数项的权三模源；统一整数坐标及权一共同周期；全素数 LCM 分母；显式等级和有限代数源；微分阶数上界及相对于源 rank 的精确式 r+2；原关系与指定尖点全阶全纯的等价；逐嵌入的不同周期边界；上述两慢行纯 LCM 预算的严格必要门槛，以及它与指定双抛物群 maps 的全 N 失败命题。

仍需另外完成：对于超出第 8.1 节指定组合的新构造，建立可用全局映射的有效 S/E 估计、核准实际独立性及其全部分母，并取得能严格超过完整算术费用的负预算。其它文件中的共同单值叶和 moving Wronskian 构造应使用本文同一 x/F/level 归一化逐项对接。

## 原始参考资料

- NIST DLMF，θ 变换：https://dlmf.nist.gov/20.7 ，椭圆积分与 θ 的关系：https://dlmf.nist.gov/20.9 ，λ 函数定义：https://dlmf.nist.gov/23.15 。
- Calegari–Dimitrov–Tang，The linear independence of 1, ζ(2), and L(2,χ_{−3})，作者 PDF：https://math.berkeley.edu/~ytang/L2chi.pdf 。本节预算使用 Theorem 8.0.1、Remark 8.0.6；数域需核 Remark 8.2.42 及其证明。
- Calegari–Dimitrov–Tang，Arithmetic holonomy bounds and effective Diophantine approximation，ICM 2026 综述：https://math.berkeley.edu/~ytang/ICM.pdf ，Theorem 2.1 明确列出上述 capping 阵列及费用。
- 项目现有数域 relaxed 证明：https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/common-apery/new-budget/NUMBER_FIELD_RELAXED_CDT_ZH.md 。

