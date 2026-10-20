# 体积的两种可复用表达：有限圆分乘积与统一正矩

2026-10-13 起稿；2026-10-15 补齐增长阶滤波的统一非零性。本地推导及内部交叉核对；不主张文献优先权或外部独立审定。**一般 Milnor 猜想仍未证明。** 本文保持固定有理方向，将同一体积实际转为两类可计算对象：一类是趋于 1 的有限代数乘积，另一类是只有两个固定常数通道的正 Stieltjes 矩。前者具有显式全参数误差、增长阶非零定理和素数子列真实分母公式；后者具有矩递推和代数积分算子。全部实共轭的净预算仍未闭合。

候选构造位于本目录；原 [MAIN](../../../proof/MAIN.md) 与 [BLOCKER](../../../proof/BLOCKER.md) 的固定 Rodrigues 对象没有改变。验证代码为 [verify.py](verify.py)，结果分批保存在 [初始检查](results.json)、[中点算术](arithmetic-results.json)、[位移滤波](filter-results.json)和[增长阶符号与整化](growth-results.json)中；2026-10-18 完成后续核验与入口同步。一般结论依据下列证明；数值测试均保留实际的体积主项，没有假定测试方向为零关系。

## 1. 固定目标与复用范围

固定 $N\ge3$，$I_N=\{a:0<a<N/2,\ (a,N)=1\}$，以及不随 $m$ 变化的 $0\ne q\in\mathbb Z^{I_N}$。有理系数先清分母。记

$$
\theta_a=\frac{\pi a}{N},\qquad
\Xi=\sum_aq_a\Lambda(\theta_a),\qquad
S=\sum_a a q_a,\qquad A=\sum_a a|q_a|.
$$

已有 [体积公式与余切单射](../general-volume-20261007/REPORT_READABLE_ZH.md)给 $D(e^{2i\theta_a})=2\Lambda(\theta_a)$。本文第一条桥复用余切的有理无关性，第二条桥复用其共同核积分。已有 [Mahler 编码](../../structural-period/MAHLER_RIGIDITY_ZH.md)已经算清对数修正、清分母、Jensen 正化和系数范数的限制；不把这些旧改写重新计作新结果。

<a id="finite-product"></a>

## 2. 从圆弧体积到一个有限代数乘积

对整数 $m\ge1$ 定义

$$
P_m(\theta)=\prod_{k=1}^m2\sin\!\left(\frac{(k-1/2)\theta}{m}\right),\qquad
\alpha_m=2^{-S}\prod_aP_m(\theta_a)^{2a q_a}.
\tag{1}
$$

所有正弦参数在 $(0,\pi/2)$，故取实对数没有分支歧义。平方化后令 $\zeta=\zeta_{2Nm}$，则

$$
\Delta_{a,k}=2-\zeta^{a(2k-1)}-\zeta^{-a(2k-1)},\qquad
\boxed{\alpha_m=2^{-S}\prod_{a,k}\Delta_{a,k}^{a q_a}
\in E_m=\mathbb Q(\zeta+\zeta^{-1}).}
\tag{2}
$$

$\Delta_{a,k}=(1-\zeta^{a(2k-1)})(1-\zeta^{-a(2k-1)})$ 是非零代数整数，每个实共轭均在 $(0,4]$。因此 $\alpha_m$ 是全正代数数，其定义不含未知周期。注意 $E_m$ 随 $m$ 改变，不能使用 MAIN 的固定数域次数。

### 2.1 中点求积的显式全参数误差

对每个 $0<\theta<\pi/2$ 和 $m\ge1$，有

$$
\log P_m(\theta)
=-\frac{m\Lambda(\theta)}\theta+\frac{\log2}{2}
-\frac{\theta\cot\theta}{24m}
+\frac{7\theta^3\cot\theta\csc^2\theta}{2880m^3}
+R_m(\theta),\qquad
\boxed{|R_m(\theta)|\le\frac{797}{40320m^5}.}
\tag{3}
$$

**证明。** 拆成

$$
f(x)=\log(2\sin\theta x)=\log x+\log(2\theta)+g(x),\qquad
g(x)=\log\frac{\sin\theta x}{\theta x},\quad g(0)=0.
$$

先精确处理奇端点：

$$
\sum_{k=1}^m\log\frac{k-1/2}{m}
=\log(2m)!-\log m!-m\log4-m\log m.
$$

Stirling 展开保留 $1/(12n)-1/(360n^3)$，单个阶乘对数的余项绝对值不超过 $1/(1260n^5)$，所以右侧为

$$
-m+\frac{\log2}{2}-\frac1{24m}+\frac7{2880m^3}+\varepsilon_m,
\qquad |\varepsilon_m|\le\frac{33}{40320m^5}.
$$

这一 Stirling 余项可直接由 Binet 积分
$2\int_0^\infty\arctan(t/n)/(e^{2\pi t}-1)\,dt$
得到：$\arctan v=v-v^3/3+\int_0^v t^4/(1+t^2)\,dt$，最后一项在 $[0,v^5/5]$ 内；积分给出上述常数。

对光滑偶延拓的 $g$ 用位移 $1/2$ 的 Euler–Maclaurin 公式至六阶。所有原点奇阶导数为零，且

$$
B_2(1/2)=-1/12,\quad B_4(1/2)=7/240,\quad B_6(1/2)=-31/1344.
$$

周期 Bernoulli 函数满足 $\|\widetilde B_6\|_\infty\le1/42$（由其绝对收敛 Fourier 级数）。把六阶边界项和积分余项一起计入，舍去部分的绝对值至多

$$
\left(\frac{31|g^{(5)}(1)|}{967680}
+\frac1{30240}\int_0^1|g^{(6)}(x)|\,dx\right)m^{-5}.
$$

写 $\rho=\theta/\pi<1/2$，由正弦乘积

$$
g(x)=-\sum_{n\ge1}\frac{\zeta(2n)}n\rho^{2n}x^{2n}
$$

及 $\zeta(2n)<2$，对 $j\ge1$ 得

$$
|g^{(j)}(x)|\le4(j-1)!\left(\frac\rho{1-\rho}\right)^j\le4(j-1)!.
$$

这里可将偶次幂级数逐项放大为 $4\sum_{l\ge1}(\rho x)^l/l$ 后求导，所有系数为正。故第五、六阶界分别为 $96,480$。三个误差之和为

$$
\frac{33}{40320}+\frac{31}{10080}+\frac1{63}=\frac{797}{40320}.
$$

最后用 $g'(1)=\theta\cot\theta-1$、$g'''(1)=2\theta^3\cot\theta\csc^2\theta-2$ 和 $\int_0^1f=-\Lambda(\theta)/\theta$ 合并，即得 (3)。

### 2.2 原有理关系给出的明确代数小量

