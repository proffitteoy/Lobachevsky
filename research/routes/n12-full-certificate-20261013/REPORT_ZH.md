# N=12 自然周期矩阵：全素数分母下界与既有 Gram 证书的限制

初稿：2026-10-13；三阶块及强化证书合账：2026-10-15。

**主猜想未证明。** 本报告固定原有自然矩阵，证明在任何可能的非零关系方向上，它对所有充分大阶数均非零，并得到真实分母理想的二次下界。下界已提高为 $92/39$，排除旧 Gram 和本文统一椭圆强化证书沿任何无限子列趋零；它不排除更强的实处估计，也不涉及 [MAIN](../../../proof/MAIN.md) 的另一族 Rodrigues 辅助数。

结论是本地数学推导。分块公式、非分裂素数的处理、十二个固定块及素数求和由另一代理独立推理复核；精确程序核验另列，不能替代一般量词的证明。本报告不称外部数学审稿或文献优先权成果。

## 1. 固定对象和关系方向

沿用[自然矩阵定义](../schur-hankel-20261009/REPORT_READABLE_ZH.md#fixed-object)。取

$$
M=12,\qquad K=\mathbb Q(\sqrt3),\qquad
q=(q_1,q_5)\in\mathbb Z^2\setminus\{0\},
$$

$$
a=q_1+q_5,\qquad b=q_1-q_5,\qquad Q=|q_1|+|q_5|.
$$

字母 $a,b$ 在本报告仅表示固定方向参数；矩阵下标统一用 $i,j$。对 $\zeta=e^{2\pi i/12}$，设

$$
U(k)=q_1\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}}
+q_5\frac{\zeta^{5k}-\zeta^{-5k}}{\zeta-\zeta^{-1}}.
$$

它的一个周期为

$$
\bigl(U(0),\ldots,U(11)\bigr)
=(0,a,\sqrt3b,2a,\sqrt3b,a,0,-a,-\sqrt3b,-2a,-\sqrt3b,-a).
\tag{1.1}
$$

定义有限和与实际周期

$$
S_\nu(t)=\sum_{k=1}^{t}\frac{U(k)}{k^\nu},\qquad
\xi=\sum_{k\ge1}\frac{U(k)}{k^2}.
$$

自然矩阵 $A_n\in M_n(K)$ 及其解析矩阵满足

$$
(A_n)_{ij}=\begin{cases}
-S_2(12i),&i=j,\\[2mm]
\dfrac{S_1(12j)-S_1(12i)}{12(j-i)},&i\ne j,
\end{cases}
\qquad 0\le i,j<n,
\tag{1.2}
$$

$$
(\mathcal M_n)_{ij}=\sum_{k\ge1}\frac{U(k)}{(k+12i)(k+12j)},
\qquad \mathcal M_n=A_n+\xi I_n.
\tag{1.3}
$$

令 $G=L(2,\chi_{-4})>0$、$L_3=L(2,\chi_{-3})>0$。由既有 [N=12 约化](../../../docs/N12_REDUCTION.md)，

$$
\xi=\frac43aG+\frac{3\sqrt3}{8}bL_3.
\tag{1.4}
$$

因此，若在指定实嵌入中反设 $\xi=0$，则必有 $a\ne0$ 且 $b\ne0$：任一为零时，另一非零项由 $G,L_3>0$ 不可能为零。该反设等价于

$$
\frac{G}{\sqrt3L_3}=-\frac{9b}{32a}\in\mathbb Q.
\tag{1.5}
$$

反之，有理比值给出非零有理 $a,b$，再统一清分母并使同奇偶，即对应某个整数 $q_1,q_5$。所以证明所有上述关系不可能成立，才是 $N=12$ 情形的目标。以下有限处结论本身只需 $a\ne0$，不使用实际周期零关系。

## 2. 全素数的 Frobenius 方向

对任意素数 $p\nmid12$，令 $U_p(h)=U(ph)$。由 (1.1) 直接有

| $p\bmod12$ | $U_p$ 对应的方向 $(a,b)$ |
|---|---|
| $1$ | $(a,b)$ |
| $5$ | $(a,-b)$ |
| $7$ | $(-a,b)$ |
| $11$ | $(-a,-b)$ |

