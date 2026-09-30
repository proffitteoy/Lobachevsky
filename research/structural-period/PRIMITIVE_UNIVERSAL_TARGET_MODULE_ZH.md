# period 系数的全 R 通用不可约超几何模块

同一原 moment/Ore 接口：[Dixon–Anderson](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[精确可分离性](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[传递与residue](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md)、[显示证书边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)、[通用目标模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。目标系数存活与过滤误差最终非零须分别核准。

2026-09-30。独立续稿，已通过独立审读，见 [PRIMITIVE_UNIVERSAL_TARGET_MODULE_REVIEW_ZH.md](PRIMITIVE_UNIVERSAL_TARGET_MODULE_REVIEW_ZH.md)。本稿把已审 Ore 分离判据中必须保留的目标 density 显式化。它不证明实际坏块都包含或都不包含目标模块，也不把一个函数的 monodromy 结论当成原 period 数值的线性无关性。

## 1. determinant density 的普适概率分布

沿用 $d=R+1$、$V$、$\Delta$、
\[
\mathcal P=\frac{4V^3\Delta^2}{d^{2d}},\qquad
D_n=\pi\sqrt{V\Delta}\,\tau_n,
\]
\[
\tau_n=\frac{((2n)!)^{R+2}V^{3n}\Delta^{2n}}
{(n!)^2(2dn+R)!}.
\]
将原正 determinant measure 除以总质量 $D_0=\pi\sqrt{V\Delta}/R!$，并把相位 $t$ 除以 $\mathcal P$，得到 $[0,1]$ 上的概率 measure $\mu_R$。其 moments 是
\[
\boxed{u_n=\int_0^1z^n\,d\mu_R(z)
=R!\frac{\tau_n}{\mathcal P^n}.}
\tag{1.1}
\]
所以这个分布只依赖 $R$，不再依赖 $f_M$ 的具体根。

Dixon–Anderson 的残数坐标还给直接概率表示。令
\[
(T_0,\ldots,T_d)\sim\operatorname{Dirichlet}(\tfrac12,1,\ldots,1,\tfrac12).
\]
则 $\mu_R$ 是随机变量
\[
\boxed{Z=4d^{2d}T_0T_d\prod_{j=1}^RT_j^2}
\tag{1.2}
\]
的分布。事实上，残数公式逐节点相乘给
\[
\prod_{i=0}^RW(x_i)=16V^3\Delta^2\,T_0T_d\prod_{j=1}^RT_j^2.
\]
$n=0$ 的残数 Jacobian 将原 measure 变成上述 Dirichlet measure 的常数倍。加权 AM–GM 在 $T_0=T_d=1/(2d)$、$T_j=1/d$ 达到最大值1，故支撑恰为 $[0,1]$。

由前稿的相位论证，$\mu_R$ 在 $(0,1)$ 有非零解析 density $g_R(z)$，且在1附近
\[
g_R(z)=(1-z)^{(R-1)/2}\times\text{非零解析 germ}.
\tag{1.3}
\]

## 2. 完整约去共同参数后的 moments

定义两个长度均为 $2R$ 的参数列表
\[
\mathbf a_R=(\underbrace{\tfrac12,\ldots,\tfrac12}_{R+1},
\underbrace{1,\ldots,1}_{R-1}),
\]
\[
\mathbf b_R=\left(\frac{d+k}{2d}\right)_{1\le k\le2d-1,\ k\ne d}.
\tag{2.1}
\]
Gamma 倍乘公式与 (1.1) 逐项化简给
\[
\boxed{u_n=\frac{\prod_{a\in\mathbf a_R}(a)_n}
{\prod_{b\in\mathbf b_R}(b)_n}.}
\tag{2.2}
\]
计算中先得到 $(1/2)_n^{R+2}(1)_n^R$ 与 $2d$ 个分母参数 $(d+k)/(2d)$（$0\le k<2d$），再约去 $k=0$ 的 $1/2$ 和 $k=d$ 的1。不能保留这些公共参数再误称算子不可约。

另一正测度交叉核验是独立 Beta 乘积：把 $R$ 个位于 $(1/2,1)$ 的 $b$ 和一个位于 $(1,3/2)$ 的 $b$ 配给 $a=1/2$，余下 $R-1$ 个 $b>1$ 配给 $a=1$。若独立 $Y_j\sim\operatorname{Beta}(a_j,b_j-a_j)$，则 $\prod_jY_j$ 的 moments 为 (2.2)，由 $[0,1]$ 上 moment 唯一性，其分布正是 $\mu_R$。

## 3. 正确的 Mellin 反变换算子

令 $\vartheta=z\partial_z$，置
\[
\boxed{\mathscr H_R=
\prod_{a\in\mathbf a_R}(\vartheta+1-a)
-z\prod_{b\in\mathbf b_R}(\vartheta+2-b).}
\tag{3.1}
\]
它的 order 是 $2R$。第二乘积中必须是 $2-b$。

验证：设 $A(n)=\prod_a(n+a)$，$B(n)=\prod_b(n+b)$，则 moments 满足 $[B(n)S-A(n)]u=0$。反 Mellin 中 $n\mapsto-\vartheta-1$，而
\[
B(-\vartheta-1)z=zB(-\vartheta-2).
\]
因 $2R$ 偶，得到 (3.1) 的整体负号版本。这也可对普通 Beta density 作一阶交叉核验。

在紧支撑 distribution 意义，$\mathscr H_R\mu_R$ 的全部 moments 为零，故该 distribution 为零。特别地
\[
\mathscr H_R g_R=0\quad(0<z<1).
\tag{3.2}
\]
这不是省略边界的形式积分分部。对于 $M=4$ 的整数端点，本式本身仍有效；但前一普遍 Ore 分离定理中任意其它坏块的边界等价仍保留其 $M\ne4$ 范围。

## 4. 全 R 的绝对不可约性

已下载并读 Beukers–Heckman, [Monodromy for the hypergeometric function nF(n−1)](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf), Inventiones Mathematicae 95 (1989), 325–354。这里使用印刷第331页 Propositions3.2–3.3 的非整差不可约条件；第332页 Levelt Theorem3.5 给 companion 实现。

按该文的算子约定，(3.1) 对应超几何参数
\[
\alpha_j=2-b_j,\qquad\beta_j=2-a_j.
\]
交叉差为
\[
\alpha_i-\beta_j=a_j-b_i.
\]
每个 $b_i$ 严格在 $(1/2,3/2)$，且既不为 $1/2$ 也不为1；$a_j$ 只有 $1/2$ 或1。因此所有这些差都不是整数。重复的同侧参数不破坏该条件。

所以 $\mathscr H_R$ 的复 monodromy 不可约；等价地，其 monic 版本在 $\mathbb C(z)\langle\partial_z\rangle$ 中没有非平凡右因子。特别地，由于 $g_R\ne0$，它的具体最小 annihilator 正是这个 order $2R$ 算子，而不是某个未识别的更小因子。

其 Levelt 两个特征多项式还可完全写出：
\[
\boxed{F_R(T)=\frac{T^{2d}-1}{T^2-1},\qquad
G_R(T)=(T+1)^{R+1}(T-1)^{R-1}.}
\tag{4.1}
\]
前者的根是全部 $2d$ 次单位根去掉 $\pm1$，后者只含 $\pm1$，故两者互素，与不可约条件一致。该谱与伴随矩阵描述不依赖 $M$ 的具体圆分根，只依赖 $R$。

## 5. 对实际坏模块的显式全参数判据

改回原相位变量 $t$，只需把 (3.1) 的 $z$ 换成 $t/\mathcal P$，并用 $\vartheta=t\partial_t$。因 $\mathcal P\in\mathbb Q_{>0}$，目标算子
\[
\mathscr H_R^{(\mathcal P)}\in\mathbb Q(t)\langle\partial_t\rangle
\]
始终在原数域之内，且仍绝对不可约。

设 $A_{\rm bad}\in K(t)\langle\partial_t\rangle$ 是前稿中已经对**具体坏解最小化并下降到原 K**后的共同算子。则
\[
\boxed{\text{全部坏群滤波都杀掉 period 系数}
\Longleftrightarrow
\mathscr H_R^{(\mathcal P)}\text{ 是 }A_{\rm bad}\text{ 的右因子}.}
\tag{5.1}
\]
因此其右 gcd 的 order 只能是0或 $2R$。这给一个不再含目标 density 黑箱的精确测试。

特别地，若找到一个认证的共同坏群 annihilator，其 differential order 小于 $2R$，它一定不消去目标 density，因而（在前稿半整数边界条件下）给 period 系数存活的合法滤波器。这个充分条件甚至不要求该坏算子最小；但若一个非最小坏算子含目标右因子，不能由此推全类失败。

实际 $A_{\rm bad}$ 的 order 可能很大；本稿没有无证给其小于 $2R$ 的全 M 上界，也没有从 off-diagonal residue 为零推出右 gcd 为1。恰相反，当前原 conjecture 的剩余模块问题已被精确压成：它们是否包含这个明确的通用不可约超几何因子。

## 6. 不变的算术与数值边界

目标模块的函数不可约性不等于原 Lobachevsky 数值独立性。其全部 moments $u_n$ 本来就是有理数，不能从 $g_R$ 的复杂 monodromy 推出某个未知 period 值的无理性。

即使实际坏群能够分离，还须核过滤误差最终非零；当前 $3dr$ 范数证书对 $M\ge4096$ 的固定过滤障碍也仍成立。更小真实分母理想或不同权重，不能由这个目标模块公式代替。