令

$$
C_2=\sum_a a^2q_a\cot\theta_a,\qquad
C_4=\sum_a a^4q_a\cot\theta_a\csc^2\theta_a.
$$

在 (3) 中乘 $2a q_a$ 并求和，$2^{-S}$ 恰好消掉常数项：

$$
\boxed{\log\alpha_m=-\frac{2Nm}{\pi}\Xi
-\frac{\pi C_2}{12Nm}
+\frac{7\pi^3C_4}{1440N^3m^3}+r_m,\qquad
|r_m|\le\frac{797A}{20160m^5}.}
\tag{4}
$$

所有非零有理方向都有 $C_2\ne0$：直接对有理系数 $(a^2q_a)_a$ 使用既有余切无关性。因此，**若指定实周期 $\Xi=0$**，则

$$
\alpha_m-1\sim-\frac{\pi C_2}{12N}\,m^{-1},
\tag{5}
$$

特别地，$\alpha_m\to1$ 且充分大阶 $\alpha_m\ne1$。这里只把原体积关系用于指定实嵌入，不将其作 Galois 共轭。

<a id="integer-filter"></a>

## 3. 复用整数消项：把小量推到三次阶

取同一方向的有限乘积

$$
\beta_m=\frac{\alpha_{2m}^2}{\alpha_m}\in E_{2m}.
$$

两者的域有自然包含 $E_m\subset E_{2m}$。直接作 $2\log\alpha_{2m}-\log\alpha_m$，得到

$$
\boxed{\log\beta_m=-\frac{6Nm}{\pi}\Xi
-\frac{7\pi^3 C_4}{1920N^3m^3}+s_m,\qquad
|s_m|\le\frac{13549A}{322560m^5}.}
\tag{6}
$$

误差系数是 (4) 的 $1+2/32=17/16$ 倍。原周期系数保留为三倍，消项操作只使用整数幂。

### 3.1 三阶余切观测的有理单射

$C_4\ne0$ 可以直接证明，不需假定体积无关。令

$$
Z_a=\frac{1+\zeta_N^a}{1-\zeta_N^a}=i\cot\theta_a,\qquad
H_a=2Z_a-2Z_a^3=i\cot''\theta_a\in\mathbb Q(\zeta_N).
$$

若 $\sum_a b_a\cot''\theta_a=0$，$b_a\in\mathbb Q$，则 $\sum_ab_aH_a=0$ 是代数数等式。对其合法共轭给 $H_a\mapsto H_{ab}$；这是对显示的有理函数作替换，没有单独假设 $i$ 被共轭固定。把系数奇延拓到单位群，所得乘法卷积在每个奇特征 $\chi$ 上的特征值（至多重标号）非零，因为

$$
\sum_{a\in(\mathbb Z/N\mathbb Z)^*}\chi(a)\cot''(\pi a/N)
=4\left(\frac N\pi\right)^3 L(3,\chi)\ne0.
\tag{7}
$$

公式来自绝对收敛的部分分式 $\cot''t=2\sum_{n\in\mathbb Z}(t+n\pi)^{-3}$。$L(3,\chi)$ 的绝对收敛 Euler 乘积非零，包含非本原特征。于是奇部算子可逆，$b=0$。取 $b_a=a^4q_a$，并用 $\cot''t=2\cot t\csc^2t$，即证 $C_4\ne0$。

所以在 $\Xi=0$ 下，

$$
\beta_m-1\sim-\frac{7\pi^3C_4}{1920N^3}\,m^{-3}\ne0
\quad\text{（充分大阶）}.
\tag{8}
$$

(4)、(6) 的误差是全参数界。例如令 $b=\pi C_2/(12N)$、$c=7\pi^3C_4/(1440N^3)$、$R=797A/20160$；在关系假设下，只要 $m^2\ge4|c|/|b|$ 且 $m^4\ge4R/|b|$，便有 $|\log\alpha_m|\ge|b|/(2m)$。对 $b'=7\pi^3C_4/(1920N^3)$、$R'=13549A/322560$，$m^2\ge2R'/|b'|$ 给 $|\log\beta_m|\ge|b'|/(2m^3)$。这些是可认证的阈值公式；本次没有为每个方向生成最小阈值证书。

<a id="same-conductor-filter"></a>

### 3.2 为增长阶消项实际更换采样：同一分母的对称位移

逐次使用 $\alpha_{2^jm}$ 会扩大环境导子。一个改进是保留同一个 $m$，改变采样位移。对有理 $0<t<1$，定义

$$
F_{m,a}(t)=\frac{\displaystyle\prod_{k=0}^{m-1}
2\sin\frac{\theta_a(k+t)}m\,2\sin\frac{\theta_a(k+1-t)}m}
{2\sin\pi t},\qquad
\alpha_m(t)=\prod_aF_{m,a}(t)^{a q_a}.
$$

当 $t=1/2$ 时精确恢复 $\alpha_m$。逐个子区间换元，且 $\int_0^1\log(2\sin\pi t)\,dt=0$，给出全参数恒等式

$$
\int_0^1\log\alpha_m(t)\,dt=-\frac{2Nm}{\pi}\Xi.
$$

令 $n=J+1$，取 $t_r=r/(2n)$，$1\le r\le n$。存在显式整数权 $w_r$，$W=\sum w_r\ne0$，使

$$
\sum_rw_rB_{2l}(t_r)=0\quad(1\le l\le J),\qquad
\Gamma_{J,m}=\prod_r\alpha_m(t_r)^{w_r}
\in\mathbb Q(\zeta_{4nNm})^+.
$$

共同环境域次数至多 $2nNm$。确实，分子每一对正弦由 $2\sin A\,2\sin B=2\cos(A-B)-2\cos(A+B)$ 落在 $\mathbb Q(\zeta_{2nNm})^+$；分母 $2\sin(\pi r/(2n))=-i(\zeta_{4n}^r-\zeta_{4n}^{-r})$ 落在 $\mathbb Q(\zeta_{4n})^+$。这是导子的线性上界；不能把不同采样阶数 $\alpha_{km}$ 的最大导子当作共同导子。

**权的精确构造。** 在 $y=1-2t$ 上，用节点 $k/n$、$0\le k<n$ 对 $y^2$ 插值，取

$$
v_k=\int_0^1\prod_{\substack{0\le h<n\\h\ne k}}
\frac{n^2y^2-h^2}{k^2-h^2}\,dy.
$$

这些权对次数至多 $2J$ 的偶多项式精确，且 $\sum v_k=1$。将顺序反转与 $t_r$ 配对，再乘
$D_n=\operatorname{lcm}(1,3,\ldots,2n-1)(2n-2)!$
即可整化：Lagrange 分母为 $((n-1)!)^2$ 或 $\pm(n-1-k)!(n-1+k)!/2$，均整除 $(2n-2)!$；逐单项式积分只引入所列奇数分母。最后可除共同 gcd。由此 $\log\sum|w_r|=O(n\log n)$。前三组本原权为

