# 一般分母 Legendre 逼近的大公因子：逐项约消的精确指数与求和后局部判据

日期：2026-09-25。对象：`proffitteoy/Lobachevsky` 中一般分母的 Milnor 猜想 B。

**状态：本报告未证明 Milnor B，也未证明最后的全处高度上界。** 本轮证明了任意固定偶分母、任意固定非零整数方向的逐项公因子精确渐近，包括方向自身的全部初始圆分消去；证明了这个固定双重和展开中，逐项抽取公因子的最强整性证书仍不足以收尾；给出求和后额外约消的逐素数精确公式。后者的全局指数下界尚未建立。不能将限定于逐项抽因子的结果扩大成对所有大公因子方法的否定。

全阶推导是本轮给出的自足论证，未主张文献优先权，尚未经独立同行审稿。有限复算不能承担无限量词。没有修改远程仓库。

## 1. 输入与修正后的验收条件

使用前一轮一般分母报告 [R1] 的 Legendre 构造。原始目标、奇分母的有理约化以及主证明的证据边界以 [R2] 为准。奇数 N 先经固定的有理可逆矩阵转到 M=2N；偶数 N 取 M=N。固定分母后清除这个有理矩阵的分母，只改变下文依赖于方向的固定常数。

固定偶数 M≥4，置 h=M/2、r=φ(M)/2、ζ=exp(2πi/M)、K=Q(ζ+ζ⁻¹)。定义 u_k=(ζ^k−ζ⁻k)/(ζ−ζ⁻¹)。它们为代数整数、以 M 为周期，并满足二阶整数递推。由于 M 为偶数，有 r≤h/2。原目标统一归一化为 ξ_a=∑_{k≥1}u_{ak}/k²，其中 a 遍历 I_M={a:0<a<M/2,(a,M)=1}。

次数先记为任意整数 n；只在范数反证的最后取 n=p 为充分大的好素数。对固定 q∈Z^r\{0}，记

$$
U_q(k)=\sum_{a\in I_M}q_a u_{ak},\qquad
w_{0,n}=1,\qquad
w_{j,n}=\frac12\binom nj\binom{n+j}j\quad(1\le j\le n).
\tag{1}
$$

这些权重是整数，因为中央二项式系数 binom(2j,j) 在 j≥1 时为偶数。它们对应正核 (1+P_n(1−2u))/2。定义

$$
\begin{aligned}
T_n&=hn+r,&\mathscr L_n&=\operatorname{lcm}(1,\ldots,T_n),\\
A_n&=\sum_{j=0}^n w_{j,n}=\frac{1+P_n(3)}2,&D_n&=A_n\mathscr L_n^2,\\
B_n(q)&=\sum_{j=0}^n w_{j,n}\sum_{k=1}^{hj+r}\frac{U_q(k)}{k^2},&
\beta_n(q)&=\frac{B_n(q)}{A_n}.
\end{aligned}
\tag{2}
$$

前一轮已给出 A_n≈常数·ρ^n/√n，ρ=3+2√2，以及指定嵌入的误差 O_{M,q}(A_n⁻¹)。所有其他嵌入有界；充分大的好素数次数 p 上 β_p(q)≠0。这里继续使用这些输入，不把它们重新计为本轮结果。[R1, §§3.1–3.3]

令 X_n=D_nβ_n∈O_K，分母理想记为 d(β_n)，并定义整理想

$$
\mathfrak g_n=(D_n,X_n),\qquad
C_n=\log N\mathfrak g_n.
\tag{3}
$$

由每个素理想处取最小赋值得到精确恒等式

$$
H_{\rm fin}(\beta_n)=r\log D_n-C_n.
\tag{4}
$$

如果 M_{X_n} 是任意整基下的乘法矩阵，Smith 不变量为 s_{1,n},…,s_{r,n}，则 C_n=∑_i log gcd(D_n,s_{i,n})。这是理想 (D_n,X_n) 在整数格上的指数公式。

在反设 q·ξ=0 下，充分条件为 H_fin(β_p)−log A_p→−∞。所以当前大公因子路线的**精确**目标是

$$
C_p-\bigl((r-1)\log A_p+2r\log\mathscr L_p\bigr)
\longrightarrow+\infty
\tag{5}
$$

沿同一无限好素数子列成立。届时非零主分式理想的范数给出 1≤常数·exp(H_fin)/A_p→0。

