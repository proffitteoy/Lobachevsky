# Rodrigues 完整和：局部算术与自动机接口

更新：2026-10-03。本页维护原 [MAIN](../rodrigues/MAIN.md) 所用固定构造的算术工具；完整目标与量词见 [BLOCKER](../rodrigues/BLOCKER.md)。仍需对每个固定可能关系方向，在同一无限子列控制完整有限和的真实分母理想净量。

## 完整求和后的局部式

既有材料给归一化与 LCM 重叠的精确拆分、方向算子和整基分层同余。令 $k_0=\min\{k\ge1:U_q(k)\ne0\}$、$T=4hm+r$。在 $T/(k_0+1)<p\le T/k_0$ 的充分大非坏素数上，交换完整有限和后，模平方只剩 $k_0p$ 对应尾权重；其圆分整数系数在各素理想分支为单位。

若该尾权重的赋值为 $t<2$，提交稿给出

$$
v_p\!\left(N\mathfrak d(b_m(q))\right)=r(2+v_p(A_m)-t).
$$

更高约消层不能直接沿用此等式。固定/缓增尾长结果和方向限制的原始适用范围见[完整算术报告](../../experiments/results/2026-09-26-final-arithmetic-attack/REPORT_ZH.md)、[Kummer 尾和稿](../../experiments/results/2026-09-27-kummer-tail-attack/REPORT_ZH.md)及[移动素数平方稿](../../experiments/results/2026-09-27-prime-square-attack/REPORT_ZH.md)。

若主线判据成功，记移动区间总素数权重为 $\Theta_m$、平方约消权重为 $E_{2,m}$，则同一子列必要地满足

$$
\liminf\frac{E_{2,m}}{\Theta_m}
\ge1-\frac{\log4096}{r\tau},\qquad
\tau=\frac{4h}{k_0(k_0+1)}.
$$

这是必要条件。现有尾段推导没有统一控制正比例增长尾段，也没有证明所需约消权重存在。此前具体实例只在原始证据中按其范围使用。

## 归一化因子的全阶有限状态表示

[跨领域原稿 §6](../../experiments/results/2026-09-30-crossfield/REPORT_ZH.md)给出不依赖周期关系的恒等式

$$
A_m=[x^{3m}](1+x)^{4m}(2+x)^{3m}
=\operatorname{CT}_x L(x)^m,\qquad
L(x)=x^{-3}(1+x)^4(x+2)^3.
$$

固定素数 $p$，状态 $\Phi$ 的 Laurent 支撑位于 $[-3,4]$。Cartier 抽取算子
$\mathcal C_p(\sum c_kx^k)=\sum c_{pk}x^k$
给转移 $T_d(\Phi)=\mathcal C_p(L^d\Phi)$，其中 $0\le d<p$。Frobenius 恒等式给 $f_\Phi(pn+d)=f_{T_d(\Phi)}(n)$；支撑在转移下闭合，状态数至多 $p^8$。初态为一、输出为常数项，最低位优先读取阶数便得到所有 $A_m\bmod p$。

特别 $L(x)\equiv1+x^4\bmod2$，故所有阶数的 $A_m$ 均为奇数。完整有限和是否在该处为整还取决于分子相消。

五个已生成的固定素数自动机保存全部状态、转移与输出，共140个可达状态及1,102个转移；605次直接整数对拍通过。有限检查检验实现，全阶结论来自递推与支撑闭合证明。

## 完整分子与归一化的任意精度算法

[算法整合稿 §6](../../experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md)已将同一个完整和写成统一局部输入。固定素数 $p$，令 $e=\lfloor\log_pT\rfloor$、$a=v_p(A_m)$、$c=2e+a$，并取

$$
B_{p,m}=p^{2e}A_mb_m\in\mathcal O_K\otimes\mathbb Z_p,\qquad
W_k=\sum_{j:h(m+j)+r\ge k}\binom{3m}{j}\binom{4m+j}{3m}.
$$

对任意精度 $\ell$，完整分子满足

$$
B_{p,m}\equiv\sum_{k=1}^{T}U_q(k)W_k\,
p^{2(e-v_p(k))}\bigl(k/p^{v_p(k)}\bigr)^{-2}\pmod{p^\ell}.
$$

逆元只对 $p$ 单位求取。权重递推分开跟踪赋值及单位部分，$A_m$ 的赋值用逐倍精度恢复；$A_m>0$ 保证终止。在实圆分整基中，令分子乘法矩阵的 $p$-Smith 赋值为 $s_i$，则

