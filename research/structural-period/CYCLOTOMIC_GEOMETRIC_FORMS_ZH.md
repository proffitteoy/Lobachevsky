# 最新 Catalan 机制审计与全圆分几何线性形式

相关：[几何线性形式](CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md)、[任意方向非零与本原权重](CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md)、[正化成本](CYCLOTOMIC_GEOMETRY_POSITIVIZATION_ZH.md)、[完整审定](CYCLOTOMIC_GEOMETRY_REVIEW_ZH.md)。

日期：2026-09-30。研究对象是每个固定 $M\ge3$ 的
\[
\{\Lambda(\pi a/M):0<a<M/2,\ (a,M)=1\}
\]
在 $\mathbb Q$ 上线性无关，**不加入常数 $1$**。本报告不宣称解决一般猜想。$M=4$ 的单个值非零与 Catalan 常数无理性是两个不同命题。

## 结论先行

本稿保留初始 H_M 族的结论和边界；[后续补充](CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md)已为较低频率 H_L 的正高极点族证明任意固定非零关系方向最终非零。全嵌入真实分母净量仍未证明。

1. Sun 的指定版本仍不能作为无理性定理使用。无需重跑任何有限表，即可独立重建其缺失的全参数 $2$-adic 账本项；余子式的实估计必须另行证明。还可以合法剥去一个全参数已知的二次规模 dyadic 公因子，但这只重写剩余困难，不补上余子式估计。
2. EMN 的最终版提供的是小 motive、去除多余对数项及有效生成线性形式的机制；它没有证明 Catalan 无理性，没有给一般 $M$ 的独立性定理，也没有给仓库所需的真实分母理想净量趋零。
3. 本报告独立建立三个覆盖全部 $M$ 的结构结果：
   - 单位圆三角形 period 公式和全部单纯形矩的统一整数格；
   - **非径向**二面体不变多项式的共同 period 系数定理，且所有共轭同时落在同一个明确的分母格；
   - 对 $F_n=\bigl(\operatorname{Im}(x+iy)^M\bigr)^{2n}$ 及 $0\le t\le2n$ 的高极点族，给出共同系数、无阶乘损失的精确递推和全有限处清分母理想。顶点坏素数只来自 $\Phi_M(1)$，故 $M$ 非素数幂时顶点因子是单位。
4. 剩余困难仍是同一辅助数的非零性、所有嵌入的实估计与**真实**有限分母预算的兼容；这里的清分母理想是有效统一上界，不是已经足够小的最小分母理想。

## 0. 一手来源与避免重复

指定版本均已下载 PDF 并逐页抽取文本；没有下载或运行论文的 ancillary scripts：