这里纠正上一条答复中的简写：仅写“C_p>cp−o(p)”不能保证正余量趋于无穷。严格较大的线性系数是充分条件；达到临界系数时，必须保留并控制低阶差值。式 (5) 不存在这种歧义。它是当前逼近族的一条充分收尾条件，未建立它与原主猜想的反向等价。

## 2. 固定方向能够消去多少个初始 Fourier 项

定义

$$
m=m(q)=\min\{k\ge1:U_q(k)\ne0\}.
\tag{6}
$$

### 引理 2.1

m 存在，且 1≤m≤r≤h/2。

**证明。** 写 t_a=ζ^a+ζ⁻a。递推给出 u_{ak}=u_a Q_{k-1}(t_a)，其中 Q_{k-1} 是首一的 k−1 次多项式。各 u_a 非零，各 t_a 两两不同。因此矩阵 (u_{ak})_{1≤k≤r,a∈I_M} 的行列式是非零的 Vandermonde 乘积。若 U_q(1),…,U_q(r) 全为零，该矩阵会有非零核，矛盾。偶数 M 的 φ(M)≤M/2 给出 r≤h/2。证毕。

### 引理 2.2

对素数 ℓ∤M，令 σ_ℓ(ζ)=ζ^ℓ。则

$$
U_q(t\ell)=u_\ell\,\sigma_\ell(U_q(t)).
\tag{7}
$$

特别地，U_q(tℓ)=0 当且仅当 U_q(t)=0。

**证明。** 直接将 u_k 的分子、分母施加 σ_ℓ，得到 σ_ℓ(u_k)=u_{kℓ}/u_ℓ，再利用 q 的系数为有理整数。证毕。

式 (7) 作用于明确的有限代数数，没有对未知的实周期关系施加 Galois 自同构。

非零 U_q(k) 只取有限多个代数整数值。因而除去依赖 M,q 的固定有限素数集，这些非零值在所有相应素理想处都是单位。这一点用于把标量逐项 gcd 和最强理想逐项 gcd 比较。

## 3. 逐项标量公因子的精确指数

先对固定 q 的圆分坐标完成求和，删去 U_q(k)=0 的项，然后考虑式 (2) 中仍然保留的 j,k 双重和。定义

$$
G_{n,q}=
\gcd_{\substack{0\le j\le n,\ 1\le k\le hj+r\\U_q(k)\ne0}}
\left[w_{j,n}\left(\frac{\mathscr L_n}{k}\right)^2\right].
\tag{8}
$$

这里未把求和后才成立的整除提前计入。j=0,k=m 这一项始终存在，故 $G_{n,q}\mid(\mathscr L_n/m)^2$，尤其 $G_{n,q}\mid\mathscr L_n^2$。

### 定理 3.1：精确的逐项公因子斜率

对每个固定偶数 M≥4 及固定非零 q，有

$$
\boxed{\displaystyle
\log G_{n,q}=\kappa_{h,m}n+o_{M,q}(n),\qquad
\kappa_{h,m}=2h\left(1-\frac1m\right)+\frac{m}{h-m}.}
\tag{9}
$$

该结论覆盖所有整数次数 n→∞，不要求 n 为素数。

更精确地，设

$$
a_n=\frac{hn+h-r-1}{h-m},\qquad
b_n=\frac{hn+r}{m}.
\tag{10}
$$

则当 n 充分大、ℓ 为大于 √T_n 的素数时，有

$$
\boxed{\displaystyle
v_\ell(G_{n,q})=
\mathbf 1_{\{n<\ell\le a_n\}}+
2\mathbf 1_{\{b_n<\ell\le T_n\}}.}
\tag{11}
$$

这里 n<a_n≤b_n≤T_n；两个区间不重叠。

### 证明

**第一步：权重的素数赋值。** 对 ℓ>√T_n 且 ℓ>2，由 T_n≥2n，所有相关阶乘的 ℓ² 项消失。对 j≥1，阶乘计数直接给出

$$
v_\ell(w_{j,n})=
\left\lfloor\frac{n+j}{\ell}\right\rfloor
-\left\lfloor\frac{n-j}{\ell}\right\rfloor
-2\left\lfloor\frac j\ell\right\rfloor.
\tag{12}
$$

同时 $v_\ell(\mathscr L_n)=1$。n 充分大后，这里所有 ℓ 也都不整除固定的 M。