$$
v_pN\mathfrak d(b_m)=\sum_{i=1}^r\bigl(c-\min(c,s_i)\bigr).
$$

因此模 $p^c$ 已足够精确恢复局部分母成本，包括分裂与分歧分支、完整求和约消及归一化重叠。多层消元须对完整 Schur 余块逐层除以 $p$；精度封顶的零剩余类只说明赋值至少达到精度。[引理 5](../rodrigues/lemmas/05-denominator-ideal.md)给出其与主证明一般 Smith 公式的关系。

程序接口为 [algorithms.py](../../experiments/results/2026-09-30-arithmetic-integration/algorithms.py) 的 `rodrigues_local(C,q,m,p)` 与 `smith_profile(A,p,precision)`。全局支持包含所有 $p\le T$ 及 $A_m$ 的全部素因子，后者可大于 $T$。算法对每个有限阶有效；它尚未给出随 $m$ 改变的有界状态自动机。

## 素数幂轨道：增长精度与稳定完整分子

[素数幂续稿 §§2—6](../../experiments/results/2026-09-30-prime-power-lift/prime_power_lift/REPORT_ZH.md)继续使用原完整和。记
$a_{j,m}=\binom{3m}{j}\binom{4m+j}{3m}$、$P_m(X)=\sum_ja_{j,m}X^j$、$W_m(J)=\sum_{j\ge J}a_{j,m}$，尾和的越界值分别为 $A_m$ 和零。所有以下结论不假定周期关系。

### 增长精度不只来自固定模数的自动机

剥离二项式阶乘中的 $p$ 倍数，对奇素数 $p$ 得到膨胀比的上、下参数赋值界。分别作用于实际两个二项式，报告给出逐系数同余

$$
P_{pm}(X)\equiv P_m(X^p)\pmod{p^{v_p(m)+1}},\qquad
W_{pm}(J)\equiv W_m(\lceil J/p\rceil)\pmod{p^{v_p(m)+1}}.
$$

因此沿 $m=kp^s$ 降阶时，精度也随轨道层数增长。另有显式模平方首提升：令 $c_{i,k}=(3k-i)a_{i,k}$、$q_p(2)=(2^{p-1}-1)/p\bmod p$，则

$$
A_{pk}\equiv A_k+2p q_p(2)\sum_i c_{i,k}\pmod{p^2}.
$$

一般不能删去右侧修正项。完整尾和的首个不完整块另有调和尾修正，由 `first_tail_lift(k,p,J)` 精确返回。

### 降阶后的稳定局部展开

固定 $k\ge1$ 和奇素数 $p>4hk+r$，令 $m_s=kp^s$、$B_s=p^{2s}A_{m_s}b_{m_s}$。设 $\sigma_p(\vartheta)=\zeta_M^p+\zeta_M^{-p}$，并用圆分单位定义 $Y_s=\sigma_p^{-s}(B_s/u_{p^s})$。固定精度 $\alpha\ge1$，取 $t=\alpha-1$，则对所有 $s\ge\alpha$，

$$
Y_s\equiv
\sum_{d=0}^{\lfloor(\alpha-1)/2\rfloor}p^{2d}
\sum_{\substack{1\le\ell\le4hkp^d\\p\nmid\ell}}
\frac{U_q(\ell p^{-d})}{\ell^2}
W_{kp^t}\!\left(\left\lceil\frac{\ell p^{t-d}}h\right\rceil-kp^t\right)
\pmod{p^\alpha}.
$$

$p^{-d}$ 在 $U_q$ 的下标中是模 $M$ 的逆元，$\ell^{-2}$ 是模 $p^\alpha$ 的单位逆元。右侧不依赖 $s$；实际完整序列保证各精度相容，得到 $Y_\infty-Y_s\in p^s(\mathcal O_K\otimes\mathbb Z_p)$。这推进了特定轨道上的增长精度信息，尚未给任意阶数和全部移动素数的统一高度。

### 首层非退化与精确局部分母

首层有限代数数为

$$
C_k^{(0)}(q)=\sum_{j=0}^{3k}a_{j,k}
\sum_{\ell\le h(k+j)}\frac{U_q(\ell)}{\ell^2}.
$$

