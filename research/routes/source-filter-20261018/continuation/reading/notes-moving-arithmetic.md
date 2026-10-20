# 第八线继续：随阶数增长的端点校正、完整分母与整数局部化

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-moving-arithmetic.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。承接 `notes-arithmetic.md`、`notes-endpoint.md`，基础仓库版本为 `c1415b65b05e3f5e670587fd0ad5226419b377ad`。

本文处理前一轮尚未处理的 moving 情形：端点消项次数随投影阶数增长。得到的结论是完整的原域算术构造、显式新增有限处费用、全嵌入收敛和最终非零；没有把固定消项次数的结论直接外推。本文还把一个更经济的单端窗口与该无条件收敛构造分开，供真正的指数解析估计使用。本文没有声称完成 Milnor 猜想。

## 1. 固定对象与一个可精确计算的算术基准

沿用原稿的实圆分域 $K$、$r=[K:\mathbb Q]$、$D\in\mathbb Q[x]$、$t=\deg D$、$R_q=U_q/D$、$f_q=P_q/\omega$、$\omega=(1-x)^{-1/2}$ 和有理投影残差 $r_n$。记

$$
d=n+t+1,\qquad \eta_{n,j}=\int_0^1x^j r_n(x)\omega(x)\,dx\quad(0\le j\le d).
$$


因为 $1-r_n\in G_n$，存在唯一的 $H_n\in\mathbb Q[x]_{<n}$ 满足

$$
1-r_n=\mathcal A[D H_n],\qquad
\beta_n(q)=\int_0^1 U_q(x)H_n(x)\,dx.
\tag{1}
$$


定义 $h_{N,n}$ 为同时清整 $r_n$、$H_n$ 的所有单项式系数以及 $\eta_{n,j}$（$0\le j\le d$）的最小正整数。这个量可由有理四则运算和有限个整数 LCM **精确计算**，不是未指定的分母猜测。上一稿的固定余维压缩直接给

$$
\log h_{N,n}=O_N(n).
\tag{2}
$$


这里多加入整个 $\eta$ 向量没有产生次数为 $n$ 的分母乘积：$\eta=C_d^TB_d^{-1}e$，各分量共用 $C_d$ 的指数阶清分母和同一个固定阶整数矩阵的行列式。$H_n$ 由 $\mathcal A$ 的显式逆和固定 $D$ 的多项式除法得到，也只有指数阶共同清分母。上一稿的所有大素数已包含在 $h_{N,n}$ 内。

以下以 $L_j=\operatorname{lcm}(1,\ldots,j)$、$L_0=1$、$\psi(j)=\log L_j$ 记完整矩分母。可用初等界 $\psi(j)\le 2j\log2$ 得到全显式线性上界；保留 $\psi$ 形式时则可直接计算而无需使用这一粗界。

令

$$
D_0=2^rD\in\mathbb Z[x],\quad U_{0,q}=2^rU_q\in\mathcal O_K[x],
\quad a_0=D_0(0)=2^r,\quad a_1=D_0(1)\in\mathbb Z_{>0}.
\tag{3}
$$


证明整性：写 $z_a=2c_a\in\mathcal O_K$，则 $D_0=\prod_a(2-z_ax)$ 是有理的代数整数系数多项式，而
$U_{0,q}=\sum_a q_aU_a\prod_{b\ne a}(2-z_bx)$。这里 $U_a=\sin(2\pi a/N)/\sin(2\pi/N)$ 是 $2\cos(2\pi/N)$ 的整数多项式，故为代数整数。若 $N=4$，零余弦因子只是常数 $2$，公式不变。

由 (1)，基础完整 scalar 清分母可取

$$
\boxed{A_{N,n}=h_{N,n}a_0L_d.}
\tag{4}
$$


理由是 $\deg U_q\le t$、$\deg H_n<n$，故普通积分需要的分母至多 $L_d$。选择 (4) 而不随意合并全部清分母，使后面的 moving 新增费用可以精确写成 LCM 的比。

## 2. 两个端点的所有代数系数：统一 moving 清分母

在 $0$ 展开 $f_q(x)=\sum_{j\ge0}\alpha_j(q)x^j$。在 $1$ 沿用

