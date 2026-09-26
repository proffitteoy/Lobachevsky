# M=8 求和后约消：局部化简、双层预算与公共因子必要条件

日期：2026-09-26。

**状态：本稿没有证明 Milnor B，也没有证明实周期关系能推出最后的高度预算。** 本轮完成了所提两项检查：把 M=8 的局部和写成显式有理坐标及二项式尾和；把归一化因子 A_n 的约消独立核算。由此得到一条对所有次数成立的限制：仅在未知关系方向出现巨大约消不足以支撑原先的方案；两个有理坐标必须先具有足够大的、与方向无关的公共因子。

本稿的代数命题附有证明。有限检验与无限量词分开；未主张文献优先权或独立同行审稿。没有修改远程仓库。

## 1. 固定输入与记号

仓库读取到的 main 提交为 `d3ae08e7270e119e2a90eafad3af3cf3acb69734`。输入为 `history/submissions/2026-09-25/GENERAL_N_GCD_REPORT_ZH.md`，blob `fba0b4130f1d8afe6caa8e9f5440247f933ad500`，以及 `docs/problem.md`、`docs/research-status.md`。

这里使用该报告的 **Legendre** 权重，不与更早的 Chebyshev 权重混用。固定 $M=8$，$K=\mathbb Q(\sqrt2)$，$\mathcal O_K=\mathbb Z[\sqrt2]$，$h=4$，$r=2$。记

$$
w_{0,n}=1,\qquad w_{j,n}=\frac12\binom nj\binom{n+j}j\quad(1\le j\le n),
\qquad W_{j,n}=\sum_{v=j}^n w_{v,n}.
$$

设 P_n^{Leg} 为 Legendre 多项式。置

$$
A_n=\sum_{j=0}^n w_{j,n}=\frac{1+P_n^{Leg}(3)}2,
\quad T_n=4n+2,
\quad \mathscr L_n=\operatorname{lcm}(1,\ldots,T_n),
\quad D_n=A_n\mathscr L_n^2.
$$

Legendre 的有限展开参见 NIST DLMF 18.5.7，取 Jacobi 参数 alpha=beta=0。记 rho=3+2sqrt(2)，则输入报告使用 log A_n=n log rho-(1/2)log n+O(1)。

对 q=(q_1,q_3) 属于 Z^2，定义

$$
u_k=\frac{\sin(k\pi/4)}{\sin(\pi/4)},\quad U_q(k)=q_1u_k+q_3u_{3k},
\quad \xi_a=\sum_{k\ge1}\frac{u_{ak}}{k^2},
$$

有限逼近为

$$
B_n(q)=\sum_{j=0}^n w_{j,n}\sum_{k=1}^{4j+2}\frac{U_q(k)}{k^2},
\qquad \beta_n(q)=B_n(q)/A_n,
\qquad X_n(q)=\mathscr L_n^2B_n(q).
$$

令 $\mathfrak g_n(q)$=(D_n,X_n(q))。输入报告的精确恒等式是

$$
H_{\rm fin}(\beta_n(q))=2\log D_n-\log N\mathfrak g_n(q).
$$

在 $q\cdot\xi=0$ 下，解析输入给出指定嵌入的误差 O(A_n^{-1})。因此该范数反证路线需要另行证明：沿同一无限子列，$H_{\rm fin}(\beta_n(q))-\log A_n$ 趋于负无穷。该条件在本稿仍未证成。

## 2. 先分清对照方向与可能的关系方向

设 s=q_1+q_3，d=q_1-q_3。定义实字符

$$
\chi_4(k)=
\begin{cases}1&k\equiv1\pmod4,\\-1&k\equiv3\pmod4,\\0&2\mid k,\end{cases}
\qquad
\chi_{-8}(k)=
\begin{cases}1&k\equiv1,3\pmod8,\\-1&k\equiv5,7\pmod8,\\0&2\mid k.\end{cases}
$$

### 命题 2.1：精确的有理坐标分解

对所有整数 k，有

$$
U_q(k)=
\begin{cases}
s\chi_{-8}(k),&k\equiv1\pmod2,\\
\sqrt2\,d\chi_4(k/2),&k\equiv0\pmod2.
\end{cases}
$$

证明只需比较两个周期为 8 的序列：

- u_k 在 k=0,...,7 上为 (0,1,sqrt(2),1,0,-1,-sqrt(2),-1)；
- u_{3k} 为 (0,1,-sqrt(2),1,0,-1,sqrt(2),-1)。