这里的截断**没有 $+r$**，不是 $A_kb_k$。报告证明对每个固定目标分母、每个 $k\ge1$ 和每个非零有理方向均有 $C_k^{(0)}(q)\ne0$：奇字符分解将有限群矩阵化为加权字符系数，后者距非零 Euler 乘积极限的相对误差至多 $1370/1419<1$；字符系数均非零，故有限代数矩阵可逆。Galois 操作只施加于此有限代数数。这不排除指定实周期行的有理关系。

有 $Y_s\equiv C_k^{(0)}(q)\pmod p$。若首层在所有 $p$ 分支为单位，精确得到

$$
v_pN\mathfrak d(b_{kp^s})=r\bigl(2s+v_pA_{kp^s}\bigr).
$$

特别令 $D_M=\operatorname{lcm}(1,\ldots,4h)$、$Z_q=D_M^2C_1^{(0)}(q)\ne0$。对 $p>4h+r$ 且 $p\nmid129|NZ_q|$，所有 $s\ge1$ 都有

$$
v_pN\mathfrak d(b_{p^s})=2rs.
$$

坏素数只有有限个，报告还给显式总对数权重上界。该素数处成本为 $2r\log(p^s)$，是对数尺度；它不妨碍阶数尺度的解析收益，也没有估计其余有限处。不同 $p$ 产生不同阶数，不能把各轨道局部等式相加成同一个辅助数的全局成本。

### 固定平移的局部消去限制

对固定有限非负平移集 $C$，在报告给出的足够大且避开有限坏集的素数上，所有 $s\ge1,c\in C$ 有

$$
p^{2s}b_{kp^s+c}\equiv
u_{p^s}\sigma_p^s(C_k^{(0)}(q)/A_k)\pmod p.
$$

因此系数在 $p$ 处整、总和为一的有限仿射组合，保留同一首层单位极点和局部分母指数 $2rs$。它只限制这种消去机制；系数含 $p$ 极点、平移随阶数增长或更换对象都不在结论范围。总和为零的差分还会消去目标周期，不能直接接回原逼近。

实现见 [lift.py](../../experiments/results/2026-09-30-prime-power-lift/prime_power_lift/lift.py)：`stable_jet` 的成本依赖精度而不依赖稳定范围内的轨道指数；`full_scaled_oracle` 独立遍历原完整截断，另有 `leading_coefficient` 和 `shifted_pole_oracle`。复算使用隔离组装的旧依赖，见[实验索引](../../experiments/README.md)。

## 自动性桥接的显式反例

[闭合核查 §3](../../experiments/results/2026-09-30-closure-review/CLOSURE_REVIEW_ZH.md)排除了一个一般推论：全嵌入指数逼近、辅助数与 Galois 矩阵非退化，加上每个固定 $p,\alpha$ 的联合自动性，并不足以推出极限行的有理线性无关性。

取 $\lambda=99+70\sqrt2$、$\lambda^m=a_m+d_m\sqrt2$，则 $a_m^2-2d_m^2=1$，$a_m$ 为奇数。令

$$
x_m=2-d_m\sqrt2/a_m=1+\varepsilon_m,\qquad
y_m=2+d_m\sqrt2/a_m=3-\varepsilon_m,\qquad
0<\varepsilon_m\le a_m^{-2}\le4\lambda^{-2m}.
$$

每个非零有理组合在有限阶非零，共轭矩阵也可逆，但极限行 $(1,3)$ 有关系 $(3,-1)$。整数递推模固定 $p^\alpha$ 周期；再按原式的固定精度尺度归一化，整分子输出最终为零，联合自动性仍成立。对该关系的辅助数

$$
f_m=3x_m-y_m=4\lambda^{-m}/a_m,\qquad
N\mathfrak d(f_m)|Nf_m|=16.
$$

分母成本精确阻止了整数范数矛盾。这个反例针对一般桥接准则，既不是 Lobachevsky 值的反例，也没有否定实际 Rodrigues 权重的特殊定量潜力。继续使用自动机须提供变动素数、变动精度及同一阶数的成本估计。

## 全素数分拆与最小系数域下降

[全局算术审查](../../experiments/results/2026-09-30-global-arithmetic-audit/REPORT_ZH.md)在同一个完整和上取 $B_m=A_mb_m$，把 $(B_m)$ 写成互素整理想的商 $\mathfrak a_m\mathfrak d_m^{-1}$，并定义 $C_m=N(\mathfrak a_m+A_m\mathcal O_K)$。逐素理想计算给出

