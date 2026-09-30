# Lobachevsky：Rodrigues 的素数幂提升、稳定局部展开与精确分母

日期：2026-09-30。已核对远端 `main` 为 #027，提交 `a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f`。

**Milnor 猜想 B 仍未证明。** 本文是继续尝试闭合主证明时得到的局部算术推导，附精确回归。所有“全阶”结论均以正文量词为准；它们不等于全部有限处的高度估计，不构成独立同行审定，也不主张通用二项式同余、字符或群谱工具的文献首创性。

本轮没有写入远端，不修改 MAIN、BLOCKER 或旧冻结结果。具体改变的是：把实际 Rodrigues 权重的固定精度自动性，推进成特定素数幂轨道上的增长精度相容性；证明首层代数系数在所有基阶非零；求出同一轨道上真实分母理想的精确局部指数；继续核对有限平移与保持目标周期的仿射组合。

## 0. 必须先纠正的预算判断

前一次聊天曾从二维报告的一个正三次主项，推断真实净成本有正三次主项并排除相应路线。该推断过强。

前一报告的公式实际上形如“真实局部成本 = 显式正基线 − 非负共同剩余赋值”。三次主项属于基线的加权和，因而给的是上界的一部分，不能直接成为真实成本的下界。即使某一窗口有正贡献，其他素数处的共同分式理想仍可产生负贡献。本文不沿用这一排除结论。

同样，本轮下文将得到一个素数处的分母指数正等式。它不能被误写成原 Rodrigues 路线的全局失败定理。

## 1. 固定原对象

固定偶数 $M=2h\ge4$，$r=\varphi(M)/2$，$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$。记

$$
u_\ell=\frac{\zeta_M^\ell-\zeta_M^{-\ell}}{\zeta_M-\zeta_M^{-1}},\qquad
U_q(\ell)=\sum_{a\in I_M}q_a u_{a\ell},\qquad
I_M=\{a:0<a<h,\ (a,M)=1\},
$$

其中 $q\in\mathbb Z^{I_M}\setminus\{0\}$ 固定，不随阶数改变。代码使用 $1,\vartheta,\ldots,\vartheta^{r-1}$，$\vartheta=\zeta_M+\zeta_M^{-1}$ 的实圆分整基。

对 $n\ge1$，仍使用主稿的同一个构造：

$$
a_{j,n}=\binom{3n}{j}\binom{4n+j}{3n},\quad
P_n(X)=\sum_{j=0}^{3n}a_{j,n}X^j,\quad A_n=P_n(1),
$$

$$
b_n(q)=\frac1{A_n}\sum_{j=0}^{3n}a_{j,n}
\sum_{\ell\le h(n+j)+r}\frac{U_q(\ell)}{\ell^2},\qquad
T_n=4hn+r.
$$

定义索引尾和

$$
W_n(J)=\sum_{\substack{0\le j\le3n\\j\ge J}}a_{j,n}.
$$

约定 $J\le0$ 时为 $A_n$，$J>3n$ 时为零。它与按实际截断下标定义的尾权重满足
$W(n,\ell)=W_n(\lceil(\ell-r)/h\rceil-n)$。

本文的 Galois 操作只用于这些有限代数数，不作用于未知超越周期。后文所有局部等式都不假定周期关系成立。

## 2. 系数多项式的增长精度提升

### 引理 2.1：两个二项式膨胀界

固定奇素数 $p$，$0<b<a$。令
$R(a,b)=\binom{pa}{pb}/\binom ab\in\mathbb Z_p^\times$。则

$$
R(a,b)\equiv1\pmod {p^{v_p(a)+1}},\qquad
R(a,b)\equiv1\pmod {p^{v_p(b)+1}}.
$$

**证明。** 从阶乘中剥离 $p$ 的倍数，有

$$
R(a,b)=\prod_{\substack{1\le i<pb\\p\nmid i}}(1-pa/i).
$$

符号消失，因为单位因子数为 $(p-1)b$，是偶数。每一因子均为 $1\bmod p^{v_p(a)+1}$，得到第一式。

