# Rodrigues 主线独立审计：实际截断的每阶有理同构

日期：2026-10-18。冻结仓库提交：`c1415b65b05e3f5e670587fd0ad5226419b377ad`。

## 1. 审计范围与结论

已逐项阅读 `proof/MAIN.md`、`proof/lemmas/01-rational-reduction.md`、`02-algebraic-approximation.md`、`03-rodrigues-family.md`、`04-integer-criterion.md`、`05-denominator-ideal.md`、`06-sharp-rodrigues-certificate.md`，以及 2026-09-26 Rodrigues 原报告与 2026-09-30 独立解析报告。未发现其奇偶约化、有限和定义、完整余项恒等式、固定参数渐近、4096 指数、有理证书及真实分母理想范数步骤的致命错误。

原引理 3 的余项首项对任意固定非零有理方向成立，因此单凭已有材料已经可以推出每个固定方向的辅助数无条件最终非零。下面进一步证明：原构造在每一阶、对所有非零有理方向同时非零。该结果直接作用于实际含 `+r` 的完整和。

证明采用仓库 `experiments/results/2026-09-30-prime-power-lift/prime_power_lift/REPORT_ZH.md` 定理 4.1 的奇字符方法。原文只为去掉 `+r` 的首层数证明非退化；这里保留实际截断，并说明为何非负截断平移不改变任何统一尾界。因此这是原方法对主证明实际对象的严格推广，未主张字符工具的原创性，也未证明 Milnor 猜想或分母预算。

## 2. 定理：所有阶数与所有非负截断平移

固定偶数 $M=2h\ge4$，令 $r=\varphi(M)/2$、$I_M=\{1\le a<h:(a,M)=1\}$、$\zeta=e^{2\pi i/M}$、$K=\mathbb Q(\zeta+\zeta^{-1})$。对任意整数 $m\ge1$ 与 $c\ge0$，定义

$$
a_{j,m}=\binom{3m}{j}\binom{4m+j}{3m},\quad
A_m=\sum_{j=0}^{3m}a_{j,m},\quad
\lambda_{j,m}=a_{j,m}/A_m,
$$

以及 $u_k=(\zeta^k-\zeta^{-k})/(\zeta-\zeta^{-1})$ 和有限代数数

$$
\beta_{m,c}(a)=\sum_{j=0}^{3m}\lambda_{j,m}
\sum_{1\le k\le h(m+j)+c}\frac{u_{ak}}{k^2}.
$$

**定理。** 数族 $(\beta_{m,c}(a))_{a\in I_M}$ 是 $K$ 的一组有理基。等价地，对每个 $m\ge1$、每个 $c\ge0$，映射

$$
\mathbb Q^{I_M}\longrightarrow K,\qquad
q\longmapsto\sum_aq_a\beta_{m,c}(a)
$$

为同构。取 $c=r$，这正是主证明的实际 $q\mapsto b_m(q)$。

若 $G_{m,c}=(\sigma_b\beta_{m,c}(a))_{b,a\in I_M}$ 是全部实嵌入组成的矩阵，则还具有统一下界

$$
\sigma_{\min}(G_{m,c})>\frac1{20M}.
$$

这里量词同时覆盖所有偶数 $M\ge4$、所有阶数 $m\ge1$ 与所有非负截断平移 $c$；不存在依赖未知周期关系的前提。

## 3. 有限字符变换

令 $G=(\mathbb Z/M\mathbb Z)^\times$。对正整数 $L$，定义其上的实奇函数

$$
F_{L,c}(a)=\sum_{k\le hL+c}\frac{\sin(2\pi ak/M)}{k^2},\qquad
F_{m,c}(a)=\sum_{j=0}^{3m}\lambda_{j,m}F_{m+j,c}(a).
$$

任取奇字符 $\chi$，即 $\chi(-1)=-1$。它由导子 $f\mid M$ 的本原奇字符 $\chi^*$ 诱导，故 $f\ge3$。写 $M=fv$，并令 $S$ 为所有整除 $M$ 而不整除 $f$ 的素数集合，$D_S=\prod_{p\in S}p$，$E_S=\prod_{p\in S}(p-1)$；空积均为一。

记 $\tau(\chi^*)=\sum_{a\bmod f}\chi^*(a)e^{2\pi ia/f}$。有限容斥与模 $f$ 的重复周期分组给出

