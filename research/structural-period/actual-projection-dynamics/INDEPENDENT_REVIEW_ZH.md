# 实际 Rodrigues 序列的单位返回与对角传递独立审查

日期：2026-10-02。

**结论：通过。** 在原固定非零整数向量的单个指定关系假设下，实际 Rodrigues 输入的所述单位投影确有固定单位的正自然密度返回，完整清分母范数在该子列精确等于 1。固定参数 Jacobi 递推、相邻参数恒等式及新增的有限维有理对角传递均正确。这里没有证明零关系存在，也没有证明原猜想。

本次通过 GitHub 只读接口核对提交 `94fed8a6b46f5a982b58cf709dfa53c2b9529525` 的引理 2、引理 3 和单位投影独立审查。解析误差证书与群谱下界作为已审定的继承结果使用；没有重新证明其完整解析或字符和推导。本次另独立推导新结论、逐项检查实现，并在隔离副本重跑。没有修改远端仓库。

最终完整稿 `ACTUAL_RODRIGUES_UNIT_RETURN_AND_RECURRENCE_ZH.md` 已逐段复读，本审查绑定其 SHA-256 `ffcbbbe0406be18db457ea2baeca1967863d86ed4f0152c5bcd5482337738e2d`。初稿将强迫项称为“明确非零”的措辞已改为“明确的代数强迫项，不能无证明地删去”，因此不再额外声称对每个方向和阶数强迫项均非零。全文未发现其余抄写或逻辑错误。

## 一 实际输入与缩放误差

固定 $M=12$、$K=\mathbb Q(\sqrt3)$、$\varepsilon=2+\sqrt3$、原 $0\ne q\in\mathbb Z^2$，记 $Q=\|q\|_1$。仅假设 $\Xi_0(q)=0$。继承下界在此确为

$$
|\Xi_1(q)|>B_q=\frac{3Q}{10Mr}=\frac Q{80}.
$$

固定有理数 $0<\eta<B_q/4$，例如 $\eta=Q/65536$，并按待审构造取 $D_m=8^m$、$j_m=\lfloor\log(D_m\eta)/\log\varepsilon\rfloor$、$u_m=\varepsilon^{-j_m}$。令

$$
\theta_m=\left\{\frac{m\log8+\log\eta}{\log\varepsilon}\right\},
\qquad Y_m=\frac{\Xi_1(q)}\eta\varepsilon^{\theta_m}.
$$

由 $\varepsilon^{j_m}=D_m\eta\varepsilon^{-\theta_m}$，对实际 $x_m=D_mu_m^{-1}b_m(q)$ 精确得到

$$
|\sigma_0x_m|\le Q\eta\,64^m\Delta_m,
\qquad
|\sigma_1x_m-Y_m|\le Q\varepsilon\Delta_m/\eta.
$$

因此在整基 $(1,\sqrt3)$ 中，坐标一致等于

$$
\left(\frac{Y_m}{2},-\frac{Y_m}{2\sqrt3}\right)
+O_{q,\eta}\!\left(m^{-s}\log m\,64^{-m}\right).
$$

这个步骤始终使用实际完整 $b_m$，没有换成 Pell 输入，也没有把未知实周期关系施加给另一嵌入。固定 $q$ 和固定 $\eta$ 是必要的量词。

## 二 单位返回的准确密度

置 $T=|\Xi_1|/\eta>4$、$s_0=\operatorname{sign}\Xi_1$，写 $\varepsilon^k=a_k+b_k\sqrt3$。取最小的 $k$ 使 $2a_k>T$。由于

$$
2a_k=\varepsilon^k+\varepsilon^{-k},\qquad
\frac{2a_k}{2a_{k-1}}<\varepsilon,
$$

有 $T<2a_k<\varepsilon T$。事实上 $k\ge2$；原陈述中较弱的 $k\ge1$ 也成立。

令 $R=2a_k$。对 $|y-R|\le1$，第二坐标有严格舍入余量：

$$
\left|\frac{y}{2\sqrt3}-b_k\right|
\le\frac{1+2\varepsilon^{-k}}{2\sqrt3}<\frac12.
$$

所以在极限直线上，除端点外，舍入到 $s_0\varepsilon^{-k}$ 当且仅当 $|y-R|<1$。令

$$
y_-=\max(T,R-1),\qquad y_+=\min(\varepsilon T,R+1).
$$

则 $y_-<y_+$，而实际返回集合的自然密度精确为

$$
\boxed{\displaystyle
\operatorname{dens}\{m:z_m=s_0\varepsilon^{-k}\}
=\frac{\log(y_+/y_-)}{\log\varepsilon}>0.}
$$