另一种写法是

$$
R(a,b)=\prod_{\substack{1\le i\le pb\\p\nmid i}}
\frac{p(a-b)+i}{i}.
$$

令 $e=v_p(b)$。区间 $1,\ldots,pb$ 的单位剩余类模 $p^{e+1}$ 恰好重复整数次；平移 $p(a-b)$ 置换这些单位剩余类。分子分母乘积相同模 $p^{e+1}$，得到第二式。边界 $b=0,a$ 时比值为一，另行直接处理。证毕。

### 定理 2.2：逐系数的素数幂提升

对每个奇素数 $p$ 和每个 $n\ge1$，有

$$
\boxed{P_{pn}(X)\equiv P_n(X^p)\pmod {p^{v_p(n)+1}}.}
\tag{2.1}
$$

**证明。** 若 $p\nmid j$，由
$\binom{3pn}{j}=(3pn/j)\binom{3pn-1}{j-1}$，该系数被 $p^{v_p(n)+1}$ 整除。

若 $j=pi$，对 $\binom{3pn}{pi}$ 使用引理的上参数估计，对 $\binom{(4n+i)p}{3np}$ 使用下参数估计。二者分别同余于 $\binom{3n}{i}$、$\binom{4n+i}{3n}$，精度均至少为 $p^{v_p(n)+1}$。相乘得结论。证毕。

因此

$$
W_{pn}(J)\equiv W_n(\lceil J/p\rceil)\pmod {p^{v_p(n)+1}}.
\tag{2.2}
$$

更一般地，$s>t\ge0$ 时，反复应用 (2.2) 得

$$
W_{kp^s}(J)\equiv W_{kp^t}(\lceil J/p^{s-t}\rceil)
\pmod {p^{t+v_p(k)+1}}.
\tag{2.3}
$$

取 $J=0$ 可知 $A_{kp^s}$ 在 $\mathbb Z_p$ 中收敛，且
$A_\infty-A_{kp^s}\in p^{s+v_p(k)+1}\mathbb Z_p$。

### 命题 2.3：完整的第一提升层

记

$$
c_{i,n}=(3n-i)a_{i,n},\qquad
q_p(2)=\frac{2^{p-1}-1}{p}\bmod p,
$$

$$
H_p(b)=\sum_{v=\max(1,b)}^{p-1}\frac{(-1)^{v-1}}v\bmod p,
\qquad 0\le b<p.
$$

若 $J=ap+b$、$0\le b<p$，则在有效尾和范围内

$$
\boxed{
W_{pn}(J)\equiv W_n(a+1_{b>0})+
 p\left(c_{a,n}H_p(b)+2q_p(2)\sum_{i>a}c_{i,n}\right)
\pmod {p^2}.}
\tag{2.4}
$$

**证明。** 对奇素数，完整单位块满足
$\prod_{v=1}^{p-1}(jp+v)\equiv(p-1)!\pmod {p^2}$，因为
$\sum_{v=1}^{p-1}v^{-1}\equiv0\pmod p$。剥离阶乘的单位块即得
$\binom{pa}{pb}\equiv\binom ab\pmod {p^2}$，故
$a_{ip,pn}\equiv a_{i,n}\pmod {p^2}$。

对 $1\le v<p$，先把第一个二项式提出因子 $3pn/(ip+v)$，再利用
$(1+X)^{pa+b}\equiv(1+X^p)^a(1+X)^b\pmod p$ 比较其余系数，得到

$$
a_{ip+v,pn}\equiv p(3n-i)a_{i,n}\frac{(-1)^{v-1}}v\pmod {p^2}.
$$

另外，$\sum_{v=1}^{p-1}\binom pv=2^p-2$，两侧除以 $p$ 后模 $p$ 化简，给出 $H_p(0)=2q_p(2)$。把尾和分成首个不完整块和其后的完整块即可。证毕。

特别地

$$
A_{pn}\equiv A_n+2p q_p(2)\sum_i(3n-i)a_{i,n}\pmod {p^2}.
\tag{2.5}
$$

