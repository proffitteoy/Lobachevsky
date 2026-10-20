# 第 8 条路线的实际解析增益：移动端点校正产生正指数逼近

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-moving-analysis.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。沿用 `notes-arithmetic.md` 的固定数域 Sobolev 辅助族，源版本 `c1415b65b05e3f5e670587fd0ad5226419b377ad`。

本文证明一个正向结论：对每个固定 N，存在仍位于原实圆分域 K 的移动校正辅助数，完整整数清分母为 exp(O_N(n))，全部嵌入以真正的正指数率逼近相应体积周期，且所有充分大 n 上同时对全部非零有理方向非零。这不是 Milnor 猜想的完整证明：目前得到的合法解析率尚未证明超过同一对象的完整算术费用。

## 1. 对象与精确配对

沿用

$$
R_q(x)=\frac12\sum_{a\in I_N}\frac{q_aU_a}{1-c_ax},\quad
D(x)=\prod_a(1-c_ax),\quad
\omega(x)=(1-x)^{-1/2},
$$


$$
\mathcal A[Q]=x^2Q-x(1-x^2)Q',\qquad
h_q(x)=\int_0^x\frac{R_q(t)}{\sqrt{1-t^2}}dt,\qquad
f_q(x)=\frac{h_q(x)}{x\sqrt{1+x}}.
$$


设 G_n=span_R{A[D x^j]:0≤j<n}，r_n=1−Π_{G_n}1，β_n 为原实际代数辅助数。则

$$
\xi_q-\beta_n(q)=\langle f_q,r_n\rangle_\omega,
\quad \langle g,r_n\rangle_\omega=0\ (g\in G_n),
\quad \|r_n\|_\omega\le\sqrt2.
\tag{1}
$$


这里的正交性针对实向量空间；分析时用于逼近的多项式允许具有实系数，不需要把周期当作代数数。

## 2. 一个足够的低费用移动校正

令 J_q=h_q(1)。在 x=1 附近有收敛展开

$$
f_q(x)=\frac{J_q}{x\sqrt{1+x}}
 +\sqrt{1-x}\sum_{j\ge0}b_j(q)(1-x)^j,
\qquad b_j(q)\in K.
\tag{2}
$$


所有 b_j 对 q 线性，b_0=−R_q(1)。其生成式为

$$
\sum_{j\ge0}b_j(q)y^{2j+1}
=-\frac1{(1-y^2)\sqrt{1-y^2/2}}
\int_0^y\frac{R_q(1-v^2)}{\sqrt{1-v^2/2}}dv.
\tag{3}
$$


因此存在只依赖 N 的 B,ρ>0，对全部实嵌入同时满足 |σb_j(q)|≤B||q||_1ρ^{-j}。

定义

$$
V_M(x)=\sum_{j=0}^M b_j(q)(1-x)^j,
\qquad W_M(x)=1-(1-x)^{M+1},
\qquad \overline V_M=W_MV_M.
\tag{4}
$$


W_M(0)=0；在 x=1，W_M−1 有 M+1 阶零点。故 \overline V_M 保留式 (2) 的前 M+1 个半整数系数，且 \overline V_M(0)=0。其次数至多 2M+1。这里不需要先证明 \overline V_M 在 M→∞ 时一致有界：下面的真实误差估计本身将给出全部嵌入的收敛。

设

$$
F_{q,M}(x)=f_q(x)-R_q(0)-\sqrt{1-x}\,\overline V_M(x),
\tag{5}
$$


$$
\widetilde\beta_{n,M}(q)
=\beta_n(q)+R_q(0)\|r_n\|_\omega^2
 +\int_0^1\overline V_M(x)r_n(x)dx.
\tag{6}
$$


式 (6) 属于 K，且有精确误差式

$$
\xi_q-\widetilde\beta_{n,M}(q)
=\langle F_{q,M},r_n\rangle_\omega.
\tag{7}
$$