$$
f_q(1-y^2)=\frac{J_q}{(1-y^2)\sqrt{2-y^2}}
 +\sum_{j\ge0}b_j(q)y^{2j+1}.
\tag{5}
$$


所有 $\alpha_j,b_j\in K$，并且对 $q$ 线性。对任意整数 $L\ge1$、$M\ge0$，定义

$$
\boxed{\mathcal F_L=a_0^L4^L L_{2L}^{\,2},\qquad
\mathcal B_M=a_1^{M+1}8^M L_{2M+1}.}
\tag{6}
$$


则 $\mathcal F_L\alpha_j\in\mathcal O_K$（$0\le j<L$），且 $\mathcal B_Mb_j\in\mathcal O_K$（$0\le j\le M$）。这些量对任意 $L,M$ 同时有效，因而可以令它们随 $n$ 增长。

### 2.1 零端点的证明

若 $R_q(x)=\sum R_jx^j$，由 $D_0R_q=U_{0,q}$ 的递推得到 $a_0^{j+1}R_j\in\mathcal O_K$。写 $P_q=\sum p_jx^j$，算子 $\mathcal T[P_q]=R_q$ 给出

$$
p_j=\frac{R_j+jp_{j-2}}{j+1},\qquad p_{-1}=p_{-2}=0.
$$


从输入单项式 $R=x^k$ 到输出 $p_j$ 的系数在同奇偶且 $j\ge k$ 时为

$$
\frac{j!!}{(j+1)!!}\frac{(k-1)!!}{k!!}.
$$


若 $j=2s,k=2l$，此数为

$$
\frac{4^{s-l}\binom{2l}{l}}{(2s+1)\binom{2s}{s}};
$$


若 $j=2s+1,k=2l+1$，则为

$$
\frac{\binom{2s+2}{s+1}}{4^{s+1-l}(2l+1)\binom{2l}{l}}.
$$


利用 $\binom{2m}{m}\mid L_{2m}$，$4^{j+1}L_{2j+2}^2$ 同时清整这些系数。$f=P\sqrt{1-x}$；$\sqrt{1-x}$ 的第 $u$ 个系数分母整除 $4^u$。在总次数 $j$ 的卷积中，所需的 $4$ 次幂仍只到 $4^{j+1}$，不能把两个无关的最大次数重复相乘。结合输入的 $a_0^{j+1}$，得到 (6)。

### 2.2 终点半整数系数的证明

令 $z=y^2$、$H(z)=(1-z/2)^{-1/2}$。原稿的生成式等价于

$$
b(z):=\sum_{j\ge0}b_jz^j
=-\frac{H(z)}{1-z}
\sum_{m\ge0}\frac{[z^m]\{R_q(1-z)H(z)\}}{2m+1}z^m.
\tag{7}
$$


$[z^k]R_q(1-z)$ 由 $a_1^{k+1}$ 清整，而
$[z^u]H(z)=\binom{2u}{u}/8^u$。每个总次数 $j$ 的乘积中，两个 $H$ 的总次数不超过 $j$；积分的奇数分母不超过 $2j+1$。因此 $a_1^{j+1}8^jL_{2j+1}$ 清整 $b_j$，从而得到统一的 $\mathcal B_M$。

例如 $N=12$ 时 $D_0=4-3x^2$，所以 $a_1=1$；这一端没有额外的固定整数幂费用。$N=8$ 时 $D_0=4-2x^2$、$a_1=2$；$N=10$ 时 $D_0=4-2x-x^2$、$a_1=1$。本节证明包含所有系数分母，不只包含某个主导项的分母。

## 3. 全部嵌入的一致系数高度

令 $Q=\sum_a|q_a|$。对每个实嵌入，$|\sigma U_a|\le N/2$。并且

$$
\delta_N:=\min_a(1-|c_a|)\ge\frac2{N^2}.
\tag{8}
$$


因为各角到最近的 $\pi\mathbb Z$ 的距离至少 $\pi/N$，(8) 由 $1-\cos u=2\sin^2(u/2)$ 和 $\sin v\ge2v/\pi$ 得出。