$$
\sum_{a\in G}\chi(a)e^{2\pi iak/M}
=\tau(\chi^*)\sum_{d\mid D_S}\mu(d)\chi^*(d)\frac vd
1_{v/d\mid k}\overline{\chi^*}(kd/v).
\tag{1}
$$

具体而言，先将 $1_{(a,M)=1}\chi^*(a)$ 对额外素数集 $S$ 容斥，令 $a=db$；因为 $d\mid D_S$ 与 $f$ 互素且 $d\mid v$，可提出 $\chi^*(d)$。剩下模 $M/d=fv/d$ 的和，按模 $f$ 分组后，内层几何和仅在 $v/d\mid k$ 时保留；随后使用本原 Gauss 和公式即得 (1)。这避免了将一般模 $M$ 字符误当本原字符。

本原 Gauss 和公式在全部整数下标上成立：若 $(n,f)=1$，代换给出 $\sum_a\chi^*(a)e^{2\pi ian/f}=\overline{\chi^*}(n)\tau$；若 $(n,f)>1$，本原性保证存在一个保持该加性字符不变、但字符值不为一的单位乘子，因此该和为零。有限 Fourier 的 Parseval 等式遂给 $|\tau|=\sqrt f$。

由于 $\chi$ 为奇字符，正弦的字符变换是上述指数变换乘以 $-i$。因此

$$
\sum_{a\in G}\chi(a)F_{L,c}(a)
=-i\tau(\chi^*)B_{L,c},
$$

其中

$$
B_{L,c}=\frac1v\sum_{d\mid D_S}\mu(d)\chi^*(d)d
\sum_{n\le N_d(L,c)}\frac{\overline{\chi^*}(n)}{n^2},\qquad
N_d(L,c)=\left\lfloor\frac{fdL}{2}+\frac{cd}{v}\right\rfloor.
\tag{2}
$$

**实际截断的关键点就在 (2)：** 主证明的 `+r` 对应 $c=r$，字符变换的截止只增加 $rd/v\ge0$，不减小任何 $N_d$。

## 4. 所有奇字符共享一个不含零的误差圆盘

由绝对收敛，(2) 的极限为

$$
B_\infty=\frac1v\prod_{p\in S}(1-p\chi^*(p))L(2,\overline{\chi^*}).
\tag{3}
$$

每个因子 $1-p\chi^*(p)$ 的模至少为 $p-1>0$。绝对收敛的 Euler 乘积给

$$
|L(2,\overline{\chi^*})|\ge\prod_p(1+p^{-2})^{-1}>\zeta(2)^{-1}>3/5.
$$

最后一个常数可直接从 $\zeta(2)<\sum_{n=1}^5n^{-2}+1/5<5/3$ 得到。因此 $|B_\infty|>(3/5)E_S/v$。

对 $c\ge0$，因 $fdL$ 为整数且 $fd\ge3$，有

$$
N_d(L,c)\ge\left\lfloor fdL/2\right\rfloor
\ge(fdL-1)/2\ge fd(L-1/3)/2>0.
$$

使用 $\sum_{n>N}n^{-2}\le1/N$，得到

$$
|B_{L,c}-B_\infty|
\le\frac1v\sum_{d\mid D_S}\frac d{N_d(L,c)}
\le\frac{2\,2^{|S|}}{vf(L-1/3)}.
$$

又 $2^{|S|}/E_S=\prod_{p\in S}2/(p-1)\le2$：只有 $p=2$ 的因子可超过一，$p=3$ 的因子等于一，其余均小于一。结合 $f\ge3$，可得统一相对尾界

$$
\frac{|B_{L,c}-B_\infty|}{|B_\infty|}
\le\frac{20}{9(L-1/3)}.
\tag{4}
$$

令 $\overline B_{m,c}=\sum_j\lambda_{j,m}B_{m+j,c}$。权重均正且和为一，所以

$$
\frac{|\overline B_{m,c}-B_\infty|}{|B_\infty|}
\le\frac{20}{9A_m}\sum_{j=0}^{3m}\frac{a_{j,m}}{m+j-1/3}
\le\frac{1370}{1419}<1.
\tag{5}
$$