F_{q,M}(0)=0。在 x=1，F_{q,M} 的非整数部分从 (1−x)^{M+3/2} 开始。其整数幂解析部分包含 J_q，但将通过正交性在分析中消去，不会写入式 (6) 的代数数据。

## 3. 逆伴随算子的全局解析桥梁

### 引理 1

若 F 在 [0,1) 解析、F(0)=0，并在 x=1 附近具有解析部分加 (1−x)^{M+3/2} 乘解析函数的展开，则

$$
Q(x)=\frac1{\sqrt{1-x^2}}
\int_x^1\frac{F(t)}{t\sqrt{1-t^2}}dt
\tag{8}
$$


满足 A[Q]=F，Q 在 x=0 解析，在 x=1 具有相同的第一个可能半整数指数 M+3/2。

证明：直接微分 √(1−x²)Q 即得 A[Q]=F。在 0，F(t)/t 解析，故没有对数奇点。选取终点 1 的积分常数去掉 A 的齐次解的 (1−x²)^{-1/2} 奇点。若 F 的局部项为 (1−x)^ν，则 A 在这个首项上乘以 1+2ν；ν≥0 时此系数不为零，故不改变其半整数指数。也可以对 (8) 逐项积分直接验证。

### 引理 2（固定复邻域、移动阶的有效上界）

置 x(θ)=(1+cosθ)/2。对 F=F_{q,M} 的式 (8)，令

$$
\psi_{q,M}(\theta)=Q(x(\theta))/D(x(\theta)).
$$


存在 δ_N>0、A_N≥1、C_N>0，与 q,M 无关，使 ψ 在闭区间 [0,π] 的复 δ_N 邻域解析，且

$$
\sup_{\operatorname{dist}(\theta,[0,\pi])\le\delta_N}
 |\psi_{q,M}(\theta)|
 \le C_N\|q\|_1 A_N^{M+1}.
\tag{9}
$$


在 θ=π 的全部奇阶导数为零；在 θ=0，奇阶导数 1,3,…,2M+1 为零。

证明如下。令 H(θ)=h_q(x(θ))。其导数有无奇点公式

$$
H'(\theta)=-\frac{R_q(x(\theta))\cos(\theta/2)}{\sqrt{1+x(\theta)}},
\qquad H(\pi)=0.
\tag{10}
$$


D(x(θ)) 与 1+x(θ) 在实区间上无零点。取一个固定较小的复管状邻域，选择 √(1+x) 的正实分支，则式 (10) 给 H 的全局解析延拓。θ=π 时 H 有二阶零点，恰好约去 x(θ) 的二阶零点，所以 f_q(x(θ)) 也解析。

式 (3) 的 Cauchy 系数上界给 V_M 在这个固定复邻域上的上界 C||q||A^M；W_M 是显式的 1−(1−x)^{M+1}，其上界同样为常数的 M 次幂。因此 F(x(θ)) 的上界为 C||q||A^{M+1}。

式 (8) 经过 θ 变换成为

$$
Q(x(\theta))=
\frac{1}{\sin(\theta/2)\sqrt{1+x(\theta)}}
\int_0^\theta
\frac{F(x(u))\cos(u/2)}{x(u)\sqrt{1+x(u)}}du.
\tag{11}
$$


在 u=π，F(0)=0 约去分母 x(u)；在 θ=0，积分的一阶零点约去 sin(θ/2)。通过固定嵌套复邻域上的 Cauchy 估计，约去这些可去奇点只增加依赖 N 的常数。再除以 D，即得 (9)。

θ=π 的偶性来自 x(π+v)=x(π−v)，以及 Q 在 x=0 的解析性。θ=0 时，式 (2)、(4) 给 F(x(θ)) 的奇幂从 θ^{2M+3} 开始；式 (11) 的核除显式 sin(θ/2) 外均为偶函数，积分后再除以该奇函数，仍从 θ^{2M+3} 才可能出现奇幂。这证明全部所需的端点消去。