可取完全显式的半径和系数上界

$$
\rho_0=\frac34,\quad A=4NQ;\qquad
\rho_1=\frac1{4N^2},\quad B=N^3Q,
$$


使所有 $\sigma$ 同时满足

$$
|\sigma\alpha_j|\le A\rho_0^{-j},\qquad
|\sigma b_j|\le B\rho_1^{-j}.
\tag{9}
$$


证明零端点界：在 $|z|\le\rho_0$，

$$
|f_q(z)|\le
\frac{NQ}{4(1-\rho_0)^{3/2}\sqrt{1-\rho_0^2}}<4NQ.
$$


证明终点界：将 (7) 写为

$$
b(z)=-\frac1{(1-z)\sqrt{1-z/2}}
\int_0^1\frac{R_q(1-zu^2)}{\sqrt{1-zu^2/2}}\,du.
\tag{10}
$$


在 $|z|\le\rho_1$，每个有理源分母至少为 $\delta_N-\rho_1\ge7/(4N^2)$；因此 $|R_q(1-zu^2)|\le N^3Q/7$。另外两个平方根及 $1-z$ 的乘积绝对值的倒数小于 $2$，故 $|b(z)|\le N^3Q$。Cauchy 估计给 (9)。

这些显式半径故意取小。应用时可以用 $D_0$ 的精确代数根隔离来选择更大的有理半径 $\rho_1$，再从 (10) 给对应的有效 $B_NQ$，不改变后面的证明。

## 4. 原始 moving Taylor 多项式为什么不足以证明收敛

令 $V_M(x)=\sum_{j=0}^Mb_j(1-x)^j$。它消除所需的终点半整数项，但其 Taylor 展开的半径不必覆盖整个 $[0,1]$。例如 $N=12$ 的正余弦极点给 $z=1-2/\sqrt3$，到原点的距离只有 $2/\sqrt3-1<1$。对在该极点有非零留数的方向，(10) 确实有对数型奇点。

所以，$\|r_n\|_\omega\to0$ 与“对每个固定 $M$ 的校正趋零”不能推出 $M=M_n\to\infty$ 时的校正趋零。下面构造一个整数系数窗口，给真正统一于 moving 参数的结论。

## 5. 整数 Bernstein 窗口：保持任意多的端点数据并统一有界

对整数 $S\ge1$、$m\ge0$ 定义

$$
W_{S,m+1}(x)=\sum_{k=0}^m\binom{S+m}{k}x^{S+m-k}(1-x)^k.
\tag{11}
$$


它有以下精确性质：整数系数、$0\le W\le1$、次数 $S+m$，并且

$$
W=O(x^S)\quad(x\to0),\qquad
1-W=O((1-x)^{m+1})\quad(x\to1).
\tag{12}
$$


第二个性质可由完整二项式和为 $1$ 看出。其单项式系数的绝对值之和不超过 $3^{S+m}$。

### 定理 1：统一局部化界

若 $|b_j|\le B\rho^{-j}$、$0<\rho\le1$，且 $m\ge1$、$S\ge6m/\rho$，则

$$
\boxed{\sup_{0\le x\le1}\left|
W_{S,m+1}(x)\sum_{j=0}^mb_j(1-x)^j\right|\le2B.}
\tag{13}
$$


对于 $m=0$，任意 $S\ge1$ 也满足同一界。这个结论对每个实嵌入分别有效。

**证明。** 设 $t=1-x$、$\lambda=S/m$，并记

$$
C(\lambda)=\frac{(\lambda+1)^{\lambda+1}}{\lambda^\lambda}.
$$


在 $t\ge1/(\lambda+1)$，对二项分布的左尾使用其生成函数并优化一个正参数，得到

$$
W\le\{C(\lambda)t(1-t)^\lambda\}^{m}.
\tag{14}
$$


这也可直接用 $\Pr(X\le m)\le u^{-m}\mathbb E(u^X)$，取 $u=(1-t)/(\lambda t)\le1$ 验证。若 $\lambda>2/\rho-1$，令

$$
\kappa=C(\lambda)(\rho/2)(1-\rho/2)^\lambda<1.
$$