$$
(4,-1),\qquad(11,-14,13),\qquad(920,-1908,4392,-2459).
$$

第二组的权和为 10，且 $\sum w_rB_6(t_r)=-205/27216\ne0$，实际消掉前两个逆奇次项。

**可用于增长 $J$ 的误差。** 写 $u=t-1/2$。分子中 $u=\pm(k+1/2)$、$0\le k<m$ 的零点恰好消掉分母 $\cos\pi u$ 的对应零点；其余零点与极点距原点至少 $m+1/2$。将正弦乘积配成偶因子并展开对数，得到

$$
\log\alpha_m(t)=H_0+\sum_{l\ge1}h_lu^{2l},\qquad
|h_l|\le\frac{4A}{l}m^{1-2l}.
$$

具体地，分母剩余正零点为 $j+1/2$、$j\ge m$；分子其余正零点分成至多两组，每组间距至少 1、首项至少 $m+1/2$。三组的逆 $2l$ 次幂和至多 $3m^{1-2l}/(2l-1)$，小于所用的 $4m^{1-2l}$；对数展开再除以 $l$。这是显式尾和估计，不是把固定阶渐近余项用于增长阶。

前 $J$ 个偶矩精确，$|u|\le1/2$，故

$$
\boxed{\left|\log\Gamma_{J,m}+\frac{2NmW}{\pi}\Xi\right|
\le\frac{32Am\sum_r|w_r|}{3(J+1)(4m^2)^{J+1}}
\quad(J\ge0,\ m\ge1).}
\tag{8a}
$$

证明只需对 $l\ge J+1$ 的两种平均之差用 $2\sum|w_r|4^{-l}$，再求几何尾和。特别地，该界允许 $J=J(m)$。

单个因子的高度至多 $m\log4+\log2$，所以直接高度估计为
$h(\Gamma_{J,m})\le A(m\log4+\log2)\sum|w_r|$。
下节补齐增长阶非零性，第 4 节继续核算有限处；这些结论仍不提供全部实共轭的获胜净预算。

<a id="growing-order-nonzero"></a>

### 3.3 增长阶的统一非零定理

**定理。** 对每个固定 $N,q\ne0$，存在可由有理不等式确定的整数 $L_0=L_0(N,q)\ge1$，使

$$
\boxed{\Xi=0\ \Longrightarrow\ \Gamma_{J,m}\ne1
\qquad(m\ge1,\ J+1\ge L_0).}
\tag{8b}
$$

阈值不依赖 $m$，所以覆盖任意满足该阈值的增长阶 $J=J(m)$。证明分为系数尾部的统一符号与求积误差的统一符号。

**系数尾部。** 令 $e_a=aq_a$、$\lambda_a=N/a>2$。约去最前面的 $m$ 对半整数零点后，分子剩余正零点与分母剩余正零点分别按重数列为

$$
\nu_{a,j,r}=j\lambda_am-m+\tfrac12+r,\qquad
d_{j,r}=(2j-1)m+\tfrac12+r,
\quad j\ge1,\quad0\le r<2m.
$$

两列可能继续重合；保留重数相减即可，不要求它们已经完全约分。设
$T_a(l,m)=\sum_{j,r}\nu_{a,j,r}^{-2l}$、$T_0(l,m)=\sum_{j,r}d_{j,r}^{-2l}$。正弦的偶无限乘积给出精确系数

$$
h_l=\frac{S T_0(l,m)-\sum_a e_aT_a(l,m)}l.
$$

全部对数级数在 $|u|\le1/2$ 绝对一致收敛。逐项恒等式

$$
3\nu_{a,j,r}-(\lambda_a+1)d_{j,r}
=(\lambda_a-2)((j+1)m-\tfrac12-r)>0
$$

给 $T_a/T_0\le[3/(\lambda_a+1)]^{2l}$。若 $S\ne0$，取
$\rho=\max_{q_a\ne0}3/(\lambda_a+1)<1$，并选 $L_0$ 使 $A\rho^{2L_0}\le|S|/2$。于是对所有 $m\ge1,l\ge L_0$，

$$
\operatorname{sgn}h_l=\operatorname{sgn}S,\qquad
|h_l|\ge\frac{|S|}{2l}T_0(l,m)>0.
$$

若 $S=0$，取最大的活跃下标 $a_*$。同样逐项有

$$
(\lambda_{a_*}+1)\nu_{a,j,r}-(\lambda_a+1)\nu_{a_*,j,r}
=(\lambda_a-\lambda_{a_*})((j+1)m-\tfrac12-r)>0\quad(a<a_*).
$$

所以 $T_a/T_{a_*}\le[(\lambda_{a_*}+1)/(\lambda_a+1)]^{2l}$。令
$B=A-|e_{a_*}|$、$\rho_* =\max_{q_a\ne0,\,a<a_*}(\lambda_{a_*}+1)/(\lambda_a+1)<1$，选 $L_0$ 使 $B\rho_*^{2L_0}\le|e_{a_*}|/2$。此时至少有两个活跃指标，最大值有定义；并且

$$
\operatorname{sgn}h_l=-\operatorname{sgn}e_{a_*},\qquad
|h_l|\ge\frac{|e_{a_*}|}{2l}T_{a_*}(l,m)>0
\quad(m\ge1,\ l\ge L_0).
$$

**全部未消偶矩。** 整数权使用正的整化倍数并除正 gcd，故 $W>0$。令

$$
E_l=\sum_rw_r\left(\frac{r-n}{2n}\right)^{2l}
-\frac{W}{(2l+1)4^l}.
$$

已知 $E_l=0$（$0\le l<n$）；下面证明 $E_l<0$（所有 $l\ge n$）。置
$P_n(x)=x^2\prod_{k=1}^{n-1}(x^2-k^2)$。对所有整数 $s\ge0$，有

$$
\int_0^n x^{2s}P_n(x)\,dx>0.
$$

$n=1$ 直接成立。$n\ge2$ 时，在相邻单位区间内

$$
\frac{P_n(x+1)}{P_n(x)}
=\frac{(x+1)(x+n)}{x(x-n+1)}\quad(0<x<n-1).
$$

符号翻转，且绝对值严格增大，因为
$(x+1)(x+n)-x(n-1-x)=2x^2+2x+n>0$。乘上 $x^{2s}$ 后仍然成立。由最右侧正区间开始，将每个负区间与右邻正区间配对；若有剩余，最左区间本身为正，故积分严格正。

对节点 $z_k=(k/n)^2$，设 $I_n$ 为次数小于 $n$ 的插值算子，$\omega_n(z)=\prod_k(z-z_k)$。单项式的精确除法给