- [Sun, arXiv:2609.04176v1](https://arxiv.org/pdf/2609.04176v1)，2026-09-03，20 页
- [Wachs, arXiv:2609.22339v1](https://arxiv.org/pdf/2609.22339v1)，2026-09-16，8 页
- [Eskandari–Murty–Nemoto, arXiv:2510.20648v3](https://arxiv.org/pdf/2510.20648v3)，2026-08-29，39 页

此前文献记录只列 Sun/Wachs 为待核线索，本次已审读指定版本全文。本轮没有复用有限扫描结论作为无限阶证明。下文页码均是 PDF 印刷页码，从 1 开始。原始文献版本指纹见 [来源记录](cyclotomic-geometry-qa/SOURCES.md)。

## 1. Sun/Wachs：同一个 scalar 的全参数算术账本

### 1.1 可修复的秩证明，应与渐近账本分开

Sun 第 3—6 页 Theorem 2.1 的印刷推导混用 $T_i,T_{i+1}$；Wachs 第 2 页 §2.1 指出修法。本轮独立核算如下。

固定任意整数 $B>S>0$，令 $D=2B$、$N=2B+S+3$，
\[
\Pi_i=\prod_{h=1}^B(2(i+h)+1)^2,\quad
R_{a,j}=\sum_{i=0}^{2B+a}(-1)^i\binom{2B+a}{i}\Pi_i u_{i+j}.
\]
把 $G$ 暂换为任意复参数 $z$，定义
\[
T_m(z)=(-1)^m\left(z-\sum_{k<m}\frac{(-1)^k}{(2k+1)^2}\right),
\quad u_m(z)=T_m(z)/(2m+1).
\]
始终有 $T_m+T_{m+1}=(2m+1)^{-2}$，以及对 $j\ge1$
\[
T_{i+j}=(-1)^{j-1}T_{i+1}
 +\sum_{k=1}^{j-1}\frac{(-1)^{j-1-k}}{(2(i+k)+1)^2}.
\tag{1.1}
\]
若 $R(z)\lambda=0$，则 $f_i=\sum_j\lambda_j\Pi_i u_{i+j}$ 写成
\[
f_i=T_{i+1}\widetilde D(i)+P(i),\qquad
\widetilde D(X)=\sum_{j=1}^S\frac{(-1)^{j-1}\lambda_j\Pi(X)}{2(X+j)+1},
\]
其中 $\deg P\le2B-3$、$\deg\widetilde D\le2B-1$。$\lambda\ne0$ 蕴含 $\widetilde D\ne0$，因为除去共同因子后在不同半整数根上求值能分离各系数。高阶有限差分为零，故存在次数 $\le2B-1$ 的多项式 $A$，在 $0\le i\le2B+S+2$ 上满足 $A(i)=T_{i+1}\widetilde D(i)$。（Newton 插值系数采用通常的 $\Delta^n f(0)$ 符号约定即可。）

令
\[
K(X)=(2X+3)^2[A(X)\widetilde D(X+1)+A(X+1)\widetilde D(X)]
-\widetilde D(X)\widetilde D(X+1).
\]
它有 $2B+S+2$ 个非负整数零点，另有来自共同线性因子的 $2B-S-2$ 个负半整数零点（按重数计），且 $-3/2$ 是额外零点。若非零，则次数至少 $4B+1$，但直接次数界为 $4B$。若恒零，$A/\widetilde D$ 满足
\[
R(X)+R(X+1)=(2X+3)^{-2},
\]
不可能：最右极点与最左极点分别迫使不相容的端点位置；无极点的有理函数则是多项式，也不可能满足此式。因此秩为 $S$。

**量词范围：这个修复证明对所有 $B>S>0$、所有复数 $z$ 成立。** 它证明至少一个余子式非零，不证明一个预先固定的余子式对全部 $z$ 均非零，更不提供其大小。

### 1.2 精确恒等式：漏掉的 $2\log2\,B^2$ 不依赖有限表

写
\[
P_B=\prod_{i<N}\Pi_i\quad(\text{奇整数}),\quad
F_D=\prod_{r=0}^{D-1}r!,\quad m_A=\det R[A,1{:}S].
\]
Sun 第 7 页 Proposition 3.1 给定的 scalar 是
\[
\widehat q_B=\pm F_Dm_A/P_B.
\tag{1.2}
\]
在假设 $G=a/q$ 下，$qT_m\in\mathbb Z_{(2)}$，因此 $q^Sm_A\in\mathbb Z_{(2)}$。所以真实最小整数化因子 $H_B^{\min}=\operatorname{den}(q^S\widehat q_B)$ 在 2 处没有分母。**这并不消掉 (1.2) 实绝对值中的 $F_D$。**

用 Sun 第 9—12 页 §5 的记号 $m^A_{p^\nu,B}$，设其奇素数预算的形式右端为
\[
\mathcal U_B=\sum_{p\text{ odd},\nu\ge1}
\left(a_{p^\nu,B}-m^A_{p^\nu,B}\right)\log p.
\]
单纯将素因子乘积相消，得到对每个 $B,S,A$ 的精确等式
\[
\boxed{\mathcal U_B+\log|\widehat q_B|
=\log|m_A|+v_2(F_D)\log2
-\sum_{p\text{ odd},\nu\ge1}m^A_{p^\nu,B}\log p.}
\tag{1.3}
\]
这里只要 $m_A\ne0$ 即可；没有近似，没有求极限，也没有有限表。将 $\mathcal U_B$ 援用为 Sun 已证的分母上界时，保留其证明实际使用的 $B\ge20,S\le B/20$ 范围；形式恒等式 (1.3) 本身仍适用于全部 $B>S>0$。由 Legendre 公式
\[
v_2(F_D)=\sum_{r=0}^{2B-1}(r-s_2(r))
=B(2B-1)-\sum_{r=0}^{2B-1}s_2(r)
=2B^2+O(B\log B).
\tag{1.4}
\]
因而未列出的实成本确实是 $(2\log2)B^2+O(B\log B)$。这独立重现 Wachs 第 5 页式 (5)，而非用其有限计算拟合一个系数。Sun 第 18—19 页 Proposition 9.5 / Remark 9.3 没有给出足以核验抵消 (1.4) 的展开。

对于所选奇素数预算，通过该预算证明净量衰减，**充要的剩余实估计**是
\[
\log|m_A|-\sum_{p\text{ odd},\nu\ge1}m^A_{p^\nu,B}\log p
\le -v_2(F_D)\log2-\delta B^2+o(B^2).
\tag{1.5}
\]
本文没有证明 (1.5)。Wachs 的有限余子式大小也不能证明它对所有大 $B$ 为假。

### 1.3 额外可核的 dyadic 公因子，以及合法重归一化的边界

Cauchy–Binet 的每项由一个整数 Pascal minor、$\Pi_iqT_{i+1}\in\mathbb Z_{(2)}$、以及 Cauchy determinant 构成。后者含
\[
2^{S(S-1)}V(I)V(1,\ldots,S)
\]
而其分母为奇数。对任意 $S$ 个不同整数，
\[
\frac{V(I)}{\prod_{r=0}^{S-1}r!}
=\det\bigl[\binom{i_j}{k}\bigr]_{j,\,0\le k<S}\in\mathbb Z.
\]
因此全参数、每个余子式都满足
\[
v_2(q^Sm_A)\ge C_S:=S(S-1)+2v_2\left(\prod_{r=0}^{S-1}r!\right).
\tag{1.6}
\]
同样结论成立于余子式作为 $z$ 的多项式的全部系数（在 $\mathbb Z_{(2)}[z]$ 中）。故可合法改用
\[
\widehat q_B^{\rm red}=2^{-v_2(F_D)-C_S}\widehat q_B.
\]
此时 $q^S\widehat q_B^{\rm red}$ 仍在 2 处整，奇素数分母不变，整数化因子不变。剥去已证明的 dyadic 分子内容是真实可用的优化；所以“漏项”本身不能被升级成“任何修改都不可能成功”。但新剩余条件变为
\[
\log|m_A|-C_S\log2-\sum_{p\text{ odd},\nu\ge1}m^A_{p^\nu,B}\log p\to-\infty,
\]
仍需对同一余子式证明，不能由秩定理推得。

### 1.4 另一个全参数局部层：未应遗漏的外侧素数区间

对奇素数
\[
N<p\le2N+1-2S
\]
有精确层公式 $m^A_{p,B}=-2S$，与行集 $A$ 无关。原因：$p>N$ 使占位碰撞、行阶乘和列阶乘层均为零；当 $i\ge(p-1)/2$ 时，所有奇线性因子位于 $p$ 与 $3p$ 之间且不等于奇倍数 $p$，故对应单点成本为 $-2$；其余成本至少 $-1$。区间上端恰好保证有至少 $S$ 个成本 $-2$ 的点。这证明最小值确为 $-2S$。

若 $S/B\to\rho$，素数定理给该区间对 $m$-和的贡献
\[
-(4\rho-2\rho^2)B^2+o(B^2).
\]
这是 Wachs 第 6 页所定位的外侧层，本文直接用定义重证。它只是一块账本，不能替代全部区间或余子式实估计。

## 2. EMN 最终版到底增加了什么

精确阅读入口：第 17—18 页 Lemma 6.1、Definition 6.2 和式 (6.3)；第 21—24 页 Theorem 7.2.4、Proposition 7.3.1 及其修订后的 motivic 证明；第 27 页 Proposition 8.1.1；第 31 页 Theorem 8.3.1；第 33—37 页极点降阶。

- 二维 Catalan motive 的 period matrix 含 $1,G$ 及 Tate period。矩阵可逆并不推出 $G\notin\mathbb Q$；其行列式本身就不依赖 $G$。
- 最终版实质补充是：不假设旋转作用能直接延伸到原相对 motive，而通过扩大边界轨道、进一步 blow-up 并核对 residue 图，证明相应不变微分形式落入小子对象。第 23—24 页还明确警告，某个自然映射有非零 kernel，不能仅说“由函子性显然交换”。
- 简单极点的 period 系数是限制到 $zw=1$ 后的 Laurent 常数项（第 27 页）。第 31 页给整数多项式次数 $d$ 的显式共同分母上界。它是上界，不是最小分母，也没有证明清分母后趋零；第 31—32 页 Remark 8.3.4 正讨论这个缺口。

因此可推广的是**边界去对数机制、常数项投影和保持边界正则性的降极点**。不能直接推广的是“一个二维 motive 已排除所有数值 period 关系”。下面真正进行全 $M$ 构造。

## 3. 全 $M$ 三角形 period 与统一矩格

固定 $0<\theta<\pi$，写 $c=\cos\theta,s=\sin\theta>0$，令 $T_\theta$ 是顶点
\[
(0,0),\quad(1,0),\quad(c,s)
\]
的正向三角形，$r^2=x^2+y^2$。

### 定理 A：共同几何模型

\[
\boxed{\int_{T_\theta}\frac{dxdy}{1-r^2}=2\Lambda(\theta/2)=\operatorname{Cl}_2(\theta).}
\tag{3.1}
\]
**证明。** 极坐标中 $0\le\phi\le\theta$，径向上界
\[
R(\phi)=\frac{\cos(\theta/2)}{\cos(\phi-\theta/2)}.
\]
径向积分为 $-\frac12\log(1-R^2)$，且
\[
1-R^2=\frac{\sin\phi\sin(\theta-\phi)}{\cos^2(\phi-\theta/2)}.
\]
所以积分为 $\Lambda(\theta)+2\Lambda((\pi-\theta)/2)$。用二倍分布关系即得 (3.1)。端点仅为可积对数奇点。

把标准单纯形 $\Delta=\{u,v\ge0,u+v\le1\}$ 线性映到 $T_\theta$：
\[
x=u+cv,\ y=sv,\quad Q_c(u,v)=u^2+2cuv+v^2.
\]
因此
\[
J_0(c):=\int_\Delta\frac{du\,dv}{1-Q_c}=\frac{\operatorname{Cl}_2(\theta)}s.
\tag{3.2}
\]

### 引理 A1：binomial-row lcm 的独立证明

对 $n\ge0$，
\[
\operatorname{lcm}_{0\le k\le n}\binom nk=\frac{L_{n+1}}{n+1},\qquad L_j=\operatorname{lcm}(1,\ldots,j).
\tag{3.3}
\]
逐素数证明：令 $h=\lfloor\log_p(n+1)\rfloor$，$a=v_p(n+1)$。$n$ 的最低 $a$ 个 $p$ 进制位全是 $p-1$，减去任何 $k\le n$ 时这些位置不能发生借位，其余至多 $h-a$ 次。因此 $v_p\binom nk\le h-a$。选 $k=p^h-1$，恰在第 $a,\ldots,h-1$ 位连续借位，达到 $h-a$（$a=h$ 时两边均零）。这就是右端的赋值。

### 引理 A2：单纯形矩没有阶乘尺度的分母成本

\[
\int_\Delta u^pv^q\,du\,dv=\frac{p!q!}{(p+q+2)!}
=\frac1{(n+1)(n+2)\binom np},\quad n=p+q.
\]
故所有总次数 $n$ 的矩的最小共同分母恰为
\[
(n+2)L_{n+1}.
\tag{3.4}
\]
令 $X=2c$，则
\[
\mu_j(X):=\int_\Delta Q_c^jdu\,dv
=\frac1{(2j+2)!}\sum_{a+b+e=j}
\frac{j!}{a!b!e!}X^b(2a+b)!(2e+b)!.
\tag{3.5}
\]
由 (3.4)
\[
(2j+2)L_{2j+1}\mu_j(X)\in\mathbb Z[X].
\tag{3.6}
\]
特别地，对于全部 $j\le m$，**同一个** $L_{2m+2}^2$ 清掉所有系数。其 2-adic 指数仅为 $2\lfloor\log_2(2m+2)\rfloor$；不能把原积分公式的 $(2j+2)!$ 当成不可避免的实际成本。

例如整数径向 $P(r^2)$，$\deg P=n$，满足
\[
\frac{P(T)}{1-T}=\frac{P(1)}{1-T}-\frac{P(T)-P(1)}{T-1}.
\]
于是
\[
\int_{T_\theta}\frac{P(r^2)}{1-r^2}\frac{dxdy}s
=P(1)J_0(c)+A_P(2c),\qquad L_{2n}^2A_P\in\mathbb Z[X].
\tag{3.7}
\]
若 $P(1)=0$，period 项完全消失；小积分本身并没有逼近目标 period 的作用。

## 4. 非径向推广：共同 period 系数，不引入额外对数

固定 $M\ge3$。设 $F\in\mathbb Z[x,y]$，次数 $d$，在角度 $2\pi/M$ 的旋转及反射 $(x,y)\mapsto(x,-y)$ 下均不变。令
\[
z=x+iy,\ w=x-iy,\qquad
F=\sum_{k,l}\lambda_{kl}z^kw^l.
\]
则 $\lambda_{kl}\in2^{-d}\mathbb Z$，$\lambda_{kl}=\lambda_{lk}$，非零项满足 $M\mid k-l$。定义
\[
b_F=\sum_k\lambda_{kk}\in2^{-d}\mathbb Z.
\]

### 定理 B：全圆分、所有共轭共享同一个系数

存在一个 $A_F(X)\in\mathbb Q[X]$，使对每个 $0<a<M/2$（不必先要求互素），$\theta_a=2\pi a/M$ 均有
\[
\boxed{\frac1{\sin\theta_a}\int_{T_{\theta_a}}
\frac{F\,dxdy}{1-r^2}
=b_F\frac{\operatorname{Cl}_2(\theta_a)}{\sin\theta_a}
+A_F(2\cos\theta_a).}
\tag{4.1}
\]
而且
\[
2^dL_{d+2}^2A_F(X)\in\mathbb Z[X].
\tag{4.2}
\]
这里不声称 $A_F$ 在所有实数 $X$ 上满足同一积分关系；恒等式 (4.1) 使用 $M$ 次旋转不变性。多项式代表可以取模实圆分多项式化简，故不唯一。

**证明的非径向关键。** 对 $k>l$、$m=k-l$，旋转向量场 $V=-y\partial_x+x\partial_y$ 满足 $V(z^kw^l)=imz^kw^l$。若 $T=r^2$，则
\[
\frac{z^kw^l\,dxdy}{1-T}
=d\left[-\frac{z^kw^l\,dT}{2im(1-T)}\right].
\tag{4.3}
\]
先把三角形截为 $T\le1-\varepsilon$：圆弧上的 $dT=0$；两条径向边贡献因 $e^{im\theta_a}=1$ 相消。弦用 $v\in[0,1]$ 参数化，$z=1+(\zeta_a-1)v$，$w=1+(\zeta_a^{-1}-1)v$，并有
\[
1-T=2(1-c_a)v(1-v),\quad
-dT/(1-T)=(1-2v)\,dv/[v(1-v)].
\]
设
\[
f_{kl}(Z,v)=(1+(Z-1)v)^k(1+(Z^{-1}-1)v)^l,
\]
\[
C_{kl}(Z,v)=\frac{f_{kl}(Z,v)-1-v(Z^{k-l}-1)}{v(1-v)}
\in\mathbb Z[Z,Z^{-1},v].
\tag{4.4}
\]
在 $Z=\zeta_a$ 时 $Z^m=1$。弦的两个截点对称，常数 $1$ 的对数积分恰相消。因此
\[
\int_{T_{\theta_a}}\frac{z^kw^l\,dxdy}{1-T}
=\frac1{2im}\int_0^1 C_{kl}(\zeta_a,v)(1-2v)dv.
\tag{4.5}
\]
把 $(k,l)$ 与 $(l,k)$ 配对后除以 $s_a=(\zeta_a-\zeta_a^{-1})/(2i)$，得到
\[
\frac1m\int_0^1
\frac{C_{kl}(Z,v)-C_{kl}(Z^{-1},v)}{Z-Z^{-1}}
(1-2v)dv\Big|_{Z=\zeta_a}.
\tag{4.6}
\]
任何反对称 Laurent 整多项式除以 $Z-Z^{-1}$ 都在 $\mathbb Z[Z+Z^{-1}]$ 中；这是 $ (Z^j-Z^{-j})/(Z-Z^{-1})$ 的整系数 Chebyshev 递推。因此 (4.6) 没有 $1/s_a$ 或顶点单位分母。$v$ 次数至多 $k+l-1\le d-1$，积分分母整除 $L_d$，外部 $m$ 也整除 $L_d$。对角项由 (3.7) 处理。合起来即得 (4.1)—(4.2)。

若 $F$ 的 $z,w$ 系数实际上都在 $h^{-1}\mathbb Z$，可把 (4.2) 中的 $2^d$ 替换为 $h$。此精化在下一节重要。

**核对点。** $M=4,F=x^2y^2$ 时本公式给 $b_F=1/8$、$A_F(0)=-5/48$，与 EMN 第 31 页 Example 8.3.2 一致。该核对只检查归一化；全参数证明是 (4.3)—(4.6)。

## 5. 高极点全 $M$ 族：精确共同系数与有限分母理想

令
\[
H_M(x,y)=\operatorname{Im}(x+iy)^M\in\mathbb Z[x,y],\qquad
F_n=H_M^{2n},\quad d=2Mn,\quad0\le t\le2n.
\]
$F_n$ 是非负、二面体不变齐次多项式，在每个 $M$ 次单位圆顶点消失至少 $2n$ 阶。故下列积分收敛且严格为正：
\[
J_{n,t}(c_a)=\frac1{s_a}\int_{T_{\theta_a}}
\frac{F_n\,dxdy}{(1-r^2)^{t+1}}.
\tag{5.1}
\]

### 5.1 Euler–Stokes 递推及边界项

对齐次 $F$、次数 $d=2m$，取径向向量场 $E=x\partial_x+y\partial_y$。直接微分给
\[
\frac{F\,dxdy}{g^{k+1}}
=\frac1{2k}d\left(\frac{F(xdy-ydx)}{g^k}\right)
-\frac{d+2-2k}{2k}\frac{F\,dxdy}{g^k},\quad g=1-r^2.
\tag{5.2}
\]
$F=F_n,k\le2n$ 时径向边贡献为零，截去顶点的小圆弧贡献趋零；弦上 $xdy-ydx=s_a\,dv$。写 $X_a=2c_a$、$\alpha_a=2-X_a$，则
\[
J_{n,k}(c_a)=\frac{B_{n,k,a}}{2k}-\frac{Mn+1-k}{k}J_{n,k-1}(c_a),
\tag{5.3}
\]
\[
B_{n,k,a}=\alpha_a^{-k}\int_0^1
\frac{F_n(1+(c_a-1)v,s_av)}{v^k(1-v)^k}\,dv.
\tag{5.4}
\]
被积式在去掉 $\alpha_a^{-k}$ 后是多项式；这是完整 $F_n$ 的端点消失，不是把单独发散的 monomial 积分分别处理。

### 5.2 递推分母从 $t!$ 精确降到 $2L_t$

对 $0\le t\le2n\le Mn$，展开 (5.3)：
\[
J_{n,t}=(-1)^t\binom{Mn}{t}J_{n,0}
+\sum_{k=1}^t\gamma_{t,k}B_{n,k,a},
\]
\[
\gamma_{t,k}=\frac{(-1)^{t-k}}{2k}
\frac{\binom{Mn-k}{t-k}}{\binom tk}
=\frac{(-1)^{t-k}\binom{Mn-k}{t-k}}
{2t\binom{t-1}{k-1}}.
\tag{5.5}
\]
由 (3.3)，$2t\operatorname{lcm}_{j}\binom{t-1}{j}=2L_t$。所以
\[
2L_t\gamma_{t,k}\in\mathbb Z
\quad\text{对全部 }k.
\tag{5.6}
\]
这是真正的无限阶消去，不是用有限表猜测 $t!$ 可约掉。

### 定理 C：显式共同系数

令 $K=\mathbb Q(\zeta_M+\zeta_M^{-1})$，$r=[K:\mathbb Q]=\varphi(M)/2$。存在 $A_{n,t,a}\in K$，且互为圆分共轭，使
\[
\boxed{J_{n,t}(c_a)=b_{n,t}J_0(c_a)+A_{n,t,a},}
\]
\[
\boxed{b_{n,t}=(-1)^t\binom{Mn}{t}\binom{2n}{n}/4^n\ne0.}
\tag{5.7}
\]
这是因为 $F_n=(-1)^n(z^M-w^M)^{2n}/4^n$ 的对角系数为 $\binom{2n}{n}/4^n$，然后应用 (5.3)。

### 定理 D：全部共轭、全部有限处的统一清分母理想

置
\[
D_0=4^nL_{2Mn+2}^2,\quad\alpha=2-\zeta_M-\zeta_M^{-1}.
\]
$t=0$ 时 $D_0A_{n,0,a}\in\mathcal O_K$。$t\ge1$ 时同一个代数整数
\[
\boxed{\delta_{n,t}=2L_tD_0\alpha^t}
\tag{5.8}
\]
满足
\[
\delta_{n,t}A_{n,t,a}\in\mathcal O_K\qquad\text{对每个 }(a,M)=1.
\tag{5.9}
\]

**证明。** 简单极点由定理 B 的精化版给出 $D_0$。边界多项式在 $z,w$ 展开中的分母只含 $4^n$；反射不变使其系数落在 $4^{-n}\mathbb Z[\zeta_a+\zeta_a^{-1}]$。除 $v^k(1-v)^k$ 不增加系数分母，积分分母整除 $L_{d-2k+1}$。因此
\[
4^nL_{d+2}\alpha_a^k B_{n,k,a}\in\mathcal O_K.
\]
对互素 $a$，$\alpha_a/\alpha$ 是圆分单位：$(1-\zeta^a)/(1-\zeta)$ 及其逆均由有限几何和给出整性，再乘共轭。故 $\alpha^t/\alpha_a^k\in\mathcal O_K$，$k\le t$。合并 (5.6) 即得 (5.9)。

此外
\[
N_{K/\mathbb Q}(\alpha)=\Phi_M(1)
=\begin{cases}p,&M=p^e,\\1,&M>1\text{ 非素数幂}.\end{cases}
\tag{5.10}
\]
首等号来自 $\alpha=(1-\zeta)(1-\zeta^{-1})$。第二式可由 $\prod_{d\mid M,d>1}\Phi_d(1)=M$ 及对 $M$ 的归纳推出。

因此任何由这些 $A_{n,t,a}$ 以代数整数系数组合的辅助数 $A$ 均满足
\[
\mathfrak d(A)\supseteq\delta_{n,t}\mathcal O_K,\qquad
N\mathfrak d(A)\le(2\cdot4^nL_{2Mn+2}^2L_t)^r\Phi_M(1)^t.
\tag{5.11}
\]
这是**清分母理想的包含与范数上界**，不是最小理想的精确等号。

逐有限素理想 $\mathfrak p\mid p$ 的完整保证为
\[
\max(0,-v_{\mathfrak p}(A))
\le e_{\mathfrak p/p}\bigl(v_p(2\cdot4^n)+2v_p(L_{2Mn+2})+v_p(L_t)\bigr)
+t\,v_{\mathfrak p}(\alpha).
\tag{5.12}
\]
特别地，2 处没有被省略：有 $2n+1+2\lfloor\log_2(2Mn+2)\rfloor+\lfloor\log_2t\rfloor$ 的显式整数成本，若 $M$ 是 2 的幂，还要加入顶点因子 $t\,v_{\mathfrak p}(\alpha)$。$M$ 非素数幂时，几何顶点对所有有限处分母成本为零。

## 6. 与原猜想的同一归一化、多 period 系统和准确停点

记
\[
s_1=\sin(2\pi/M),\quad
u_a=\frac{\zeta^a-\zeta^{-a}}{\zeta-\zeta^{-1}}\in\mathcal O_K,
\quad \xi_a=\frac{\operatorname{Cl}_2(2\pi a/M)}{s_1}.
\]
于是 $\xi_a=\nu_aJ_0(c_a)$。把 (5.7) 乘以 $\nu_a$：
\[
\nu_aJ_{n,t}(c_a)=b_{n,t}\xi_a+\nu_aA_{n,t,a}.
\tag{6.1}
\]
对全部 $a\in I_M$ 联立，period 系数矩阵是 **$b_{n,t}I_r$**，并且 $b_{n,t}\ne0$；所有代数余项同时由同一 $\delta_{n,t}$ 清分母。这不是把各坐标分别乘不同代数数后误称保留有理关系：式 (6.1) 恰使用与仓库相同的共同缩放 $s_1$。

对固定 $q\in\mathbb Z^r$，设
\[
a_{n,t}(q)=-\sum_aq_a\nu_aA_{n,t,a}\in K,\quad
E_{n,t}(q)=\sum_aq_a\nu_aJ_{n,t}(c_a).
\]
则
\[
b_{n,t}\xi_q-a_{n,t}(q)=E_{n,t}(q).
\tag{6.2}
\]
若 $\xi_q=0$，指定嵌入中 $a_{n,t}(q)=-E_{n,t}(q)$。对嵌入 $\sigma_b$，所有代数系数一起变换：$X_a\mapsto X_{ab}$，$\nu_a\mapsto\nu_{ab}/\nu_b$；用 $J_0(X_{ab}/2)$、$J_{n,t}(X_{ab}/2)$ 定义对应解析周期和余项，得到同一公式。不能只控制指定嵌入，忽略其余 $r-1$ 个因子。

### 6.1 一条真实的无限小量族，但现有统一预算不够

$t=0$ 时令 $h_M(x,y)=|H_M(x,y)|$。在每个闭三角形上，$h_M<1$：内部 $r<1$，单位圆仅碰到两个顶点，而这些顶点 $H_M=0$。有限个 $a$ 的并上存在 $0<\eta_M<1$，从而
\[
0<J_{n,0}(c_a)\le\eta_M^{2n}J_0(c_a),
\quad b_{n,0}\sim(\pi n)^{-1/2}.
\tag{6.3}
\]
这是全 $n$ 的指数衰减与明确非零 period 系数。它没有自动变成主猜想证明：

- 对带混合符号的固定 $q$，$E_{n,0}(q)$ 可能相消；各坐标积分正并不证明关系方向的代数数非零。原 Rodrigues 非零引理不能移植到一个新辅助数上。
- 用 (5.11) 的已证上界，$\log D_0=n\log4+4Mn+o(n)$，净指数测试包含
  \[
  2\log\eta_M+r(\log4+4M).
  \]
  这一粗证书不会为负：取 $a=1$、$\phi=\pi/(2M)$ 的弦点给 $\eta_M\ge[\cos(\pi/M)/\cos(\pi/(2M))]^M\ge2^{-M}$，于是该表达式至少 $-2M\log2+r(\log4+4M)>0$。

此结论仅说**这里写出的统一清分母上界不足以闭合**，不是证明真实分母过大，不是证明所有选择都失败，也不是有限扫描的外推。

### 6.2 高极点已经有完整算术接口，但尚无净量证书

$t/n\to\kappa\in[0,2]$ 时 (5.11) 给
\[
\frac1n\log N\mathfrak d(a_{n,t}(q))
\le r(\log4+4M+\kappa)+\kappa\log\Phi_M(1)+o(1).
\]
同时共同系数含 $\binom{Mn}{t}$，其指数为 $M\,\mathcal H(\kappa/M)$；在其余嵌入中必须计入。真实积分由 $H_M^2/(1-r^2)^\kappa$ 的全域极值及端点行为决定。本文未证明能选同一个 $t=t(n)$ 让完整范数净量趋零，也未建立任意 $q$ 的非零性。因此不能将定理 C/D 直接塞入 `BLOCKER.md` 当成已解。

## 7. 全 $M$ 的 motivic 边界分裂引理及其限制

这是 EMN 第 17—18 页边界分裂机制的一个独立全参数形式。令 $A:x^2+y^2=1$ 带圆群结构，$e=(1,0)$，$A[M]$ 为 $M$-torsion 子群。相对上同调正合列为
\[
0\to H^0(A[M])/\mathbb Q\to H^1(A,A[M])\xrightarrow r H^1(A)\to0.
\]
乘法映射给出 pairs 的态射
\[
[M]:(A,A[M])\longrightarrow(A,\{e\}).
\]
因为 $H^1(A,\{e\})\simeq H^1(A)$，且 $[M]^*$ 在 $H^1(A)$ 上是 $M$ 倍，
\[
s=M^{-1}[M]^*:H^1(A)\longrightarrow H^1(A,A[M])
\]
满足 $r\circ s=\mathrm{id}$。在与 EMN 相同的有理系数 motivic 范畴中这些均为几何态射，所以是有理 motivic 分裂；也可分别在 Betti/de Rham realization 直接检查。对包含于 $A[M]$ 的非空边界子集，在该子集的定义域上视为 pair，复合相对限制映射仍给一个分裂；非 Galois 稳定子集不能无说明仍视为 $\mathbb Q$-pair。

这只剥去边界的 weight-0 augmentation 部分。要把它提升为完整二维三角形相对 motive 的 period 子对象，仍需处理边界轨道、blow-up 和 residue kernel；不能省略 EMN 第 23—24 页强调的那一步。更不能从边界分裂推出数值 period pairing 在 $\mathbb Q$ 上单射。本报告定理 B/C 的积分证明绕过该未建立的全 $M$ motivic 提升，因此不依赖它。

## 8. 可复查材料与下一步的验收对象

- [check_structure.py](cyclotomic-geometry-qa/check_structure.py)：自行编写；精确核 binomial-row lcm、矩格以及非径向系数；不执行外来源码
- [exact_checks.json](cyclotomic-geometry-qa/exact_checks.json)：有限回归核验，明确不承担全参数证明
- [quadrature_checks.json](cyclotomic-geometry-qa/quadrature_checks.json)：独立一维极坐标积分核对 $M=3,4,5,7$ 的归一化，误差小于 $10^{-45}$；数值精度不是严格区间证明，也不是主猜想证据
- [一手来源与版本指纹](cyclotomic-geometry-qa/SOURCES.md)：源 PDF 仅链接

真正可继续使用的是 (4.1)、(5.5)—(5.12)、(6.2) 的同一对象接口。若继续此路，验收需同时交付：固定任意关系方向的非零辅助数、同一 $n,t$ 子列的所有实嵌入控制、完整求和后的真实分母理想改进。新增有限表、单独改善某个实上界或单独控制某个素数，都不满足这三个条件。