最后一步的全部阶数证明如下。$m=1$ 时，权重为 $(4,30,60,35)$，$A_1=129$，加权倒数精确等于 $411/946$；乘 $20/9$ 得 $1370/1419$。$m=2$ 时，$a_{0,2}=28$、$a_{1,2}=504$，故 $a_{0,2}/A_2\le1/19$；$j=0$ 的倒数是 $3/5$，其余不超过 $3/8$，得到相对尾界至多 $49/57$。$m\ge3$ 时直接由最小分母得到 $20/[9(m-1/3)]\le5/6$。后两个界均小于 $1370/1419$。

从而 $\overline B_{m,c}\ne0$，并且

$$
|\overline B_{m,c}|\ge\frac{49}{1419}|B_\infty|.
\tag{6}
$$

以上比较的是同一字符的一系列截断值与同一非零极限；正权重平均始终留在不含零的同一个圆盘内，不需要假定复数截断值本身同号。

## 5. 从奇群矩阵回到真实数域中的有理基

置 $H_{m,c}=(F_{m,c}(ab))_{a,b\in I_M}$。在全群奇函数空间上，矩阵 $T=(F_{m,c}(ab))_{a,b\in G}$ 将字符 $\chi$ 映为 $\overline\chi$ 乘以非零系数 $-i\tau(\chi^*)\overline B_{m,c}$。字符构成正交基，故 $T$ 在奇函数空间可逆。

将半群代表上的向量延为全群奇函数，$a$ 与 $-a$ 的两项相加给出因子二。因此上述限制在半群代表基中就是 $2H_{m,c}$，所以 $H_{m,c}$ 可逆。

同时，$\sigma_b$ 由 $\zeta\mapsto\zeta^b$ 诱导，且

$$
\sigma_b(\beta_{m,c}(a))
=\frac{F_{m,c}(ab)}{\sin(2\pi b/M)}.
$$

这里分母非零，且 $b\in I_M$ 时为正。故 $G_{m,c}$ 是 $H_{m,c}$ 乘以非零行对角矩阵，仍可逆。

若 $\sum_aq_a\beta_{m,c}(a)=0$ 且 $q_a\in\mathbb Q$，可对这个有限代数恒等式合法施加全部实嵌入，得到 $G_{m,c}q=0$。矩阵可逆强迫 $q=0$。由于该数族有 $r=[K:\mathbb Q]$ 个元素，它构成有理基。证毕。

**统一最小奇异值。** 由字符基中的精确尺度与半群因子二，(6) 给

$$
\sigma_{\min}(H_{m,c})
\ge\frac12\sqrt f\frac{49}{1419}|B_\infty|
>\frac{49}{4730}\frac{\sqrt fE_S}{v}
\ge\frac{49\,3\sqrt3}{4730M}>\frac1{20M}.
$$

这个式子应理解为对每个奇字符先作下界再取最小值。最后使用 $E_S\ge1$、$f\ge3$、$v=M/f$。将 $H$ 变成 $G$ 的行乘子为 $1/\sin(2\pi b/M)\ge1$，故相同下界适用于 $G$。

## 6. 对主证明的精确影响

取 $c=r$，则 $\beta_{m,r}(a)=b_m(e_a)$。因此对每个非零有理方向 $q$ 与每个整数 $m\ge1$，都有 $b_m(q)\ne0$。原整数范数步骤可从第一阶开始应用；无需先判断未知的“充分大”阈值。

对固定整数方向 $q$，若在某一阶计算得到原证书 $\mathcal N_m(q)<1$，这一单阶事实已经严格排除了 $\xi_q=0$，因为该阶辅助数非零现已无条件保证。但定理不保证任何这样的阶数存在，更不保证覆盖全部 $q$。

奇分母 $N$ 使用 `proof/lemmas/01-rational-reduction.md` 中的 $T_N\in GL_r(\mathbb Q)$。对原关系 $q\cdot\theta_N=0$，只需把 $T_N^Tq$ 清分母后送入上述偶分母定理。$T_N$ 可逆保证新方向仍非零；无需对超越周期施加 Galois 作用，也无需引入各坐标不同的缩放。

该有限代数基结论与极限行的有理线性无关性之间仍存在严格逻辑差距：$G_{m,c}$ 的可逆性控制全部嵌入组成的矩阵；目标只要求指定实嵌入中的一个周期行。取极限后，即使整个周期矩阵可逆，其单行仍可能有非零有理关系。因此这里没有完成 BLOCKER。

## 7. 精确有理诊断