$$
z^l-I_n(z^l)=\omega_n(z)\,\mathsf h_{l-n}(z,z_0,\ldots,z_{n-1}),
$$

其中 $\mathsf h_j$ 是完全齐次对称多项式。代入 $z=y^2$ 后，第二因子是非零、系数非负的 $y^2$ 多项式；按上段积分逐项得到
$\int_0^1(y^{2l}-I_n(y^{2l}))\,dy>0$，即 $E_l<0$。特别地

$$
-E_n=\frac{W}{4^n n^{2n+1}}\int_0^nP_n(x)\,dx>0
$$

是精确正有理数。$n=1$ 亦可直接读出 $E_l=-1/((2l+1)4^l)$。

**合并。** 用积分身份减去求积和，得到无条件等式

$$
\log\Gamma_{J,m}+\frac{2NmW}{\pi}\Xi
=\sum_{l\ge n}h_lE_l,\qquad n=J+1.
$$

当 $n\ge L_0$ 时右侧全为严格同号项，所以在关系假设下
$|\log\Gamma_{J,m}|\ge|h_nE_n|>0$，证明 (8b)。这是对一般参数的证明；有限测试仅用于核查实现。

<a id="norm-cost"></a>

## 4. 将扩域、负指数与全部共轭一起计入

记 $e_a=a q_a$，$E_+=\sum\max(e_a,0)$、$E_-=\sum\max(-e_a,0)$，$S_+=\max(S,0)$、$S_-=\max(-S,0)$。令

$$
P=\prod\Delta_{a,k}^{\max(e_a,0)},\qquad
Q=\prod\Delta_{a,k}^{\max(-e_a,0)},\qquad
D=2^{S_+}Q,
$$

$$
\eta=2^{S_-}P-2^{S_+}Q\in\mathcal O_{E_m},\qquad
\alpha_m-1=\eta/D.
$$

这里 $P,Q$ 是本节整因子，与 (1) 的 $P_m(\theta)$ 区分。对每个实嵌入都有

$$
|\sigma D|\le D_m^*=2^{S_+}4^{mE_-},\qquad
|\sigma\eta|\le H_m^*=2^{S_-}4^{mE_+}+2^{S_+}4^{mE_-}.
$$

若 $\eta\ne0$，以 $d_m=[E_m:\mathbb Q]=\varphi(2Nm)/2$ 得真实整数判据

$$
\boxed{1\le|N_{E_m/\mathbb Q}\eta|
\le D_m^*|\alpha_m-1|(H_m^*)^{d_m-1}.}
\tag{9}
$$

这是包含负指数和全部嵌入的一个充分账本，不声称给出最小分母理想。也可用绝对对数高度记录 $h(\alpha_m)\le(|S|+2mA)\log2$。

对 $\beta_m$，标量仍为 $2^{-S}$，正负整因子的指数总量分别为 $m(4E_++E_-)$ 和 $m(4E_-+E_+)$。故在 $E_{2m}$ 中有同样的 (9)，只需替换

$$
D_{\beta,m}^*=2^{S_+}4^{m(4E_-+E_+)},\qquad
H_{\beta,m}^*=2^{S_-}4^{m(4E_++E_-)}+2^{S_+}4^{m(4E_-+E_+)},\qquad d_m\mapsto d_{2m}.
\tag{10}
$$

关系下的小量分别只有 $m^{-1}$、$m^{-3}$，而 (9)—(10) 的显示因子随扩域和 $m$ 快速增长：粗上界的对数为 $O_{N,q}(m^2)$，仅 $D_m^*$ 在混合方向上就已指数增长。因此**当前显示证书没有变成小于 1**。这没有排除更精确的共轭乘积约消、另一种滤波或新的域下降；也没有证明真实分母费用具有二次下界。

与 [量子径向桥](../../structural-period/QUANTUM_RADIAL_BRIDGE_ZH.md)相比，(2) 是直接给定的有限圆分域内元素；量子桥里的 $C_\eta$ 是另一个对象并带特定 Kummer 次数结论。尚未证明两者具有所需等同或运输，不能把后者的次数定理移到 $\alpha_m$、$\beta_m$ 上。

<a id="prime-denominators"></a>

### 4.1 素数子列的真实分母理想：有限处费用降为线性阶

以下先按 MAIN 的有理可逆约化固定**偶数** $N$，于是所有活跃 $a$ 都是奇数。固定 $m_0\ge1$，令 $p>\max I_N$ 为奇素数，且 $p\nmid2Nm_0$。有精确单位关系

$$
\boxed{\alpha_{m_0p}=\alpha_{m_0}u_{p,m_0},\qquad
u_{p,m_0}\in\mathcal O_{E_{m_0p}}^\times.}
\tag{19}
$$

**证明。** 若 $p\nmid 2k-1$，则 $\zeta_{2Nm_0p}^{a(2k-1)}$ 的阶同时含因子 $2$ 和 $p$。它不是素数幂阶，由 $\Phi_d(1)=1$ 得 $1-\zeta^t$ 是代数整数单位，其实乘积 $\Delta_{a,k}$ 也是单位。网格中 $p\mid2k-1$ 恰对应
$2k-1=p(2j-1)$、$1\le j\le m_0$，这些因子精确恢复 $\alpha_{m_0}$ 的全部网格。标量 $2^{-S}$ 不变，其余因子的任意整数幂都是单位，得到 (19)。

任意有限赋值处，当 $v(\gamma)<0$ 时 $v(\gamma-1)=v(\gamma)$，否则二者均整。因此 $\mathfrak d(\gamma-1)=\mathfrak d(\gamma)$。结合 (19) 及扩张次数 $p-1$，得到实际分母公式

$$
\boxed{\mathfrak d_{E_{m_0p}}(\alpha_{m_0p}-1)
=\mathfrak d_{E_{m_0}}(\alpha_{m_0})\mathcal O_{E_{m_0p}},\qquad
N\mathfrak d(\alpha_{m_0p}-1)
=\bigl(N\mathfrak d(\alpha_{m_0})\bigr)^{p-1}.}
\tag{20}
$$

这是全部有限处的**等式**，不再是 (9) 的粗清分母估计。固定 $m_0$ 后，其对数只为 $O_{N,q,m_0}(p)$。$\beta_p/\beta_1$ 同样是 $E_{2p}$ 中单位，所以 $\beta_p-1$ 的真实分母也来自固定理想 $\mathfrak d_{E_2}(\beta_1)$ 的扩张。

对 $m_0=1$ 还可直接写出基准理想。若偶数 $N$ 不是 $2$ 的幂，所有 $\Delta_{a,1}$ 都是单位，故