等价地，

$$
U(ph)=\nu_p\sigma_p(U(h)),\qquad
\nu_p\in\{1,-1\},\qquad \sigma_p\in\operatorname{Gal}(K/\mathbb Q).
\tag{2.1}
$$

这里 $p\equiv5,7\pmod{12}$ 在 $K$ 中不分裂，剩余域为 $\mathbb F_{p^2}$；这不妨碍下面的块可逆性。各块均是固定 $K$-元素的共轭再乘 $\nu_p$，排除其范数的有限个素因子即可同时覆盖所有素数和所有剩余分支。**本报告没有将素数限制为 $p\equiv1\pmod{12}$，求和中也没有遗漏相应的密度因子。**

## 3. 按矩阵下标模 p 分块

固定满足

$$
\frac n2<p<\frac{12n}{13},\qquad p^2>12(n-1),\qquad p>23
\tag{3.1}
$$

的素数。第二、三个条件对所有充分大的 $n$ 及上述区间内所有 $p$ 自动成立。令 $\mathfrak p\mid p$，规范化 $v_{\mathfrak p}(p)=1$；$p\nmid12$ 保证未分歧。

有限和中只有 $hp\le12(n-1)$ 的分母可被 $p$ 整除，且无 $p^2$ 倍数。故 $v_{\mathfrak p}(S_1(t))\ge-1$、$v_{\mathfrak p}(S_2(t))\ge-2$。由 $n<2p$，不同下标之差至多有一个 $p$ 因子。因此 $p^2A_n$ 在 $\mathfrak p$ 处整。

若 $i\not\equiv j\pmod p$，则 (1.2) 的非对角分母为 $p$-单位，给出

$$
(p^2A_n)_{ij}\equiv0\pmod{\mathfrak p}.
\tag{3.2}
$$

将下标按模 $p$ 排列。代表元 $0\le i<n-p$ 对应双块 $(i,i+p)$；$n-p\le i<p$ 对应单块。令

$$
v=\left\lfloor\frac{12i}{p}\right\rfloor\in\{0,\ldots,11\},\qquad
T_{\nu,p}(v)=\sum_{h=1}^{v}\frac{U_p(h)}{h^\nu}.
$$

提取有限和中的 $p$ 倍数，双块恰为

$$
B_{v,p}=\begin{pmatrix}
-T_{2,p}(v)&\dfrac{T_{1,p}(v+12)-T_{1,p}(v)}{12}\\[2mm]
\dfrac{T_{1,p}(v+12)-T_{1,p}(v)}{12}&-T_{2,p}(v+12)
\end{pmatrix}
\pmod{\mathfrak p}.
\tag{3.3}
$$

例如其非对角元来自

$$
\frac p{12}\sum_{k=12i+1}^{12i+12p}\frac{U(k)}k
\equiv\frac1{12}\sum_{h=v+1}^{v+12}\frac{U(ph)}h.
$$

单块为 $-T_{2,p}(v)$。条件 $p<12n/13$ 等价于 $n-p>p/12$，故所有单块代表元都满足 $i>p/12$，从而 **单块只会出现 $v=1,\ldots,11$**。可能退化的 $v=0$ 必定属于双块。

## 4. 十二个固定块全部非零

先以 $U$ 替换 $U_p$，定义 $T_\nu(v)=\sum_{h=1}^vU(h)/h^\nu$ 与固定矩阵 $B_v$，其公式同 (3.3)。由 (2.1)，

$$
B_{v,p}=\nu_p\sigma_p(B_v),\qquad
T_{2,p}(v)=\nu_p\sigma_p(T_2(v)).
\tag{4.1}
$$

对 $1\le v\le11$，写

$$
T_2(v)=\alpha_v a+\sqrt3\beta_v b,
\qquad \alpha_v,\beta_v\in\mathbb Q.
$$

所有 $\alpha_v>0$。正项首先贡献 $1$，负的奇数项仅可能为 $-1/49,-2/81,-1/121$，它们绝对值之和小于 $1$。因此当 $a\ne0$ 时，每个 $T_2(v)\ne0$，利用的是 $1,\sqrt3$ 在 $\mathbb Q$ 上线性无关。