该引理是实际的全局桥梁：终点校正控制 θ=0 的奇 jet；F(0)=0 则使逆 A 在另一端无对数。两者共同允许对同一个 G_n 使用有效的谱逼近。

## 4. 全阶误差定理

### 定理 A（有效的双参数误差）

存在只依赖 N 的常数 C_N>0、B_N≥1，使所有 n≥2、M≥2 及 q∈Q^{I_N} 满足

$$
\boxed{
|\xi_q-\widetilde\beta_{n,M}(q)|
\le C_N\|q\|_1 B_N^{M+1}
\frac{(2M+2)!}{(n-1)^{2M-1}}.
}
\tag{12}
$$


同一常数可对全部实嵌入同时选取。

证明：设 m=2M+2，为偶数。将 ψ_{q,M}(θ) 作余弦展开。对 k≥1，余弦系数为

$$
a_k=\frac2\pi\int_0^\pi\psi_{q,M}(\theta)\cos(k\theta)d\theta.
$$


分部积分 m 次时，全部边界项均含端点的奇阶导数 1,3,…,m−1；这些正好由引理 2 全部消去。于是由 Cauchy 估计

$$
|a_k|\le2C_N\|q\|_1A_N^{M+1}m!\delta_N^{-m}k^{-m}.
\tag{13}
$$


取次数 n−1 的 Chebyshev 截断 H_{n-1}(x)=a_0/2+Σ_{1≤k<n}a_kT_k(2x−1)。在 [0,1] 上 |T_k|≤1、|(T_k(2x−1))'|≤2k²，故

$$
\|Q/D-H_{n-1}\|_\infty
\le \frac{2C_N\|q\|_1A_N^{M+1}m!\delta_N^{-m}}{m-1}(n-1)^{1-m},
$$


$$
\|(Q/D-H_{n-1})'\|_\infty
\le \frac{4C_N\|q\|_1A_N^{M+1}m!\delta_N^{-m}}{m-3}(n-1)^{3-m}.
\tag{14}
$$


因为 A[D H_{n-1}]∈G_n，可以在 (7) 中精确减去它。A 是一阶固定系数算子，D 固定，所以

$$
|\langle F,r_n\rangle_\omega|
\le \|r_n\|_\omega\,
\|A[D(Q/D-H_{n-1})]\|_\omega
\le C'_N\big(\|Q/D-H_{n-1}\|_\infty+
\|(Q/D-H_{n-1})'\|_\infty\big).
$$


使用 m≥6，将 δ_N^{-2M-2} 与 A_N^{M+1} 合并为 B_N^{M+1}，便得到式 (12)。特别地，导数尾的幂确为 n^{3-m}=n^{1-2M}，没有遗漏 k² 的导数费用。

### 推论 B（真正的正指数率）

固定 ε>0，使 2ε√B_N<1，令 M_n=floor(εn)。则

$$
\limsup_{n\to\infty}\frac1n
\log|\xi_q-\widetilde\beta_{n,M_n}(q)|
\le -\gamma_N(\varepsilon),
$$


$$
\boxed{\gamma_N(\varepsilon)=2\varepsilon
\log\frac1{2\varepsilon\sqrt{B_N}}>0.}
\tag{15}
$$


证明：在 (12) 中用 (2M+2)!≤(2M+2)^{2M+2}，除以 n 取上极限。剩余多项式因子仅贡献 o(1)。Stirling 的 −2ε 项可进一步改善 (15)，这里保留更保守的显式合法率。

这个结论不要求原周期关系成立，是对全部目标周期的固定域代数逼近。在假定 ξ_q=0 的指定嵌入，才将其读成实际非零代数数的指数小量。

## 5. 算术与非零性仍是同一对象