$$
H_K(b_m)=H_K(B_m)+r\log A_m-\log C_m.
$$

若 $V=DB_m\in\mathcal O_K$，则 $C_m=N(DA_m,V)/N(D,V)$，可由两次整基 HNF 求得，无需分解 $A_m$；它包括全部分歧分支及 $p>T$ 的归一化素因子。归一化成本 $r\log A_m-\log C_m$ 非负，不能以有理范数 gcd 替代。

对全部 $\sqrt T<p\le T$、$p\nmid M$，$B_m$ 的局部分母只需完整求和后的模 $p^2$ Smith 资料。其余 LCM 小素数成本为 $O_M(\sqrt T\log T)=o(m)$，得到 $H_K(b_m)=L_m+r\log A_m-\log C_m+S_m$，其中 $L_m$ 是全部上述移动素数成本、$0\le S_m=o(m)$。这仍未估计 $L_m-\log C_m$ 的所需无限阶增长。由 [引理 6 的误差首项](../rodrigues/lemmas/06-sharp-rodrigues-certificate.md)，原判据成功子列必要地满足

$$
\liminf_m\frac{\log C_m-H_K(B_m)}m\ge r\log432-\log4096.
$$

因此 $r\ge2$ 时，哪怕截断 LCM 成本全部消去，归一化仍要求指数大的完整分子理想约消。这个必要条件不是主缺口的完成，也没有证明 $C_m$ 次指数。

另取任一非零 $c=U_q(k_0)$，令 $F_q=\mathbb Q(U_q(k)/c:1\le k\le M)$。则 $b_m/c\in F_q$，且对 $d=[K:F_q]$ 有 $H_K(b_m)=dH_{F_q}(b_m/c)+O_{M,q}(1)$。指定实关系会使同一 $F_q$ 嵌入之上全部 $d$ 个 $K$ 嵌入趋零，但有限处成本也同比放大；不能把这些重复小嵌入视为免费收益。证明没有对超越周期施加 Galois 自同构。

120 个有限配置的 3578 项精确断言通过；另 138 项只核对稳定子恒等式，不构成最小子域的完整识别。独立数学交叉审查见同目录。以上全阶恒等式均未证明 BLOCKER。

## 首活跃带：获胜阶计数与同对归一化

[首活跃带定理](../../research/structural-period/third-prime-band-20261003/FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md)继续使用同一个 $b_m(q)$、数域和原正误差证书。对固定偶数 $M\ge10$，首活跃权 $t_*=\min\{t\ge1:U_q(t)\ne0\}\le r$，并有

$$
\log N\mathfrak d(b_m)\ge C_{M,q}m+o(m)-Z_m,\qquad
C_{M,q}=\frac{8rh}{t_*(t_*+1)}\ge\frac{80}{7}>\log4096,
\qquad \sum_{m\le X}Z_m=O_{M,q}(X^{7/4}).
$$

因此原预算的 $\mathcal N_m(q)<1$ 阶数计数至多 $O_{M,q}(X^{3/4})$。定理不假定周期关系，不要求相关归一化因子为单位；原 BLOCKER 的无限稀疏子列仍开放。此前[上半带](../../research/structural-period/moving-tail-zero-counts/README.md)、[第二带](../../research/structural-period/second-prime-band/README.md)及新增[第三带](../../research/structural-period/third-prime-band-20261003/ACTUAL_THIRD_PRIME_BAND_THEOREM_ZH.md)各自的平均差额范围不能替代完整费用。

[归一化不变量](../../research/structural-period/normalization-invariant-20261003/README.md)逐阶对原系数对 $A=A_m,B=A_mb_m$ 证明

$$
A\mathcal O_K+B\mathcal O_K=A\mathfrak d(b_m)^{-1}.
$$

同乘标量、准确保留共同理想并搬运原嵌入界，预算不变；实际整标量实现只会乘以一个整理想范数。该边界只限制同一系数对，不排除改分子、非比例新行、新辅助族或更强解析界。

<a id="n12-square-cancellation"></a>

### N=12：无界获胜子列的平方约消质量