$$
\mathfrak d_{E_1}(\alpha_1)=(2)^{S_+},\qquad
N\mathfrak d_{E_p}(\alpha_p-1)=2^{S_+d_p}.
$$

若 $N=2^e$，$e\ge2$，则 $d_1=N/2$，$2$ 上唯一素理想 $\mathfrak p$ 满足 $(2)=\mathfrak p^{d_1}$、$(\Delta_{a,1})=\mathfrak p$、$N\mathfrak p=2$。故

$$
\mathfrak d_{E_1}(\alpha_1)=\mathfrak p^{(d_1-1)S_+},\qquad
N\mathfrak d_{E_p}(\alpha_p-1)=2^{(p-1)(d_1-1)S_+}.
$$

例如 $N=4,q=(1),p=7$ 给真实分母范数 $64$；$N=6,q=(1),p=11$ 给 $2^{20}$。更一般地，把方向替换为 $-q$ 可以令 $S\le0$，于是这一素数子列中的 $\alpha_p$ 及 $\alpha_p-1$ 已经是代数整数。这解决了本乘积族的有限处问题，但还需全部实嵌入。

<a id="relative-norm"></a>

### 4.2 实际尝试固定域下降：相对范数精确丢掉新增体积通道

若再取 $p\equiv\pm1\pmod{2Nm_0}$，则

$$
\boxed{N_{E_{m_0p}/E_{m_0}}\alpha_{m_0p}
=\alpha_{m_0}^{p-1},\qquad
N_{E_{m_0p}/E_{m_0}}u_{p,m_0}=1.}
\tag{21}
$$

证明令 $n_0=2Nm_0$、$\eta=\zeta_{n_0}$、$c=p^{-1}\pmod{n_0}$。对 $p\nmid t$，在完整圆分域中逐个相对共轭相乘，得到

$$
N(1-\zeta_{n_0p}^t)=\frac{1-\eta^t}{1-\eta^{ct}},\qquad
N\Delta_t=\frac{2-\eta^t-\eta^{-t}}{2-\eta^{ct}-\eta^{-ct}}=1.
$$

$t=a(2k-1)$ 为奇数，所以分母非零；$c=\pm1$ 给最后一个等号。中央因子已经在固定域中，范数只是其 $p-1$ 次幂。相对实圆分域的自同构与上述相对自同构一一对应，因此同式成立。标量也取 $p-1$ 次幂，即得 (21)。

这不是“尚未找到下降”的泛泛说法，而是对直接相对范数的实际计算：新增单位部分被完全送到 1。取任意单个正坐标方向，原体积严格正，单位部分的指定嵌入仍含非零体积主项，但相对范数恒为 1。因此不能把 (21) 的零对数重新当成原 $\Xi=0$ 的忠实检测。该计算没有评价 $N(\alpha_{m_0p}-1)$；范数不可与减 1 交换。

更一般地，对 $u=u_{p,m_0}$ 的任意共轭整数单项式 $v=\prod_\sigma\sigma(u)^{c_\sigma}$，阿贝尔性给相对范数 $Nv=1$。若 $v$ 实际落在基准域，则 $v^{p-1}=1$；全正性迫使 $v=1$。因此此类乘法下降都会丢掉新增单位通道。这不限制相对迹等加法运算。

<a id="expanding-conjugate"></a>

### 4.3 完整 regulator 检测到另一个指数增长共轭

固定正整数 $b$，$(b,2N)=1$，且取充分大素数 $p>b,N$。记 $\sigma_b(\zeta_{2Np})=\zeta_{2Np}^b$ 及
$\Xi_b=\sum_aq_a\Lambda(\pi ab/N)$。则

$$
\log\sigma_b(\alpha_p)
=-\frac{2Np}{\pi b}\Xi_b+O_{N,q,b}(\log p),\qquad
\log\sigma_b(\beta_p)
=-\frac{6Np}{\pi b}\Xi_b+O_{N,q,b}(\log p).
\tag{22}
$$

证明对 $f_{a,b}(x)=\log|2\sin(\pi abx/N)|$ 作中点求积。它只有固定有限个有理对数奇点 $r_j=jN/(ab)$；中点与其距离至少 $1/(2abp)$，因为相减后的整数分子一奇一偶。把每个 $\log|x-r_j|$ 从 $f$ 中提出，剩余函数光滑。含奇点的有限网格缩放后误差有界，其他网格按距离求和给 $O(\log p)$，故和为 $p\int_0^1f+O(\log p)$。积分恰为 $-N\Lambda(\pi ab/N)/(\pi ab)$，乘上 $2aq_a$ 即得 (22)。

已有完整 regulator 非退化保证 $q\ne0$ 时有某个单位 $b$ 的 $\Xi_b\ne0$。必要时取 $N-b$，可使 $\Xi_b<0$。在假设 $\Xi_1=0$ 时这是另一个真实嵌入，其 $\alpha_p$ 和 $\beta_p$ 按 (22) 指数增长。

因此，即使使用 (20) 的真实分母，若只利用指定嵌入的小量，并把其余嵌入逐个截为至少 1 的上界，例如

$$
N\mathfrak d(\alpha_p-1)\,|\alpha_p-1|
\prod_{\sigma\ne\mathrm{id}}\max\{1,|\sigma(\alpha_p-1)|\},
$$

这个具体证书也会趋于无穷：一个因子至少按 $\exp(cp)$ 增长，而指定因子仅按 $p^{-1}$ 缩小；$\beta_p$ 的 $p^{-3}$ 同理。**不能只解决有限处分母后就结束证明。** 尚未排除真实全共轭乘积中的其他小因子；要完成此族，必须利用这些因子的集体收缩，或取得改变这一对比的新构造。这不构成对全部体积法的不可能性定理。

**固定共轭中的常数也不能省略。** 对固定正整数 $b$，令

$$
\kappa_{b,m}=\prod_a\prod_{j=1}^{\lfloor ab/N\rfloor}
\left|2\cos\frac{\pi m jN}{ab}\right|^{2a q_a},\qquad
C_{2,b}=\sum_a a^2q_a\cot(\pi ab/N).
$$

对 $(b,m)=1$ 的采样阶数，进一步有

$$
\log\sigma_b\alpha_m=\log\kappa_{b,m}
-\frac{2Nm}{\pi b}\Xi_b-\frac{\pi b C_{2,b}}{12Nm}
+O_{N,q,b}(m^{-3}).
$$

证明把 $\log|2\sin\Theta x|$ 中的 $\log x$ 和内部零点 $\log|x-r|$ 全部提出，剩余函数在闭区间光滑。内部零点有精确网格乘积

$$
\prod_{k=0}^{m-1}\left|\frac{k+1/2}{m}-r\right|
=\frac{\Gamma(m(1-r)+1/2)\Gamma(mr+1/2)}{\pi m^m}
|\cos\pi mr|.
$$