由绝对收敛，可分别求奇、偶项。记

$$
F=\sum_{k\ge1}\frac{\chi_{-8}(k)}{k^2},\qquad
G_{\rm Cat}=\sum_{v\ge0}\frac{(-1)^v}{(2v+1)^2}.
$$

则

$$
q\cdot\xi_8=sF+\frac{\sqrt2\,d}{4}G_{\rm Cat}.
\tag{2.1}
$$

F>0：每个长度为 8 的块中，1/(8j+1)^2-1/(8j+5)^2 与 1/(8j+3)^2-1/(8j+7)^2 均为正。G_Cat>0：将相邻正、负项配对即可。

因此 q=(1,-1) 满足 $q\cdot\xi_8$=(sqrt(2)/2)G_Cat>0。这是严格恒等式与正性证明，完全不需要 Catalan 常数的无理性。

它作为普通对照方向是有效的。但若非零 q 真满足 $q\cdot\xi_8$=0，则必有 $sd\ne0$；否则式 (2.1) 已直接排除。此时 U_q(1)=s!=0，故 m(q)=1。对照方向 (1,-1) 则有 m=2。

### 推论 2.2：关系方向应使用更高的门槛

输入报告给出 lambda_(h,m)=2h/m-m/(h-m)，Gamma=(r-1)log rho+r lambda。代入 M=8：

- q=(1,-1)：m=2，lambda=3，Gamma=6+log rho=7.762747174039086...；
- 任何可能的非零关系方向：m=1，lambda=23/3，Gamma=46/3+log rho=17.09608050737242...。

用户原先将 (1,-1) 用作非关系方向的尺度诊断并无问题；不能把它的较低门槛当成所有关系方向的门槛。

## 3. 修正 LCM 与 A_n 两层预算

以下先抽取标量逐项公因子 G_n(q)，即输入报告中的 G_(n,q)。它整除 $\mathscr L_n^2$。置

$$
K_n(q)=\mathscr L_n^2/G_n(q),\qquad Y_n(q)=X_n(q)/G_n(q).
$$

定义两个按顺序分配的理想范数收益：

$$
E_{L,n}=\log N(K_n(q),Y_n(q)),
$$

$$
E_{A,n}=\log\frac{N(A_nK_n(q),Y_n(q))}{N(K_n(q),Y_n(q))}.
\tag{3.1}
$$

该定义即使 A_n 与 $\mathscr L_n$ 不互素也有效，避免重复计算公共素因子。在素理想处它只是恒等式 min(e_L+e_A,v)=min(e_L,v)+min(e_A,max(0,v-e_L))。

因此严格有

$$
0\le E_{L,n}\le2\log K_n(q),\qquad
0\le E_{A,n}\le2\log A_n.
\tag{3.2}
$$

若 R_n(q) 仍按输入报告定义为“求和后理想约消减去最强逐项理想约消”，则

$$
R_n(q)+\varepsilon_n(q)=E_{L,n}+E_{A,n},
\quad \varepsilon_n(q)=C_n^{term}(q)-2\log G_n(q)=O_q(1).
\tag{3.3}
$$

故在 (1,-1) 方向，LCM 层的线性容量确为 6n+o(n)，但 A_n 层的容量为 2log rho n+o(n)，并非只有 log rho n。总门槛为 (6+log rho)n 并不强迫 LCM 层拿满 6n。例如从容量约束看，LCM 取得 (6-log rho+epsilon)n，A_n 取得 2log rho n，同样超过门槛。这里只是纠正必要性推理，并未断言这种分配实际能够发生。

上一条答复“几乎必须吃满剩余 LCM 预算”的表述应撤回。

## 4. 完全显式的 M=8 局部和

设 j(k)=max(0,ceil((k-2)/4))。交换有限和：

$$
B_n(q)=\sum_{k=1}^{T_n}\frac{W_{j(k),n}U_q(k)}{k^2}.
$$

对于奇素数 ell，若 ell^2>T_n，所有下式分母在模 ell^2 下可逆。定义有理剩余类

$$
a_{\ell,n}=\chi_{-8}(\ell)
\sum_{\substack{t\le T_n/\ell\\t\ {\rm odd}}}
\frac{\chi_{-8}(t)W_{j(\ell t),n}}{t^2},
$$

