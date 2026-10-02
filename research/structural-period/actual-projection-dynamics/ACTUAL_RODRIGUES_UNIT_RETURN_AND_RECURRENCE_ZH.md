# 实际 Rodrigues 序列的单位状态复现与精确对角递推

2026-10-02。基线为 `proffitteoy/Lobachevsky` 的提交 `94fed8a6b46f5a982b58cf709dfa53c2b9529525`。本文保持原固定整数方向，不使用 Hermite 新族，不把指定实关系传播到其他嵌入。**一般 Milnor 猜想仍未证明。**

## 0. 本文获得了什么

1. 对原完整 Rodrigues 有限和建立明确的相邻递推：固定参数的三项式带一个可完全计算的 Mellin 导数强迫项；另一参数的相邻式没有强迫项。将二者组合，得到原对角线 $(n,L)=(3m,m)$ 的固定维数有理传递系统，保留原来的 $+r$ 截断。
2. 对 $M=12$ 的实际原序列证明一个新的条件性全阶结果：若仅有指定关系 $\Xi_0(q)=0$，则在下文固定的二进分母、单位选择和整基舍入下，**某个固定非零单位舍入状态具有严格正的自然密度**。这些实际阶数的新分子是单位，完整净范数恰为 $1$。
3. 给出该密度的明确公式，以及原关系与“每个固定单位状态均为零密度”的准确逻辑联系。这个结果没有构造一条实际零关系，也没有排除另取子列、单位规则、舍入规则或辅助数。

第二项不是用 Pell 序列替换 $b_m$ 的反模型。输入始终是原二项式加权完整和。证明使用实际输入已有的全嵌入误差，因而也适用于满足同样误差条件的其他输入；不把它称为 Rodrigues 特有的算术非消失定理。

## 1. 冻结对象与来源

一般递推部分固定偶数 $M\ge4$，

$$
h=M/2,\quad r=\varphi(M)/2,\quad
K=\mathbb Q(\zeta_M+\zeta_M^{-1}),\quad
u_k=\frac{\zeta_M^k-\zeta_M^{-k}}{\zeta_M-\zeta_M^{-1}},
$$

$$
U_q(k)=\sum_{a\in I_M}q_a u_{ak},\qquad
s_j(q)=\sum_{k=1}^{hj+r}\frac{U_q(k)}{k^2},\qquad
0\ne q\in\mathbb Z^{I_M}.
$$

$q$ 不随 $n,L,m$ 改变。定义

$$
a_{j;n,L}=\binom nj\binom{n+L+j}{n},\qquad
A_{n,L}=\sum_{j=0}^n a_{j;n,L},\qquad
B_{n,L}(q)=\sum_{j=0}^n a_{j;n,L}s_{L+j}(q).
\tag{1.1}
$$