$n=1$ 时 $P_1=4+30X+60X^2+35X^3$，所以

$$
A_p\equiv129+264p q_p(2)\pmod {p^2}.
$$

不能把它简化成一般不成立的 $A_p\equiv A_1\pmod {p^2}$。

## 3. 完整局部整分子的稳定展开

固定 $k\ge1$ 和奇素数 $p>4hk+r$。对 $s\ge1$ 令

$$
n_s=kp^s,\quad B_s=p^{2s}A_{kp^s}b_{kp^s}(q)
\in\mathcal O_K\otimes\mathbb Z_p.
$$

上述素数条件保证 $\lfloor\log_pT_{n_s}\rfloor=s$。令 $\sigma_p$ 为 $\vartheta\mapsto\zeta_M^p+\zeta_M^{-p}$ 的自同构。由于 $p$ 与 $M$ 互素，$u_{p^s}$ 为实圆分单位。定义扭转后的整元

$$
Y_s=\sigma_p^{-s}(B_s/u_{p^s}).
$$

### 定理 3.1：稳定模 $p^\alpha$ 展开及增长精度相容性

固定 $\alpha\ge1$，令 $t=\alpha-1$、$d_*=\lfloor(\alpha-1)/2\rfloor$。则对**所有 $s\ge\alpha$**，有

$$
\boxed{Y_s\equiv R_{k,p,\alpha}(q)\pmod {p^\alpha},}
\tag{3.1}
$$

其中右端不依赖 $s$，显式为

$$
R_{k,p,\alpha}(q)=
\sum_{d=0}^{d_*}p^{2d}
\sum_{\substack{1\le\ell\le4hk p^d\\p\nmid\ell}}
\frac{U_q(\ell p^{-d})}{\ell^2}
W_{kp^t}\left(\left\lceil\frac{\ell p^{t-d}}h\right\rceil-kp^t\right)
\pmod {p^\alpha}.
\tag{3.2}
$$

$U_q$ 中的 $p^{-d}$ 指模 $M$ 的逆元；$\ell^{-2}$ 则指模 $p^\alpha$ 的单位逆元。这两个含义不能混淆。

**证明。** 将原完整有限和的指标写成 $\ell p^{s-d}$，$p\nmid\ell$。乘以 $p^{2s}$ 后，$2d\ge\alpha$ 的项消失。由于 $s\ge\alpha$，保留下来的层满足 $s-d\ge1$；由 $p>r$，其截断恰为 $\ell\le4hk p^d$。

相应索引尾和的下界是
$J_s=\lceil(\ell p^{s-d}-r)/h\rceil-kp^s$。利用定理 2.2 将阶数降到 $kp^t$，可保持模 $p^{t+1}=p^\alpha$ 的精度。嵌套上取整满足

$$
\left\lceil J_s/p^{s-t}\right\rceil
=\left\lceil\ell p^{t-d}/h\right\rceil-kp^t.
$$

这里 $0<r/p^{s-t}<1$，而 $\ell p^{t-d}$ 是整数，所以删去这一小量不改变最后的上取整。

最后，实际有限代数系数满足
$U_q(\ell p^{s-d})=u_{p^s}\sigma_p^s(U_q(\ell p^{-d}))$。
代入 $Y_s$ 的定义即得 (3.2)。证毕。

同一实际序列给出的剩余类自动相容。因此存在 $Y_\infty\in\mathcal O_K\otimes\mathbb Z_p$，且

$$
Y_\infty-Y_s\in p^s(\mathcal O_K\otimes\mathbb Z_p).
\tag{3.3}
$$

这是指定轨道上的增长精度收敛，不只是“每个固定精度存在一个自动机”。其适用范围仍是 $n=kp^s$、$p>4hk+r$；没有统一控制任意 $n$ 和全部移动素数。

### 首层系数

定义有限代数数

$$
C_k^{(0)}(q)=\sum_{j=0}^{3k}a_{j,k}
\sum_{\ell\le h(k+j)}\frac{U_q(\ell)}{\ell^2}.
\tag{3.4}
$$