对双块，令

$$
\det B_v=A_v a^2+\sqrt3 C_v ab+D_v b^2,
\qquad A_v,C_v,D_v\in\mathbb Q.
\tag{4.2}
$$

这些数由长度不超过 $23$ 的有限有理和完全确定。为给出可复核的有限证书，以下列出 $A_v,D_v$ 的符号及 $C_v$ 的精确值；$T_\nu$ 的定义与 (3.3) 是全部输入。

| $v$ | $\operatorname{sgn}A_v$ | $\operatorname{sgn}D_v$ | $C_v$ |
|---|---:|---:|---|
| 0 | $-$ | $-$ | $-611/59400$ |
| 1 | $+$ | $-$ | $350047/1235520$ |
| 2 | $+$ | $+$ | $77268619471/129859329600$ |
| 3 | $+$ | $+$ | $17215143497/25971865920$ |
| 4 | $+$ | $+$ | $55206716657/74205331200$ |
| 5 | $+$ | $+$ | $709971214492031/938233656360000$ |
| 6 | $+$ | $+$ | $709971214492031/938233656360000$ |
| 7 | $+$ | $+$ | $49783967214284267711/66385660589408160000$ |
| 8 | $+$ | $+$ | $508574347473979181/698796427256928000$ |
| 9 | $+$ | $+$ | $502591211176891231/698796427256928000$ |
| 10 | $+$ | $+$ | $305672646858548713/433893206466720000$ |
| 11 | $+$ | $+$ | $1217698087776157047187/1735816890795517530000$ |

特别地，$A_v,C_v,D_v$ 均非零。若 $ab\ne0$，(4.2) 的 $\sqrt3$ 系数非零，故行列式不能为零；若 $ab=0$ 而 $(a,b)\ne(0,0)$，相应平方项非零。因此

$$
\det B_v\ne0\qquad(0\le v\le11)
\tag{4.3}
$$

对所有非零有理方向成立。

固定 $a\ne0$ 的方向后，选择整数 $D>0$ 同时清掉上述有限有理分母。所有

$$
N_{K/\mathbb Q}\bigl(DT_2(v)\bigr)\quad(1\le v\le11),\qquad
N_{K/\mathbb Q}\bigl(D^2\det B_v\bigr)\quad(0\le v\le11)
$$

都是非零整数。排除整除它们及 $12D$ 的有限个素数，(4.1) 就保证每个单块和双块在每个 $\mathfrak p\mid p$ 上均可逆。此处有限坏素数集合可依赖固定 $q$，不能随 $n$ 改变。

## 5. 二次分母下界与全大阶非零性

**定理 5.1（全素数带）。** 固定整数方向 $q\ne0$ 且 $a\ne0$。排除上节的有限坏素数后，每个满足 (3.1) 的素数及每个 $\mathfrak p\mid p$ 均满足

$$
v_{\mathfrak p}(\det A_n)=-2n.
\tag{5.1}
$$

证明：按模 $p$ 重排之后，$p^2A_n\bmod\mathfrak p$ 是上节可逆单块、双块的直和。故其行列式为单位。整体缩放给出 (5.1)。证明没有要求 $p$ 在 $K$ 分裂，也没有使用 $\xi=0$。

设 $\alpha_n=\det A_n$。通常素数定理保证区间 $(n/2,12n/13)$ 对所有充分大 $n$ 都有不属固定坏素数集合的素数。因此 (5.1) 还证明

$$
\alpha_n\ne0\quad\text{对所有充分大 }n.
\tag{5.2}
$$

对非零 $\alpha\in K$，记其真实分母理想

$$
\mathfrak d(\alpha)=\{z\in\mathcal O_K:z\alpha\in\mathcal O_K\},
\qquad
\log N\mathfrak d(\alpha)=\sum_{\mathfrak p}
\max\{0,-v_{\mathfrak p}(\alpha)\}\,f_{\mathfrak p}\log p.
$$

因 $p\nmid12$ 未分歧，$\sum_{\mathfrak p\mid p}f_{\mathfrak p}=2$。所以无论分裂或惰性，每个上述素数都恰贡献 $4n\log p$。令 $\vartheta(x)=\sum_{p\le x}\log p=x+o(x)$，由 (5.1) 得