在 $t\le\rho/2$，Taylor 部分的绝对值不超过 $2B$。在 $\rho/2<t<\rho$，Taylor 部分不超过 $B(m+1)$，而 (14) 不超过 $\kappa^m$。在 $t\ge\rho$，Taylor 部分不超过 $B(m+1)(t/\rho)^m$；函数 $t^2(1-t)^\lambda$ 在这一范围下降，因此乘积仍不超过 $B(m+1)\kappa^m$。

最后 $C(\lambda)\le e(\lambda+1)$。若 $\lambda\ge6/\rho$，写 $a=\lambda\rho/2\ge3$，则

$$
\kappa\le e(a+\rho/2)e^{-a}\le\frac{3+\rho/2}{e^2}<\frac12.
$$


于是 $(m+1)\kappa^m\le1$，得 (13)。$m=0$ 时 $W=x^S$，结论直接成立。证毕。

**可优化版本。** 不必固定 $6/\rho$。任意 $\lambda>2/\rho-1$ 已给
$\sup\le B\max(2,\sup_{m\ge1}(m+1)\kappa^m)$，右端有限且可计算。增大 padding 的意义是保证统一实区间界；它不是不收费的解析变换，其次数会进入第 7 节的完整普通矩 LCM。

## 6. 同时 moving 的双端校正与无条件最终非零

取任意 $L\ge1$、$M\ge0$，设

$$
\begin{aligned}
\overline V_{M,S,q}(x)&=W_{S,M+1}(x)\sum_{j=0}^Mb_j(q)(1-x)^j,\\
\overline T_{L,R,q}(x)&=W_{R,L}(1-x)\sum_{j=0}^{L-1}\alpha_j(q)x^j.
\end{aligned}
\tag{15}
$$


这些多项式的次数分别不超过

$$
\ell_V=S+2M,\qquad \ell_T=R+2L-2.
\tag{16}
$$


它们的系数分别由 $\mathcal B_M$、$\mathcal F_L$ 清整；整数窗口没有引入任何新的系数分母。它们还具有以下完整嵌入系数高度界：

$$
\begin{aligned}
\|\sigma\overline V\|_1&\le B(M+1)(2/\rho_1)^M3^{S+M},\\
\|\sigma\overline T\|_1&\le A L\rho_0^{-(L-1)}3^{R+L-1}.
\end{aligned}
\tag{17}
$$


这里的 $\|\cdot\|_1$ 是单项式系数绝对值之和，因而 (17) 同时控制每个系数；乘以 (6) 便控制清整后全部系数的 house。固定整系数生成基与嵌入矩阵的逆将其转成整基坐标高度，只增加一个依赖 $N$ 的常数。

选择

$$
S\ge\max(1,L,6M/\rho_1),\qquad
R\ge\max(1,6(L-1)/\rho_0).
\tag{18}
$$


则所有嵌入满足 $\|\sigma\overline V\|_\infty\le2B$、$\|\sigma\overline T\|_\infty\le2A$。新源

$$
F_q=f_q-\overline T_{L,R,q}-\sqrt{1-x}\,\overline V_{M,S,q}
$$


在 $0$ 为 $O(x^L)$；在 $1$ 的前 $M+1$ 个半整数项严格消失。这里 $S\ge L$ 保证另一端的校正不破坏零端点数据，无需把两个 Taylor 操作的最坏分母再相乘。

定义实际辅助数

$$
\boxed{\widetilde\beta_{n;L,M,R,S}(q)=\beta_n(q)
+\int_0^1\overline T_{L,R,q}r_n\omega dx
+\int_0^1\overline V_{M,S,q}r_n dx\in K.}
\tag{19}
$$


精确误差为 $\xi_q-\widetilde\beta=\int F_qr_n\omega$，没有额外周期。

### 定理 2：全嵌入极限和充分大阶同构

任取随 $n$ 改变的整数参数 $L_n,M_n,R_n,S_n$，只要求 (18)，不要求它们有界。则

$$
\sigma\widetilde\beta_n(q)\longrightarrow\int_0^1\sigma R_q(x)w(x)\,dx
$$