$$
b_{\ell,n}=\frac{\chi_4(\ell)}4
\sum_{\substack{v\le(2n+1)/\ell\\v\ {\rm odd}}}
\frac{\chi_4(v)W_{(\ell v-1)/2,n}}{v^2}
\quad\pmod{\ell^2}.
$$

那么局部对象精确化为

$$
\boxed{Z_{\ell,n}(q)=s a_{\ell,n}+\sqrt2\,d b_{\ell,n}\pmod{\ell^2O_K}.}
\tag{4.1}
$$

**证明。** 原局部和只保留 k=ell t。将 t 分为奇数及 t=2v；偶项中 v 偶数时字符为零。使用两个字符的乘法性与 j(2ell v)=(ell v-1)/2 即得。全局整数坐标与局部坐标的核对见下一节。

在输入报告采用的 ell 不整除 2MA_n 的范围，式 (4.1) 可直接接入其模平方分母公式。化简本身并不要求 ell 不整除 A_n；只是此时不能沿用“标准分母恰有两层”的简式。

### 4.1 对照方向的单尾和

对 q=(1,-1)，式 (4.1) 变为

$$
Z_{\ell,n}(1,-1)=\frac{\sqrt2}{2}\chi_4(\ell)
\sum_{\substack{v\le(2n+1)/\ell\\v\ {\rm odd}}}
\frac{\chi_4(v)W_{(\ell v-1)/2,n}}{v^2}.
\tag{4.2}
$$

当 n<ell<=2n，和中只有 v=1：

$$
Z_{\ell,n}(1,-1)=\frac{\sqrt2}{2}\chi_4(\ell)W_{(\ell-1)/2,n}
\pmod{\ell^2}.
\tag{4.3}
$$

令 m=ell-1-n。对于 m+1<=j<=n，有精确的一阶素数展开

$$
\frac{w_{j,n}}\ell\equiv
\frac{(-1)^{j+m}}2\frac{(m+j)!(j-m-1)!}{(j!)^2}\pmod\ell.
\tag{4.4}
$$

**证明。** 写 n=ell-1-m。模 ell，有 binom(n,j)=(-1)^j binom(m+j,j)。在 binom(n+j,j) 的乘积中，唯一的 ell 因子对应 t=m+1。将它除去后，余下分子模 ell 为 (-1)^m m!(j-m-1)!。相乘即得 (4.4)。所有所用阶乘的参数都小于 ell。

所以这一段模 ell^2 的全消失已经变成一项明确的有限域阶乘尾和是否为零。它没有在化简过程中产生任何含真实周期 $q\cdot\xi_8$ 的因子。

### 4.2 一个精确反例：不存在普遍的模平方消失

取 n=5，ell=7。权重为 (1,15,105,280,315,126)，A_5=842，W_(3,5)=721。由 (4.3)，

$$
Z_{7,5}(1,-1)=-\frac{721\sqrt2}{2}\equiv7\sqrt2\not\equiv0\pmod{49O_K}.
\tag{4.5}
$$

这只否定“不加额外条件就普遍模平方消失”的候选恒等式。它不反驳“假设有真实关系之后”的条件命题，因为 (1,-1) 已知不是关系方向。

## 5. 哪些局部约消能够依赖方向

### 定理 5.1：整环全消失与惯性素数处的方向不变性

固定 $sd\ne0$，且 ell 不整除 2sd。

第一，Z_(ell,n)(q)=0 mod ell^2 O_K 当且仅当 a_(ell,n)=b_(ell,n)=0 mod ell^2。它对所有这样的方向 q 完全相同。

第二，若 ell mod 8 为 3 或 5，ell 在 Q(sqrt(2)) 中惯性。此时理想 (ell^2,Z_(ell,n)(q)) 的范数与 s,d 无关。

第三，若 ell mod 8 为 1 或 7，去掉两个有理坐标共有的 ell 次幂后，方向所特有的约消最多发生在 ell 上方的一个素理想分支。另一个分支保留单位。

**证明。** 第一项只用 O_K 在 Z 上的基 (1,sqrt(2))，及 s,d 模 ell^2 可逆。

对第二项，除去 a,b 的共同 ell 次幂后，至少一个剩余系数为单位。由于 2 在 F_ell 中为非平方，非零的一次式 sa+sqrt(2)db 在 F_(ell^2) 中不可能为零。因而赋值只由两个原始系数的最小赋值决定。

对第三项，选择 t^2=2 的 ell-adic 根。两个分支为 sa+t db 与 sa-t db。若它们同时被 ell 整除，相加、相减迫使 a,b 都被 ell 整除，矛盾。第二层及更高层的结论同理。