$$
\begin{aligned}
\log N\mathfrak d(\alpha_n)
&\ge4n\sum_{n/2<p<12n/13\atop p\ \mathrm{非坏}}\log p\\
&=4n\left(\frac{12}{13}-\frac12\right)n+o(n^2)\\
&=\left(\frac{22}{13}+o(1)\right)n^2.
\end{aligned}
\tag{5.3}
$$

端点至多两个素数、有限坏素数和条件 $p>23$ 只影响低阶项。其他素数处的分母贡献均非负，未计入它们不会削弱该下界的合法性。

### 5.1 三阶块把下界提高到 92/39

补充保存：2026-10-15；有限三阶块证据已于2026-10-13生成。

对 $0\le v\le11$，定义 $D_{v,m}$ 的下标为 $0\le i,j<m$，对角为
$-T_2(12i+v)$，非对角为
$(T_1(12j+v)-T_1(12i+v))/(12(j-i))$。于是 $D_{v,2}=B_v$。三阶块展开为

$$
\det D_{v,3}
=a(\alpha_v a^2+\gamma_v b^2)
+\sqrt3\,b(\beta_v a^2+\delta_v b^2).
\tag{5.4}
$$

四个有理系数由不超过35项的有限和唯一确定。
[程序](check.py)从 (1.1)–(1.2) 重建并约去 $z^2-3$；
[完整分数](result.json) 的 size3_coefficients 按
$(\alpha_v,\gamma_v,\beta_v,\delta_v)$ 排列。精确符号为：

| $v$ | $\alpha_v$ | $\delta_v$ | $\alpha_v\delta_v-\beta_v\gamma_v$ |
|---|---:|---:|---:|
| 0 | $+$ | $+$ | $-$ |
| 1 | $-$ | $+$ | $-$ |
| 2,…,11 | $-$ | $-$ | $-$ |

例如第一项交叉积是

$$
-\frac{42538232988669474022416976879082496996513872669}
{108338270294610665025281644266144271515801600000000}.
$$

这是固定有理数的有限精确证书，并非对关系方向的有限搜索。
若 $ab\ne0$ 且 (5.4) 为零，分离 $1,\sqrt3$ 得
$\alpha_v a^2+\gamma_v b^2=\beta_v a^2+\delta_v b^2=0$，
与非零交叉积矛盾。若一个方向坐标为零，$\alpha_v,\delta_v\ne0$ 排除零值。
故每个三阶块对全部非零有理方向非零。

现在固定 $a\ne0$，扩大素数带为

$$
\frac n3<p<\frac{12n}{13},\qquad
p^2>12(n-1),\qquad p>35.
\tag{5.5}
$$

当 $p>n/2$ 时复用单块、双块论证；当 $n/3<p<n/2$ 时，
每个模 $p$ 类含两个或三个下标，没有单块。
任意同余类中的下标 $i+hp$ 满足
$\lfloor12(i+hp)/p\rfloor=12h+\lfloor12i/p\rfloor$，
所以清除 $p^2$ 后的块恰为
$\nu_p\sigma_p(D_{v,m})$，$m=1,2,3$。
不同同余类之间仍为零；下标差小于 $3p<p^2$，没有额外 $p$ 层。
端点 $p=n/2$ 可直接按双块处理，或略去至多一个素数。

将十二个非零三阶行列式的清分母范数加入固定坏素数集合，
全部块在每个 $\mathfrak p\mid p$ 上均为单位。因此 (5.1) 扩展至 (5.5)，
并得到同一完整分母理想的更强下界

$$
\boxed{
\log N\mathfrak d(\alpha_n)
\ge4n\!\!\sum_{n/3<p<12n/13\atop p\ {\rm 非坏}}\!\!\log p
=\left(\frac{92}{39}+o(1)\right)n^2.
}
\tag{5.6}
$$

这是对所有充分大 $n$ 的结论，固定坏素数集合只依赖 $q$；
不是只在已测试的素数或阶数上成立。全大阶非零性亦保持。

## 6. 明确的旧 Gram 证书

