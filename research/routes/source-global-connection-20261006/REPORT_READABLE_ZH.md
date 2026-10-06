# 原 source 的实际全局连接：有理 Taylor 基上的 B 行、完整原点返回与 Fourier 矩约束

维护阅读版（2026-10-06）。[冻结原稿](REPORT_ZH.md)、[原包说明](README.md)、[统一接入收据](../b-pairing-evaluation-20261006/INTAKE_REPLAY.json)及[恢复运行布局](../../../history/docs/source-three-intake-2026-10-06.md#replay-layout)分别提供正文、来源与复算证据。原包的相对命令须先在项目外恢复布局。

本稿是三轮新包内附带、此前未接入的必要前置证明。三维公式只作用于原 $d=2$、零常数齐次 Taylor 扇区；$[\xi^4]H_2$ 的实际对数返回不等于每个 primitive 样本的反例。Fourier 两矩约束没有评价剩余多项式或截止。维护者在项目外复算114项精确检查，并核对固定 Git witness 的完整3×5原块；45位诊断残差小于 $10^{-40}$。

以下保留原提交全部数学正文与原作者的核验叙述；维护者实际重放范围以以上说明和接入收据为准。


日期：2026-10-06。仓库输入固定为 `995355a9c74885918bfaeea7ea8a495dbc952b1f`。本轮没有读取或更改更新后的主分支，也没有推送远端。

**一般 Milnor–Lobachevsky 猜想及 N=12 的完整有理线性无关性仍未证明。** 本稿给出新的推导、实际有理初值、原递推核验及一个实际 source 的完整返回公式。未经过外部独立审定，未核查文献优先权。“本轮结果”只表示本次推导所得。


<a id="results"></a>

## 1. 本轮交付与准确范围

本轮转向原规范 source/global transport，不继续将饱和商等价变换登记为分母收益。

得到三项实际结果。

**第一项：实际 B 连接行。** 在原 d=2 三矩系统中，构造三组有理 Taylor 解。其第一系数矩阵行列式精确为 `3826375200/7`。将 B 鞍点的原连接行按周期解归一化，它在这组基下精确等于

$$
(1,2\zeta(3),4\zeta(5)).
$$

这里评价的是三维、零常数项、由原递推生成的齐次 Taylor 子空间，绝非整个63维非最小齐次微分实现，更非完整 source 扩张。证明使用实际连续核的参数系数及独立的增长估计，不由小数识别常数。

**第二项：实际原点返回。** 对原 source 的参数值 ξ=0，算出 d=2 的整个返回芽：一个含 π²、ζ(3) 的 `z^{-1}` 对数多项式，加一个系数全有理的收敛 Puiseux 级数。它同时给出原标量半部 `H_2=E G_2` 的第四参数系数，最高对数项恰为

$$
-\frac{5}{48z}\log^3z.
$$

这次使用原 source 家族，不再使用三维比较反例。ξ=0 是该实际参数家族的解析延拓点，不是原 primitive 有理角样本；此结论不能外推为每个原 q 的返回都存在该对数项。

**第三项：实际鞍点配对的两个 Fourier 矩约束。** 对仓库已经证明为有限正弦级数的实际 `C_i(ξ)`，证明

$$
\sum_n n\gamma_{i,n}=0,\qquad \sum_n n^3\gamma_{i,n}=0.
$$

于是实际配对具有因子 `sin(2πξ)(1−cos(2πξ))²`。没有计算剩余多项式，也没有假定 Fourier 截止不超过2。

这三项没有给出原任意 q 的 `ell_B(E v_a(q))`，没有构造满足全部条件的整数 continuation word，也没有给 CDT 正预算。


<a id="input"></a>

## 2. 原对象与约定

使用原 source

$$
S_{\xi,d}(z)=\sum_{k\ge0}
\frac{(4k+1)![(1-\xi)_k(1+\xi)_k]^6}
{(k!)^{12}(k+1)^{2d}(1-\xi)_{2k}(1+\xi)_{2k}}z^k,
\qquad S_{\xi,d}(0)=1.
$$

在正实基点 `0<z_*<1/16` 取原规范平方根、对数。`T=T_16` 是不绕0、沿正实接近路径到1/16的正向 lollipop；`E=(I−T)/2`。实际半整数局部结构保证这个 T 是反射。所有公式都用相容的同一套路径。

原 universal Cauchy 核为

$$
G_d(\xi,z)=\frac{\pi}{2i}\int_{-i\infty}^{i\infty}
x^{2d+1}\csc^2\pi(x-\xi)[S_{x,d}(z)-1]\,dx.
$$

初始小圆盘内采用仓库的系数定义；它给 ξ 的亚纯延拓。本文不将 E 随意放进这个非紧积分，也不由单个 source 在鞍点 ordinary 推断无限积分 ordinary。

记

$$
\mathcal B_d(z)=b_d(z)/M^{2d+2},\quad
\Psi_0(\xi)=\tfrac12[\psi_1(\xi)-\psi_1(1-\xi)],\quad
\mathcal A_d(\xi,z)=G_d(\xi,z)-\Psi_0(\xi)\mathcal B_d(z).
$$

`mathcal B_d` 不依赖 M、q，`mathcal A_d` 的 z 系数是 ξ 的有理函数。只有原指定实嵌入的周期可以在反证中设零。

一般所有 `[ξ^j]` 均指 Taylor/Laurent 系数，不是 j 阶导数；两者相差 j!。


<a id="homogeneous-jets"></a>

## 3. 实际参数一次、三次系数为何进入齐次系统

### 3.1 有限阶的完全有理定义

对 k≥1、e≥2，作实际多项式除法

$$
\mathcal R_{k,e}(t)=t^e
\frac{\prod_{j=1}^k(t+j^2)^5}{\prod_{j=k+1}^{2k}(t+j^2)}
=P_{k,e}(t)+\sum_{j=k+1}^{2k}\frac{\beta_{k,e,j}}{t+j^2},
\qquad P_{k,e}=\sum_l p_{k,e,l}t^l.
$$

这与原 `t^e D_k^6/D_{2k}` 是同一个有理函数，已经约掉共同因子。所有 p、β 为有理数。置

$$
J_{k,e}(\xi)=\sum_l p_{k,e,l}(-1)^{l+1}B_{2l+1}(\xi)
 +\sum_j\beta_{k,e,j}\Psi_j(\xi),
\quad
\Psi_j(\xi)=\tfrac12[\psi_1(j+\xi)-\psi_1(j+1-\xi)].
$$

这是仓库实际系数公式中的括号。设

$$
\gamma_{k,d}=\frac{(4k+1)!}{(k!)^{12}(k+1)^{2d}},\qquad
\mathbf G_{d,k}(\xi)=
\left(\gamma_{k,d}k^{-2e}(-1)^eJ_{k,e}(\xi)\right)_{e=2,3,4}.
$$

这些是原 dimensionless 高三矩坐标。原标量 d=2 由第一坐标精确恢复为 `−theta^4 U_2`，`theta=z d/dz`；不是把三个递推坐标等同于所有微分解。

### 3.2 全 k 的实际源消失阶

原 Pearson 更新的 source 行为

$$
(\phi(\xi)+\xi\phi'(\xi),\ \xi\phi(\xi)),
$$

其中每个实际 `phi` 都被 ξ⁴ 整除。这既适用于 Geronimus 步，也适用于全部六个 Christoffel 补矩步骤。因此更新矩阵的 value 列含 ξ⁴，derivative 列含 ξ⁵；中间源更新不会降低这个阶。其参数分母只在 `2k+1±ξ,2k+2±ξ` 等处出现，对 k≥1 在 ξ=0、1 附近均合法。

对固定 k≥1，实际 raw source 系数在 ξ=1 恰含 `(1−ξ²)^5`：分子 j=1 的六次零与一个分母因子相消后留五次。其参数导数至少四次为零。ξ=0 附近 source 系数为偶函数。

universal 偶矩的 source 以相反符号配对 ξ 与1−ξ。准确的高三矩递推是

$$
\mathbf G_{d,k+1}(\xi)=A_d(k)\mathbf G_{d,k}(\xi)
+\tfrac12 B_d(k,\xi)V_{d,k}(\xi)
-\tfrac12 B_d(k,1-\xi)V_{d,k}(1-\xi).
$$

这里 `V=(S_k,partial_xi S_k)^t`，后一个导数仍是对其局部参数的导数。`±1/2` 不参与该参数微分。该配对可由原偶泛函或 Cauchy 核的反射得到；程序另在两个合法非整数参数上用原有限矩核对其符号和归一化。

两项 forcing 在 ξ=0 都是 `O(ξ^4)`。因此 **所有 k≥1** 的一次、三次参数系数严格满足

$$
\boxed{[\xi^j]\mathbf G_{d,k+1}
=A_d(k)[\xi^j]\mathbf G_{d,k},\qquad j=1,3.}
$$

这一步依靠全参数除式和原更新，而非有限 k 样本外推。

### 3.3 从参数系数分离 ζ(3)、ζ(5)

由绝对收敛的 polygamma 级数，|ξ|<1 时

$$
\Psi_0(\xi)=\frac1{2\xi^2}
-2\sum_{m\ge0}(m+1)\zeta(2m+3)\xi^{2m+1}.
$$

对 j≥1，具体有

$$
\begin{aligned}
[\xi]\Psi_j&=-2\zeta(3)+H_{j-1}^{(3)}+H_j^{(3)},\
[\xi^3]\Psi_j&=-4\zeta(5)+2H_{j-1}^{(5)}+2H_j^{(5)}.
\end{aligned}
$$

定义有理向量序列 `V_B,V_1,V_3`：对 e=2,3,4，

$$
(V_{B,k})_e=\gamma_{k,2}k^{-2e}(-1)^e\sum_j\beta_{k,e,j},
$$

`V_1,V_3` 分别使用上述两个表达式的有理部分，加上同阶 Bernoulli 多项式系数，乘同一个规范因子。于是精确有

$$
[\xi]\mathbf G_{2,k}=V_{1,k}-2\zeta(3)V_{B,k},\qquad
[\xi^3]\mathbf G_{2,k}=V_{3,k}-4\zeta(5)V_{B,k}.
$$

周期序列 V_B 本来就齐次。由§3.2，V_1,V_3 也齐次，不需要假设任何 ζ 值的有理线性无关性。


<a id="b-row"></a>

## 4. 原三维齐次 Taylor 扇区的 B 行：明确评价

### 4.1 原第一系数与独立性

直接在 k=1 做上述有限运算，列顺序为 `(V_B,V_1,V_3)`，得到

$$
Y_1=\begin{pmatrix}
-29160&-980883/14&-484875/4\\
-116640&-1964196/7&-482580\\
-466560&-7843608/7&-1942710
\end{pmatrix},
\qquad \det Y_1=\frac{3826375200}{7}\ne0.
$$

所以三列是一组真正的有理初值基。这里的三维空间是从任意 `U_1∈C³`、`U_0=0` 按原递推生成的 Taylor 解。实际63维齐次 companion 中还有其他原点指数和 Euler 方向，本文没有将它们删除或称作这个三维空间。

标量恢复也没有在这个扇区丢失维数。前3个第一坐标观测行组成的矩阵

$$
O=\begin{pmatrix}e_1^t\\e_1^t A_2(1)\\e_1^t A_2(2)A_2(1)\end{pmatrix}
$$

具有精确行列式 `−90775130157850578125/708588`。乘上恢复标量所需的各 k⁴ 仍非零。因此这里的三个原标量芽在常数系数意义下也独立；本文不由此额外声称 C(z) 上的独立性。

### 4.2 B 全纯性的独立增长证明

需要证明 `G_1=[ξ]G_2`、`G_3=[ξ³]G_2` 在 B 点全纯，不能只因为其 source 消失就认为它们在所有鞍点都全纯。

在 x=iη 上，定义实际非负有理权

$$
r_k(i\eta)=\frac{\prod_{j=1}^k(j^2+\eta^2)^5}
{\prod_{j=k+1}^{2k}(j^2+\eta^2)}.
$$

对所有 η≥0，

$$
r_k(i\eta)\le(k^2+\eta^2)^{4k}
\le k^{8k}e^{4\eta}.
$$

最后一步使用 `log(1+x²)≤x`，可由导数 `2x/(1+x²)≤1` 直接证明。

csc² 核的一次、三次参数系数在无穷远为 `O(e^{-2πη})`，在原点分别为 `O(η^{-3})`、`O(η^{-5})`。乘上 `η^{2e+1}` 后，对 e≥2 都局部可积。把 ξ 的移动极点移回0时，新增残差是 `partial_xi[xi^{2e+1}r_k(xi)]`，从 ξ^{2e} 起，因此不改变一次、三次系数。这给出了这些参数系数的合法积分，未对 E 作积分交换。

于是相应矩系数绝对值至多为常数乘 `gamma_{k,2} k^{8k-2e}`。由对 log(k!) 的上下积分估计，

$$
\gamma_{k,2}k^{8k}
\le\frac{e\,4k(4k+1)}{(k+1)^4}(256e^8)^k.
$$

取完全安全的整数 `R_*=256·3^8=1679616`，这些芽在 `|z|<1/R_*` 全纯。

原最大增长率 Λ_B 是

$$
\chi(\lambda)=\lambda^3-385277200\lambda^2
+707092545536\lambda-17592186044416
$$

的最大实根；`χ(R_*)<0<χ(400000000)` 保证 `Λ_B>R_*`。故原 `r_B=1/Λ_B` 严格落在这个全纯圆盘内。本文无需重新调用连续核的尖锐 Laplace 常数，也没有把保证半径说成实际收敛半径。

### 4.3 连接行公式

沿原 B 接近路径，设 `ell_B` 为原实际 saddle 行。仓库已证明 `ell_B(v_B)≠0`。定义

$$
\mathfrak b(v)=\frac{\ell_B(v)}{\ell_B(v_B)}.
$$

两个已经证明 B 全纯的组合给

$$
\boxed{\mathfrak b(v_B)=1,\quad
\mathfrak b(v_1)=2\zeta(3),\quad
\mathfrak b(v_3)=4\zeta(5).}
$$

因此对这个原 Taylor 扇区任意第一系数 `u∈C³`，有

$$
\boxed{\mathfrak b(u)=(1,2\zeta(3),4\zeta(5))Y_1^{-1}u.}
$$

这给了一个实际、原周期敏感的连接评价。其逆矩阵和原三矩坐标中的完整行向量保存在 `results.json`。

作为同一推导的另一种表述，原标量的有理系数列满足两个精确 Apéry 极限：`a_{1,k}/b_k→2ζ(3)`、`a_{3,k}/b_k→4ζ(5)`。这来自 B 主分支和上述更大的全纯圆盘；不由有限小数拟合，也不证明任何新的 ζ 值无理性。

**使用边界：** 一个 source-free 向量若返回原点后有对数、负幂或额外 Euler 分量，不能未经处理就将其塞进这个三维公式。尤其本结果尚未计算原 `Pi_0 v_a(q)` 的所有原点分量。


<a id="source-return"></a>

## 5. 原 source 在 ξ=0 的完整1/16返回

这一节直接评价实际 S 家族，不使用替代微分系统。

### 5.1 一个代数输入及其 Euler 积分

令 `p=2d`、`y=4sqrt(z)`。实际源在 ξ=0 精确简化为

$$
S_{0,d}(z)=\sum_{k\ge0}\frac{(4k+1)!}{((2k)!)^2(k+1)^p}z^k.
$$

设

$$
F(z)=\tfrac12[(1-y)^{-3/2}+(1+y)^{-3/2}].
$$

二项式系数逐项给

$$
(\theta+1)^pS_{0,d}=F.
$$

考察参数 a 在1附近的唯一原点全纯解

$$
F_a=(\theta+a)^{-1}F
=z^{-a}\int_0^z t^{a-1}F(t)dt.
$$

换元 y=4sqrt(z) 后，含 `(1-y)^{-3/2}` 的项为

$$
16^{-a}z^{-a}B_y(2a,-1/2).
$$

另一项在这条1/16回路上没有变分。由
`B_y(A,-1/2)=B(A,-1/2)-B_{1-y}(-1/2,A)`，后一个局部幂为半整数，正向绕1后变号。故

$$
E F_a=16^{-a}z^{-a}[B_y(2a,-1/2)-B(2a,-1/2)].
$$

完整 beta 值使用解析延拓，不能将 b=−1/2 的端点积分写成普通收敛积分。以上是局部不完全 beta 分解的恒等式。

定义

$$
K(a)=-16^{-a}\frac{\Gamma(2a)\Gamma(-1/2)}{\Gamma(2a-1/2)}.
$$

于是返回的原点芽严格为

$$
E F_a=K(a)z^{-a}
+\sum_{m\ge0}\frac{(3/2)_m}{m!(2a+m)}(4\sqrt z)^m.
$$

### 5.2 所有固定 d 的显式返回

对参数 a 微分 p−1 次，得到

$$
\boxed{
E S_{0,d}=
\left.\frac{(-1)^{p-1}}{(p-1)!}
\partial_a^{p-1}[K(a)z^{-a}]\right|_{a=1}
+\frac12\sum_{m\ge0}
\frac{(3/2)_m(4\sqrt z)^m}{m!(1+m/2)^p}.
}
$$

级数在 `|4sqrt z|<1` 收敛，所有系数为有理数。第一个部分是 `z^{-1}` 乘次数 p−1 的对数多项式。由于 K(1)=1/4，其最高项对每个固定 d 都精确为

$$
\frac{1}{4(2d-1)!z}(\log z)^{2d-1}.
$$

任意有限覆盖 `z=u^e` 后，此非零对数项仍存在，不能成为亚纯芽。该断言针对原参数家族的 ξ=0 返回源，不针对每个原有理方向 q。

### 5.3 d=2：完整对数常数

从 gamma 比的导数，精确得到

$$
K(1)=\tfrac14,\quad K'(1)=-\tfrac12,\quad
K''(1)=4-\pi^2/3,\quad
K'''(1)=-48+2\pi^2+24\zeta(3).
$$

记 `L=log z`，则

$$
\boxed{
E S_{0,2}(z)=\frac{P(L)}z+
\frac12\sum_{m\ge0}\frac{(3/2)_m(4\sqrt z)^m}{m!(1+m/2)^4},
}
$$

$$
\boxed{P(L)=L^3/24+L^2/4+(2-\pi^2/6)L+8-\pi^2/3-4\zeta(3).}
$$

例如级数前六个系数（按 `(sqrt z)^m`）为
`1/2,16/27,15/16,224/125,35/9,3168/343`。

作为额外的数值诊断，在 y=1 处将相应 _5F_4 的值与该对数多项式比较，45位计算的残差约 `2.1e-44`。这是非区间数值交叉检查，不承担公式证明；证明是上面的不完全 beta 单值分解和参数微分。


<a id="scalar-return"></a>

## 6. 接回实际标量 H=EG，而非只检查 raw source

仓库的原 shift/reflection 恒等式为

$$
G_d(\xi+1)-G_d(\xi)
=\partial_\xi[\xi^{2d+1}(S_{\xi,d}-1)],\qquad
G_d(1-\xi)=-G_d(\xi).
$$

S 是 ξ 的偶函数。将前式在 −ξ 处使用，得到准确的偶部

$$
G_d(\xi)+G_d(-\xi)
=-\partial_\xi[\xi^{2d+1}(S_{\xi,d}-1)].
$$

故

$$
\boxed{[\xi^{2d}]H_d
=-\frac{2d+1}{2}E S_{0,d}.}
$$

d=2 时，H 的0、2次系数为零；§3的齐次性和1/16处 ordinary 性还使其1、3次系数为零。第四次系数则已完全求出，其最高对数项为

$$
\boxed{[\xi^4]H_2(z)=-\frac{5}{2z}P(\log z)-\frac54\sum_{m\ge0}\frac{(3/2)_m(4\sqrt z)^m}{m!(1+m/2)^4}.}
$$

这是原实际标量半部的返回项，明确区别于此前的比较反例。它同时说明，raw source 局部算术和一个有理群代数系数的投影，不足以保证返回标量有原点 Taylor 展开。

在这个已知参数系数上，修复也可以精确执行：减去已算出的 `−5P(log z)/(2z)` 后，剩下的平方根级数在二次覆盖上全纯、系数有理。或用 `(theta+1)^4` 恰好消去整个对数多项式，得到

$$
(\theta+1)^4[\xi^4]H_2=-\tfrac54(1-4\sqrt z)^{-3/2}.
$$

这个固定参数系数的修复不能冒充原全部 q 的统一修复；它涉及 E 半部，仍然对原齐次周期方向盲。


<a id="fourier"></a>

## 7. 实际全局 saddle 配对的新 Fourier 约束

固定原允许 d、同一1/16路径和同一组 saddle 路径。仓库已证明，`C_i,d(ξ)` 是 H_d 的实际 saddle 对数配对，并为整个 ξ 平面上的奇、1周期三角多项式：

$$
C_i(\xi)=\sum_{n=1}^{N}\gamma_{i,n}\sin(2\pi n\xi).
$$

N 和 γ 尚未求出，不能沿用 local source 的指数型上界冒充运输后的 Fourier 截止。

§3的低参数系数齐次性对任意固定 d 的高三矩成立；其 scalar 恢复的 source 项也含相同的四阶零。因此 H_d 的一次、三次参数系数严格为零：原齐次模块在1/16处 ordinary，E 在其上为零。固定路径解析继续和线性 saddle 行保留这些恒等式。

由此

$$
\boxed{C_i'(0)=C_i'''(0)=0,
\qquad\sum_n n\gamma_{i,n}=\sum_n n^3\gamma_{i,n}=0.}
$$

进一步，用 `sin(n theta)=sin(theta)U_{n-1}(cos theta)`，写

$$
C_i=\sin(2\pi\xi)Q_i(\cos(2\pi\xi)).
$$

第二类 Chebyshev 递推给 `U_{n-1}(1)=n`、`U'_{n-1}(1)=n(n²−1)/3`。两个矩条件恰使 Q_i 在1有二重零，因此

$$
\boxed{C_i(\xi)=\sin(2\pi\xi)(1-\cos(2\pi\xi))^2
P_i(\cos(2\pi\xi)).}
$$

若 N≥3，可取 `deg P_i≤N−3`；若 N≤2，则 C_i 恒零。这是条件结论，本文没有证明 N≤2。也没有将 P_i 的系数称为代数数。

原 cyclotomic sampling 仍必须保留全部 Fourier 混叠。参数原点的五阶零不意味着所有 ξ=r/M 处都零或非零，不能直接推出原 q 的周期无关性。


<a id="scope"></a>

## 8. 这一轮没有跨越的边界

本轮评价了真实 B 行在明确齐次 Taylor 扇区上的作用，也在实际 source 家族中算出了一个完整的原点返回。没有评价完整 `ell_B(Ev_a(q))` 对全部原有理方向的值；没有证明原 `Pi_0 v_a(q)` 的所有返回原点分量都属于本稿三维扇区。

得到 Fourier 因子不等于求出了 P_i，更不等于单一整数换叶词所需的复线性相容条件与整数格条件。CDT 仍有原固定 d、实际系数域、全部分母阵列、共同亚纯拉回及能量费用。

本稿没有宣称 `1,zeta(3),zeta(5)` 有理线性无关，没有将它用作前提，也没有把这三个已识别的连接常数换成原 Lobachevsky 目标的新假设。

saturated 路线没有因为本轮转移主攻就被证明失败。此前固定阶成本或超过某保证衰减率的分母下界，都不能无条件排除所有更强解析证书。


<a id="replay"></a>

## 9. 复算与证据范围

执行：

```bash
python checks.py
```

程序只读包内源文件，写 `results.recomputed.json` 并与冻结 `results.json` 的精确字段比较，不覆盖冻结结果。需要 Python 3、SymPy、mpmath。

本次实际两次运行（生成结果一次，默认重放一次）均通过114项精确断言，包括：原一阶初值和逆、三组序列的递推、独立 Pearson 更新与实际 witness 比较、两个非整数参数下的完整配对 forcing、实际 forcing 在0和1处的四阶零、原标量的偶参数系数、scalar 可观测性、B 行的基变换、全纯圆盘的整数分离、代数 source 原函数、返回 Euler 方程、gamma 常数和 Fourier 多项式恒等式。

前四个 k 系数只用于核验实现，没有扩大任何辅助阶数扫描，也不承担全 k 定理。source 返回的一次数值特殊值检查另列为诊断，不列入114项精确证明断言。

`input/actual_ray_one_third.py` 手工转录了固定提交中原 witness 的3×3齐次块和3×2源块，源的两个末行由原系数比恢复。另一个 `pearson_direct.py` 从原有限更新重新构造矩阵，已比较实际条目，避免只相信转录。未复核全仓库、未进行全局数值 source continuation 或形式化证明。

主要文件：`jet_explore.py`（有限公式和初值）、`pearson_direct.py`（原更新）、`paired_test.py`（实际配对）、`source_jump.py`（完整返回常数）、`checks.py`、`results.json`、`PROVENANCE.json`。


<a id="sources"></a>

## 10. 来源

以下均按固定提交读取，保留其原审读范围。

- `research/structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md`：原 universal 核、系数公式、shift/reflection、整个参数延拓。本文不将其已证输入登记为本轮新结果。
- 同目录 `FINITE_FOURIER_SUPPORT_OF_ACTUAL_PAIRING.md`：继承的有限 Fourier 支撑结论；其 N、γ 未评价。
- `research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/source_closure.py` 及 `symbolic-ray-d2-xi-one-third.json`：实际有限更新、源规范及原矩阵 witness。witness blob SHA：`177db274c786e5bd3d3785dbf5294961678a4397`。
- `research/structural-period/global-transport-20261002/lobachevsky-actual-saddle-transport-20261002/ACTUAL_HOMOGENEOUS_SADDLE_TRANSPORT.md`：实际齐次实现、B 鞍点和63维/三维的区别。
- `research/structural-period/target-observability-20261003/ACTUAL_PERIOD_ROW_AND_SOURCE_BLINDNESS_ZH.md`：原周期行、原规范及半投影盲区。
- `research/structural-period/local-regularity-20261002/lobachevsky-global-monodromy-20261002/EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md`：原高三矩商和齐次模块在1/16的 ordinary 性。
- NIST DLMF §5.15，polygamma 级数、递推和特殊值：https://dlmf.nist.gov/5.15 。本稿的 ζ 展开可直接由绝对收敛级数相加得到。
- NIST DLMF §24.4，Bernoulli 多项式基本性质：https://dlmf.nist.gov/24.4 。原矩的多项式系数使用该约定，特别 `B_1(0)=-1/2`。

完整新证明在本文。上述外部来源不被标注为已证明本稿的 B 行评价、完整返回多项式或新增 Fourier 矩条件。
