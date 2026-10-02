# 实际射线 G 函数、单指定周期分支与缩放迹

**恢复说明。** 本文是环境切换后由已保留的完整数学结构重建的证明稿，非原冻结文件的逐字恢复。原件 SHA-256 为 `2a8ef38f8c27de414a63667c62b03efe09d87550671da1864d59605904b73812`；本文的新哈希另记。原稿当时正在独立审查，本文不得表述成已完成审稿或已证明原目标。恢复只保留原路线，不增加新数学结论。

## 1. 结论与适用范围

在固定导数阶数 (d\ge1\) 下，实际射线 (N=k,J=2k\) 的两种标准化系数 (a_k,b_k\) 构成 G 函数。其有理传递给出四个可能的非零有限奇点。(b\) 在最大的增长率对应的正实点有实际非亚纯分支；实际关系只在指定实嵌入成立时，只能删除该嵌入的这一分支。

选择代数整数伸缩因子并取 (g\) 个加权迹，可以得到 (g+1\) 个在 \(\mathbb Q(z)\) 上独立的有理系数 G 函数，并保留一个共同删除点。但这要付出全部共轭伸缩、最多 (4g\) 个登记点、导子分母、LCM 阵列以及依赖方向 (q\) 的 (d\) 成本。本文没有证明 CDT 的正能量余量。一个自然单叶公共域的余量为负，不能推广为整个多叶路线失败。

所有实际周期 \(\Xi_\sigma\) 都是各自实分析级数；没有把它们称为一个代数数的 Galois 共轭，也没有将实常数与 (p\)-进常数识别。

## 2. 确切定义

固定 (M\ge3\)，令
\[
K=\mathbb Q(\zeta_M+\zeta_M^{-1}),\qquad g=[K:\mathbb Q],
\]
并选取非零整方向 (q=(q_a)\)，指标为上半圆的本原有理角。记
\[
c(k)=\sum_a q_a\frac{\sin(2\pi ak/M)}{\sin(2\pi/M)}\in\mathcal O_K.
\]
这是奇的 (M\)-周期序列。令
\[
\Xi_\sigma=\sum_{k\ge1}\frac{\sigma(c(k))}{k^2},\qquad
H_j=\sum_{1\le k\le j}\frac{c(k)}{k^2}.
\]
原假设仅为 \(\Xi_{\mathrm{id}}=0\)。定义 Bernoulli 矩
\[
\mu_e=-\frac{M^e}{e+1}\sum_{r=1}^{M-1}c(r)B_{e+1}(r/M),
\qquad m_e=(2e+1)(-1)^e\mu_{2e}.
\]
在多项式及下面出现的简单负平方极点上定义线性泛函
\[
\mathcal M_X(t^e)=m_e,\qquad
\mathcal M_X\bigl((t+(Mj)^2)^{-1}\bigr)=X-H_{Mj}.
\]
线性延拓用确切多项式除法及部分分式，不能把 \(X\) 视为自动等于任何实周期。

记
\[
D_n(t)=\prod_{j=1}^n(t+(Mj)^2),\qquad
A_k=\mathcal M_0\left(t^d\frac{D_k(t)^6}{D_{2k}(t)}\right),\qquad
B_k=[X]\mathcal M_X\left(t^d\frac{D_k(t)^6}{D_{2k}(t)}\right).
\]
从 (k\ge1\) 开始，设
\[
\gamma_k=\frac{(4k+1)!}{M^{8k}(k!)^{12}(k+1)^{2d}},\qquad
\epsilon=(-1)^{d+1},\qquad
a_k=\epsilon\gamma_k A_k,\quad b_k=\epsilon\gamma_k B_k.
\tag{2.1}
\]
将常数项任取为 0 不影响以下非零奇点、G 函数性质及独立性。

每个实嵌入有连续矩 (G_{\sigma,k}\)，满足确切恒等式
\[
\sigma(A_k)+\Xi_\sigma B_k=G_{\sigma,k}.
\]
令 (g_{\sigma,k}=\epsilon\gamma_kG_{\sigma,k}\)。生成函数满足
\[
a_\sigma(z)+\Xi_\sigma b(z)=g_\sigma(z).
\tag{2.2}
\]
其中 (a_\sigma\) 是对 (a\) 的代数系数逐项施加 \(\sigma\)，而 (g_\sigma\)、\(\Xi_\sigma\) 是相应实分析对象。