对两个 Gamma 因子用第 2.1 节的半整数 Stirling 展开，对光滑部分用中点 Euler–Maclaurin，端点一次项合为 $-\Theta\cot\Theta/(24m)$，每个内部根另留 $\log|2\cos\pi mr|$。偶 $N$ 与奇 $a,b$ 保证网格不撞根；固定根远离端点，三次余项常数有限。此估计只对固定 $b$ 成立。

令 $A_0=\operatorname{lcm}\{a:q_a\ne0\}$。$\kappa_b=\kappa_{b,1}$ 是 $\mathbb Q(\zeta_{bA_0})^+$ 中的全正单位；各因子平方为 $2+\zeta_{ab}^{Nj}+\zeta_{ab}^{-Nj}$，其非平凡根阶为奇数。充分大素数 $p$ 满足 $\kappa_{b,p}=\tau_p(\kappa_b)$。因此当 $\Xi_b=0$ 时，只有 $\kappa_b=1$ 才给 $p^{-1}$ 小因子；若 $\kappa_b\ne1$，它的有限个共轭都不等于 1，$|\sigma_b\alpha_p-1|$ 最终有正下界。$C_{2,b}\ne0$ 来自同一余切无关性。

例如 $N=4,b=9,q=(1)$ 时 $\kappa_b=(2\cos(4\pi/9)-1)^2$，满足
$\kappa_b^3-9\kappa_b^2+6\kappa_b-1=0$，多项式在 1 处为 $-3$。这说明即使 $b\equiv1\pmod{2N}$、体积主项相同，也不能自动把该共轭视为趋于 1。此例不是原关系实例；固定标签分类尚未控制随 $p,n$ 增长的全部嵌入。

<a id="shifted-denominators"></a>

### 4.4 位移滤波的真实分母与二次幂整化

以下固定偶数 $N$，令 $n=J+1$。由 $Nm$ 为偶数，第 3.2 节的环境域可缩小为
$L_{n,m}=\mathbb Q(\zeta_{2nNm})^+$。假设 $\gcd(a,n)=1$ 对所有活跃下标成立，并取奇素数

$$
p>\max I_N,\qquad p\nmid2nN,\qquad p\equiv\pm1\pmod{2n}.
$$

则有精确单位关系

$$
\frac{\alpha_p(r/(2n))}{\alpha_1(r/(2n))}\in\mathcal O_{L_{n,p}}^\times,
\qquad
\frac{\Gamma_{n-1,p}}{\Gamma_{n-1,1}}\in\mathcal O_{L_{n,p}}^\times.
\tag{23}
$$

**证明。** 将各 $2\sin$ 写成根单位乘 $1-\zeta^t$，弦的根为 $\zeta_{2nNp}$，指数分别为
$a(2nk+r)$、$a(2nk+2n-r)$（$0\le k<p$）。非中央指数不被 $p$ 整除，其根阶含 $p$；如果为素数幂，只能是 $p$，这要求 $2nN\mid a(2nk\pm r)$。由于 $\gcd(a,2nN)=1$，将推出 $2n\mid r$，与 $1\le r\le n$ 矛盾。因此这些弦和对应正弦都是单位。

每条等差数列恰有一个指数被 $p$ 整除。除以 $p$ 后，两条中央数列分别恢复 $r$ 与 $2n-r$，在 $p\equiv-1$ 时交换次序；实际正弦参数也精确恢复 $m=1$ 的两个参数。固定分母 $2\sin(\pi r/(2n))$ 不变，故剩余比值为正实单位。这同时处理根单位相位，无须假设每个单独正弦都属于较小实域。

于是

$$
\mathfrak d_{L_{n,p}}(\Gamma_{n-1,p}-1)
=\mathfrak d_{L_{n,1}}(\Gamma_{n-1,1})\mathcal O_{L_{n,p}},
\qquad
N\mathfrak d_{L_{n,p}}=(N\mathfrak d_{L_{n,1}})^{p-1}.
\tag{24}
$$

这里的基准理想也可以完整算出。记 $M=2nN$、$d_n=\varphi(M)/2$，并定义
$c_\ell(D)=1/\varphi(D)$（当 $D$ 为 $\ell$ 的正整数次幂），其他情形取零。置

$$
B_\ell(n,N)=\sum_{r=1}^nw_r\left[
c_\ell\left(\frac M{\gcd(M,r)}\right)
+c_\ell\left(\frac M{\gcd(M,2n-r)}\right)
-c_\ell\left(\frac{2n}{\gcd(2n,r)}\right)\right].
$$

根阶不受 $a$ 影响，且 $v_{\mathfrak P}(1-\zeta_{\ell^h})=e(\mathfrak P/\ell)/\varphi(\ell^h)$。因此每个 $\mathfrak P\mid\ell$ 的实际赋值恰为 $e(\mathfrak P/\ell)S B_\ell$，得到

$$
\boxed{N\mathfrak d_{L_{n,1}}(\Gamma_{n-1,1})
=\prod_{\ell\mid M}\ell^{d_n\max(0,-S B_\ell(n,N))}.}
\tag{25}
$$

右侧指数为整数，由上面的整理想计算保证；没有把粗分母当作真分母。当 $S=0$ 时基准及素数子列上的滤波乘积都是单位。

**选择 $n=2^s$ 可消除全部有限处费用。** 偶数 $N$ 的活跃 $a$ 全为奇数，互素条件自动成立。写 $N=2^e u$、$u$ 为奇数，则所有奇素数的 $B_\ell$ 都为零，并有简式

$$
B_2(n,N)=\sum_{r=1}^n w_r2^{v_2(r)-s}
\left(\frac{\mathbf1_{u\mid r}+\mathbf1_{u\mid(2n-r)}}{2^e}-1\right).
\tag{26}
$$

原因是分子弦的阶始终含 $2$，只有其奇部消失时才有非零赋值；分母的阶则为 $2$ 的幂。选 $\varepsilon_n\in\{1,-1\}$ 使 $\varepsilon_n S B_2\ge0$，定义

$$
Z_{n,p}=\Gamma_{n-1,p}^{\varepsilon_n}.
$$

则 $Z_{n,p}$ 及 $Z_{n,p}-1$ 都是代数整数。方向 $q$ 始终固定；这里只允许按已知有理赋值选择辅助数或其倒数。若 $n\ge L_0$，(8b) 还给关系假设下 $Z_{n,p}-1\ne0$。因此这个子族同时具备统一非零性与完整整性。

