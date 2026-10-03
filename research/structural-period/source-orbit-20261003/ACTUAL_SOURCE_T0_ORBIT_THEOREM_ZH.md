# 实际 source 的原点轨道：精确 10 阶变分、13 维下界与一般 15 维

2026-10-03。从已发布提交 `a6de667a7dd06689197857a694dc3715f52d077e` 的实际 source 级数推导。新结论是解析 monodromy 的明确限制，不是 Milnor 猜想的证明，也没有给出新的可填 saddle 叶或完整算术负预算。

## 1. 结论

固定实参数 `0 < ξ < 1`。对原项目的实际 source 级数

\[
S_{\xi,d}(z)=\sum_{k\ge0}\frac{(4k+1)!\,[(1-\xi)_k(1+\xi)_k]^6}
 {(k!)^{12}(k+1)^{2d}(1-\xi)_{2k}(1+\xi)_{2k}}z^k,
\qquad S_{\xi,d}(0)=1,
\]

在 `0 < z_* < 1/16` 选共同基点，选与通常三穿孔球面关系相容的原点、`1/16` 正向 lollipop 回路。令 `B=T_0`、`T=T_{16}`、`E=(I-T)/2`。这些是同一实际标量微分方程解空间上的解析继续算子。不能各自任意共轭回路后仍无条件套用下列乘积关系。

对 `d=2`，以及同样对 `2≤d≤5`，记 `S_0=S_{ξ,d}`、`c=cos(2πξ)`，则

\[
\boxed{(B-I)^{10}\bigl(B^4-2cB^2+I\bigr)ES_0
       =8192\sin^{12}(\pi\xi)S_0.} \tag{1}
\]

这给出精确的高阶变分恒等式，以及更强的维数结论。若

\[
\mathcal U_{\xi,d}=\operatorname{span}_{\mathbf C}
 \{B^n ES_{\xi,d}:n\in\mathbf Z\},
\]

则对 `2≤d≤5`：

\[
\dim\mathcal U_{\xi,d}=15\quad
 (\xi\notin\{1/3,1/2,2/3\}),
\qquad
\dim\mathcal U_{\xi,d}\ge13\quad
 (\xi\in\{1/3,1/2,2/3\}). \tag{2}
\]

在三个共振参数处只声称下界 13，不把可约实际表示擅自等同于 companion 模型，不声称上界已降到 13。

任意原来允许的固定 `d≥2` 均继承至少 13 维下界；非例外 ξ 继承至少 15 维下界。原关系对应的 d、全部算术费用并未改用 d=2 的费用。

此外，在 `d=2,…,5`，`ES_0` 的原点整数指数部分的最高对数次数恰为 10，其完整 `log^{10}z` 系数函数为

\[
\boxed{-\frac2{10!}\left(\frac{\sin\pi\xi}{\pi}\right)^{10}S_0(z).} \tag{3}
\]

因此对任意非零整数 n，`B^n ES_0≠ES_0`。相应的非零 source 方向没有有限阶原点返回。

## 2. 所用的已发布输入与本次复算

科学输入固定为上述完整提交，不以移动的 main 为依据：