算术支已经在 `notes-moving-arithmetic.md` 第 8 节逐素因子核对式 (6)。采用去掉重复 LCM 后的最新证书：记 d=n+degD+1，h_{N,n} 为同时清整 r_n、A^{-1}(1−r_n)/D 和残差权矩的整数，则有固定整数 a_0,a_1，使

$$
B_M^{\rm ar}=a_1^{M+1}8^M\operatorname{lcm}(1,\ldots,2M+1)
$$


清整全部 b_0,…,b_M；一个完整清分母量是

$$
h_{N,n}\,a_0\,B_M^{\rm ar}\,
\operatorname{lcm}(1,\ldots,d+2M+2).
\tag{16}
$$


它包含原固定阶 Schur 矩阵行列式分子带来的所有新素数，且对数为 O_N(n+M)。基础证书为 A_{N,n}=h_{N,n}a_0 L_d。移动校正的新增费用精确为 (M+1)log a_1+M log8+ψ(2M+1)+ψ(d+2M+2)−ψ(d)，其中 ψ(k)=log L_k。因此 M/n→ε 时，使用 ψ(k)∼k，新增率为 ε(log a_1+log8+4)。记某个经过验证的完整指数上界为

$$
\log a_{N,n,M}\le A_N^{\rm ar}n+B_N^{\rm ar,*}M+o(n+M).
\tag{17}
$$


由于 (12) 对全部实嵌入成立，M_n=floor(εn) 时，σ\widetildeβ_{n,M_n}(q) 趋于相应的完整 regulator 行。完整 regulator 矩阵可逆，故与原定理相同：存在 n_0(N,ε)，使所有 n≥n_0 上，q↦\widetildeβ_{n,M_n}(q) 是 Q^r→K 的同构，特别对所有非零有理 q 同时非零。

在 ξ_q=0 假设下，要真正闭合整数范数，仍须对同一合法 ε 验证

$$
\gamma_N(\varepsilon)>r\big(A_N^{\rm ar}+\varepsilon B_N^{\rm ar,*}\big),
\tag{18}
$$


或者改用实际分母理想得到更强的同对象预算。目前本文只证明左端严格正；没有证明 (18)。π 通道被合法地放进分析中的 G_n 逼近，不代表它能免费提高 (15) 的大小。

## 6. 方法事实与外部公式