**第二步：ℓ≤n 的情形。** 取 j=ℓ floor(n/ℓ) 及 k=mℓ。由于 j≥ℓ、m≤h/2，k≤hj+r。由 (7)，U_q(k)≠0。把 n=aℓ+b、0≤b<ℓ 代入 (12)，得到 v_ℓ(w_{j,n})=0。此项中的 $\mathscr L_n^2/k^2$ 也为 ℓ 单位，所以 gcd 的 ℓ 赋值为零。

**第三步：ℓ>n 且 mℓ>T_n。** 截断中出现的 ℓ 倍数都形如 tℓ，其中 t<m；由 (7) 它们全被 U_q(tℓ)=0 删去。剩余每项均含 ℓ²，而 j=0,k=m 达到赋值恰为 2。因此 v_ℓ(G)=2。

**第四步：ℓ>n 且 mℓ≤T_n。** 第一个未消失的 ℓ 倍数为 mℓ，它从

$$
j_0=\left\lceil\frac{m\ell-r}{h}\right\rceil
\tag{13}
$$

开始进入截断。由 n<ℓ，式 (12) 简化成 v_ℓ(w_{j,n})=1 当且仅当 j≥ℓ−n，否则为零。其他未消失的倍数 tℓ 满足 t≥m，进入截断的 j 不会更早。因此所有这些项都被 ℓ 整除，当且仅当 j_0≥ℓ−n；这是 gcd 恰含一次 ℓ 的充分必要条件。整数取整给出

$$
j_0\ge\ell-n
\quad\Longleftrightarrow\quad
(h-m)\ell\le hn+h-r-1.
\tag{14}
$$

若条件不满足，j=j_0,k=mℓ 的项给出赋值零；满足时该项给出赋值一。其余非倍数项的赋值至少为二，所以不会改变最小值。

合并即得 (11)。区间次序来自 m≤r≤h/2；例如 (h−m)(hn+r)−m(hn+h−r−1)=h(h−2m)n+h(r−m)+m≥0，故 a_n≤b_n。

**第五步：对全部素数求和。** 由于 $G\mid\mathscr L_n^2$，所有 ℓ≤√T_n 的总贡献为 O_M(√n log n)。固定坏素数也可并入该项。由 (11)，若 θ(x)=∑_{ℓ≤x}logℓ，则

$$
\log G_{n,q}
=\theta(a_n)-\theta(n)
+2\theta(T_n)-2\theta(b_n)
+O_M(\sqrt n\log n).
\tag{15}
$$

素数定理给出 θ(x)=x+o(x)；这也是从 π(x)≈x/log x 经分部求和得到的标准等价形式。[S1] 代入各端点，线性系数恰为 h/(h−m)−1+2h−2h/m，即 (9)。证毕。

该定理已经计入了非一般位置的 q。m=1 时，斜率仅为 1/(h−1)；m 较大时，删去零 Fourier 项确实可以带来很大的线性收益。不能只用 m=1 的结论断言所有关系方向都没有大约消。

## 4. 允许代数公因子后的最强逐项证书

对式 (8) 中的非零项定义

$$
X_{j,k}=w_{j,n}\left(\frac{\mathscr L_n}{k}\right)^2U_q(k),\qquad
\mathfrak t_n=(D_n,\{X_{j,k}\}_{j,k}),\qquad
C_n^{\rm term}=\log N\mathfrak t_n.
\tag{16}
$$

这里 t_n 同时允许代数整数的逐项公因子，因而比只抽出标量 G 的证书更强。由于 X_n=∑X_{j,k}，有 g_n⊆t_n，故 C_n≥C_n^term。

### 定理 4.1

存在仅依赖 M,q 的正整数 K_q，使每个 n 均有

$$
G_{n,q}^{\,r}\mid N\mathfrak t_n,
\qquad
\frac{N\mathfrak t_n}{G_{n,q}^{\,r}}\mid K_q.
\tag{17}
$$

可以取 K_q 为 k=0,…,M−1 中全部非零 U_q(k) 的绝对范数之积。因此

$$
C_n^{\rm term}=r\log G_{n,q}+O_{M,q}(1).
\tag{18}
$$

**证明。** 对每个素理想 P，标量系数的最小 P 赋值是 v_P(G)。每个 U_q(k) 都为代数整数，所以 v_P(t_n)≥v_P(G)；D_n 也被 G 整除。另一方面，选一个标量系数达到最小赋值的项，得到 v_P(t_n)≤v_P(G)+max_{U_q(k)≠0}v_P(U_q(k))。后面的最大值不超过全部非零 U_q(k) 的赋值之和，且只有固定有限多个 P 会非零。对各 P 取范数，即得 (17)。证毕。