1. [实际 full source 闭合](https://github.com/proffitteoy/Lobachevsky/blob/a6de667a7dd06689197857a694dc3715f52d077e/research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md)，§§2、4，给出上面的真实规范、值/参数导数 source 与其微分方程
2. [实际三矩商与完整 16 monodromy](https://github.com/proffitteoy/Lobachevsky/blob/a6de667a7dd06689197857a694dc3715f52d077e/research/structural-period/local-regularity-20261002/lobachevsky-global-monodromy-20261002/EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md)，§4，给出相同 hypergeometric source
3. Beukers–Heckman, *Inventiones Mathematicae* 95 (1989), 325–354，[作者版](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf)，§2 的 (2.5)–(2.8)、Proposition 2.8，提供超几何局部指数和非整数 excess 的解析解结构。本次核对了这些页；本文不调用要求无共振的 Levelt companion 等价来处理共振参数

本次实际运行的精确核验程序为：

```
python -u check_source_closure.py
python -u check_export_fuchsian.py
python -u check_source_orbit_exact.py
```

前两项分别通过 1665 与 2565 条精确断言；后者验证完整 188×188 矩阵的 855 个非零条目。新的精确脚本验证参数约消、全变量系数比、谱多项式恒等式、例外 resultant 及实际 d 交织系数。详见同行 JSON 结果与独立审查。有限复算是实现核验，不替代下文一般证明。

## 3. 真正的 15 阶方程，不能只看未约消的 20 阶 companion

原文的未约消超几何形式有 `p=16+2d` 个分子参数。对 `2≤d≤5`，精确约消 `2d+1` 对相等参数 1 后，得到

\[
S_{\xi,d}(z)={}_{15}F_{14}(\mathcal A;\mathcal B_d;16z),
\]

\[
\begin{aligned}
\mathcal A&=\{1/2,3/4,5/4,(1-\xi)^{\times6},(1+\xi)^{\times6}\},\\
\mathcal B_d&=\{(1-\xi)/2,(2-\xi)/2,(1+\xi)/2,(2+\xi)/2,
1^{\times(10-2d)},2^{\times2d}\}.
\end{aligned} \tag{4}
\]

这里保留正好 15 个分子、14 个分母参数。对于 `d=2`，分母中的整数参数是六个 1、四个 2，加上超几何方程隐含的一个 1。

可直接由相邻系数比验证 (4)，不依赖特殊值识别。其比值是

\[
\frac{s_{k+1}}{s_k}=
\frac{\prod_{j=2}^{5}(4k+j)}{(k+1)^{12}}
 \left(\frac{k+1}{k+2}\right)^{2d}
\frac{((k+1)^2-\xi^2)^6}{((2k+1)^2-\xi^2)((2k+2)^2-\xi^2)},
\]

恰为发表的真实 source 递推，初值都是 1。所有 ξ∈(0,1) 的分母参数都合法。

令 `x=16z`、`θ=x d/dx`。使用 15 阶方程

\[
\left[\theta\prod_{b\in\mathcal B_d}(\theta+b-1)
      -x\prod_{a\in\mathcal A}(\theta+a)\right]y=0. \tag{5}
\]

该方程即使可约，仍有 15 维局部解空间 V；实际 S 是 V 中非零向量。本文不宣称该方程在例外参数处是 S 的最小方程。

原点的局部指数为隐含的 0 与 `1-b`。因此真实 B 的特征多项式为

\[
g(X)=(X-1)^{11}Q(X),\qquad Q(X)=X^4-2cX^2+1. \tag{6}
\]

这里 11 重特征值 1 包括相差整数的指数；还不能只凭 (6) 宣称一个 11 阶 Jordan 块。该事实将在 §5 由 rank-one 扰动证明。

在 x=1，excess 为

\[
\beta=\sum\mathcal B_d-\sum\mathcal A=2d-3/2\notin\mathbf Z.
\]

Proposition 2.8 给出 14 个解析解；另一 Frobenius 解具有非整数指数 β。故 `T-I` 恰秩一，`T^2=I`，E 是非零秩一投影。此结论不要求分子、分母参数无整数差，也适用于 ξ=1/3、1/2、2/3。

取基于同一三穿孔回路关系的 `A=TB`（调换乘积次序只作共轭）。A 是 infinity monodromy 的逆或同特征多项式的共轭。∞ 分子参数的指数集合在反演下不变，因此

\[
f(X)=\det(XI-A)=(X+1)(X^2+1)(X^2-2cX+1)^6. \tag{7}
\]

尤其

\[
Q(1)=4\sin^2(\pi\xi)\ne0,\qquad
f(1)=16384\sin^{12}(\pi\xi)\ne0. \tag{8}
\]

S 的 Taylor 初值保证 `BS=S`。从此只需有限维线性代数。

## 4. 一个不要求不可约性的 rank-one 引理

**引理。** 设 V 有限维，B 可逆，`T=I-2hℓ` 是反射，`ℓ(h)=1`。令 `A=TB`，其特征多项式分别为 g、f。假定

\[
g(X)=(X-1)^mQ(X),\quad Q(1)\ne0,\quad f(1)\ne0,
\quad BS=S\ne0.
\]

则

\[
R:=(B-I)^{m-1}Q(B)=\operatorname{adj}(I-B),
\quad RES=\frac{f(1)}2S,\quad E=h\ell. \tag{9}
\]

并且 B 的 1-primary 部分只有一个大小 m 的 Jordan 块。

**证明。** 若 `dim ker(B-I)≥2`，存在非零 w 同时满足 `Bw=w` 与 `ℓ(w)=0`，从而 `Aw=TBw=w`，与 `f(1)≠0` 矛盾。因此 `ker(B-I)=CS`，结合特征多项式得到唯一 m 阶 Jordan 块。

矩阵多项式的伴随恒等式给出

\[
\operatorname{adj}(I-B)=\left.\frac{g(X)}{X-1}\right|_{X=B}
=(B-I)^{m-1}Q(B)=R.
\]

也可用 `(λI-B)adj(λI-B)=g(λ)I` 的多项式除法直接验证，无需在奇异矩阵上取逆。R 的像是 `CS`，故写 `R=Sφ`，且 `BR=R`。

利用不要求 I-B 可逆的 rank-one 行列式公式，

\[
f(1)=\det(I-B+2h\ell B)
     =g(1)+2\ell B\operatorname{adj}(I-B)h
     =2\ell(S)\varphi(h).
\]

于是

\[
RES=Rh\ell(S)=S\varphi(h)\ell(S)=\frac{f(1)}2S.
\]

特别 `ES≠0`，且它张成反射像线。证毕。

把 (6)–(8) 代入此引理，得到 (1)。其正号和系数 8192 由实际特征多项式确定，不是浮点拟合或未定连接归一化。

## 5. 由 11 维加强到 13 / 15 维

设 `m_h(X)` 是 h 的 B-cyclic 最小多项式。其次数等于 `span{B^n h}` 的维数。因为 `ES` 是 h 的非零倍数，这也是所研究 source 轨道维数。

对一般 λ，行列式引理给出

\[
\frac{f(\lambda)}{g(\lambda)}
=1+2\ell B(\lambda I-B)^{-1}h. \tag{10}
\]

右侧的 resolvent 向量只涉及 h 的循环子空间，其每个有理函数分量的约简分母都整除 `m_h`。因此

\[
\frac{g}{\gcd(f,g)}\mid m_h,
\qquad
\dim\mathcal U\ge\deg g-\deg\gcd(f,g). \tag{11}
\]

这一论证没有把 h 的可观测性当作前提，也不要求实际表示与 companion 模型等价；需要的只是分母整除，故是可靠的下界。

由于 `f(1)≠0`，公因子只能来自 Q。置 `H(X)=X²-2cX+1`，精确计算

\[
\operatorname{Res}(Q,H)=4(c-1)^2(2c+1)^2,
\]

\[
\operatorname{Res}(Q,(X+1)(X^2+1))=-8(c-1)(c+1)^2.
\]

对于 `-1≤c<1`，只有 c=-1 或 c=-1/2 可能共因。具体为

\[
\gcd(f,g)=
\begin{cases}
X^2+1,&\xi=1/2,\\
X^2+X+1,&\xi=1/3,2/3,\\
1,&\text{其它 }\xi\in(0,1).
\end{cases} \tag{12}
\]

故得 (2)。非例外时下界 15 与 V 的维数 15 相等；在例外点仅有下界 13，本文不额外断言取等。

## 6. 对数首项与原点无限阶作用

令 Π 为 B 的特征值 1 的广义特征空间投影，`N=B-I` 限制在该空间。唯一 11 阶块给出 `N^{11}Π=0`。由于 R 在其它 primary 部分为零，且 `N^{10}Q(B)Π=Q(1)N^{10}Π`，(1) 给

\[
N^{10}\Pi ES=2048\sin^{10}(\pi\xi)S. \tag{13}
\]

方程为正则奇点，ΠES 有整数幂 Laurent–log 展开，系数具有有限主部。最高 log 次数至多 10；(13) 非零迫使它恰为 10。正向原点回路使 `log z→log z+2πi`，而整数 Laurent 系数不变。因此

\[
N^{10}(a_{10}(z)\log^{10}z+\cdots)
=(2\pi i)^{10}10!a_{10}(z).
\]

与 (13) 比较，即得 (3)。该最高系数是完整解析函数 S 的确定倍数，并非仅常数项的渐近猜测。更换 log 的加法常数不会改变最高系数。

最后，在 1-primary 部分，对于非零整数 n，

\[
B^n-I=N\,[nI+\text{N 的高次多项式}],
\]

方括号可逆。如果 `B^n ES=ES`，则 `NΠES=0`，与 (13) 矛盾。因而该 source 向量的所有非零整数原点返回都非平凡。

## 7. 原来所有固定 d 的严格传递

从真实系数而非辅助 companion 维数直接得到

\[
P_dS_{\xi,d}=S_{\xi,2},\qquad
P_d=(\theta+1)^{2d-4},\qquad d\ge2. \tag{14}
\]

P_d 是单值有理微分算子，与沿固定回路的实际解析继续交换。因此在匹配回路上

\[
P_dB_d^nE_dS_{\xi,d}=B_2^nE_2S_{\xi,2}.
\]

这给原 d 的循环空间到 d=2 循环空间的满射，故原 d 的维数不能更小。它也表明原 d 的 `E_d S_{ξ,d}` 没有非零整数原点返回。若原 d 出现更高的 log 次数或更多 Euler 方向，本文没有把它们删除。

对真实截断 source `S-1`，E 杀掉常数，所以 `E(S-1)=ES`；源边界常数没有被错误忽略。对非零多通道 full source 向量，只要有一个非零值通道 `c(r)S_{r/M,d}`，其坐标投影与继续相容，上面的维数下界传给完整轨道。值/参数导数的其余方向可以增加维数，不会降低这个投影下界。

如果另取一个可能相消的标量组合，不能仅靠单通道结论断言同样下界。例如通用 Cauchy 构造的反对称配对在 ξ=1/2 可整体为零；这与本文非零单 source 结论不矛盾。

## 8. 对原研究的意义与尚未完成之处

这将 `T_0` 从不可忽略的形式生成元变成有可计算高阶变分的实际算子。非零 source 的半分支经过原点继续后，至少保留 13 维状态；在一般参数、d=2,…,5 的单 source 校准空间中恰有 15 维。完整多通道向量或更大的 d 只继承下界，不在此宣称其总维数为 15。因而，不能把 T0 当作在远处换叶后仍平凡，也不能将这个轨道免费压缩为一条或几条固定 source 方向。

这些结论仍不计算 saddle-to-source 泛函 `ℓ_j E v`，不确定其核在 source 轨道中何处相交，不提供整数 monodromy word，不保证恢复后的标量 a_d 仍能检测每个 source 方向。源坐标存在 log 不自动等同于目标标量不能填点。

原主猜想仍在已登记的无限阶算术/全局解析接口处开放。本文新增的是可独立复算的真实 source 轨道定理，给下一步跨 saddle 运输保留了正确维数与明确原点对数规范。