密度证明需要明确两步。第一，$\log8/\log\varepsilon$ 无理：若 $8^b=\varepsilon^a$，取域范数会得 $64^b=1$，矛盾；故相位等分布。第二，除任意小的有限端点邻域外，趋零扰动最终不改变舍入结果；这些邻域的上密度随其长度趋零。因此实际集合与极限集合具有相同自然密度。仅指出一个开区间，直接所得是正下密度；补上第二步后才得到完整自然密度。半整数舍入约定不改变结果。

## 三 完整范数结论

在上述返回阶数，

$$
\beta_m=u_mz_m=s_0\varepsilon^{-(j_m+k)}\in\mathcal O_K^\times,
\qquad g_m=N(D_m,\beta_m)=1.
$$

由于二次域中 $N(-1)=1$，两种符号均有 $N\beta_m=1$。因此

$$
\boxed{N\mathfrak d(\beta_m/D_m)\,|N(\beta_m/D_m)|=1.}
$$

这与继承恒等式 $N\mathfrak d(\beta/D)|N(\beta/D)|=|Nz|/g$ 完全一致，包含所有有限素理想分支。

## 四 Jacobi 递推与相邻参数恒等式

令 $K_{n,L}(u)=u^LP_n^{(L,0)}(1-2u)$，使用待审的四个系数

$$
\begin{aligned}
a&=2(n+1)(n+L+1)(2n+L),\\
b&=(2n+L+1)(2n+L)(2n+L+2),\\
c&=(2n+L+1)L^2,\\
d&=2n(n+L)(2n+L+2).
\end{aligned}
$$

核的标准三项式给出 $aK_{n+1,L}=[b(1-2u)+c]K_{n,L}-dK_{n-1,L}$。利用

$$
\int_0^1\frac{u^s(-\log u)}{1+u}K_{n,L}(u)\,du
=-V'_{n,L}(s)-T_{n,L}(s),
$$

及源完整余项恒等式，得到

$$
aB_{n+1,L}=(3b+c)B_{n,L}-dB_{n-1,L}
-(-1)^L\frac{2b}{h^2}\sum_{v=1}^hU_q(r+v)V'_{n,L}(s_v).
$$

强迫项符号正确。可用范围为 $n\ge1,L\ge0$；$n=0,L>0$ 时去掉 $d$ 项仍可用，而 $n=L=0$ 退化为 $0=0$。

相邻参数核恒等式给出

$$
(2n+L+2)B_{n,L+1}
=(n+1)B_{n+1,L}-(n+L+1)B_{n,L},
$$

没有额外强迫项。$A$ 满足相同的相邻参数式及无强迫的三项式。

## 五 新增对角传递确实闭合

置 $W_{n,L}(s)=(-1)^LV_{n,L}(s)$，保留状态