互素和二次幂条件有实际内容。例如 $N=8,n=3,q_3=1$、其余 $q_a=0$，权为 $(11,-14,13)$，取 $p=7$。节点 $r=2$ 的两个弦为本原七次根，指数 $3w_2=-42$，给每个 $\mathfrak P\mid7$ 处 $v_{\mathfrak P}\Gamma=-84$。在 $L_{3,7}=\mathbb Q(\zeta_{336})^+$（次数 $48$）中，七部分分母理想是 $(7)^{14}$，范数为 $7^{672}$。若使用较大的 $\mathbb Q(\zeta_{672})^+$ 环境，次数为 $96$，同一扩张理想的范数应为 $7^{1344}$。这个例子的原体积为正，只是否定无条件移植单位公式。

<a id="filtered-norm-target"></a>

### 4.5 已整化、已非零的同一辅助数还缺什么

令 $n=2^s\ge L_0$，$p$ 满足 (23) 的条件，$R_n=\sum_r|w_r|$，并置

$$
\delta_{n,p}=\frac{32ApR_n}{3n(4p^2)^n}.
$$

在 $\Xi=0$ 的假设下，以上结果给出完整且合法的整数判据

$$
\boxed{1\le\left|N_{L_{n,p}/\mathbb Q}(Z_{n,p}-1)\right|
\le(e^{\delta_{n,p}}-1)
\prod_{\sigma\ne\mathrm{id}}|\sigma(Z_{n,p}-1)|.}
\tag{27}
$$

不存在遗漏的有限处分母；环境次数为 $\varphi(2nNp)/2$。若能对每个固定假定关系找到满足条件的一对 $(n,p)$，使右侧严格小于 $1$，就完成该关系的反证。目前未证明这样的全共轭估计，不能把 (27) 本身称为主猜想的证明。

现有逐因子高度上界仍为 $H=A(p\log4+\log2)R_n$。令 $d=[L_{n,p}:\mathbb Q]\le D=2nNp$，由整性及高度定义控制全部共轭的乘积：

$$
\prod_{\sigma\ne\mathrm{id}}|\sigma Z_{n,p}-1|
\le2^{d-1}\prod_\sigma\max(1,|\sigma Z_{n,p}|)
=2^{d-1}e^{d h(Z_{n,p})}\le2^{D-1}e^{DH}.
$$

由此得到的显式充分证书

$$
\delta_{n,p}e^{\delta_{n,p}}2^{D-1}e^{DH}
$$

始终大于 $1$：$DH\ge2nNp^2\log4$ 已严格超过 $n\log(4p^2)+\log n$，其余对数项合计为正。因此仅把消项阶数提高、再原样套这个粗高度账本不能闭合。(27) 中真实全共轭乘积仍可能有未利用的收缩；上面的判断只排除此显示证书，绝不是实际高度的下界。

<a id="stieltjes"></a>

## 5. 第二条桥：把体积变成只有两个固定常数通道的正矩

设 $\phi_a=2\pi a/N$、$s=\sin(2\pi/N)$、$U_a=\sin\phi_a/s\in K=\mathbb Q(\zeta_N+\zeta_N^{-1})$。从已有径向体积积分置 $x=\operatorname{sech}u$，定义

$$
w(x)=\frac{\operatorname{arcosh}(1/x)}{\sqrt{1-x^2}},\qquad
F(z)=\int_0^1\frac{w(x)}{1-zx}\,dx,\quad |z|<1.
$$

由 $dx=-x\sqrt{1-x^2}\,du$，严格得到

$$
\boxed{D(e^{i\phi})=\frac{\sin\phi}{2}F(\cos\phi),\qquad
\xi_q=\frac{2\Xi}s=\int_0^1R_q(x)w(x)\,dx,\quad
R_q(x)=\frac12\sum_a\frac{q_aU_a}{1-\cos\phi_a x}.}
\tag{11}
$$

$w>0$，在 $0$ 端渐近为 $\log(2/x)$，在 $1$ 端趋于 1。全部矩有限；其与旧 $x=e^{-u}$ 的周期有理核是不同的矩实现。

令 $G$ 为 Catalan 常数，$L=\log2$，则

$$
m_k=\int_0^1x^kw(x)\,dx=\int_0^\infty u\operatorname{sech}^{k+1}u\,du,
\quad m_0=2G,\quad m_1=L,
$$

$$
\boxed{k m_k=(k-1)m_{k-2}-\frac1{k-1}\quad(k\ge2).}
\tag{12}
$$

第一个初值由 $\operatorname{sech}$ 的指数级数积分得到，逐项绝对积分之和收敛；第二个由 $R\tanh R-\log\cosh R\to\log2$ 得到。递推来自
$[\tanh u\operatorname{sech}^{k-1}u]'=k\operatorname{sech}^{k+1}u-(k-1)\operatorname{sech}^{k-1}u$
及分部积分。于是 $e_k=k!m_k$ 满足

$$
e_k=(k-1)^2e_{k-2}-(k-2)!,\qquad e_k\in\mathbb ZG+\mathbb ZL+\mathbb Z.
\tag{13}
$$

前三通道是形式系数表示，不假设 $G,L,1$ 在 $K$ 上无关。由 (12) 逐项求和还有