该定理并未把“一个分支消失”误作“整个 O_K/ell^2 O_K 中消失”。前者可以依赖 q，后者在上述非坏素数处不能。

对于整除 2sd 的固定素数，不直接套用该局部陈述；下一节的全局不等式在这些素数处仍然成立，无需忽略它们或猜测 v_ell(A_n) 的增长。

## 6. 关键全阶结果：公共因子是不可绕开的前置成本

为避免 Legendre 多项式记号混淆，本节用 P_n、Q_n 表示两个整数坐标：

$$
P_n=\sum_{\substack{k\le T_n\\ k\ {\rm odd}}}
W_{j(k),n}\chi_{-8}(k)(\mathscr L_n/k)^2,
$$

$$
Q_n=\sum_{\substack{k\le T_n\\k\equiv2\pmod4}}
W_{j(k),n}\chi_4(k/2)(\mathscr L_n/k)^2.
$$

于是 X_n(q)=sP_n+sqrt(2)dQ_n。两者均为整数，而且 P_n,Q_n>0：它们分别是正权重下的正字符部分和与正 Catalan 部分和。

定义与 q 无关的整数

$$
\boxed{c_n=\gcd(D_n,P_n,Q_n).}
\tag{6.1}
$$

对于两个分量 s,d 均非零的方向，定义 G_n 为共同的标量逐项因子，即

$$
G_n=\gcd\left\{w_{j,n}(\mathscr L_n/k)^2:
0\le j\le n,\ 1\le k\le4j+2,\ 4\nmid k\right\}.
$$

显然 G_n 整除 c_n。并且 G_n 就是所有 m=1 方向的标量逐项公因子。

### 引理 6.2：二次域分母理想的初等下界

任取 D>0 及整数 P,Q,s,d，$sd\ne0$，且 X=sP+sqrt(2)dQ!=0。令 c=gcd(D,P,Q)。则

$$
\boxed{N\mathfrak d(X/D)\ge\frac{D}{|sd|c}.}
\tag{6.2}
$$

**证明。** 写 a=sP，b=dQ。理想 (D,a+sqrt(2)b) 作为 Z 格由列向量 (D,0)、(0,D)、(a,b)、(2b,a) 生成，其指数为全部二阶子式的 gcd。因此

$$
N(D,a+\sqrt2 b)
=\gcd(D^2,Da,Db,a^2-2b^2)
\le D\gcd(D,a,b).
$$

另一方面，对每个素数逐一比较赋值，得到 gcd(D,sP,dQ)<=|sd|gcd(D,P,Q)=|sd|c。由精确分母公式 N d(X/D)=D^2/N(D,X)，即得 (6.2)。此论证包含分裂、惯性、分歧及整除 s,d 的全部素数。证毕。

### 定理 6.3：当前范数收尾必需公共因子超过 $\mathscr L_n^2$

对本构造，任意固定 $sd\ne0$ 的 q、每个 n>=1，均有

$$
\boxed{H_{\rm fin}(\beta_n(q))-\log A_n
\ge \log\frac{\mathscr L_n^2}{c_n}-\log|sd|.}
\tag{6.3}
$$

故若希望沿某个无限子列实现 $H_{\rm fin}(\beta_n(q))-\log A_n$ -> -infinity，必有

$$
\boxed{\frac{c_n}{\mathscr L_n^2}\longrightarrow+\infty}
\tag{6.4}
$$

沿同一子列成立。

**证明。** 将 D=D_n=A_n $\mathscr L_n^2$ 代入 (6.2)，再取对数。若左侧趋于负无穷，则右侧必须趋于负无穷，给出 (6.4)。证毕。

**量词边界。** 本定理证明的是“指定高度判据成功”蕴含 (6.4)，并未证明“$q\cdot\xi_8$=0”已经蕴含 (6.4)。后一个蕴含正是尚需独立研究的内容之一。(6.4) 是必要条件，不是充分条件，也没有被宣称与 Milnor B 等价。

### 定理 6.4：足够大的约消必须同时出现在一个已知非关系方向

取固定参考方向 e=(1,0)。它的周期 xi_1=F+(sqrt(2)/4)G_Cat>0，明确不是关系方向。令 R_n(e) 采用输入报告的最强逐项理想基线。对所有 n>=1、固定 $sd\ne0$ 的 q，有