对全部 $\sigma$ 和固定 $q$ 成立。存在 $n_0(N)$，使对所有 $n\ge n_0(N)$，$q\mapsto\widetilde\beta_n(q)$ 是 $\mathbb Q^{I_N}\to K$ 的有理线性同构。因此任何非零有理 $q$ 都给非零辅助数，包括原关系假设下的 $q$。

**证明。** 原 $\beta_n$ 已有全部嵌入极限，且 $\|r_n\|_\omega\to0$。由 (13)、(18)，两个校正的绝对值分别不超过 $2A\sqrt2\|r_n\|_\omega$ 与 $2B\sqrt{2/3}\|r_n\|_\omega$，两界统一于全部 moving 参数。对有限个基方向和嵌入同时取极限，嵌入矩阵仍趋于原稿中已证明可逆的完整 regulator 矩阵，故最终可逆。只对真正的代数辅助数施加嵌入，没有把一个实周期关系当成 Galois 稳定关系。证毕。

## 7. 完整 moving scalar 分母：含窗口新增矩费用

先给任意多项式校正的精确可执行证书。令

$$
\mathcal M_k=\operatorname{lcm}_{0\le j\le k}
\operatorname{den}\left(\int_0^1x^j\omega dx\right).
$$


因为该矩等于 $2\cdot4^j/((2j+1)\binom{2j}{j})$，有
$\mathcal M_k\mid L_{2k+1}^2$。若 $\ell_T\le d$，置 $E_T=1$；若 $\ell_T>d$，置 $E_T=\mathcal M_{d+\ell_T}$。则 (19) 的完整清分母可取

$$
\boxed{\widehat A=h_{N,n}\operatorname{lcm}
\bigl(a_0L_d,\ \mathcal F_LE_T,\ \mathcal B_ML_{d+\ell_V+1}\bigr).}
\tag{20}
$$


原因逐项明确：(1) 的普通积分由第一项清整；若 $\ell_T\le d$，$h_{N,n}$ 已清整全部 $\eta$，否则使用 $r_n$ 系数和完整新权矩；$V$ 项是普通多项式积分，最高新分母是 $d+\ell_V+1$。$\mathcal B_M$ 包含终点展开的全部奇数分母和 $a_1$ 次幂，$h_{N,n}$ 包含固定维 Schur 分母的所有新素数。这里没有遗漏 scalar 约分后出现的大素数，因为整个量在原有理运算表达式上已经被整数清整。

一个更简单但较粗、对所有次数均有效的证书为

$$
\widehat A^{\rm coarse}
=h_{N,n}a_0\mathcal F_L\mathcal B_M
L_{2(d+\ell_T)+1}^{\,2}L_{d+\ell_V+1}.
\tag{21}
$$


其完整对数费用精确上界为

$$
\begin{aligned}
\log\widehat A^{\rm coarse}
\le{}&\log h_{N,n}+(L+1)\log a_0+(M+1)\log a_1
 +L\log4+M\log8\\
&+2\psi(2L)+\psi(2M+1)
 +2\psi(2(d+\ell_T)+1)+\psi(d+\ell_V+1).
\end{aligned}
\tag{22}
$$


若 $L,M,R,S=O_N(n)$，(2)、(16)、(22) 给

$$
\log\widehat A=O_N(n),\qquad
\log N_{K/\mathbb Q}\mathfrak d_K(\widetilde\beta_n(q))
\le r\log\widehat A=O_N(n).
\tag{23}
$$


常数不依赖 $q$。清整后全部辅助数和多项式系数的对数 house 为 $O_N(n)+\log\max(1,Q)$：对系数用 (17)；对辅助数用原稿的 $L^2$ 配对界及 (13)。这一结论是针对 $L,M$ 随 $n$ 线性增长重新逐项证明的，不是固定 $L,M$ 定理的外推。

## 8. 更经济的 $S=1$ 方案与真正的新增算术常数

结构分析可尝试不使用强 padding，而取

$$
V_M^*(x)=\{1-(1-x)^{M+1}\}\sum_{j=0}^Mb_j(1-x)^j,
\qquad T^*=R_q(0).
\tag{24}
$$