$$
\boxed{(1-z^2)F'(z)-zF(z)=\log(2(1-z)),\qquad F(0)=2G.}
\tag{14}
$$

这提供全部阶数的精确矩，不必逐阶积分。$H_n=(m_{i+j})_{i,j<n}$ 对所有 $n$ 正定：任意非零实多项式的平方对 $w$ 积分严格正。相应 Vandermonde 积分为

$$
\det H_n=\frac1{n!}\int_{[0,1]^n}\prod_{i<j}(x_i-x_j)^2\prod_iw(x_i)\,dx_i>0.
$$

故 Gram、Schur 和正交多项式方法可在此实际正矩上使用；但条目属于 $KG+KL+K$，不能直接视为数域 $K$ 中元素取整数范数。

<a id="algebraic-operator"></a>

## 6. 精确消去两个常数通道的算子及其范围

对 $P\in K[x]$，令

$$
\mathcal T[P]=x(1-x^2)P'+(1-2x^2)P.
$$

直接微分 $w$ 给

$$
\mathcal T[P]w=[x(1-x^2)Pw]'+P,
\qquad
\boxed{\int_0^1\mathcal T[P]w=\int_0^1P\in K.}
\tag{15}
$$

边界项在 $0$ 端为 $O(x\log(1/x))$，在 $1$ 端为 $O(1-x)$，均为零。对非零 $P$，$\deg\mathcal T[P]=\deg P+2$，最高项系数乘 $-(\deg P+2)$。因此逐项消去最高次项，任意 $Q\in K[x]$ 唯一写作

$$
Q=a+bx+\mathcal T[P],\qquad
\int_0^1Qw=2aG+bL+\int_0^1P.
\tag{16}
$$

这是向量空间余维二的分解，$\mathcal T(K[x])$ 不是多项式理想。它是可以复用的精确代数积分接口；还没有构造保留原 $\xi_q$ 并具有获胜费用的矩阵。

同一算子有一个可核对的正化限制。令 $v=(1-x^2)^{-1/2}$，则

$$
\mathcal T[P]v=[x\sqrt{1-x^2}P]',\qquad \int_0^1\mathcal T[P]v=0.
\tag{17}
$$

故非零 $\mathcal T[P]$ 必须变号。又由 $x=\sin t$ 及半角换元，

$$
\int_0^1\frac{dx}{(1-cx)\sqrt{1-x^2}}
=\frac{\pi/2+\arcsin c}{\sqrt{1-c^2}}\quad(-1<c<1),
$$

得到

$$
\boxed{\int_0^1R_qv=\frac{\pi}{2s}\sum_aq_a(1-2a/N).}
\tag{18}
$$

特别地，当 $\sum_aq_a(N-2a)=0$ 时，任何 $\lambda R_q+\mathcal T[P]$（$\lambda\in\mathbb R\setminus\{0\}$）都具有零正参考平均，不能成为非负非零函数。例 $N=12,q=(1,-5)$ 精确满足该条件。这只限制此处的加法修正族；它不排除旧 Bézout 正化或其他构造，也不表示该例是原体积的零关系。此外，一般加入 $\mathcal T[P]$ 会给原周期额外增加 $\int P$，这笔代数修正也须保留。

### 6.1 实际正化成功的例子仍须支付代数位移

取 $N=12,q=(1,-2)$，$c=\sqrt3/2$。此时

$$
R_q=\frac{-1+3cx}{2(1-c^2x^2)},\qquad H=R_q+\mathcal T[1]=R_q+1-2x^2>0.
$$

确实，$2(1-3x^2/4)H=1+3\sqrt3x/2-11x^2/2+3x^4$ 的四次 Bernstein 系数依次为

$$
1,\quad1+\frac{3\sqrt3}{8},\quad\frac1{12}+\frac{3\sqrt3}{4},\quad
-\frac74+\frac{9\sqrt3}{8},\quad-\frac32+\frac{3\sqrt3}{2},
$$

全部严格正。然而 $\int Hw=\xi_q+1$；在关系假设下得到的代数数恰为 1，其整数范数也恰为 1。这个实际尝试完成了正化，没有完成反证。

### 6.2 有理修正的正 Gram 必付满秩周期项

(15)、(17) 同样适用于区间无极点的有理函数。一般 $\int P$ 会引入对数；若取 $P=Q'$、$Q\in K(x)$ 无区间极点，则修正恰为 $Q(1)-Q(0)\in K$，不添新周期。

若某个 $n$ 阶正 Gram 构造逐项满足

$$
h(x)f_i(x)f_j(x)=C_{ij}R_q(x)+\mathcal T[Q_{ij}'](x),
$$

其中 $h>0$，$f_i$ 线性独立、积分有限，所有有理函数无区间极点，$C_{ij}\in K$，则权 $w$ 的矩阵为 $C\xi_q+A$，$A_{ij}=Q_{ij}(1)-Q_{ij}(0)\in K$。但同一个恒等式在正参考权 $v$ 下给 $G_v=J_q C$，其中 $J_q$ 是 (18)；$G_v$ 正定。因此 $J_q=0$ 时这种构造不存在，$J_q\ne0$ 时 $C$ 必满秩 $n$。这对所有阶数成立，允许任意区间外有理极点。故不能经此算子免费继承旧 Mellin／Bézout 的低秩周期边界；满秩新族仍需自己的完整费用。

<a id="verification"></a>

## 7. 验证、可复用结果与下一步

本次采用仓库现有 Python 3.12、SymPy、mpmath。执行：

```powershell
py -3.12 research/routes/volume-transforms-20261013/verify.py
```

程序不改动旧证据。默认只输出全部检查结果；首次保存可加 `--output <新路径>`，目标存在时拒绝覆盖。`--arithmetic-only`、`--filter-only`、`--growth-only` 可分别复算后续批次。结果区分：

- **精确检查**：Bernoulli 系数、余项常数、滤波系数；有限圆分环中 (2) 与清分母等式、代数整数范数；形式矩递推、阶乘清分母、生成 ODE 和算子身份；素数单位的根阶与相对范数；位移滤波的整权、全部测试余矩符号和有限赋值公式。
- **80 位数值诊断**：有限中点乘积的无条件展开，包括真实的 $\Xi$ 主项；检查 (4)、(6)、(8a) 的显示误差界和增长阶误差的符号；正矩换元的积分与 dilogarithm 比较。诊断使用普通高精度运算，没有向外舍入，不作为区间证书。

本次通过 7 个有限圆分环实例、30 组乘积展开及 6 组体积／参考积分诊断；两种展开的最大误差／证明上界分别约为 0.025200、0.022231。形式矩检查至 14 阶，算子单项式检查至 12 阶，生成 ODE 检查至 13 次系数。圆分幂基评价按精确系数位数另加保护位；初次仅用 80 位评价时曾因大系数抵消达不到所设残差阈值，增加保护位后通过，精确环等式未受影响。实际参数和环境版本见 `results.json`。没有用测试方向冒充已知的 $\Xi=0$ 方向，也没有将数值中心化后的量冒充另一个已知代数数。

后续 [中点算术结果](arithmetic-results.json)通过 14 组素数网格单位检查、两个真实圆分环单位逆元／相对范数检查，并精确核对正化例与有理修正。[滤波结果](filter-results.json)通过 $n=1,\ldots,8$ 的精确整权与 Bernoulli 消项，以及 80 组无条件误差诊断；最大误差／证明上界约为 0.008837632。[增长阶结果](growth-results.json)通过同八个规则的余矩严格符号与首项积分身份、36 组无条件误差符号诊断、12 组二次幂采样的全部有限赋值检查，并重现非互素时七部分分母 $7^{672}$ 及混合基准赋值。这些有限核验不替代第 3.3、4.4 节的一般证明。

第一条桥现已补齐“体积关系 → 增长阶代数逼近 → 统一非零”，且二次幂采样子族经选取倒数后已完全整化。余项、非零性、全部有限处及环境域作用于同一个 $Z_{n,p}$；新的准确未证接口是 (27) 的真实全共轭乘积小于 $1$。直接相对范数和乘法下降会丢失新增单位通道，固定标签的内部零点常数也阻止自动复制小嵌入。未得到一般主猜想的整数矛盾，原 MAIN／BLOCKER 不变。

第二条桥把共同体积变成可精确递推的正矩，并给出消除两个固定常数通道的算子。下一步若造新 Hankel／Padé 辅助数，须先完整保留或消去这些通道，再证明同一个代数数的非零性和全部分母；旧 Rodrigues、Mellin 及自然矩阵的算术费用不能直接移植。