本文的主误差证明只用显式算子积分、Cauchy 估计、余弦分部积分和 Chebyshev 导数界，可以独立复核。Chebyshev 及 Jacobi 的标准公式可参见 NIST DLMF 的 [生成函数](https://dlmf.nist.gov/18.12)、[导数公式](https://dlmf.nist.gov/18.9) 与 [经典正交多项式的定义](https://dlmf.nist.gov/18.3)。这些引用不承担式 (18) 的未证算术比较。

## 7. N=12 的一套明确合法常数与实际预算判断

这里给出可直接核验的常数，不以“存在正率”代替费用比较。N=12 时

$$
R_q(x)=\frac12\left(\frac{q_1}{1-\sqrt3x/2}
 +\frac{q_5}{1+\sqrt3x/2}\right),\qquad
D(x)=1-3x^2/4.
$$


在复管状域 T_{1/2}={dist(θ,[0,π])≤1/2}，由 cosh(1/2)<8/7 得

$$
|x(\theta)|,\ |1-x(\theta)|<15/14,\quad
|\sin(\theta/2)|,|\cos(\theta/2)|<21/20,
\quad |\sqrt{1+x(\theta)}|>9/10.
$$


又 √3/2<7/8，所以 |1±√3x/2|>1/16，|R_q(x(θ))|≤8||q||_1。式 (10) 给 |H'|≤10||q||_1；从 π 到 θ 的路径长度小于 4，故 |H|≤40||q||_1。在 |x|≥1/4 时直接除以 x√(1+x)；在 |x|<1/4 时用 h(x)/x 的原点收敛积分。两种情形共同给

$$
\sup_{T_{1/2}}|f_q(x(\theta))|\le256\|q\|_1.
$$


对式 (3) 的 B(z)=Σb_jz^j，在 |z|≤1/8 上有

$$
B(z)=-\frac1{(1-z)\sqrt{1-z/2}}
\int_0^1\frac{R_q(1-zt^2)}{\sqrt{1-zt^2/2}}dt,
\qquad |B(z)|\le64\|q\|_1.
$$


因此 |b_j|≤64||q||_1 8^j，继而由 (4)

$$
\sup_{T_{1/2}}|F_{q,M}(x(\theta))|
\le512\|q\|_1\,11^{M+1}=:S.
\tag{19}
$$


以下可去奇点的费用也可显式支付。在 T_{1/4} 上，F(x(θ)) 在 θ=π 有二阶零点。若 |θ−π|≤1/4，使用以 π 为中心、半径 1/2 的 Cauchy 级数，得到 |F|≤8S|θ−π|²；而 |x|≥|θ−π|²/16。若 |θ−π|≥1/4，则 |x|≥1/256。这给 |F/x|≤256S。式 (11) 的被积函数绝对值≤512S，积分绝对值≤2048S；在 θ=0 处用积分的一阶零点约去 sin(θ/2)，其他地方直接估计。统一得到 |Q|≤2^{17}S。

在该域 |D|≥1−(3/4)(15/14)²>1/8，因此

$$
\sup_{T_{1/4}}|\psi_{q,M}|
\le2^{29}\|q\|_1\,11^{M+1}.
\tag{20}
$$


所以可以在引理 2 中明确取 δ_{12}=1/4、A_{12}=11。式 (12) 可明确写为

$$
\boxed{
|\xi_q-\widetilde\beta_{n,M}(q)|
\le2^{32}\|q\|_1\,176^{M+1}
\frac{(2M+2)!}{(n-1)^{2M-1}}.
}
\tag{21}
$$


两实嵌入只是交换 ±√3，所以上述全部常数同时适用。使用完整 Stirling 而非 (15) 的粗阶乘估计，可得合法率

$$
\gamma_{12}^{\rm St}(\varepsilon)
=2\varepsilon\left(1-\log(2\varepsilon\sqrt{176})\right).
\tag{22}
$$


这个明确 majorant 的最大值为

$$
\max_{\varepsilon>0}\gamma_{12}^{\rm St}(\varepsilon)
=\frac1{\sqrt{176}}<0.076,
\quad \varepsilon_{\max}=\frac1{2\sqrt{176}}.
$$


它没有闭合当前整数范数。即使采用算术支已经去掉重复 LCM 的最新证书，并暂且完全不计原 a_{N,n} 与 b_j 的整化费用，式 (16) 仍包含 L_{d+2M+2}。由 binom(2k,k) 整除 L_{2k}、binom(2k,k)≥4^k/(2k+1)，可得 log L_m≥(m−1)log2−O(log m)。因此这个明确选定的 scalar 证书的对数成本至少为

$$
(1+2\varepsilon)\log2\,n-o(n).
$$


K 的次数为 2，使用该证书清整的范数费用至少有 2(1+2ε)log2>1.386 的线性系数，而式 (22) 的最大合法收益小于 0.076。这里严格比较的是**当前所选清分母证书与当前解析 majorant**；不是新辅助数实际分母理想的下界，也不排除重做精确约消或更锐利的解析估计。

结论是：移动消去已经将原先仅知收敛的误差提升为可证明的正指数率，但这套具体常数仍远不足以支付最新简化的清整费用。要走到原猜想，必须进一步改变费用或得到明显强得多的同对象分析，不能把本定理当作整数范数已经趋零。

## 8. 避开 Gram 逆的具体替代：固定宽度的 Jacobi 频带

下面给出一个实际定义的新辅助族。它不求逆 B_d，也不再使用最小范数残差。其完整清分母仍为 exp(O_N(m))；实际费用是否降低须计算和估计这个新对象，不能只看未清整行列式的实大小。

记 t=deg D、p_k(x)=P_k^{(-1/2,0)}(2x−1)。令 C 为原多项式约束映射：g↦(g(0),λ(g),S 的系数)，其中 g=g(0)+λ(g)x+A[P]、P=DH+S。定义固定阶矩阵

$$
\mathcal C_m=(C(p_m),C(p_{m+1}),\ldots,C(p_{m+t+1})).
\tag{23}
$$


### 定理 C（频带残差充分大阶存在且范数下降）

所有充分大 m 上，\mathcal C_m 可逆。令

$$
(a_{m,0},\ldots,a_{m,t+1})^T=\mathcal C_m^{-1}e,
\qquad r_m^{\rm band}=\sum_{j=0}^{t+1}a_{m,j}p_{m+j}.
\tag{24}
$$


则所有 a_{m,j}∈Q、a_{m,j}=O_N(1)，并且

$$
C(r_m^{\rm band})=e,\quad r_m^{\rm band}(0)=1,
\quad \|r_m^{\rm band}\|_\omega=O_N(m^{-1/2}),
$$


$$
r_m^{\rm band}\perp\mathbb R[x]_{<m},\qquad
r_m^{\rm band}\perp G_{m-t-2}.
\tag{25}
$$


最后一个下标是精确的：G_n 的最高次数为 n+t+1，必须不超过 m−1。

### 证明：把原余式约束化为不同外点的增长

首先有精确身份

$$
\lambda(g)=\frac1\pi\int_{-1}^1
\frac{g(u)-g(0)}{u\sqrt{1-u^2}}du.
\tag{26}
$$


对 D 的每个非零实根 s（均满足 |s|>1），定义

$$
L_s(g)=\int_{\operatorname{sgn}s}^{s}
\frac{g(u)}{u\sqrt{u^2-1}}du.
$$


由 A[P]=g−g(0)−λ(g)x 在 |x|>1 的积分因子公式得

$$
L_s(g)=\sqrt{s^2-1}\,P(s)
 +A_sg(0)+B_s\lambda(g),
\quad A_s=\arccos(1/|s|),\quad
B_s=\operatorname{sgn}(s)\operatorname{arcosh}|s|.
\tag{27}
$$


这是一个固定可逆的行变换：S 的系数与 S(s)=P(s) 的值通过根的 Vandermonde 矩阵互换，再按 (27) 加入前两行。注意经过这个变换，Cr=e 的右端变为 (1,0,A_s)，不能错误地仍取 (1,0,…,0)。式 (27) 只用于分析，不把 A_s、B_s 放入算术矩阵 (23)。

对于 x∉[0,1]，定义实数

$$
z(x)=2x-1+\operatorname{sgn}(2x-1)
\sqrt{(2x-1)^2-1},\qquad |z(x)|>1.
$$


Jacobi 生成式的最近平方根奇点给出，在外区间的紧集上一致地

$$
p_k(x)=c(x)z(x)^k k^{-1/2}(1+O(k^{-1})),
\quad c(x)=\{2\pi(1+z(x)^{-1})\}^{-1/2}>0.
\tag{28}
$$


这个式子可以直接从

$$
\sum_{k\ge0}p_k(x)u^k
=\frac{\sqrt{1+R-u}}{\sqrt2R},\qquad
R=\sqrt{(1+u)^2-4xu}
$$


在 u=z(x)^{-1} 展开并使用 [u^k](1−zu)^{-1/2}=z^k binom(2k,k)/4^k 得到；下一非解析项只产生相对 O(k^{-1})。

将 (28) 用于 (26)、(27) 的实积分。λ 的主项来自 u=−1，那里 log|z(u)| 的导数为 −1/√2，积分权为非零常数乘 (u+1)^{-1/2}，故

$$
\lambda(p_k)=\gamma_0z(-1)^k k^{-1}(1+O(k^{-1})),
\qquad \gamma_0\ne0.
\tag{29}
$$


L_s 的主项来自 u=s；其端点权非零，普通端点 Laplace 积分给

$$
L_s(p_k)=\gamma_sz(s)^k k^{-3/2}(1+O(k^{-1})),
\qquad \gamma_s=\frac{c(s)}{\sqrt{s(s+1)}}\ne0.
\tag{30}
$$


负 s 的情形换元 u=−v 后端点 Laplace 相同。离主端点固定距离的部分以严格较小的指数增长；u=0 附近 (26) 的可去奇点可以用多项式导数控制，不影响 (29)。因此上述渐近也足以对固定的 j=0,…,t+1 同时使用。

矩阵 (23) 经过 (27) 的固定行变换，再依次按 (−1)^m、γ_0z(−1)^m/m、γ_sz(s)^m/m^{3/2} 归一化各行，收敛到以

$$
-1,\ z(-1),\ \{z(s):D(s)=0\}
$$


为节点的方形 Vandermonde 矩阵。这些节点两两不同；D 的根既不在 [−1,1]，也不重合。因此极限可逆，\mathcal C_m 充分大可逆。

归一化后的右端第一项为 (−1)^m，其余项指数趋零。因此所有解系数 a_{m,j} 一致有界。Jacobi 正交范数为 (2k+1/2)^{-1}，遂给 (25)。Cr=e 的代数结论由定义直接成立。证毕。

### 同一个周期的新的实际辅助数

由 Cr=e，存在唯一多项式 H_m∈Q[x] 使

$$
1-r_m^{\rm band}=A[D H_m].
$$


定义

$$
\beta_m^{\rm band}(q)=\int_0^1U_q(x)H_m(x)dx\in K.
\tag{31}
$$


则 ξ_q−β_m^{band}=⟨f_q,r_m^{band}⟩_ω。全部嵌入因 (25) 收敛，完整 regulator 极限再次给所有充分大 m 上的有理同构和所有非零方向同时非零。

对该族作 (4) 的移动半整数校正时，常数 R_q(0) 的校正**自动为零**，因为 ∫r_m^{band}ω=0。实际移动辅助数仅为

$$
\widetilde\beta_{m,M}^{\rm band}(q)
=\beta_m^{\rm band}(q)
 +\int_0^1\overline V_M(x)r_m^{\rm band}(x)dx.
\tag{32}
$$


在分析中仍可以自由减去 R_q(0)，使 F(0)=0。对有效阶 n=m−t−2 应用第 4 节的同一 Chebyshev 逼近；(25) 给新的误差估计，且 M=floor(εm) 具有同样的正指数率 (15)。全部嵌入再次同时有效。

### 算术费用：已证边界与未证改进

固定阶矩阵 (23) 的所有条目由原 C 和显式 Jacobi 系数组成，有 exp(O_N(m)) 的共同分母与清整后高度。Cramer 公式完整纳入其行列式的所有新素数；r_m^{band} 与 H_m 因而具有 exp(O_N(m)) 的共同清分母。式 (31)、(32) 的普通矩仅再付一个相应次数的 LCM。故完整 scalar 仍为 exp(O_N(m+M))。

上述证明还精确给出未清整行列式的实指数

$$
\lim_{m\to\infty}\frac1m\log|\det\mathcal C_m|
=\log|z(-1)|+\sum_{D(s)=0}\log|z(s)|.
\tag{33}
$$


这是一个可实际核对的费用重构方向：新族以单次外点频带矩阵替代原 Gram 逆。不过 (33) 不是行列式分子的增长率，也不是实际分母理想的增长率；清整矩阵条目仍会付出有限处费用。本文没有以“少一个 Gram 平方”为由声称已经将完整分母费用减半。