注意其截断没有 $+r$；不能把它误写成 $A_kb_k(q)$。取 $\alpha=1$，交换有限求和顺序即得

$$
Y_s\equiv C_k^{(0)}(q)\pmod p\qquad(s\ge1).
\tag{3.5}
$$

下一节证明这一代数数对所有基阶都非零，免去逐例假设。

## 4. 每个分母、每个基阶的有限代数非退化

### 定理 4.1

对每个偶分母 $M\ge4$、每个 $k\ge1$ 和每个非零 $q\in\mathbb Q^{I_M}$，都有

$$
\boxed{C_k^{(0)}(q)\ne0.}
\tag{4.1}
$$

这只断言一个有限代数逼近族构成 $K$ 的有理基，不断言目标实周期数族有理线性无关。

**证明。** 置
$F_L(a)=\sum_{\ell\le ML/2}\sin(2\pi a\ell/M)/\ell^2$，并考虑

$$
H_{ab}=\sum_{j=0}^{3k}a_{j,k}F_{k+j}(ab),\qquad a,b\in I_M.
$$

先证明该实矩阵可逆。取模 $M$ 的任意奇字符 $\chi$，由导子 $f\mid M$ 的本原奇字符 $\chi^*$ 诱导；必有 $f\ge3$。写 $M=fv$，令 $S$ 是整除 $M$ 而不整除 $f$ 的素数集合，$D_S=\prod_{\ell\in S}\ell$。

对 $\gcd(a,M)=1$ 的限制作有限容斥，并先对模 $f$ 的重复周期求和，得到

$$
\sum_{a\in(\mathbb Z/M)^\times}\chi(a)e^{2\pi ia n/M}
=\tau(\chi^*)\sum_{d\mid D_S}\mu(d)\chi^*(d)\frac vd
 1_{v/d\mid n}\overline{\chi^*}(nd/v).
\tag{4.2}
$$

其推导不要求字符本身模 $M$ 本原。这里的本原 Gauss 和非零且模长为 $\sqrt f$：非单位 Fourier 下标的和由本原性消失，单位下标的和是 Gauss 和乘字符值，最后用有限 Fourier 的 Parseval 恒等式得到模长。字符正交性和基本定义见来源 [D2]。

由 $\chi(-1)=-1$，$F_L$ 的字符变换等于 $-i\tau(\chi^*)B_L$，其中

$$
B_L=\frac1v\sum_{d\mid D_S}\mu(d)\chi^*(d)d
\sum_{n\le\lfloor fdL/2\rfloor}\frac{\overline{\chi^*}(n)}{n^2}.
$$

其极限为

$$
B_\infty=\frac1v\prod_{\ell\in S}(1-\ell\chi^*(\ell))
L(2,\overline{\chi^*}).
\tag{4.3}
$$

绝对收敛的 Euler 乘积给
$|L(2,\overline{\chi^*})|\ge1/\zeta(2)>3/5$。最后一个严格不等式可直接用
$\zeta(2)<\sum_{n=1}^{5}n^{-2}+1/5<5/3$ 验证。Euler 乘积及其非零性见来源 [D1]。

令 $E_S=\prod_{\ell\in S}(\ell-1)$。则 $|B_\infty|>(3/5)E_S/v$，且 $2^{|S|}/E_S\le2$。利用 $\sum_{n>N}n^{-2}\le1/N$ 和
$\lfloor fdL/2\rfloor\ge(fdL-1)/2\ge fd(L-1/3)/2$，得到

$$
\frac{|B_L-B_\infty|}{|B_\infty|}
\le\frac{20}{9(L-1/3)}.
\tag{4.4}
$$

对正权重 $a_{j,k}/A_k$ 求平均，令
$\overline B_k=A_k^{-1}\sum_j a_{j,k}B_{k+j}$。关键是该平均始终落在不含零的同一圆盘中：

$$
\frac{|\overline B_k-B_\infty|}{|B_\infty|}
\le\frac{20}{9A_k}\sum_j\frac{a_{j,k}}{k+j-1/3}
\le\frac{1370}{1419}<1.
\tag{4.5}
$$