$b_{n,L}=B_{n,L}/A_{n,L}$，$b_m=b_{3m,m}$。这是[引理 2 的原对象](https://github.com/proffitteoy/Lobachevsky/blob/94fed8a6b46f5a982b58cf709dfa53c2b9529525/proof/lemmas/02-algebraic-approximation.md)，不是删掉 $+r$ 的首层局部模型。

本稿使用[引理 3 的完整余项与证书](https://github.com/proffitteoy/Lobachevsky/blob/94fed8a6b46f5a982b58cf709dfa53c2b9529525/proof/lemmas/03-rodrigues-family.md)：

$$
|\sigma_i b_m-\Xi_i(q)|\le Q\Delta_{M,m},\qquad
Q=\|q\|_1,\qquad
\Delta_{M,m}=O_M(m^{-(r+1)/h}\log m\,4096^{-m}).
\tag{1.2}
$$

$\Xi_i$ 是对有限代数系数取嵌入后重新求和的实际实周期；不是对未知超越周期取 Galois 共轭。

同时读过[原算术接口](https://github.com/proffitteoy/Lobachevsky/blob/94fed8a6b46f5a982b58cf709dfa53c2b9529525/research/routes/rodrigues-arithmetic.md)、[单位投影原稿](https://github.com/proffitteoy/Lobachevsky/blob/94fed8a6b46f5a982b58cf709dfa53c2b9529525/research/structural-period/unit-directional-projection/UNIT_ANISOTROPIC_DIRECTIONAL_PROJECTION_ZH.md)、[其独立审稿](https://github.com/proffitteoy/Lobachevsky/blob/94fed8a6b46f5a982b58cf709dfa53c2b9529525/research/structural-period/unit-directional-projection/INDEPENDENT_UNIT_PROJECTION_REVIEW_ZH.md)及[原目标缺口说明](https://github.com/proffitteoy/Lobachevsky/blob/94fed8a6b46f5a982b58cf709dfa53c2b9529525/research/structural-period/ray-sheet-research/ORIGINAL_TARGET_GAP_MAP_ZH.md)。以下只增加新推导，不将其他对象的内容约消移植过来。

## 2. 原完整有限和的精确递推

### 2.1 核、三项式与强迫项

令

$$
K_{n,L}(u)=\frac1{n!}\frac{d^n}{du^n}
[u^{n+L}(1-u)^n]
=\sum_{j=0}^n(-1)^j a_{j;n,L}u^{L+j}.
$$

由有限系数直接可认出 $K_{n,L}(u)=u^L P_n^{(L,0)}(1-2u)$；下列式子也可仅代入上述二项式展开、逐系数约分验证，不依赖特殊函数引用。对 $n\ge1,L\ge0$ 设

$$
\begin{aligned}
a&=2(n+1)(n+L+1)(2n+L),\\
b&=(2n+L+1)(2n+L)(2n+L+2),\\
c&=(2n+L+1)L^2,\\
d&=2n(n+L)(2n+L+2).
\end{aligned}
\tag{2.1}
$$

则

$$
aK_{n+1,L}=[b(1-2u)+c]K_{n,L}-dK_{n-1,L}.
\tag{2.2}
$$

代入 $u=-1$，利用 $K_{n,L}(-1)=(-1)^LA_{n,L}$，得

$$
aA_{n+1,L}=(3b+c)A_{n,L}-dA_{n-1,L}.
\tag{2.3}
$$

保留完整的 $1/(1+u)$，记

$$
V_{n,L}(s)=\frac{\prod_{j=1}^n(j-s)}{\prod_{j=0}^n(L+s+j)},\qquad
T_{n,L}(s)=\int_0^1\frac{u^{s-1}(-\log u)}{1+u}K_{n,L}(u)\,du.
$$

由 $u/(1+u)=1-1/(1+u)$ 精确有

$$
T_{n,L}(s+1)=-V'_{n,L}(s)-T_{n,L}(s).
\tag{2.4}
$$

把 (2.2) 乘积分核，得到

$$
aT_{n+1,L}(s)=(3b+c)T_{n,L}(s)-dT_{n-1,L}(s)+2bV'_{n,L}(s).
\tag{2.5}
$$

原完整余项恒等式为

$$
A_{n,L}\Xi_0-B_{n,L}
=\frac{(-1)^L}{h^2}\sum_{v=1}^h U_q(r+v)
 T_{n,L}((r+v)/h).
\tag{2.6}
$$

令 $s_v=(r+v)/h$，以 (2.3) 消去 (2.6) 中的周期项，即得

$$
\boxed{
aB_{n+1,L}=(3b+c)B_{n,L}-dB_{n-1,L}
-\frac{(-1)^L2b}{h^2}\sum_{v=1}^hU_q(r+v)V'_{n,L}(s_v).}
\tag{2.7}
$$

右端强迫项完全属于 $K$，由有理运算和固定 $U_q$ 计算。它不是未知周期误差，也没有使用零关系。推导中的实嵌入是单射，故 (2.7) 是实际有限代数数的等式。

$n=L=0$ 时 (2.1) 全为零，三项式只给 $0=0$，不能作为初始化步骤。本文使用 $n\ge1$，初值直接由 (1.1) 取得。

特别 $L=0$ 时，约去公共因子得实际 Legendre 递推

$$
(n+1)B_{n+1,0}-3(2n+1)B_{n,0}+nB_{n-1,0}
=-\frac{2(2n+1)}{h^2}\sum_vU_q(r+v)V'_{n,0}(s_v).
\tag{2.8}
$$

这显示为什么不能把 $B$ 当作与 $A=P_n(3)$ 完全相同的齐次三项序列：完整 $1/(1+u)$ 留下了明确的代数强迫项，不能无证明地删去。

### 2.2 另一参数的精确相邻式

二项式系数直接给

$$
(2n+L+2)K_{n,L+1}
=(n+L+1)K_{n,L}-(n+1)K_{n+1,L}.
\tag{2.9}
$$

在 $u=-1$ 及 (2.6) 中分别使用它，注意 $(-1)^L$ 的换号，得到对 $F=A$ 和 $F=B$ 都成立的式子

$$
\boxed{(2n+L+2)F_{n,L+1}
=(n+1)F_{n+1,L}-(n+L+1)F_{n,L}.}
\tag{2.10}
$$

这里没有强迫项。有限 $B$ 等式同样不假设周期关系。

### 2.3 原主线已经闭合为固定维数有理传递

为避免在传递矩阵中留下 $(-1)^L$，置

$$
W_{n,L}(s)=(-1)^LV_{n,L}(s),\qquad
W'_{n,L}(s)=(-1)^LV'_{n,L}(s).
$$

使用状态

$$
\mathcal S_{n,L}=
(A_{n,L},A_{n-1,L},B_{n,L},B_{n-1,L},
\{W_{n,L}(s_v),W'_{n,L}(s_v)\}_{v=1}^h).
\tag{2.11}
$$

两个有理比率为

$$
R_n(s)=\frac{n+1-s}{n+L+s+1},\quad
\partial_sR_n=-\frac{2n+L+2}{(n+L+s+1)^2},
$$

$$
R_L(s)=\frac{L+s}{n+L+s+1},\quad
\partial_sR_L=\frac{n+1}{(n+L+s+1)^2}.
$$

$n\mapsto n+1$ 时，(2.3)、(2.7) 更新 $A,B$，并使用

$$
W_{n+1,L}=R_nW_{n,L},\qquad
W'_{n+1,L}=R_nW'_{n,L}+(\partial_sR_n)W_{n,L}.
\tag{2.12}
$$

$L\mapsto L+1$ 时，用上述 $n$ 步先取得 $F_{n+1,L}$；(2.10) 更新 $F_{n,L+1}$，其 $n-1$ 版本更新 $F_{n-1,L+1}$；同时

$$
W_{n,L+1}=-R_LW_{n,L},\qquad
W'_{n,L+1}=-R_LW'_{n,L}-(\partial_sR_L)W_{n,L}.
\tag{2.13}
$$

从 $(3m,m)$ 连续作三次 $n$ 步，再作一次 $L$ 步，正好到 $(3m+3,m+1)$。因此

$$
\mathcal S_{3m+3,m+1}=\mathcal T_q(m)\mathcal S_{3m,m},\qquad m\ge1,
\tag{2.14}
$$

其中 $\mathcal T_q(m)$ 已由 (2.3)、(2.7)、(2.10)、(2.12)、(2.13) **显式指定**，不是由有限数据猜出的递推。其系数在 $K(m)$ 中。把两个 $B$ 按固定整基展开，保留有理的 $A,W,W'$，得到维数至多 $2+2r+2h$ 的 $\mathbb Q(m)$ 传递系统。这里不声称维数最小，不把这些状态自动当成线性无关解；$A_{n,L}>0$ 保证归一化 $b=B/A$ 有定义。$b_m$ 是取商恢复的量，本稿不由此断言归一化 $b_m$ 本身满足某条标量线性递推。

## 3. 固定实际投影：全部假设

余下结论只针对 $M=12$。此时

$$
K=\mathbb Q(\sqrt3),\quad\mathcal O_K=\mathbb Z[\sqrt3],\quad
h=6,\quad r=2,\quad I_M=\{1,5\}.
$$

固定任意原方向 $0\ne q\in\mathbb Z^2$。记 $\sigma_0(\sqrt3)=\sqrt3$、$\sigma_1(\sqrt3)=-\sqrt3$。**唯一假设的周期关系是**

$$
\Xi_0(q)=0.
\tag{3.1}
$$

单位投影独审继承的实际群谱下界是

$$
\max_i|\Xi_i(q)|>B_q:=\frac{3Q}{10Mr}=\frac Q{80}.
$$

由 (3.1) 可知 $|\Xi_1(q)|>Q/80$，并非 $\Xi_1=0$。预先固定有理数

$$
0<\eta<\frac{B_q}{4};\qquad
\text{例如 }\eta=\frac{Q}{65536}.
\tag{3.2}
$$

不需要知道任何周期的数值即可作此选择，允许它依赖原固定 $q$。以下固定

$$
\varepsilon=2+\sqrt3,\quad D_m=8^m,
$$

$$
j_m=\left\lfloor\frac{\log(D_m\eta)}{\log\varepsilon}\right\rfloor,
\quad u_m=\varepsilon^{-j_m},\quad
x_m=D_mu_m^{-1}b_m(q).
\tag{3.3}
$$

单位区间可用精确二次域比较 $\varepsilon^{j_m}\le D_m\eta<\varepsilon^{j_m+1}$ 选择，算法不必近似对数。早期 $j_m$ 可能为负；仍是同一整环单位，且不影响尾部结论。

若 $x_m=c_{0,m}+c_{1,m}\sqrt3$，则

$$
z_m=\lfloor c_{0,m}+1/2\rfloor+
\lfloor c_{1,m}+1/2\rfloor\sqrt3,\qquad
\beta_m=u_mz_m,\qquad \widetilde b_m=\beta_m/D_m.
\tag{3.4}
$$

此处 $D_m$ 是新投影分母，不是原 $A_m\operatorname{lcm}(1,\ldots,24m+2)^2$。不混用二者的有限处内容。

## 4. 定理：实际序列以正密度返回同一个单位状态

**定理。** 在 §§1、3 的实际序列和固定设置下，若 (3.1) 成立，则存在一个固定整数 $k\ge1$ 和 $s=\operatorname{sign}\Xi_1(q)\in\{1,-1\}$，使

$$
\{m\ge1:z_m=s\varepsilon^{-k}\}
\tag{4.1}
$$

具有严格正的自然密度。在这组实际阶数上，

$$
\boxed{\beta_m=s\varepsilon^{-(j_m+k)}\in\mathcal O_K^\times,
\quad g_m=N(D_m\mathcal O_K+\beta_m\mathcal O_K)=1,}
\tag{4.2}
$$

$$
\boxed{N\mathfrak d(\widetilde b_m)\,|N\widetilde b_m|=1.}
\tag{4.3}
$$

### 4.1 实际余项在变换坐标中趋于零

令

$$
\theta_m=\left\{m\frac{\log8}{\log\varepsilon}
+\frac{\log\eta}{\log\varepsilon}\right\},\qquad
Y_m=\frac{\Xi_1(q)}\eta\varepsilon^{\theta_m}.
$$

由 (3.3) 精确有 $\varepsilon^{j_m}=D_m\eta\varepsilon^{-\theta_m}$。将实际误差 $E_{i,m}=\sigma_i b_m-\Xi_i$ 代入，得

$$
\sigma_0x_m=D_m^2\eta\varepsilon^{-\theta_m}E_{0,m},
\qquad
\sigma_1x_m=\frac{\varepsilon^{\theta_m}}\eta(\Xi_1+E_{1,m}).
$$

因此

$$
|\sigma_0x_m|\le Q\eta64^m\Delta_{12,m},\qquad
|\sigma_1x_m-Y_m|\le\frac{Q\varepsilon}{\eta}\Delta_{12,m}.
\tag{4.4}
$$

通过逆嵌入矩阵得到整基坐标中的**统一有理误差证书**

$$
\max\left\{|c_{0,m}-Y_m/2|,
|c_{1,m}+Y_m/(2\sqrt3)|\right\}
\le \tau_m:=\frac{Q\Delta_{12,m}}2
\left(\eta64^m+\frac4\eta\right)\longrightarrow0.
\tag{4.5}
$$

这里用 $\varepsilon<4$、$\sqrt3>1$。具体 $\tau_m=O_{q,\eta}(m^{-1/2}\log m\,64^{-m})$。所以使用的是实际完整余项，不是虚构一条替代输入。

### 4.2 相位等分布与轨迹长度

$\log8/\log\varepsilon$ 无理：若为 $p/t$，正整数幂给 $8^t=\varepsilon^p$；取 $K/\mathbb Q$ 范数得到 $64^t=1$，矛盾。

故 $\theta_m$ 在 $[0,1)$ 等分布。若需直接验证该标准结论，对每个非零整数 $\ell$，$N^{-1}\sum_{m=1}^N e^{2\pi i\ell\theta_m}$ 是公比不为一的几何和除以 $N$，趋于零；用三角多项式逼近区间指标即得区间频率。

置

$$
T=\frac{|\Xi_1|}\eta>4.
$$

于是 $|Y_m|=T\varepsilon^{\theta_m}$ 在 $(T,\varepsilon T)$ 的每个开子区间都以正频率出现；方向由固定符号 $s$ 决定。

### 4.3 轨迹必穿过一个开放单位胞腔

写

$$
\varepsilon^k=a_k+b_k\sqrt3,\qquad
2a_k=\varepsilon^k+\varepsilon^{-k},\qquad
 a_k-\sqrt3 b_k=\varepsilon^{-k}.
$$

取最小的 $k\ge1$ 使 $R:=2a_k>T$。因为 $T>4=2a_1$，实际 $k\ge2$，且 $2a_{k-1}\le T$。又

$$
2a_k<\varepsilon\,(2a_{k-1}),
$$

故

$$
T<R<\varepsilon T.
\tag{4.6}
$$

在直线点 $Y=sR$，极限整基坐标为 $(sa_k,-sa_k/\sqrt3)$，到单位 $s\varepsilon^{-k}=(sa_k,-sb_k)$ 的两个坐标差分别为 $0$ 和 $\varepsilon^{-k}/\sqrt3<1/2$。所以交点严格位于开放舍入胞腔，存在正的坐标安全余量。

事实上整个区间 $|y-R|\le1$ 的第二坐标都严格安全，因为对 $k\ge1$

$$
\left|\frac{y}{2\sqrt3}-b_k\right|
\le\frac{1+2\varepsilon^{-k}}{2\sqrt3}<\frac12.
\tag{4.7}
$$

最后的不等式只需在 $k=1$ 核对 $5<3\sqrt3$。因此，除端点外，极限直线上的坐标舍入恰好满足

$$
\operatorname{rnd}\left(sy/2,-sy/(2\sqrt3)\right)
=(sa_k,-sb_k)
\quad\Longleftrightarrow\quad R-1<y<R+1.
\tag{4.8}
$$

也可显式取以 $R$ 为中心的小闭区间，其半径小于
$\min\{R-T,\varepsilon T-R,1\}/2$；(4.7) 与第一坐标共同给一个固定正余量。由 $\tau_m\to0$，实际 $x_m$ 在该区间对应的充分大阶数必返回同一个单位状态。这已证明正下密度。

### 4.4 确切自然密度与全部有限处

令

$$
L_k=\max(T,R-1),\qquad H_k=\min(\varepsilon T,R+1).
$$

由 (4.6)，$H_k>L_k$。对应相位区间的长度为

$$
\boxed{\delta_k=\frac{\log(H_k/L_k)}{\log\varepsilon}>0.}
\tag{4.9}
$$

这也是 (4.1) 的自然密度。理由如下：远离上述区间的有限个相位边界时，(4.5) 保证实际舍入与极限舍入最终一致；只有边界任意小邻域里的阶数可能不一致。等分布使其上密度不超过邻域总长度；再让该长度趋零。正负方向的半整数取整约定只影响这些边界，故不改变密度。

单位返回时 (4.2) 直接由 (3.4) 得出。单位在所有有限素理想处赋值为零，所以 $\mathfrak d(\beta_m/D_m)=D_m\mathcal O_K$，其范数为 $D_m^2$；同时 $|N\beta_m|=1$，故 (4.3) 精确成立。分歧素数 $2$ 的所有分支均已计入，没有用普通坐标 gcd 冒充理想范数。

定理证毕。

## 5. 这个结论排除了什么，没有排除什么

### 5.1 对当前固定机制的明确结论

在本稿固定的 $M=12$、$D_m=8^m$、几何区间选单位、固定 $\eta$ 及整基舍入下，已知实际解析信息强迫的是：

$$
\Xi_0(q)=0\quad\Longrightarrow\quad
\text{某个固定非零单位状态以正密度复现。}
\tag{5.1}
$$

因此，“把原输入的快余项接进这些单位步骤，就会自动排除有限非零舍入状态”这一机制没有成立；在这组具体设置中，现有输入给出相反的条件性动力学。原 Rodrigues 余项的非零首项、交替符号或进一步渐近展开，单凭其仍趋零这一事实，无法改变有正余量的胞腔访问。

特别，不可能仅凭这套已有估计推出 $g_m\to\infty$ 的全尾部结论，或在这些返回阶数得到真实净范数严格小于 $1$ 的有效上界。它们逐阶已精确等于 $1$。

这里的“不能”具有严格范围：**没有禁止用尚未证明的、实际递推独有的新算术事实，再导出与 (5.1) 冲突的结论并由此排除原关系。** 条件命题可能因原关系不存在而空真，不能把这种逻辑问题包装成不可能性证明。

### 5.2 仍允许另一条成功子列

正密度单位返回不覆盖全部阶数。本文没有证明其他阶数的内容、指定常数或新构造没有收益，也不要求所有 $q$ 共用成功子列。因此不排除：

- 选取避开这些单位返回的另一条子列
- 改变分母增长率、单位选法、整基或舍入规则
- 合法地随阶数改变误差形状并重算全部成本
- 对原完整标量使用其他实际算术信息

原主猜想也没有被排除或证明。尤其 $M=12$ 的这一固定设置不能代表任意 $M$ 的单位秩与相位轨道。

## 6. 现在精确缺少的新定理

### 6.1 一个与原目标严格对应的可计算序列判据

对本稿的固定设置和固定非零 $q$，有

$$
\boxed{\Xi_0(q)\ne0
\quad\Longleftrightarrow\quad
\text{每个固定状态 }\pm\varepsilon^{-k}\ (k\ge1)
\text{ 的访问上密度为零。}}
\tag{6.1}
$$

正向甚至更强：$\Xi_0\ne0$ 时，

$$
\sigma_0x_m=D_m^2\eta\varepsilon^{-\theta_m}
(\Xi_0+o(1))
$$

绝对值趋于无穷；舍入在该嵌入只引入固定有界误差，所以任何固定 $z$ 仅能出现有限次。反向是 §4 的逆否命题。

因此，如果继续研究这一投影，真正足够的新定理可以具体写成：

> 对原完整有限和产生的实际状态 $z_m(q)$，每个固定 $\pm\varepsilon^{-k}$ 的访问上密度均为零。

本稿没有证明它。它在本设置中与 $M=12$ 的原固定方向非消失等价；不是由有限检查、一般等分布或原固定素数自动机已经取得的新输入，也不把它宣称为任意辅助族都必须满足的必要条件。

### 6.2 为什么精确递推尚未给出它

(2.14) 是线性有限维有理传递，且原有限初值完全固定。它确实比“存在某种 holonomic 关系”的泛泛说法具体。但它控制的是未舍入的代数状态；$z_m$ 还经过 $D_m\varepsilon^{j_m}$ 的各向异性放大以及逐坐标取整。

- $j_m$ 由无理旋转取整决定，增量不是一个固定常数
- 取整不是 $K$-线性算子，也不保持旧分子的同余或 Smith 内容
- 若把未舍入线性等式代入 $z=x+e$，会多出由各步舍入误差 $e$ 产生的强迫项；现有递推没有证明这些项消失，也没有给出它们与有限素数赋值的联系
- 已有局部算法计算的是原 $B_m$ 或 $b_m$ 的实际分子。它们不能不经新证明就变成 $z_m$ 的局部信息

从解析解空间看，$\Xi_0$ 是由指定实际初值选出的归一化连接常数。齐次主增长解与强迫项的贡献是否恰好相消，正是递推还未独立解决的非消失问题。写出递推本身没有给出该连接常数的有理非消失定理。

需要的新输入应实质性地控制这个实际连接常数，或控制实际放大后小数部分与内容的关联；只增加原余项展开的项数，在开放胞腔的正余量面前不会形成这种输入。

## 7. 精确可复算检查与边界

原创 `check_actual_recurrence.py` 只用 Python 标准库、`Fraction` 和二次域精确符号比较，不近似任何 period。

运行：

```sh
python check_actual_recurrence.py
```

输出 `exact-checks.json`，本次全部通过：

- 70 个核三项恒等式、70 个核相邻恒等式的全多项式系数对拍
- 420 个 Mellin 乘积及参数导数与直接多项式积分的有理对拍，包含 $s=1$ 的分子零点
- 原 $M=12$ 有限和的 140 个 $n$ 步、140 个 $L$ 步对拍
- 四个固定方向、$m=1,\ldots,8$ 的 32 个原对角线完整传递对拍
- 100 个单位胞腔与相邻中心比值的精确不等式检查
- 四个方向、$m=1,\ldots,12$ 的 48 个实际输入投影、整性、理想内容及净范数检查

方向包括整基生成向量 $(1,0),(0,1)$ 以及 $(1,-2),(2,-1)$。后两个不是假定存在的周期零关系。有限检查只核验推导和实现；正密度结论来自 §§3–4 的全阶证明，而非这 48 个样本。

独立审查另从原定义重建了 180 个三项式和 180 个相邻式，并审定单位状态证明的边界夹逼、符号、$\eta$ 与完整净范数。审查意见及对角闭合复核见同目录 `INDEPENDENT_REVIEW_ZH.md`。源快照、产物哈希及复算命令见 `PROVENANCE.json`。

## 8. 准确停点

本次新增了**原对角序列的明确有理传递**与**实际 $M=12$ 输入在零关系假设下的正密度单位状态定理**。这使“实际原输入也许自动摆脱有限状态”的具体设想获得可证明的回答，而没有泛化成全部投影的否定。

没有取得原周期非消失、其他子列的严格临界增益或一般 $M$ 的结论。下一项若继续沿此固定投影，应证明 §6 的实际序列新定理，而不是再次把快收敛、递推存在性或有限模算法当作它的证明。