本节在指定实嵌入中反设 $\xi=0$，把实际解析估计与同一 $\alpha_n$ 对接。定义

$$
H_n=\left(\frac1{12(i+j)+1}\right)_{0\le i,j<n}.
$$

周期生成函数由 (1.1) 化为

$$
W(t)=\sum_{k\ge1}U(k)t^{k-1}
=\frac{a(1+t^2)+\sqrt3bt}{1-t^2+t^4}.
\tag{6.1}
$$

对 $0\le t\le1$，分母至少 $3/4$，且 $|a|+|b|\le2Q$，从而

$$
|W(t)|,\ |\sigma W(t)|\le\frac{16Q}{3}.
\tag{6.2}
$$

这里 $\sigma(\sqrt3)=-\sqrt3$。由

$$
(\mathcal M_n)_{ij}=\int_0^1\int_0^1x^{12i}y^{12j}W(xy)\,dx\,dy,
$$

积分算子的范数至多 $16Q/3$，Gram 行列式界给出

$$
|\alpha_n|\le\left(\frac{16Q}{3}\right)^n\det H_n.
\tag{6.3}
$$

另有 $\|H_n\|\le9/8$。一个直接估计是把下标 $0$ 分离：尾块用 Hilbert 矩阵的 Schur 检验得范数至多 $\pi/12<1$，首行尾向量 $u_j=(12j+1)^{-1}$ 满足

$$
\|u\|_2^2<\frac1{144}\sum_{j\ge1}\frac1{j^2}<\frac1{72}<\frac1{64}.
$$

因此对角块范数至多 $1$，非对角块范数小于 $1/8$。这里尾块 Schur 检验可直接取权重 $j^{-1/2}$，由递减积分比较

$$
\sqrt i\sum_{j\ge1}\frac1{(i+j)\sqrt j}
\le\sqrt i\int_0^\infty\frac{dx}{(i+x)\sqrt x}=\pi
$$

得到，不需要额外的有限矩阵非零性假设。

对另一嵌入，有限和可逐项共轭，故仍有

$$
\sigma(A_n)=\mathcal M_{n,\sigma}-\xi_\sigma I_n,
\qquad
\xi_\sigma=\frac43aG-\frac{3\sqrt3}{8}bL_3=\frac83aG.
\tag{6.4}
$$

最后一个等号只使用指定实处的关系 (1.4)，没有假设共轭周期为零。由 $0<G<1$、$|a|\le Q$ 及 (6.2)，

$$
\|\sigma(A_n)\|
\le\frac{16Q}{3}\frac98+\frac{8Q}{3}
=\frac{26Q}{3},\qquad
|\sigma(\alpha_n)|\le\left(\frac{26Q}{3}\right)^n.
\tag{6.5}
$$

非零代数数的主分式理想给出正整数

$$
N\mathfrak d(\alpha_n)\,|N_{K/\mathbb Q}(\alpha_n)|\in\mathbb Z_{>0}.
$$

所以这套实处估计对应的**明确上界表达式**是

$$
\boxed{\quad
\mathcal C_n^{\mathrm{Gram}}
=N\mathfrak d(\alpha_n)
\left(\frac{416Q^2}{9}\right)^n\det H_n.
\quad}
\tag{6.6}
$$

若它小于 $1$ 即可反证。但 $9/8$、$16Q/3$、$26Q/3$ 只优化指数的线性项，尚未改变二次项。

## 7. 旧证书对所有无限子列均不能趋零

Cauchy 行列式给出精确正数

$$
\det H_n=12^{-n}
\frac{\displaystyle\prod_{0\le i<j<n}(j-i)^2}
{\displaystyle\prod_{0\le i,j<n}(i+j+1/12)}.
\tag{7.1}
$$

与 $i+j+1$ 的经典 Hilbert 行列式比较，其对数差为 $O(n\log n)$；例如按 $i+j=m$ 分组，使用 $\log((m+1)/(m+1/12))=O(1/(m+1))$ 即可。由经典 Hilbert 行列式的阶乘式或直接 Stirling 求和，

$$
\log\det H_n=-(\log4)n^2+O(n\log n).
\tag{7.2}
$$