最后一个统一常数分三种情况直接检验。$k=1$ 时权重为 $(4,30,60,35)$，平均倒数为 $411/946$，乘 $20/9$ 恰为 $1370/1419$。$k=2$ 时 $a_{0,2}=28$、$a_{1,2}=504$，故 $a_{0,2}/A_2\le1/19$；把 $j=0$ 的倒数界取 $3/5$，其余取 $3/8$，得到上界 $49/57$。$k\ge3$ 时直接得到上界 $5/6$。后二者均小于 $1370/1419$。

因此每个奇字符对应的加权 Fourier 系数都非零。群矩阵 $F(ab)$ 在字符基中将 $\chi$ 映到 $\overline\chi$ 乘该非零系数，故在奇函数子空间可逆；限制到半群代表 $I_M$ 后正是 $2H$，从而 $H$ 可逆。

现在若有限代数数 $C_k^{(0)}(q)=0$，对它合法施加所有 $\sigma_b\in\operatorname{Gal}(K/\mathbb Q)$。由
$\sigma_b u_{a\ell}=u_{ab\ell}/u_b$，乘掉非零行因子即可得到 $Hq=0$。这迫使 $q=0$，矛盾。证毕。

证明还给出一个保守的有限矩阵奇异值下界

$$
\sigma_{\min}(H)\ge\frac{A_k}{20M}.
$$

由 (4.5)、$|\tau|=\sqrt f$、$f\ge3$ 和从全群到半群的因子二即可得到。**这个矩阵下界不排除极限矩阵的某个指定实行具有有理关系。** 本轮未将它用于非法的周期 Galois 传播。

## 5. 素数幂轨道的真实分母等式

### 定理 5.1：固定方向之外仅有有限坏素数

固定 $M$ 和非零整数 $q$。令

$$
D_M=\operatorname{lcm}(1,\ldots,4h),\qquad
Z_q=D_M^2C_1^{(0)}(q)\in\mathcal O_K\setminus\{0\}.
$$

对每个素数 $p>4h+r$，若 $p\nmid129\,|N_{K/\mathbb Q}Z_q|$，则对**所有 $s\ge1$**，有

$$
\boxed{v_pN\mathfrak d(b_{p^s}(q))=2rs.}
\tag{5.1}
$$

**证明。** 定理 4.1 保证 $Z_q\ne0$，所以所排除的素数确实有限。因为 $p>4h$，$D_M$ 为 $p$ 单位；范数非零模 $p$ 保证 $C_1^{(0)}$ 在每个 $p$ 上方素理想均为单位。由 (3.5) 及扭转中的圆分单位，$B_s$ 在每个分支也为单位。又 $A_{p^s}\equiv A_1=129\pmod p$，因此
$b_{p^s}=B_s/(p^{2s}A_{p^s})$ 在每个分支赋值恰为 $-2s$。$p$ 非分歧，各分支剩余次数和为 $r$，得到理想范数指数 $2rs$。证毕。

坏素数的总对数权重也可显式控制。由 $|\sigma U_q(\ell)|\le MQ/4$、$\sum\ell^{-2}<2$，有
$|\sigma C_1^{(0)}|<129MQ/2$。因此

$$
\sum_{\substack{p>4h+r\\p\mid129|NZ_q|}}\log p
\le(r+1)\log129+2r\log D_M+r\log(MQ/2),\qquad Q=\sum_a|q_a|.
\tag{5.2}
$$

对一般固定 $k$，用 $C_k^{(0)}$ 替换首层系数即可得到对应结论。如果仅假定 $C_k^{(0)}$ 在所有 $p$ 分支为单位，而允许归一化含 $p$，则精确地

$$
v_pN\mathfrak d(b_{kp^s})=r(2s+v_pA_{kp^s}).
\tag{5.3}
$$

### 两个实际例子

取 $M=8,q=(1,-2)$。首层有限代数数为

$$
C_1^{(0)}=-\frac{55749267712}{405810405}+\frac{9308}{105}\sqrt2.
$$