定义这张逐项整性证书的分母成本

$$
H_n^{\rm term}=r\log D_n-C_n^{\rm term}.
\tag{19}
$$

真实 H_fin(β_n)≤H_n^term。这个不等式的方向至关重要：下面给出的 H_n^term 下界**不是**真实 H_fin 的下界。

### 推论 4.2：逐项抽取公因子仍不能收尾

记

$$
\lambda_{h,m}=2h-\kappa_{h,m}
=\frac{2h}{m}-\frac{m}{h-m}.
\tag{20}
$$

则

$$
\begin{aligned}
H_n^{\rm term}
&=r\log A_n+r\lambda_{h,m}n+o(n),\\
H_n^{\rm term}-\log A_n
&=\bigl((r-1)\log\rho+r\lambda_{h,m}\bigr)n+o(n).
\end{aligned}
\tag{21}
$$

而 λ_{h,m}≥3。因此即使取最有利的允许方向，逐项约消后仍剩一个至少为 ((r−1)logρ+3r)n 的正线性成本。

**证明。** 素数定理及高次素数幂的 o(T_n) 贡献给出 $\log\mathscr L_n=hn+o(n)$。结合 (9)、(18) 得第一式，再用 log A_n=n logρ−(1/2)log n+O(1)。令 t=m/h≤1/2，则 λ=2/t−t/(1−t) 是 t 上严格递减的函数，在 1/2 处取值 3。证毕。

还有一个简单的归一化解释：双重和中始终有 j=0,k=m 这一项 U_q(m)/(A_n m²)。这个固定非零代数分子只能与 A_n 约掉固定的理想因子；因此逐项统一清分母至少保留 r log A_n−O_{M,q}(1) 的成本。定理 (21) 进一步精确计入了截断分母尚未消掉的部分。

**适用边界。** 推论约束的是当前固定双重和表示上的逐项抽因子，已经允许先合并圆分坐标并删去精确零项。它不约束先对 j 求和、对 k 做望远镜消去、建立新的超几何恒等式、改变逼近族，或任何依赖完整和的新增整除。不能因此断言当前真实分母必然超过临界值。

## 5. 真正还需要的求和后约消

将额外约消单独定义为

$$
R_n(q)=C_n(q)-C_n^{\rm term}(q)\ge0.
\tag{22}
$$

代入 (5)，精确收尾条件现在是

$$
\boxed{\displaystyle
R_p(q)-\bigl((r-1)\log A_p+2r\log\mathscr L_p-C_p^{\rm term}\bigr)
\longrightarrow+\infty.}
\tag{23}
$$

括号的线性系数已由本轮定理算出：

$$
\Gamma_{h,r,m}=(r-1)\log\rho+r\lambda_{h,m}\ge(r-1)\log\rho+3r.
\tag{24}
$$

因此 liminf R_p/p>Γ 是一个充分的严格指数条件。若等于 Γ，则要回到 (23) 检查低阶项。

**本轮没有证明 (23)，也没有证明 R_p=o(p)。** 此处保留的是一个原先没有计算清楚的、真正依赖求和的算术增益；不能用表中有限值代替它。式 (23) 的价值在于式 (24) 的临界常数现在已经完成全阶计算，而不是再次给同一个未证量改名。

## 6. 求和后约消的精确局部公式

对 j≥0 定义尾权重 W_{j,n}=∑_{t=j}^n w_{t,n}，并置 j(k)=max(0,ceil((k−r)/h))。交换有限和得到

$$
B_n(q)=\sum_{k=1}^{T_n}\frac{W_{j(k),n}U_q(k)}{k^2}.
\tag{25}
$$

这一步会产生新的整除，不能由定理 3.1 的逐项因子替代。

### 定理 6.1：大素数处的模平方判据

设 $\sqrt{T_n}<\ell\le T_n$、$\ell\nmid2MA_n$。定义 $\mathcal O_K/\ell^2\mathcal O_K$ 中的元素

$$
Z_{\ell,n}(q)=
\sum_{t=1}^{\lfloor T_n/\ell\rfloor}
\frac{W_{j(t\ell),n}}{t^2}U_q(t\ell)
\pmod{\ell^2}.
\tag{26}
$$

这里 t<ℓ，所以逆平方有意义。则

$$
\ell^2 B_n(q)\equiv Z_{\ell,n}(q)\pmod{\ell^2O_{K,(\ell)}}.
\tag{27}
$$