因为 $W_{1,M+1}=1-(1-x)^{M+1}$，此 $V$ 的次数为至多 $2M+1$；它在 $0$ 消失，仍保留前 $M+1$ 个终点系数。因此 $F_q^*=f_q-R_q(0)-\sqrt{1-x}V_M^*$ 满足 $F_q^*(0)=0$。

此处 $2R_q(0)\in\mathcal O_K$，而 $\int r_n\omega=\eta_{n,0}$ 已由 $h_{N,n}$ 清整；因为 $2\mid a_0$，无须新加一个大的权矩 LCM。实际辅助数的完整清分母可取

$$
\boxed{A_{N,n,M}^*=h_{N,n}a_0\mathcal B_M L_{d+2M+2}.}
\tag{25}
$$


相对于同一基础证书 (4)，其新增费用是**精确的**

$$
\boxed{
\log A_{N,n,M}^* -\log A_{N,n}
=(M+1)\log a_1+M\log8+\psi(2M+1)
+\psi(d+2M+2)-\psi(d).
}
\tag{26}
$$


没有另付一次原 $L_d$，也没有把所有矩分母连乘成阶乘。若 $M/n\to\varepsilon>0$，标准的 $\psi(x)\sim x$ 给新增 scalar 率

$$
\varepsilon\{\log a_1+\log8+4\}.
\tag{27}
$$


不用渐近素数定理时仍可直接使用精确整数式 (26)；(25) 已是无条件完整清整定理。

方案 (24) 的系数高度仍是 $\exp(O_N(M))$，但第 5 节的统一实区间有界性不适用于 $S=1$。所以此时不能仅凭原 $r_n\to0$ 宣布全嵌入极限。**若**对所有嵌入建立同一族的实际误差 $\xi_\sigma-\sigma\widetilde\beta_{n,M}^*\to0$，则原 regulator 极限证明立即恢复最终非零；例如一条确实统一于 moving 参数的正指数误差率足够。这是分析代理正在独立处理的命题，不是本文借用固定参数估计得到的结论。

## 9. 下一步必须支付的真实预算

新构造已经使 moving 端点消项在原域中合法，并给出其完整分母、全部系数高度以及一版无条件收敛/非零定理。较经济的 (24) 具有 (26) 的明确新增费用。如果解析侧得到 $M=\varepsilon n$ 时 $\gamma_N(\varepsilon)=2\varepsilon\log(1/\varepsilon)-O_N(\varepsilon)>0$，这会是新的真正指数逼近，而非只得到任意固定幂次。

但正指数率本身仍不足以闭合整数范数。若用 scalar 证书，仍须比较

$$
\gamma_N(\varepsilon)
>r\limsup_n\frac{\log A_{N,n}}n
+r\varepsilon\{\log a_1+\log8+4\},
\tag{28}
$$


或者使用同一个实际辅助数的更小真实分母理想范数替代右端。尤其当 $\varepsilon\to0$ 时，新解析率趋零，而原固定余维投影的基础算术费用并不会由 (26) 自动趋零。

(28) 是需要实证比较的预算，不是从非零代数数的范数下界反推的“证明”。本文没有将任何有限测试方向假设为零关系，也没有把窗口系数的上界当成真实分母的下界。

## 10. 精确复核接口

`audit_route8_moving.py` 使用 Python 标准库的有理数运算，核对源递推、(6) 的统一清整、整数窗口及其两端消失阶、(19) 的两种精确有理实现，以及 (25) 的完整清整。有限运行输出保存在 `route8_moving_results.json`。这些检查用于排除公式、次数或新矩分母的实现错误；无限阶定理的依据是上述证明。

后续同轮改进见 `notes-even-arithmetic.md`：偶化 Chebyshev 逆只需 odd LCM，N=12 的全部非显示素数明确来自 $3^{2m+1}-1$，Gauss 引理省去确知整除后的首项系数幂；两个 moving 源的系数分母和矩 LCM 重新统一计算。该文件还给出真实二次域分母理想公式和无高阶逆矩阵的 Cauchy 端点滤波器。上述原窗口定理仍是独立有效的全嵌入收敛备用构造。