$$
\mathcal S_{n,L}=
(A_{n,L},A_{n-1,L},B_{n,L},B_{n-1,L},
\{W_{n,L}(s_v),W'_{n,L}(s_v)\}_{v=1}^h).
$$

$n$ 步采用上节递推，其强迫项变为 $-(2b/h^2)\sum U_qW'$。Mellin 部分满足

$$
\begin{aligned}
W_{n+1,L}&=R_nW_{n,L},&
W'_{n+1,L}&=R_nW'_{n,L}+R'_nW_{n,L},\\
R_n&=\frac{n+1-s}{n+L+s+1},&
R'_n&=-\frac{2n+L+2}{(n+L+s+1)^2}.
\end{aligned}
$$

$L$ 步用相邻参数式更新 $A,B$ 的当前项及前一项；当前项需要的 $F_{n+1,L}$ 已能由同一输入状态计算。Mellin 部分为

$$
\begin{aligned}
W_{n,L+1}&=-R_LW_{n,L},&
W'_{n,L+1}&=-R_LW'_{n,L}-R'_LW_{n,L},\\
R_L&=\frac{L+s}{n+L+s+1},&
R'_L&=\frac{n+1}{(n+L+s+1)^2}.
\end{aligned}
$$

全部符号和参数导数正确。恒等式不需要除以 $W$，因而 $s=1$ 等导致 $V=0$ 的位置不会丢失非零导数。

若 $N_{n,L}$、$\mathcal L_{n,L}$ 分别表示这两个线性传递，则

$$
\mathcal S_{3(m+1),m+1}
=\mathcal L_{3m+3,m}N_{3m+2,m}N_{3m+1,m}N_{3m,m}
\mathcal S_{3m,m}.
$$

固定 $M,q$ 后，这确为固定维数的 $\mathbb Q(m)$ 线性系统。$A$ 和各 $W,W'$ 为有理数，两个 $B$ 各需 $r$ 个整基坐标，因此维数为 $2+2r+2h$；$M=12$ 时为 18。主线 $m\ge1$ 的所有传递分母非零。

这已补齐“二维相邻递推尚未闭合到对角”的缺口。它不声称最小标量递推；归一化 $b_m=B_m/A_m$ 由状态取商恢复，不能未经额外论证就把它称为该线性系统的一个线性坐标。

## 六 实现核查与证据范围

审读并隔离重跑 `check_actual_recurrence.py`，生成 JSON 与原 `exact-checks.json` 逐字节一致。精确检查通过：核三项式 70 组、核相邻式 70 组、Mellin 乘积及导数 420 组、实际 $n$ 传递 140 组、实际 $L$ 传递 140 组、对角连续传递 32 组、单位开舍入格 100 组、实际投影 48 组。对角检查覆盖四个固定 $q$ 及 $m=1,\ldots,8$ 的连续传递。

此外，本次用独立直接有限和与有理二元组实现，在五个 $q$、$1\le n\le6$、$0\le L\le5$ 上分别完成 180 组 $B$ 三项式与 180 组相邻式精确检查，全部通过。该检查最初内联执行，随后将同一实现保存为 `check_independent_actual_recurrence.py`，附 `independent-exact-checks.json`，再次执行仍全部通过；没有导入或从作者程序重建实现。该独立检查没有实现新的对角程序；对角部分的独立性来自逐式数学审查，计算部分是作者程序隔离复跑。

复算 `SOURCE_MANIFEST.json` 所列 6 份本地源文件的字节数、SHA-256 和 Git blob SHA-1，全部与清单吻合。可用 `python check_independent_actual_recurrence.py` 独立重跑上述 180 加 180 项检查。

审查绑定的 SHA-256：

- `check_actual_recurrence.py`：`a7a9e1c532490aa8ecaf0cc5174ae06893034d0e554a197e4e8c6515585ba189`
- `exact-checks.json`：`2c36ed7097143275ba809830fe7a8e83293ecb8f3a9587d9a1e2b89a4cfd7db9`
- `check_independent_actual_recurrence.py`：`f683e757adbe82837c53327dccb8e819aadf6b031374d7ed2a464e398e157869`
- `independent-exact-checks.json`：`226a344ddcc6775d5f8c0735aefc1170f0a385c281e48464738ad99a0a837450`

## 七 结论的使用边界

单位返回定理是实际序列的条件结论，但其证明只需要已给的全嵌入渐近控制，并未使用额外 Rodrigues 算术结构。有限 QA 方向不是已知零关系，不能拿它们验证该条件定理的实例或推断无限阶密度。

定理表明，在所固定的 $D_m$、$\eta$ 和舍入规则下，零关系假设将迫使完整净范数在正密度子列停于 1；它不排除其他子列、其他分母、变化精度、其他辅助族或进一步运用递推的研究。新增对角系统提供了精确可研究对象，尚未给出内容增长、分母收益或排除零关系的估计。

## 八 完整稿新增等价判据审查

完整稿第 6.1 节的等价式正确，而且仅声称适用于本稿已经固定的 $M=12$、$q$、$\eta$、$D_m$、单位选择及整基舍入：

$$
\Xi_0(q)\ne0
\quad\Longleftrightarrow\quad
\text{每个固定 }\pm\varepsilon^{-k}\ (k\ge1)
\text{ 的访问上密度为零。}
$$

若 $\Xi_0\ne0$，则 $\sigma_0x_m=D_m^2\eta\varepsilon^{-\theta_m}(\Xi_0+o(1))$ 的绝对值趋于无穷；而逐整基坐标舍入总满足

$$
|\sigma_0(z_m-x_m)|\le(1+\sqrt3)/2.
$$

所以每个固定代数整数 $z$ 都只能出现有限次，正向比零上密度更强。反向由单位返回定理立即成立：若 $\Xi_0=0$，已有某个固定 $s_0\varepsilon^{-k}$ 具有正自然密度，与右侧冲突。

这不把单个投影机制的判据推广成所有辅助族的必要条件。全文明确保留该零上密度命题尚未证明，并说明它在本设置下与原固定方向非消失等价；没有把有限计算或递推存在性充当其证明。该新增段落通过审查。

来源：[引理 2](https://github.com/proffitteoy/Lobachevsky/blob/94fed8a6b46f5a982b58cf709dfa53c2b9529525/proof/lemmas/02-algebraic-approximation.md)、[引理 3](https://github.com/proffitteoy/Lobachevsky/blob/94fed8a6b46f5a982b58cf709dfa53c2b9529525/proof/lemmas/03-rodrigues-family.md)、[单位投影独立审查](https://github.com/proffitteoy/Lobachevsky/blob/94fed8a6b46f5a982b58cf709dfa53c2b9529525/research/structural-period/unit-directional-projection/INDEPENDENT_UNIT_PROJECTION_REVIEW_ZH.md)。