取 Z 的任意整数坐标提升，并令其乘法矩阵的 Smith 不变量为 z_1,…,z_r；零不变量的赋值按 +∞ 处理。置

$$
d_1=\#\{i:\ell\mid z_i\},\qquad d_2=\#\{i:\ell^2\mid z_i\}.
\tag{28}
$$

则

$$
v_\ell(N\mathfrak g_n)=d_1+d_2,\qquad
v_\ell(N\mathfrak d(\beta_n))=2r-d_1-d_2.
\tag{29}
$$

在实圆分整幂基 t=ζ+ζ⁻¹ 下，若 f_M 是 t 的最小多项式，z(t) 表示 Z mod ℓ，则另有 d_1=deg gcd(f_M,z) mod ℓ。

**证明。** 将 (25) 乘 ℓ²。ℓ∤k 的项模 ℓ² 为零；k=tℓ 的项变为式 (26)。由于 ℓ²>T_n，不出现更高幂的倍数。且 $\mathscr L_n/\ell$ 在 ℓ 处为单位，所以 $X_n=\mathscr L_n^2B_n$ 与 Z 只相差一个局部单位因子。又因 ℓ∤A_n，v_ℓ(D_n)=2。Smith 公式给出局部 gcd 指数 ∑min(2,v_ℓ(z_i))=d_1+d_2，分母指数为 2r 减去此数。

模 ℓ 的乘法映射是在 F_ℓ[t]/(f_M) 上乘 z。它的核维数等于 deg gcd(f_M,z)，也等于 Smith 不变量中被 ℓ 整除的个数。证毕。

模 ℓ 非零只会检测第一层，不能跳过 d_2。实际求和后的指数收益是所有有限素数处这种约消的总和；仅核对次数素数 p 一处不够。

### 6.2 包含所有素数与归一化素数的一般公式

上面的简式不涵盖 ℓ|A_n。一般取 $\nu=v_\ell(\mathscr L_n)$、$a=v_\ell(A_n)$、$e=a+2\nu$，只需处理 $e>0$ 的素数。对每个 k，写 k=ℓ^{b_k}k_0、ℓ∤k_0，定义

$$
Z^{(e)}_{\ell,n}(q)=
\sum_{k=1}^{T_n}
W_{j(k),n}U_q(k)\,
\ell^{2\nu-2b_k}k_0^{-2}
\pmod{\ell^e}.
\tag{30}
$$

这是 ℓ^{2ν}B_n 的整数局部表示。X_n 与它相差局部单位。若其乘法矩阵 Smith 不变量为 z_i，则

$$
v_\ell(N\mathfrak g_n)=\sum_{i=1}^r\min(e,v_\ell(z_i)).
\tag{31}
$$

该公式只用 O_K 作为自由 Z_ℓ 模，不要求 ℓ 在 K 中不分歧。式 (30)–(31) 给出含 A_n 素因子的完整接口；包内全局 Smith 计算直接验证真实理想范数，没有用未检查的局部假设跳过这些素数。其中 `local_residues.json` 验证较短的 (26)–(29)，`all_prime_layers.json` 在 n=23 时逐一验证全部标准分母素数处的 (30)–(31)，包括整除 A_n 和 M 的素数。

## 7. 有限精确复核

运行环境和时长见 `results/summary.json`。当前记录为 Python 3.13.5、SymPy 1.14.0；脚本全部成功，93 份全局记录、3985 项大素数模平方检查，另有 1689 项包含归一化素数和分歧素数的全层局部检查。覆盖 M=8,10,14,16,18,20,22,24,26,28,30,32，次数 n=23,47,97。

每个 M 使用 e_1、一个固定交替整数方向，以及用有理零空间选出的初始 Fourier 消去方向；重复方向去重。没有把任何方向假定为真实的周期关系。次数和方向选择用于有限复核，不用于外推定理。

复核内容包括：式 (11) 中全部适用素数的精确赋值；全局乘法 Smith 与逐项理想 HNF 的相容性；式 (17) 的固定范数界；小次数下独立求和顺序重建 X_n；式 (27) 的完整模 ℓ² 同余；式 (29) 的局部与全局 Smith 指数一致；模 ℓ 多项式 gcd 的维数解释。