现在对**表达式 (6.6) 本身**取对数，以 (5.3)、(7.2) 得

$$
\boxed{\quad
\log\mathcal C_n^{\mathrm{Gram}}
\ge\left(\frac{22}{13}-\log4+o(1)\right)n^2,
\qquad \frac{22}{13}-\log4>0.
\quad}
\tag{7.3}
$$

故固定任何可能的关系方向后，$\mathcal C_n^{\mathrm{Gram}}\to+\infty$，尤其没有无限子列使它趋零或最终小于 $1$。这是有限处真实成本与指定显式上界表达式之间的比较；没有把 $|\alpha_n|$ 的上界倒读成 $|\alpha_n|$ 的下界。

这一结果关闭的是 (6.3)–(6.6) 这套旧 Gram 证书的收尾方式。它不证明 $N=12$ 猜想为假，不排除自然矩阵在更强实处估计下成功，也不排除其他辅助数族。

## 8. 解析核强化及其证书的全子列限制

[解析核证明](ANALYTIC_KERNEL_ZH.md)对同一 $A_n$ 使用紧积分算子
$T_qf(x)=\int_0^1W_q(xy)f(y)\,dy$ 的全部奇异值。
在焦点0、1的 Bernstein 椭圆上作统一低秩逼近，取 $\rho=5/2$，得到完整有理证书

$$
\mathcal U_n=
N\mathfrak d(\alpha_n)
\left(\frac{520}{3}40^4Q^2\right)^n
(5/2)^{-n(n-1)/2}\det H_n.
\tag{8.1}
$$

它的实处二次衰减系数为
$\log4+\tfrac12\log(5/2)\approx1.8444397271$，
确实强于旧 Gram 证书。但 (5.6) 给出

$$
\log\mathcal U_n
\ge\left(\frac{92}{39}-\log4-\frac12\log(5/2)+o(1)\right)n^2
\longrightarrow+\infty.
\tag{8.2}
$$

因此当前强化证书也不能沿任何无限子列趋零。
更一般，可能关系方向的最近极点没有被消掉，
同一统一椭圆方法只能用固定
$1<\rho<\rho_*=S_*+\sqrt{S_*^2-1}$，
其中 $S_*=1+\sqrt{2-\sqrt3}$。
有 $\rho_*<3$：因为
$S_*<5/3=(3+1/3)/2$，这又等价于 $\sqrt3>14/9$。
又 $\log4+\frac12\log3<2<92/39$；
第一个严格不等式由 $e^4>48$ 得到，使用指数级数前七项即足够。
故整个固定统一椭圆证书族都受同一障碍限制。

这里下界作用于已明确写出的证书表达式，不是实际
$|N(\alpha_n)|$ 的下界。没有排除自然矩阵配合更尖锐的有理逼近、
双变量积分估计或实际余项消去机制；这些方法须重新证明同一对象的全部费用。
继续搜索旧证书的“罕见获胜阶”已不能完成收尾。

## 9. 复核范围和来源

- 固定对象、有限和公式及原 Gram 方法来自[既有自然矩阵与 Hankel 阅读稿](../schur-hankel-20261009/REPORT_READABLE_ZH.md)；(6.6) 对应该稿明确证书在原自然子空间的形式。
- 周期比的准确归一化来自 [N12_REDUCTION](../../../docs/N12_REDUCTION.md)；本报告未以 Catalan 单值无理性或任何未核新手稿主定理为前提。
- 本轮新增并给出证明的是全素数分块、固定块非零性、全大阶非零性、$22/13$ 及 $92/39$ 分母下界，以及旧 Gram／统一椭圆强化证书限制。十二个固定块以精确有理数和 $\mathbb Q(\sqrt3)$ 算术核查；一般量词由 §§2–5 的论证承担。
- 通常素数定理、Cauchy 行列式和 Stirling 公式为所用标准输入；没有新增外部全文审读或文献优先权声明。
- [验收程序](check.py)与[结果](result.json)精确重建十二个二阶及三阶块，并核对24组完整矩阵共119612个元素，涵盖四种 $p\bmod12$；3组存在固定坏素数块，原样保留。有限算例检验公式实现，§§2–5承担全阶量词。