在 $p=19$，它同余于 $14+15\sqrt2$，范数同余于 $12\ne0$，且 $129\equiv15\pmod {19}$。所以

$$
v_{19}N\mathfrak d(b_{19^s}(1,-2))=4s\quad(s\ge1).
$$

在 $p=43$，归一化并非单位。由 $q_{43}(2)=25$ 及 (2.5)，
$A_{43}\equiv1032=43\cdot24\pmod {43^2}$。定理 2.2 保证 $A_{43^s}$ 对所有 $s\ge1$ 都有同样的模 $43^2$ 剩余类。首层系数模 $43$ 为 $36+35\sqrt2$，其范数为 $7\bmod43$。故

$$
v_{43}N\mathfrak d(b_{43^s}(1,-2))=4s+2\quad(s\ge1).
$$

这些是沿无限轨道的等式；其依据是上述证明，有限算例用于检查实现。

## 6. 继续尝试有限平移与仿射消去

固定 $k\ge1$ 和有限个非负整数平移 $c\in C$，令 $c_*=\max C$。取足够大的奇素数，例如

$$
p>4h(k+c_*)+r+7c_*.
$$

再要求 $p\nmid A_k\prod_{c\in C}A_c$，以及 $C_k^{(0)}(q)$ 在每个 $p$ 分支为单位。这里约定 $P_0=A_0=1$。对固定 $M,k,q,C$，所有这些要求只删除有限多个素数。

### 定理 6.1：固定平移保留同一个首层极点

对每个 $s\ge1$ 和每个 $c\in C$，

$$
\boxed{
p^{2s}b_{kp^s+c}(q)
\equiv u_{p^s}\sigma_p^s(C_k^{(0)}(q)/A_k)\pmod p.
}
\tag{6.1}
$$

右侧不依赖 $c$，且在每个分支为单位。

**证明。** 由基本二项式数字分离，同余 $P_{kp^s+c}(X)\equiv P_k(X^{p^s})P_c(X)\pmod p$ 成立。具体地，只有 $j=ip^s+v$、$0\le v\le3c$ 的系数可能存活，并且
$a_{ip^s+v,kp^s+c}\equiv a_{i,k}a_{v,c}\pmod p$；$p>7c$ 排除了低位进位。

乘以 $p^{2s}$ 后，只有实际求和下标为 $\ell p^s$ 的层存活。其截断条件为
$\ell p^s\le h(k+i)p^s+h(c+v)+r$。由 $h(c+v)+r<p^s$，这等价于 $\ell\le h(k+i)$。因此完整整分子的首层是
$A_c u_{p^s}\sigma_p^s(C_k^{(0)})$，而归一化同余于 $A_kA_c$；约去单位 $A_c$ 即得。证毕。

### 推论 6.2：保持目标周期的有限仿射组合不能消去这一局部极点

若有理系数 $\lambda_{c,s}$ 在该素数处整，且 $\sum_c\lambda_{c,s}=1$，则

$$
\widetilde b_s=\sum_c\lambda_{c,s}b_{kp^s+c}(q)
\quad\Longrightarrow\quad
v_pN\mathfrak d(\widetilde b_s)=2rs.
\tag{6.2}
$$

只须把 (6.1) 相加。系数允许依赖 $s$，但必须保持 $p$-整性和总和一。系数总和为零的差分会连目标周期一起消去，不能直接作为原目标的逼近。本文没有排除具有 $p$ 极点的系数、随阶增长的平移或不同辅助对象。

## 7. 为什么上述结果仍没有完成主猜想

这里必须保留量级和量词。

在 $n=p^s$ 上，定理 5.1 只确定一个素数处的贡献
$2rs\log p=2r\log n$。它是 $O_M(\log n)$，而原解析误差带来的收益是 $n\log4096+O_M(\log n)$。**一个对数级的局部成本不妨碍全局净量趋零，因而本轮没有证明素数幂轨道的全部范数证书必然失败。**