脚本使用 t=ζ+ζ⁻¹ 的整幂基。其整性可从 O_{Q(ζ)}=Z[ζ] 推出：任意整数多项式在 ζ²−tζ+1 下写成 A(t)+ζB(t)，复共轭不变性迫使 B(t)=0，所以 O_K=Z[t]。乘法矩阵在这个整基上计算。

表中每个数是精确整数范数取自然对数后的显示值，保留六位小数；整数本身完整保存在 JSON。临界系数 Γ 是全阶定理给出的值，R_97/97 只是单阶实际额外约消。

| M | 固定 q | m(q) | 临界系数 Γ | 实际 R_97/97 | 实际 H_fin(β_97)/97 |
|---:|:---|---:|---:|---:|---:|
| 8 | (-1,1) | 2 | 7.762747 | 0.045304 | 9.200009 |
| 16 | (-1,1,-1,1) | 4 | 17.288242 | 0.090607 | 18.421455 |
| 18 | (1,-1,1) | 3 | 20.025494 | 0.208433 | 21.250814 |
| 20 | (0,-1,1,0) | 2 | 44.288242 | 0.220627 | 45.506482 |

这些数据没有证明 R_n=o(n)，更没有排除某个未知关系方向的额外特殊结构。例子已经显示非逐项约消真的会发生；只能说本轮没有从其局部同余证明足够的全局指数收益。

## 8. 与 Fischler–Zudilin 大公因子判据的准确关系

核对 [S2] 的 Theorem 1、Corollary 1（印刷页 740–741）。该判据把已构造的整数线性形式系数中的整除信息计入维数下界，同时要求实际线性形式的非零衰减以及相容的系数、因子增长条件。它不自动产生所需公因子。

这里的 Smith 不变量来自一个代数数 X_n 的乘法矩阵；它们尚未被识别成一族满足该判据全部假设的整数周期线性形式的系数因子。故不能把“已经算出 Smith 因子”直接当成“可以套用 F–Z 完成独立性”。本轮借鉴的是先查整除、再核算指数的工作方式；没有声称已完成 F–Z 的适用性验证。

## 9. 结论边界

已证明的是任意固定 M,q 的逐项 gcd 精确指数 (9)、含所有代数逐项因子的比较式 (18)、限定证书的剩余正成本 (21)，以及求和后全部有限处的精确局部计算公式 (26)–(31)。这些结论不依赖 Milnor B，也不假设 ξ_q≠0。

仍未证明的是式 (23) 的无限阶额外约消。把 H_fin 粗放缩为 O(p)，或把逐项公因子的指数完整取出，都没有补上它。不能因此宣称主猜想、真实分母压缩定理或 regulator 下降定理已经完成。

本报告将当前大公因子路线中的可直接抽取部分完整算清，并把求和后整除落实到具体同余；主猜想的最后一步仍未闭合。

## 来源与可追溯性

[R1] 当前对话生成文件：`lobachevsky_general_N/REPORT_ZH.md`，2026-09-25；以及 `Lobachevsky_general_N_20260925.zip`。使用 §§3.1–3.3 的 Legendre 构造、误差和素数阶输入。其固定仓库输入为 `57a56067316ded020aadd0248b66e4bd3bc8c0ca`。未把该报告当成独立同行审稿。

[R2] `proffitteoy/Lobachevsky`，`docs/MAIN_CONJECTURE_PROOF_WITH_GAP.md`，读取到的 blob SHA `ba9f3105ef9728ca05b8cdd082519b5d503a9fc4`。其 §6 明确将分母理想条件称为充分路线。

```text
https://github.com/proffitteoy/Lobachevsky/blob/57a56067316ded020aadd0248b66e4bd3bc8c0ca/docs/MAIN_CONJECTURE_PROOF_WITH_GAP.md
```

[S1] NIST Digital Library of Mathematical Functions，§27.2(i)、式 27.2.3：素数定理。访问日期 2026-09-25。θ 与 log lcm 的形式由分部求和及高次素数幂估计得到；公因子区间与系数由本文直接推导。

```text
https://dlmf.nist.gov/27.2
```

[S2] Stéphane Fischler、Wadim Zudilin，*A refinement of Nesterenko’s linear independence criterion with applications to zeta values*，Mathematische Annalen 347 (2010), 739–763，DOI 10.1007/s00208-009-0457-y。核对 PDF 第 2–3 页（印刷 740–741）的 Theorem 1 与 Corollary 1。未将其有条件判据改述成公因子存在定理。

```text
https://www.imo.universite-paris-saclay.fr/~fischler/linearindep.pdf
```