## 3. 固定系统及射线 P 递归

这里重列已冻结 Pearson 系统的全部生成公式，避免只引用“存在一个递推”。令
\[
r_{N,J}(x)=\frac{D_N(-x^2)^6}{D_J(-x^2)},\qquad
F_{N,J,X}(x^{2e})=(-1)^e\mathcal M_X\left(t^e\frac{D_N^6}{D_J}\right),
\]
奇次矩为 0。设
\[
A_-(x)=x^4(x-M(N+1))^6(x+MJ),\quad
A_+(x)=x^4(x+M(N+1))^6(x-MJ),
\]
\[
L_{N,J}p=A_-p-A_+p(x+M).
\]
确切带源 Pearson 恒等式为
\[
F_{N,J,X}(L_{N,J}p)=
\sum_{r=1}^{M-1}c(r)\left[\frac d{dx}
\bigl(xr_{N,J}(x)A_-(x)p(x)\bigr)\right]_{x=r}.
\tag{3.1}
\]
这是在 (K[X]\) 中的恒等式，不需要令 (X=\Xi\)。右边包含所有源，不能删掉。

取状态
\[
Y_{N,J}=(u_0,\ldots,u_4,v_1,\ldots,v_{M-1},z_1,\ldots,z_{M-1})^T,
\]
其中 (u_e=F(x^{2e})\)，(v_r=c(r)r_{N,J}(r)\)，(z_r=c(r)r'_{N,J}(r)\)，维数是 (2M+3\)。将 (p=x^{2n}\) 代入 (3.1)，(u_{n+5}\) 的系数为
\[
\kappa_n=-2M(6N+6+n-J).
\tag{3.2}
\]
在锥 (J>N,\ J<6N+6\) 中所有 \(\kappa_n\ne0\)，故五个低矩与源恢复全部高矩。

### 3.1 两个精确传递

增加 (N\) 时，令 (b=M(N+1)\)、(h(x)=(b^2-x^2)^6\)。则
\[
u'_e=\sum_{\ell=0}^6\binom6\ell b^{2(6-\ell)}(-1)^\ell u_{e+\ell},\quad
v'_r=h(r)v_r,\quad z'_r=h'(r)v_r+h(r)z_r.
\tag{3.3}
\]
所需至 (u_{10}\) 的高矩按 (3.2) 恢复。

增加 (J\) 时，令 (a=M(J+1)\)、(b=M(N+1)\)，并以新参数构造
\[
P_0=A_{-,\mathrm{new}}-A_{+,\mathrm{new}},\quad
D=P_0(a)=2a^5(a-b)^6,\quad Q(x)=\frac{P_0(x)-D}{a^2-x^2}.
\]
(P_0,Q\) 为偶多项式，\(\deg Q=8\)。旧参数 (J>N\) 保证 (D\ne0\)。传递为
\[
v'_r=\frac{v_r}{a^2-r^2},\quad
z'_r=\frac{z_r}{a^2-r^2}+\frac{2rv_r}{(a^2-r^2)^2},
\]
\[
u'_0=\frac{S_{\mathrm{new}}(1)-F_{\mathrm{old}}(Q)}{D},\qquad
u'_e=a^2u'_{e-1}-u_{e-1}.
\tag{3.4}
\]
这里 (S\) 是 (3.1) 的右边，由新 (v',z'\) 计算。

起点必须取 (N=0,J=1\)，此时
\[
u_0=X-H_M
\]
保留形式变量 (X\)。从 (N=J=0\) 的多项式起点出发，全部矩无 (X\)，源系统不可能凭空恢复它。安全路径先增 (J\) 再增 (N\)，全程 (J>N\)。极点全消的 (J\le N\) 图上不能宣称该传递可逆。

### 3.2 射线

由 ((k,2k)\) 到 ((k+1,2k+2)\) 的矩阵为
\[
T(k)=T_N(k,2k+2)T_J(k,2k+1)T_J(k,2k).
\tag{3.5}
\]
全程处于上述非奇异锥，矩阵元是 (K(k)\) 中的有理函数。固定 (d\) 的 (u_d\) 是五矩及源的有理行组合。并且
\[
\frac{\gamma_{k+1}}{\gamma_k}
=\frac{(4k+2)(4k+3)(4k+4)(4k+5)}{M^8(k+1)^{12}}
\left(\frac{k+1}{k+2}\right)^{2d}.
\tag{3.6}
\]
有限维有理系统经消元给出 (a_k,b_k\) 的多项式系数递推，因而生成函数是 D 有限的。这里确实沿参数 (k\) 传递；不是把固定矩阵大小的消元误称为跨参数闭合。

## 4. 所有有限素点的显式公分母

以下使用已冻结的实际常数内容证书，不把多项式 Gauss 内容当作必要条件。对 (p\nmid M\)，标准化后
\[
v_\mathfrak p(a_k)\ge-2\lfloor\log_p T_k\rfloor-2d\,v_p(k+1),
\]
\[
v_p(b_k)\ge v_p(4k+1)-2d\,v_p(k+1),\qquad
T_k=\max(2Mk,12k+2d+1).
\tag{4.1}
\]
包括好素数 (p=2\)。对 (p^a\Vert M\)，记
\[
B_p=\begin{cases}2a-1,&M=p^a,\\
2\lceil\log_p(2m)\rceil,&M=p^am,\ m>1.
\end{cases}
\]
实际未标准化 (A_k\) 满足 (v_\mathfrak p(A_k)\ge-B_p\)。使用
\[
12v_p(k!)-v_p((4k+1)!)\le8v_p(k!)\le\frac{8k}{p-1}
\]
支付阶乘与 (M^{8k}\) 的成本。设
\[
C_M=\prod_{p\mid M}p^{B_p},\quad
\mathcal D_n=C_MM^{8n}\prod_{p\mid M}p^{\lceil8n/(p-1)\rceil}
\operatorname{lcm}(1,\ldots,T_n)^2
\operatorname{lcm}(1,\ldots,n+1)^{2d}.
\tag{4.2}
\]
则对 (1\le k\le n\)
\[
\mathcal D_na_k\in\mathcal O_K,\qquad \mathcal D_nb_k\in\mathbb Z.
\]
若 \(\psi(x)=\log\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)\)，则
\[
\log\mathcal D_n=8n\log M+8n\sum_{p\mid M}\frac{\log p}{p-1}
+2\psi(T_n)+2d\psi(n+1)+O_{M,d}(1)=O_{M,d}(n).
\tag{4.3}
\]
这是前缀公分母，不能仅逐项清分母后直接援引 G 函数定义。下节各实嵌入系数至多指数增长，结合第 3 节 D 有限性，给出 (a\in K[[z]],b\in\mathbb Q[[z]]\) 的 G 函数性质。