`audit_rodrigues_basis.py` 使用 Python 标准库 `Fraction`、整数多项式除法与有理 Gaussian 消元，直接重建实际 `+r` 截断；不调用字符分解或上述尾界。实圆分最小多项式由 $z^{-r}\Phi_M(z)$ 的对称系数得到，随后在幂基 $1,t,\ldots,t^{r-1}$ 中计算矩阵。

对 $M=4,6,8,10,12,18,30$ 与 $m=1,2$ 的 14 个配置，全部精确有理行列式非零。部分配置如下。

| $M$ | $m$ | $r$ | 实际最高截断 | 行列式分子位数（二进制） | 分母位数（二进制） |
|---:|---:|---:|---:|---:|---:|
| 8 | 1 | 2 | 18 | 66 | 67 |
| 8 | 2 | 2 | 34 | 134 | 135 |
| 10 | 1 | 2 | 22 | 117 | 116 |
| 10 | 2 | 2 | 42 | 240 | 240 |
| 12 | 1 | 2 | 26 | 96 | 97 |
| 12 | 2 | 2 | 50 | 223 | 223 |
| 18 | 1 | 3 | 39 | 234 | 235 |
| 18 | 2 | 3 | 75 | 520 | 522 |
| 30 | 1 | 4 | 64 | 680 | 680 |
| 30 | 2 | 4 | 124 | 1359 | 1359 |

完整矩阵、行列式分子与分母保存在 `audit_rodrigues_basis_results.json`。有限检查只诊断实际实现；全部阶数结论由 §§3–5 的证明承担。

## 8. 来源