$$
\boxed{H_{\rm fin}(\beta_n(q))-\log A_n
\ge \log\frac{\mathscr L_n^2}{G_n}
-\frac12 R_n(e)-\log(\sqrt2|sd|).}
\tag{6.5}
$$

因此当前高度判据若能在 q 方向闭合，则同一子列必须满足

$$
\boxed{R_n(e)-2\log\frac{\mathscr L_n^2}{G_n}\longrightarrow+\infty.}
\tag{6.6}
$$

**证明。** e 方向的所有逐项系数，在抽出 G_n 后，除 sqrt(2) 可能贡献的一个分歧层外，没有额外公共因子。更形式地，将奇 k 项的标量 gcd 记作 g_o、k=2 mod 4 项的标量 gcd 记作 g_e，G_n=gcd(g_o,g_e)。去掉 G_n 后，g_o/G_n、g_e/G_n 至少一个为奇数；在所有奇素数处它们不可能同时为零。在 2 处，剩余逐项理想至多含 (sqrt(2))。故

$$
G_n^2\le N\mathfrak t_n(e)\le2G_n^2.
$$

又因为 c_n 同时整除 D_n,P_n,Q_n，有 $N\mathfrak g_n(e)$>=c_n^2。因此

$$
R_n(e)\ge2\log(c_n/G_n)-\log2.
$$

将其改写为 log(c_n/G_n)<=R_n(e)/2+log(2)/2，代入 (6.3)，得到 (6.5)。其余即刻成立。证毕。

这里“至少一个为奇数”的说法只用于素数 2；对一般奇素数，是由 gcd(g_o/G_n,g_e/G_n)=1 逐素数得出。

### 6.5 临界斜率的新解释

在 m=1 情形，输入报告的逐项公式给出 log G_n=n/3+o(n)。这一特例也可直接核查：对于 ell>sqrt(T_n)，v_ell(G_n)=1 当且仅当 n<ell<=(4n+1)/3，其余大素数赋值为零；小素数总贡献为 O(sqrt(n)log n)。由素数定理，log $\mathscr L_n$=4n+o(n)。因此

$$
2\log(\mathscr L_n^2/G_n)=\frac{46}{3}n+o(n).
$$

式 (6.6) 特别要求，在某个已知非关系方向 e 上，也出现至少 15.333333...n 这一量级的额外约消。只让“未知关系方向”从 o(n) 跳到足够大的 cn，而其余普通方向一直保持 o(n)，不符合这套具体构造的算术结构。

严格地说，若将来证明 R_n(e)=o(n)，由 (6.5) 将立即推出本构造的这项高度判据对任何固定 $sd\ne0$ 的方向都无法趋于负无穷。它会是一条针对指定范数预算的禁阻结果，**并不会独自证明或否定 Milnor B**。本稿没有证明 R_n(e)=o(n)。

## 7. A_n 层检查的实际结果

在 K 的基 (1,sqrt(2)) 中，a+sqrt(2)b 的乘法矩阵为 [[a,2b],[b,a]]。令 g=gcd(a,b)，则非零时 Smith 不变量为 g 与 |a^2-2b^2|/g，故

$$
N(D,a+\sqrt2 b)=\gcd(D,g)\gcd(D,|a^2-2b^2|/g).
\tag{7.1}
$$

这提供了无需分解巨大 A_n 的精确计算方法。结合 (3.1)，可以完整计算与 LCM 层重叠后的 A_n 净收益。

对 n=5、q=(1,-1)，逐项标量因子及归一化整数为

$$
G_5(q)=71090615232,\qquad Y_5(q)=293975046\sqrt2,\qquad A_5=842=2\cdot421.
$$

精确计算得到 gcd(A_5,N(Y_5))=2，且 N(Y_5)=293 mod 421。因此 A_n | N(Y_n) 不是本族自动具有的恒等式。按“LCM 先、A_n 后”的不重复计数，n=5 的 A_n 净收益为零。

与局部反例相同，这只能排除无条件的候选整除，不能用非关系方向反驳一个尚未证成的关系条件命题。

## 8. 本轮实际执行的有限检验

`verify.py` 只用 Python 标准库，以精确整数、Fraction 和模算术执行。默认范围为所有 1<=n<=101，而非只检查若干大素数次数。方向为 (1,-1)、(1,0)、(2,-1)、(1,-2)、(1,1)、(3,1)、(5,2)。