## 5. 离散周期系数的实际正系数表示

在极点已经相消后作 Laurent 系数计算，得到确切恒等式
\[
\frac{\epsilon B_k}{(Mk)^{8k+2d+2}}
=[x^{4k+d+1}]P_k(x),
\]
\[
P_k(x)=(1+x)^d
\frac{\displaystyle\prod_{j=1}^k\bigl(1+(1-j^2/k^2)x\bigr)^5}
{\displaystyle\prod_{j=k+1}^{2k}\bigl(1-(j^2/k^2-1)x\bigr)}.
\tag{5.1}
\]
所有系数非负，所取系数严格正，所以 (b_k>0\)。这里是在实际周期系数上获得正系数，不是用总变差替换实际有符号行列式。

设
\[
G(\rho)=5\int_0^1\log(1+(1-y^2)\rho)\,dy
-\int_1^2\log(1-(y^2-1)\rho)\,dy,
\]
\[
\Phi(\rho)=G(\rho)-4\log\rho.
\]
方程 \(\rho G'(\rho)=4\) 在 \((0,1/3)\) 有唯一根 \(\rho_*\)：左边严格递增，从 0 增至无穷。令
\[
V=\rho_*\frac d{d\rho}(\rho G'(\rho))\bigg|_{\rho_*}>0.
\]
Euler–Maclaurin 在严格内部点给出
\[
P_k(\rho_*)=e^{kG(\rho_*)}(1+\rho_*)^{d-5/2}
(1-3\rho_*)^{-1/2}(1+O(k^{-1})).
\tag{5.2}
\]
把归一化因子解释为独立 Bernoulli 与几何随机变量的概率母函数。均值为 (4k+O(1)\)，方差为 (kV+O(1)\)。有正比例的参数落在远离退化端点的紧区间内；特征函数在离开 0 的区间指数衰减，0 邻域用二阶 Taylor 及三阶一致误差。因此 Fourier 反演得到局部中心极限定理
\[
[x^{4k+d+1}]P_k(x)
=C_dk^{-1/2}e^{k\Phi(\rho_*)}(1+o(1)),\quad C_d>0.
\tag{5.3}
\]
这个证明是一般参数论证；有限系数核对不承担局部极限定理。

令 (z_*=(1+1/\rho_*)^{1/2}>2\)。鞍点方程等价于
\[
\left(\frac{z_*+1}{z_*-1}\right)^6=\frac{z_*+2}{z_*-2}.
\]
故 (u_B=z_*^2\) 是
\[
f(u)=2u^3-5u^2-12u-1
\tag{5.4}
\]
在 \((4,81/20)\) 内的唯一根，更有 \(201/50<u_B<81/20\)。利用鞍点关系化简
\[
\Phi(\rho_*)=6\log(u_B-1)-2\log(u_B-4)-8.
\]
定义
\[
\Lambda_B=256\frac{(u_B-1)^6}{(u_B-4)^2}.
\tag{5.5}
\]
将 (5.3) 与 Stirling 公式及 (2.1) 合并，所有 (k\) 幂相消到
\[
b_k\sim C_Bk^{-3}\Lambda_B^k,\qquad C_B>0.
\tag{5.6}
\]
在 \(\rho_B=\Lambda_B^{-1}\)，(b\) 和 (b'\) 径向有有限极限，而 (b''\) 径向发散。有限值排除极点，二阶导发散排除正则点，故这是实际非亚纯分支点。不能只凭“半整数指数”或数值拟合断言分支。

## 6. 连续部分的三个实际增长率

对每个嵌入，以 (a_\sigma\) 表示其非零有限 Fourier 组合的最小正频率。实核来自
\[
H_\sigma(y)=\sum_a q_{\sigma,a}\frac{\sinh((\pi-2\pi a/M)y)}{\sinh\pi y},
\qquad w_\sigma(y)=-\frac{yH_\sigma'(y)}{\sin(2\pi/M)}.
\]
其最低频率的非零系数决定大 (y\) 符号及指数衰减。固定方向 (q\) 后，可选择一个共同的固定 (d\ge1\)，使所有实嵌入在所需极限积分中有非零值，并获得实际标量的固定符号。这由紧区间负部与更右侧固定正区间的 (y^{2d}\) 比较实现。该 (d\) 一般依赖 (M,q\)；没有证明一个对所有 (q\) 一致的有限范围。

令
\[
I_L(x)=\int_0^L\log(x^2+y^2)\,dy,\qquad
C_a(x)=6I_1(x)-I_2(x)-2\pi a x.
\]
对 (a=1,2\)，(C_a\) 严格凹且有唯一正内鞍点 (x_a\)，满足
\[
6\arctan(1/x_a)-\arctan(2/x_a)=\pi a.
\tag{6.1}
\]
令 (u_a=-x_a^2\)，它们是 (5.4) 的两个负根：
\[
-3/2<u_1<-1,\qquad -1/10<u_2<-1/12.
\]
设
\[
\Lambda_a=256\frac{(1-u_a)^6}{(4-u_a)^2},\qquad a=1,2.
\tag{6.2}
\]
在内鞍点的 Laplace 展开与 Stirling 展开给出
\[
g_{\sigma,k}\sim C_{\sigma,d}k^{-3}\Lambda_{a_\sigma}^k,
\qquad C_{\sigma,d}\ne0\quad(a_\sigma=1,2).
\tag{6.3}
\]
相同的有限值与高阶导发散论证给出实际非亚纯点。

若 (a_\sigma\ge3\)，则是端点机制。标准化核逐点收敛到
\[
F_\infty(y)=\left(\frac{\sinh(\pi y/M)}{\pi y/M}\right)^5,
\]
且由其支配；最小频率至少 3 使乘上实核后可积。按共同固定 (d\) 的选择，极限积分 (I_{\sigma,d}\ne0\)。因
\[
\frac{D_k(0)^6}{D_{2k}(0)}=
M^{8k}\frac{(k!)^{12}}{((2k)!)^2},
\]
可得
\[
g_{\sigma,k}\sim \epsilon\frac{4I_{\sigma,d}}{\sqrt{2\pi}}
k^{1/2-2d}16^k.
\tag{6.4}
\]
(d\ge1\) 保证函数在 (1/16\) 径向有限；某阶导的同号尾项发散，故仍为实际非亚纯点。

三个根的精确有理夹逼给出
\[
16<\Lambda_2<\Lambda_1<\Lambda_B,
\]
\[
24<\Lambda_2<32,\quad 16384/25<\Lambda_1<2500,
\quad74649600<\Lambda_B<10^9.
\tag{6.5}
\]
相邻增长率之比均大于 (3/2\)。所有 (g_\sigma\) 至少在 \(|z|<1/\Lambda_1\) 正则。

## 7. 原假设删除的确切分支

在 \(z=\rho_B\) 的局部非亚纯类空间中，(2.2) 给出
\[
[a_\sigma]=-\Xi_\sigma[b].
\tag{7.1}
\]
因此 \(\Xi_{\mathrm{id}}=0\) 删除且只保证删除指定 (a\) 的该分支。没有理由推出其他嵌入的同类删除。

在指定假设下 (a=g_{\mathrm{id}}\)；第 6 节表明 (a\) 非有理。若
\(r_0+r_1a+r_2b=0\)，在 \(\rho_B\) 取非亚纯类，得到 (r_2[b]=0\)，故 (r_2=0\)。随后 (a\) 非有理给出 (r_0=r_1=0\)。所以 \(1,a,b\) 在 \(\mathbb C(z)\) 上独立。但是把 (b\) 放回公共解析函数包会重新引入已经删除的点；不能既用它增加维数，又免费保留较大的共同好域。

另一个有范围限制的结果：当前整数化 (Z_k=\mathcal D_ka_k\) 的每个实嵌入，其实际增长率若 \(\Xi_\sigma\ne0\) 则为 \(\Lambda_B\)，若为 0 则为 \(\Lambda_1,\Lambda_2,16\) 中之一。因此
\[
\liminf_{k\to\infty}\frac1k\log|N_{K/\mathbb Q}(Z_k)|\ge g\log16>0.
\tag{7.2}
\]
这只说当前单系数加当前公分母证书不能给出趋于 0 的非零整数范数；不排除新线性组合、新归一化或固定小子式。

## 8. 极限传递矩阵与四个登记值

以射线状态作平衡
\[
\widetilde Y_k=\gamma_k\operatorname{diag}
(1,(Mk)^{-2},(Mk)^{-4},(Mk)^{-6},(Mk)^{-8},1,\ldots,1)Y_{k,2k}.
\tag{8.1}
\]
将 (3.3)–(3.6) 逐项代入，得到在无穷远有界的有理矩阵 \(\widetilde T(k)\)。齐次五矩极限是商代数
\[
\mathbb Q[z]/(z^2f(z))
\]
上乘法
\[
R(z)=256\frac{(1-z)^6}{(4-z)^2}
\tag{8.2}
\]
的对偶。分母与模多项式互素。按基 (1,z,z^2,z^3,z^4\) 的矩阵为
\[
L=\begin{pmatrix}
16&-88&132144&1615976&1061680\\
0&16&530752&6502224&4270176\\
0&0&2135104&26151808&17177664\\
0&0&8588832&105201088&69095968\\
0&0&34547984&423164640&277941008
\end{pmatrix}.
\tag{8.3}
\]
这里 (R(0)=16,R'(0)=-88\)，故 0 的二重局部代数产生一个二阶 Jordan 块，不能把它当成两个已知独立特征向量。源块趋于 (16I_{2(M-1)}\)，源到五矩的块为 (O(k^{-4})\)，反向块为 0。因此完整极限谱为
\[
16\quad(\text{代数重数 }2M),\qquad\Lambda_1,\Lambda_2,\Lambda_B.
\]
后三个数满足
\[
\lambda^3-385277200\lambda^2+707092545536\lambda
-17592186044416=0.
\tag{8.4}
\]

**依赖边界。** (8.1) 到 (8.3) 的精确跨参数传递来源是第 3 节的已冻结实际 Pearson 系统；恢复时不能只因 (8.3) 的特征多项式算对，就称已重新验证整个传递极限。该项仍应由独立审查从 (3.1)–(3.6) 直接核对。重建 QA 明确将“商代数矩阵核对”与“实际传递来源”区分。

取公分母使 \(\widetilde T(k)=P(k)/Q(k)\)，\(\deg P\le\deg Q\)。生成函数满足
\[
\bigl(Q(\theta-1)I-zP(\theta)\bigr)\mathcal Y(z)=\text{多项式},
\quad\theta=z\frac d{dz}.
\tag{8.5}
\]
最高阶系数在非零有限点是 \(Q_{\rm top}(I-zT_\infty)\)，所以登记的可能非零有限奇点只有
\[
\rho_B=1/\Lambda_B,\quad\rho_1=1/\Lambda_1,
\quad\rho_2=1/\Lambda_2,\quad\rho_0=1/16.
\tag{8.6}
\]
这些是系统的登记可能值，不是声称每个解在每个值、每个延拓叶上都非亚纯。标量有理行抽取的有限 (k\) 分母可由积分形式实现，只可能增加 0 和无穷远的系统行为，不增加新的非零有限值。

从选定 Taylor 支 0 出发可以沿路径延拓，路径内部要避开 0 及 (8.6)。0 本身可能是微分系统奇点；所选 Taylor 支在 0 正则不等于所有绕行返回的支都在 0 正则。这是恢复时明确保留的审稿限定。

## 9. 缩放有理迹及独立性

选
\[
\alpha=10+\zeta_M+\zeta_M^{-1}\in\mathcal O_K.
\]
其 (g\) 个共轭 \(\alpha_\sigma\) 两两不同，均在 ((8,12)\)；指定嵌入值 \(\alpha_{\rm id}\) 最大。定义
\[
H_j(z)=\operatorname{Tr}_{K/\mathbb Q}(\alpha^j a(\alpha z))
=\sum_\sigma\alpha_\sigma^j a_\sigma(\alpha_\sigma z),
\quad0\le j<g.
\tag{9.1}
\]
逐项系数在 \(\mathbb Q\)，且因为 \(\alpha\) 为代数整数，第 4 节的同一个前缀公分母清掉这些迹。代价是所有阿基米德系数可能增加至 (12^k\)，以及全部共轭的奇点位置。

全部登记点为
\[
\left\{\frac1{\alpha_\sigma\Lambda}:\sigma,
\ \Lambda\in\{\Lambda_B,\Lambda_1,\Lambda_2,16\}\right\}.
\tag{9.2}
\]
同一增长率内由 \(\alpha\) 的不同共轭区分，不同增长率之间由 (6.5) 的比值 (>3/2\) 及 \(\alpha_{\max}/\alpha_{\min}<3/2\) 区分，所以共 (4g\) 个互异点。

在
\[
z_*=\frac1{\alpha_{\rm id}\Lambda_B}
\]
只有指定分量有登记可能奇点，其余分量仍在初始 Taylor 圆内。由 (7.1)
\[
[H_j]=-\alpha_{\rm id}^j\Xi_{\rm id}[b(\alpha_{\rm id}z)].
\]
原假设删除全体 (H_j\) 在这一点的所选支。

**独立性证明。** 假设
\[
r_*(z)+\sum_{j=0}^{g-1}r_j(z)H_j(z)=0,\qquad r_j\in\mathbb C(z).
\]
固定一个 \(\sigma\)。若 \(\Xi_\sigma\ne0\)，选它的实际 B 分支点；若 \(\Xi_\sigma=0\)，选第 6 节确定的实际连续分支点。该点只属于这个分量的登记集合。取从 Taylor 支出发的延拓路径，保留这个分量的实际径向支，并避开其他分量的登记点。其他分量在目标点的邻域为正则支。于是非亚纯局部类给出
\[
\left(\sum_{j=0}^{g-1}r_j(z)\alpha_\sigma^j\right)
[a_\sigma(\alpha_\sigma z)]=0.
\]
非零亚纯因子乘一个非亚纯 germ 仍不可能变为亚纯，否则除以该因子会使原 germ 亚纯；所以括号必恒等于 0。对全部 \(\sigma\) 应用 Vandermonde 可逆性，得到全部 \(r_j=0\)，再得 \(r_*=0\)。因此
\[
1,H_0,\ldots,H_{g-1}
\quad\text{在 }\mathbb C(z)\text{，从而在 }\mathbb Q(z)\text{ 上独立}.
\tag{9.3}
\]
若另加 \(H_B=\operatorname{Tr}(b(\alpha z))\)，它会在共同删除点重新有非亚纯支；不能把它用作同一扩域函数包中的免费额外维数。

## 10. 实际 CDT 分母阵列和未闭合的不等式

为改用标准 LCM 阵列，定义整数
\[
Q_M=M^8\prod_{p\mid M}p^{\lceil8/(p-1)\rceil},\qquad
B_*=\max(2M,13+2d),\qquad m=g+1.
\tag{10.1}
\]
使用有理系数函数
\[
f_0=1,\qquad f_{j+1}(z)=C_MH_j(Q_Mz),\quad0\le j<g.
\]
对次数 (n\ge1\)，
\[
\operatorname{lcm}(1,\ldots,B_*n)^2
\operatorname{lcm}(1,\ldots,2n)^{2d}
\]
清掉系数。阵列第 0 行全为 0，其他行是
\[
(B_*,B_*,\underbrace{2,\ldots,2}_{2d\text{ 次}}).
\]
按 CDT 的加权行和定义
\[
\tau=\left(1-\frac1{m^2}\right)(2B_*+4d).
\tag{10.2}
\]
每列满足“前导 0 后常值”条件，且函数 D 有限且独立。

所用主来源是 Calegari–Dimitrov–Tang 作者版论文的 Theorem 2.5.1：
https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf 。按该版的归一化，若 \(\varphi:(\mathbb D,0)\to(\mathbb C,0)\) 全纯，所有 \(f_i\circ\varphi\) 在圆盘内亚纯，且
\[
\log|\varphi'(0)|>\tau,
\]
则
\[
m\le\frac{\mathcal E(\varphi)}{\log|\varphi'(0)|-\tau},\qquad
\mathcal E(\varphi)=\iint_{\mathbb T^2}
\log|\varphi(z)-\varphi(w)|\,d\mu(z)d\mu(w).
\tag{10.3}
\]
两重 Haar 测度都归一化为 1；能量前面没有再乘一个 2。要产生矛盾，需要证明实际余量
\[
m\bigl(\log|\varphi'(0)|-\tau\bigr)-\mathcal E(\varphi)>0
\tag{10.4}
\]
以及全部复合函数的亚纯性，不能只检查导数或一个指定分量。

全部标准化登记点是 \(1/(Q_M\alpha_\sigma\Lambda)\)，其中原假设只共同删除指定 B 点。在所有其他正实登记点之外选公共 slit 域，首个剩余点
\[
R=\begin{cases}
1/(Q_M\alpha_{\rm second}\Lambda_B),&g>1,\\
1/(Q_M\alpha_{\rm id}\Lambda_1),&g=1.
\end{cases}
\]
自然单叶映射 \(4Rz/(1+z)^2\) 的导数远小于 1，所以无法越过正的 \(\tau\)。这只否定这个显式单叶候选；多叶的实际检验另稿记录。

固定 (d\) 是原方向 (q\) 的函数。增大 (d\) 会增加 (B_*\) 和 (4d\) 分母成本，而四点登记集合不变；因此没有“对所有方向免费取足够大 (d\)”的统一正余量。因子 \((k+1)^{-2d}\) 同样非免费：它使 B 系数成为 (k^{-3}\) 以证明实际非亚纯；移除此因子会出现 (k^{2d-3}\) 的首项，可能与极点一致，须另证更细局部结构，不能沿用当前分支论证。

## 11. 证据、来源与未完成项

原固定系统被父任务报告为已独立审查并发布到提交 `e098b0c4e51dcc03fcc463fd9337e5a4dd08e589`。本环境没有该仓库副本，故这只是父任务提供的来源记录，不是本次重新核验的 HEAD。原固定系统正文 SHA 为 `c6daa03605ab7b11985d9d63f128b872f8328fd64379ee2eae81008defd3805b`。

有限素点内容来源原稿 SHA `e04a398b8d3db314a5d8fd6d8829b25088944c85ab197873feca6bbecb08cbdb`；周期平方阶乘种子原稿 SHA `96cb0f1d3474a89369eb58b64d118983c767257e1d1d4158400edcabe9a9b0e9`。无限乘积所用基本恒等式见 DLMF 4.36.E1：https://dlmf.nist.gov/4.36.E1 。原 ray QA 为 1023 项 Fraction 精确检查，不涉及周期数值，也不以有限检查代替一般鞍点或 G 函数证明。

重建保留的结论是：实际射线的闭合系统、所有有限素点公分母、实际分支与缩放迹独立性提供了可以交给 CDT 的明确定义输入。仍未证明的是满足 (10.4) 的、逐支亚纯性已核实的实际多叶拉回。原单指定嵌入关系没有被扩张为所有共轭关系。