- 固定原对象：`proof/MAIN.md` 与 `proof/lemmas/02-algebraic-approximation.md`，冻结提交如上。
- 原有完整余项与解析证书：`proof/lemmas/03-rodrigues-family.md`、`06-sharp-rodrigues-certificate.md`，及 `experiments/results/2026-09-30-analytic-certificate/REPORT_ZH.md`。
- 本次推广所依据的去掉 `+r` 首层非退化证明：`experiments/results/2026-09-30-prime-power-lift/prime_power_lift/REPORT_ZH.md`，§4，定理 4.1。
- 标准字符与 Euler 乘积事实：NIST DLMF [§25.15](https://dlmf.nist.gov/25.15)（25.15.1、25.15.2、25.15.6）及 [§27.8](https://dlmf.nist.gov/27.8)（字符定义、正交性、本原与诱导字符），本轮已实际打开核查。本文同时展开了需要的有限 Gauss 公式与定量尾界。

**剩余主障碍没有改变：** 同一个 $b_m(q)$ 的完整分母理想，仍须在同一无限子列上满足主证明规定的负预算。每阶非零性定理不能代替这个无限阶算术估计。

## 9. 追加审查：首活跃指标的 gcd 轨道与平方自由分母

以下两项为本轮提出并经不同推导独立核查的初等补强。

### 9.1 零性仅依赖 gcd

任取模 $M$ 的单位 $b$，由有限代数定义直接得到

$$
U_q(bk)=u_b\sigma_b(U_q(k)),\qquad u_b\ne0.
$$

因 $\sigma_b$ 为域自同构，$U_q(bk)=0$ 当且仅当 $U_q(k)=0$。单位群在所有满足同一个 $d=(k,M)$ 的剩余类上传递：写 $k=dk_1$，则 $k_1$ 为模 $M/d$ 的单位；需要的模 $M/d$ 单位乘子可以提升为模 $M$ 的单位。提升的直接证明是，对整除 $M$ 而不整除 $M/d$ 的每个额外素数，另要求该乘子同余于一，再用 CRT；其余素数的单位性已经由原剩余类保证。

因此 $U_q(k)=0$ 当且仅当 $U_q(d)=0$。令 $t_*\ge1$ 为第一个非零指标，取 $d=(t_*,M)$；则 $U_q(d)\ne0$ 且 $d\le t_*$，极小性强迫 $d=t_*$。所以

$$
\boxed{t_*\mid M.}
$$

已有的正弦 Vandermonde 矩阵非退化又给 $t_*\le r$。这里是零性在 Galois 轨道上保持，不是给未知周期关系施加 Galois 作用。

### 9.2 平方自由分母的原始根基

若 $M$ 平方自由，写 $M=\prod_{p\mid M}p$。对每个素数 $p$，$\{\zeta_p^a:1\le a\le p-1\}$ 是 $\mathbb Q(\zeta_p)$ 的有理基。理由是一个次数至多 $p-1$、常数项为零的多项式若在 $\zeta_p$ 为零，只能是 $\Phi_p$ 的常数倍；$\Phi_p$ 的常数项为一，迫使该倍数为零。$p=2$ 时该基为单元素 $\{-1\}$，同样成立。

各素数分量的乘法映射

$$
\bigotimes_{p\mid M}\mathbb Q(\zeta_p)\longrightarrow\mathbb Q(\zeta_M)
$$

满射：各 $\zeta_p=\zeta_M^{M/p}$，而 CRT 可将 $1\pmod M$ 写成 $\sum_p e_pM/p$，故这些分量共同生成 $\zeta_M$。两端维数均为 $\prod_{p\mid M}(p-1)=\varphi(M)$，所以该线性映射为同构。

张量基的像为 $\prod_p\zeta_p^{a_p}=\zeta_M^{\sum_pa_pM/p}$。CRT 将所有 $a_p\not\equiv0\pmod p$ 的元组双射到模 $M$ 的全部单位。因此

$$
\{\zeta_M^a:(a,M)=1\}
$$

是整个圆分域的有理基。

现在假定 $U_q(1)=0$，乘以非零的 $\zeta-\zeta^{-1}$，得到

$$
\sum_{a\in I_M}q_a\zeta^a-\sum_{a\in I_M}q_a\zeta^{-a}=0.
$$

因为 $M\ge4$，单位类 $a$ 与 $-a$ 不会相同；$I_M$ 与 $-I_M$ 恰好无重叠地覆盖全部单位类。上述关系在原始根基上的系数依次为 $q_a$ 与 $-q_a$，基的独立性遂迫使 $q=0$。因此，对平方自由偶数 $M\ge4$ 与每个非零有理方向，

$$
\boxed{U_q(1)\ne0,\qquad t_*=1.}
$$

在仓库已有首活跃带定理的 $M\ge10$ 范围内，常数因此化为 $C_{M,q}=8rh/[t_*(t_*+1)]=4rh=M\varphi(M)$。这仍是带有原异常项 $Z_m$ 的分母下界，不能删去 $Z_m$ 后宣称逐阶失败。若奇数 $N$ 平方自由，则约化后的 $M=2N$ 仍平方自由。

## 10. 第二份独立精确核验程序的数学审查

已审阅 `rodrigues_exact_verify.py`。

- `real_cyclotomic` 从最高对称项依次减去 $z^r(z+z^{-1})^k$，其断言验证 $z^r\Psi_M(z+z^{-1})=\Phi_M(z)$。次数 $r$ 与 $[K:\mathbb Q]$ 相等，得到正确的实圆分最小多项式。
- 该幂基确为整基。任意 $x\in\mathcal O_K\subset\mathbb Z[\zeta]$，利用 $\zeta^2-t\zeta+1=0$ 写成 $A(t)+\zeta B(t)$，其中 $A,B$ 为整系数多项式；共轭不变性给 $(\zeta-\zeta^{-1})B(t)=0$，从而 $x=A(t)\in\mathbb Z[t]$。反向包含由整性立即成立。
- `reduce`、`multiply` 与 `mult_matrix` 正确实施商环运算，乘法矩阵的第 $j$ 列是 $t^jv$ 的整基坐标。
- `scaled_columns` 保留实际截断与完整尾权重，返回 $v=\mathscr L^2B_m$。传给原 $b_m$ 分母函数的共同分母为 $A_m\mathscr L^2$，所以归一化引入的大素数亦全部计入。
- Smith 算法仅用整数初等行列变换；遇到剩余块有元素不被枢轴整除时，将其加到枢轴行再做 Euclid，保证最终整除链。公式 $\prod_iD/\gcd(D,s_i)$ 因而计算真实分母理想范数。
- Bareiss 算法的有符号前枢轴、行交换与准确整除均处理正确。
- 有理证书的多项式导数递推同时更新旧 $p, p'$，没有在 $p_j(s)=0$ 时除以零；按式核对与原 R7/R8 一致。但是当前 `run()` 不调用这些证书函数，其已报告计数不能被解释为完整净证书测试。

建议在整数分子理想范数的 `//` 之前增加一次余数为零的断言，以免诊断中的意外错误被向下取整掩盖。`content` 的相应整除已由后续恒等断言覆盖。这是验证防护建议，不是已发现的数学反例。