反过来，局部整分子模高素数幂稳定也没有给其余素数处的上界。在不同 $p$ 上构造出来的 $n=p^s$ 是不同的阶数，不能把它们的局部结论相加成同一个 $b_n$ 的全局结论。

准确的原目标仍是：在每个固定可能关系方向下，为同一个 $b_n(q)$、同一无限子列证明

$$
N\mathfrak d(b_n(q))\,Q^r\Delta_{M,n}
(M/2+\Delta_{M,n})^{r-1}\longrightarrow0.
$$

本轮没有得到这个极限，没有得到主猜想的否定，也没有给出原构造所有子列的失败证明。固定平移的推论同样只限制其指出的局部消去机制。

## 8. 实际精确验证与复用

环境：Python 3.13.5、SymPy 1.14.0，随机种子 20260930。全部同余、代数数、分母理想和阈值检查使用精确整数或有理算术；没有用浮点残差承担证明。

| 检查 | 本轮完成范围 |
|---|---|
| 增长精度系数同余 | 60 个配置，18,264 个系数；另有 36,528 个模权重剩余类与直接整数权重对拍 |
| 模 $p^2$ 尾和提升 | 1,055 个尾和阈值；另有 240 个独立二项式系数 oracle |
| 完整整分子的稳定展开 | 12 个配置；精度至 $p^3$，轨道指数至 4；实际阶数最高 17,956，完整截断最高 287,298 |
| 独立完整有理和及 Smith 范数 | 9 个配置，包含归一化含素因子的 $p=43$ |
| 首层代数非退化 | 14 个偶分母、基阶 1、2、4，共 42 个有理系数矩阵行列式非零；最高数域次数 8 |
| 固定平移与仿射组合 | 7 个配置中的 21 个完整平移和、21 个有理仿射组合 |
| 群谱证明的有理常数 | $411/946,1370/1419,49/57,5/6$ 逐项精确核验 |

`stable_jet` 使用降阶后的有限表达式；`full_scaled_oracle` 则重新遍历原完整截断，并未调用稳定公式。完整有理和的独立对照另用既有 `rodrigues_exact` 和整基 Smith 分母实现。二项式权重递推还与直接 `math.comb` 核对。

这不是新增的全局主判据扫描：本轮没有计算新的完整净证书并声称其小于 1。先前 30 个或 14 个失败净证书也没有被算作本轮新增测试。

## 9. 来源和交付

直接复用文件来自本对话上传的上一研究包，保持原字节：

- `2026-09-30-arithmetic-integration/algorithms.py`：完整 Rodrigues 有理 oracle、模素数幂权重、整基操作。
- `2026-09-30-pascal-mellin/core.py`：实圆分域与真实分母理想的 Smith 计算。
- `2026-09-30-pascal-mellin/verify_mellin.py`：原部分和函数。

新代码为 `prime_power_lift/lift.py`、`prime_power_lift/verify.py`。冻结结果为 `prime_power_lift/results.json`，源码与报告的 SHA-256 见包内清单。通过复制到独立目录并重跑验证器检查结果，具体记录见 `reproduction_check.json`。

外部基础输入：

[D1] NIST DLMF §25.15(i)，公式 25.15.1、25.15.2、25.15.6。网址：`https://dlmf.nist.gov/25.15`。本轮实际核对 Dirichlet L 级数、Euler 乘积、右半平面非零性及 Gauss 和定义；未将更深的点值无关性定理作为输入。

[D2] NIST DLMF §27.8，字符定义、正交关系 27.8.6、本原与诱导字符。网址：`https://dlmf.nist.gov/27.8`。本轮实际核对这些基础定义和关系，正文展开用于有限矩阵的专门推导。

此前 Rowland–Yassawi 的固定精度 Cartier 理论是出发背景；本轮的增长精度同余和稳定公式使用第 2—3 节给出的初等证明，不把背景论文冒称为已提供本对象的全局高度界。

仓库读取入口为 `proof/MAIN.md`、前序报告与 #027 的分支元数据。本文保持原主证明的未证状态。所有本轮内容在本地交付，不冒充已经产生新远端提交。