[五路线续稿 §3](../../research/routes/five-routes-20261005/REPORT_READABLE_ZH.md#route3-rodrigues)继续使用原完整和与固定误差证书。对 $q=(q_1,q_5)$，若 $q_1+q_5=0$ 且 $q\ne0$，二倍分布给 $\xi_q=2q_1\Lambda(\pi/6)\ne0$。因此每个可能关系方向都有首活跃权 $t_*=1$。

令 $T_m=24m+2$，只在移动带 $T_m/2<p\le T_m$ 内求和，剔除依赖固定方向的有限坏素数；充分大阶时它们已离开该带。原完整整数尾和为

$$
a_p=\left\lceil\frac{p-2}{6}\right\rceil,\qquad
F_{m,p}=\sum_{j=\max(0,a_p-m)}^{3m}
\binom{3m}{j}\binom{4m+j}{3m}.
$$

置 $\tau_p=\min(v_p(F_{m,p}),2)$，并分别记带内的总对数质量、一重约消质量与二重约消质量为

$$
S_m=\sum_{T_m/2<p\le T_m}\log p,\qquad
S_{1,m}=\sum_{\substack{T_m/2<p\le T_m\\p\mid F_{m,p}}}\log p,\qquad
S_{2,m}=\sum_{\substack{T_m/2<p\le T_m\\p^2\mid F_{m,p}}}\log p.
$$

逐素理想下界给 $\log N\mathfrak d(b_m)\ge4S_m-2(S_{1,m}+S_{2,m})$，不要求 $p\nmid A_m$。结合 $S_m=12m+o(m)$ 与原固定证书的双边渐近，沿任一无界获胜子列必须有

$$
\liminf\frac{S_{1,m}}{S_m}\ge1-\frac{\log2}{4}\approx0.8267132049,\qquad
\liminf\frac{S_{2,m}}{S_m}\ge1-\frac{\log2}{2}\approx0.6534264097.
$$

这是按 $\log p$ 加权的渐近必要条件，不是每个小阶的精确门槛。旧六阶 $m=1,\ldots,6$ 的完整尾和复算中，仅 $m=1$ 的 $p=19$ 有一重约消，均无二重约消；它们不排除无限稀疏子列。下一步需要控制同一移动带中的平方约消质量，并与其余全部有限处合账。

## 实际初值、斜线共同整数与选带算术

[实际初值归约](../../research/structural-period/actual-seed-height-20261003/README.md)把真实首活跃带尾和及其模平方修正化为固定有理序列与一阶导数，并证明全阶 $O_M(\ell+1)$ 对数高度及统一 LCM 九次方共同分母。[Newton 共同整数](../../research/structural-period/diagonal-prime-coupling-20261003/README.md)在同一固定阶耦合实际异常素数，保留带内 radical／算术导数 gcd 的精确公式。

[原初值非零性](../../research/structural-period/seed-newton-nonvanishing-20261003/README.md)已证明实际平方根主连接非零、Newton 外插在充分大阶非零及准确指数率。最终非零输入已完成；允许改变初值的递推解族限制不作用于这个实际初值。

当前应估计共同整数**在指定移动素数带内**的选择性 radical／gcd。整个整数高度收费过宽，不能直接给足够小的带质量；固定方向的[归一化分子约消渐近](../../research/structural-period/normalizer-cancellation-20261003/README.md)也未证明。两者与其余有限处须作用于同一阶数、同一子列，见[原对象接口](../research-main-direction-action.md#actual-row-content)。

## 距离收尾仍差什么

完整分子—归一化及素数幂相消已有有限算法。现在还需证明这些局部指数在同一无限子列上的统一总成本估计。标量归一化的模素数零集合不足以替代这一总量定理，也不能从若干固定素数推出全部移动素数的统一高度。

增长尾段平方约消权重、归一化重叠以外的层及全部其他有限处仍须共同计入。有限对拍、固定尾段定理与获胜阶计数限制未证明 BLOCKER；也未排除该构造所有可能无限子列。

闭合核查另外以原 R7/R8 误差证书与真实分母检查30个有限主判据，均未小于1，140位诊断仅检查误差界。有限结果不能排除真正关系方向或稀疏子列。将正成本基线减去共同理想收益的式子视为全局成本下界，同样不合法；其他有限处可能给负贡献，详见[二维路线的预算边界](mellin-constructions.md)。

原稿、代码与冻结结果的复算边界见[实验索引](../../experiments/README.md)，接收哈希见[历史记录](../../history/README.md)。新贡献直接接入[数学推进接口](../research-main-direction-action.md)，明确同一个完整有限和、全部有限处和同一无限子列。