实际运行通过 **120086 项断言**。包括：1190 项周期坐标分解；2430 项独立整数格二阶子式与 Smith 公式交叉核验；32 项有理数直接重建；707 项全局理想与707项逐项理想交叉核验；27468 项局部原始和与化简和的一致性；19607 项全模平方消失的方向不变性；10347 项惯性素数方向不变性；9260 项分裂素数单分支上界；36600 项阶乘模素数公式。完整计数与环境在 `results/verification.json`。

无限量词来自正文证明，断言计数只验证实现及有限实例，不替代证明。

表中 G_n、c_n 均取 m=1 的公共基线；(1,-1) 的 R 列使用其自身 m=2 的逐项理想基线。不能把两种基线下的 R 误当成同一分母成本。

| n | c_n/G_n | R_n(1,-1)/n | R_n(1,0)/n | (1,0) 的 R_required/n | log($\mathscr L_n^2$/c_n)/n |
|---:|---:|---:|---:|---:|---:|
| 5 | 1 | 0.878890 | 0.000000 | 14.179136 | 6.485305 |
| 17 | 7 | 0.000000 | 0.228931 | 15.690845 | 6.948620 |
| 23 | 208 | 0.898084 | 0.464134 | 15.740322 | 6.833168 |
| 47 | 544 | 0.446963 | 0.268040 | 16.407058 | 7.229319 |
| 97 | 9 | 0.045304 | 0.045304 | 16.973773 | 7.604677 |
| 101 | 8099 | 0.178208 | 0.178208 | 16.878912 | 7.490030 |

n=97 的 (1,-1) 数值与输入报告的 0.045304 相容。本轮并未声称 R/n 随 n 单调下降；表中已有明显起伏。

对 n=97、101，(1,-1) 和 (1,0) 的 A_n 后置净收益都为零。对 n=23、47 则存在有限收益，原始整数均已保存。因此连“A_n 层永远没有收益”也不能从本次计算推出。

## 9. 本轮完成与没有完成的内容

完成的是：

1. M=8 的有理坐标分解、可能关系方向 m=1 的严格排除论证。
2. LCM/A_n 两层不重复计数，及对原先“LCM 必须饱和”判断的纠正。
3. 局部 Z 的显式公式、单尾和形式与模素数阶乘表达；一个模平方全消失的精确反例。
4. 局部全消失的方向不变性、惯性素数不变性、分裂素数单分支限制。
5. 全次数分母下界 (6.3)、公共因子必要条件 (6.4)、向已知非关系方向转移的定量不等式 (6.5)。
6. A_n 层的精确核算与对简单范数整除候选的反例，以及可复现代码和原始数据。

没有完成的是：从 $q\cdot\xi_8$=0 独立推出足够强的公共因子增长或最终高度负预算。也没有证明公共因子增长不可能、R_n(e)=o(n)、M=8 的全部有理线性无关，或一般 M 的 Milnor B。

因此，本轮不能登记为“主猜想解决”。原先“只等一个关系方向专属的全模平方超同余”的直觉必须修改：对于本构造，大规模公共约消本身是一项不可略过、且在普通参考方向可见的要求。

## 10. 复现与来源

运行：

```bash
python verify.py --max-n 101
```

程序重新生成 `results/verification.json`。所有 gcd、理想范数、模平方等式均采用精确整数；只有显示用对数和运行时间为浮点数。没有联网、PSLQ、随机搜索或远程写操作。

来源：

- 仓库输入报告 `GENERAL_N_GCD_REPORT_ZH.md`，上述固定提交；使用其权重、分母定义、R 的基线及逐项斜率。§6 的本轮新不等式均附自身证明。
- NIST DLMF §18.5，式18.5.7：Jacobi/Legendre 有限展开。访问日期2026-09-26。
- NIST DLMF §27.11：素数定理及其算术级数版本。本稿线性斜率只需普通素数定理。
- Mao–Pan, *Supercongruences on some binomial sums involving Lucas sequences*, arXiv:1511.07221。仅核对检索所得摘要中的具体 Pell 二项式和及 p mod 8 条件，没有将摘要当成全文审读，也未把该文结论作为本稿证明前提。其求和对象和参数并不等于式(4.1)。

```text
https://github.com/proffitteoy/Lobachevsky/blob/d3ae08e7270e119e2a90eafad3af3cf3acb69734/history/submissions/2026-09-25/GENERAL_N_GCD_REPORT_ZH.md
https://dlmf.nist.gov/18.5#E7
https://dlmf.nist.gov/27.11
https://arxiv.org/abs/1511.07221
```
