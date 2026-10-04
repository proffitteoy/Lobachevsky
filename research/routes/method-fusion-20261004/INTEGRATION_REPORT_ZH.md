# Lobachevsky：不同方法的实际组合检验

日期：2026-10-04。核对时远端 main 指向 `8a5ce1e77e1e89be3294218b4beb0b13a015d78c`，阅读层标注材料基线 `9a36e5d`。

**结论：本次没有证明 N=12 或一般 Milnor 猜想。** 完成了一个由既有输入推得的构造级组合引理、一个 N=12 的因子化精确核验，以及 Rodrigues / Apéry 的 2,322 个有界整数混合检验。没有修改远端仓库。

组合引理的基础 Schur 率和 Hilbert 列分母引理来自仓库，不在这里冒充新结果。以下给出组合步骤的证明；尚未经外部独立审定，也没有声称已遍历仓库全部历史材料、证明其文献新颖性。

## 1. 输入与选择

本次主要读取的原文件：

- `proof/MAIN.md`、`proof/lemmas/03-rodrigues-family.md`；
- `research/structural-period/ACTIVE_PROOF_MAP_ZH.md`、`research/methods-overview.md`；
- `research/structural-period/bezout-mellin-schur-20261003/POSITIVE_REFERENCE_GRAM_CERTIFICATE_ZH.md`、`SCHUR_QUOTIENT_CERTIFICATE_ZH.md`、`PRIOR_SCHUR_RATE_COMPARISON_ZH.md`；
- `research/routes/parity-denominator-20261004/ACTUAL_CONTINUOUS_SCHUR_DENOMINATOR_ZH.md`、`BORDER_DETERMINANT_IDEAL_CANCELLATION_ZH.md`；
- `research/routes/period-coupling-20261004/common-apery/COMMON_APERY_GERM_ZH.md`、`RETURN_CUSP_HOLOMORPHY_ZH.md`。

原 Mellin 商已经具有强二次 Schur 衰减，但原商的完整分母尚未过关。连续 Hilbert 内部方法已经在另一族证明完整二次分母上界。本次尝试在构造阶段对接它们：保留原域、原有理方向和边界周期，重新定义内部空间，重新核算同一新商的全部有限处。

另一次尝试把 Rodrigues 与 C/E Apéry 对齐到同一原周期后作整数仿射混合。它提供一个可直接复算的比较，检验“把两个成品相加”是否有净收益。

## 2. 构造级组合引理：饱和有理内部

### 2.1 固定原对象

固定偶数 M、原实圆分域 K、非零整数方向 q。使用原 Bézout 正则化输入

\[
G_q(t)=R(t)/D(t),\qquad R(t)S(t)\equiv\lambda\pmod {D(t)},\qquad
\rho(t)=R(t)^2S(t)/D(t),
\]

其中 R,D,S 的系数在 O_K，D 首一且次数为正，lambda 是正整数，D 整除 t^M−1，全部实嵌入中的 D 在 [0,1] 为正，S≥1。记 Z(t)=R(t)S(t)。只有指定嵌入中的原周期 xi_q 被假定为零。

固定边界 B_n=(1,x^M,…,x^(Mn),y^M,…,y^(Mn))，维数 s=2n+1。原内部是 (t^M−1) 乘 M-step 双变量多项式空间，t=xy。

### 2.2 改变内部，保留边界

令 w=deg(DS)，取 d_n=max(Mn+deg Z+1,w)。定义新内部

\[
\mathcal I_n^{\mathrm{sat}}=\frac{D(xy)}{R(xy)}
 K[x,y]_{\deg_x,\deg_y<d_n}.
\]

这是有理函数的加权 L² 空间。R 的实零点处可能出现极点，但各内积的被积式完全约消：交叉权为 Z=RS，内部权为 W=DS。事实上，令 f=(D/R)p，则 rho f=RS p，rho f²=DS p²。因而积分存在，且系数由有限代数矩给出。

不能把这一变换误写成原辅助数的免费归一化。新内部更大，新 Schur 商通常改变；以下所有分母均属于新商。

### 2.3 原内部确实包含于新内部

由 D | t^M−1，P(t)=(t^M−1)R(t)/D(t) 属于 O_K[t]。原内部元素满足

(t^M−1)x^(Mi)y^(Mj)=(D/R)P(xy)x^(Mi)y^(Mj)。

当 i,j<n 时，其后方多项式的各变量次数不超过 Mn+deg R−deg D，小于 d_n。因此包含关系对全部足够大 n 成立；上述 max 定义还覆盖列清分母需要的 d_n≥w。

### 2.4 非退化与 Schur 率

边界与新内部线性独立。若 R(xy)B(x,y)+D(xy)p(x,y)=0，由 Bézout 恒等式可得 D(xy) | B。取 D 的任意根 z，再令 y=z/x。因 z^M=1，边界化为不同幂次的 Laurent 多项式 c_0+sum c_j x^(Mj)+sum d_j x^(−Mj)。它恒为零只能使全部系数为零。

因此真实 Gram 在每个实嵌入都正定。扩大内部之后，固定边界的 Schur 补满足 0<S_sat≤S_old；这是最小二次能量的变分式直接给出的。

边界未变，周期仍只出现在同一个 lambda xi_q J 块。因此新商 b_n=Gamma_n/Delta_n 属于 K，而且

\[
\sigma b_n=\det(S_{\mathrm{sat},\sigma}-\lambda\xi_{q,\sigma}J).
\]

在原指定关系下，b_n=det S_sat>0，对所有构造阶非零。沿用原族的完全有理界 B_s,C_s，新的指定嵌入界不大于 B_s，其他嵌入界不大于 C_s。

基础文档已经证明 log B_s=−C_*n²+o(n²)、log C_s=O(n)，C_*=4log2+16G_Cat/pi≈7.4375631867。因此本新族继承“至少这么快”的衰减上界；**没有证明新族的精确衰减常数仍等于 C_***。

## 3. 同一新商的完整二次分母上界

令 H_d=(1/(i+j+1))，H=H_d tensor H_d。新内部矩 D_n 是多项式权 W=DS 的矩矩阵，设 Q_n=H^(−1)D_n。

采用仓库已有的固定宽度末列引理。令

ell=binom(2d,d) product_(j=1)^(w−1) 2(2d+2j−1)，

T 为对每个张量因子的末 w 列乘 ell 的对角矩阵之张量积，则 Q_n T 的元素在 O_K，且 det T=ell^(2wd)。

设 C_n 是交叉块。由于它对应多项式 Z(xy)B_n，且各变量次数小于 d，H^(−1)C_n 恰好是该多项式的系数矩阵，已经在 O_K。

取 a=lcm(1,…,2d−1)^2。它清除上方 s 行的边界和交叉矩分母。边界中的有限部分和截断不超过 2Mn；正则化多项式的次数也被 2deg Z 控制。故形成两个真实代数整数 U_n,V_n：

U_n=det(Q_n T)，

V_n=det[diag(a I_s,I) diag(I_s,H^(−1)) A_n^0 diag(I_s,T)]。

完整行列式恒等式为

\[
 b_n=\frac{V_n}{a^sU_n},\qquad
 N\mathfrak d_K(b_n)
 =\frac{|N_{K/\mathbb Q}(a^sU_n)|}
 {N(V_n,a^sU_n)}.
\]

该式没有删掉 U_n 分子的任何新素数，涵盖全部分裂、惰性和分歧素理想。因为内部正定，U_n≠0；关系假设保证 V_n≠0。

若各嵌入下 0<W_sigma≤B_sigma，则 Gram 比较给 det Q_sigma≤B_sigma^(d²)。于是逐阶有

\[
\log N\mathfrak d_K(b_n)
\le 2rs\,\psi(2d-1)+2rwd\log\ell+d^2\sum_\sigma\log B_\sigma,
\]

其中 r=[K:Q]，psi(T)=log lcm(1,…,T)。代入 d=Mn+O(1) 得完整 O_(M,q)(n²) 上界，其可用主常数为

C_arith=8rM+4rwM²log2+M² sum_sigma log B_sigma。

这是构造级的合法组合：新商自己的全嵌入解析界与新商自己的完整分母相配。它把朴素逐行清分母可能产生的三次上界换成二次上界，**没有证明原 Mellin 商本身也获得该上界，更没有证明二次常数足够小**。

## 4. N=12 的实际代数输入及核验

取 q=(1,−2)，K=Q(sqrt3)。原源约分后为

R=−1+3sqrt3 t−t²，D=t⁴−t²+1。

取 S0=2+3sqrt3 t−t²−3sqrt3 t³，S=S0+3D。精确成立 RS≡24 mod D。由于 3/4≤D≤1，且 3sqrt3 t(1−t²)≤2，在两个实嵌入都有 5/4≤S≤7。因此 W=DS≤7。

原多项式内部权 (t^12−1)² rho 的次数是 28；新内部权 DS 的次数为 8。这是同一固定原关系模型下的实际次数降低。

在边界阶 n=1，d=19，内部维数361，完整矩阵维数364。`saturated_schur_check.py` 完成：

- Bézout、旧内部包含及权分解的精确多项式恒等式；
- 3,249 个一维 Hilbert 归一化条目，因子化认证整个张量内部的整性；
- 2,565 个未截断投影条目；
- 1,083 个实际交叉矩条目及9个边界条目的清分母核验。

**没有计算364阶行列式，也没有把因子化接口核验说成真实 scalar 分母的测量。**

代入这个例子的明确上界，C_arith≈7140.46653897，而目前继承的解析衰减系数仅为 C_*≈7.43756319。该上界没有达到整数矛盾门槛。7140.47 是粗上界的系数，不能当成真实分母增长的下界；7.43756 是可继承的衰减保证，也不能当成新族衰减速度的上限。

## 5. Rodrigues × C/E Apéry：同周期直接融合

N12 的共同归一化为 xi_a=4Lambda(pi a/12)。由仓库的原有理周期归约，对 q=(q1,q5)，

xi_q=(4/3)(q1+q5)G+(3/8)(q1−q5)sqrt3 L。

C/E 的整数 u_n、有限有理 v_n 满足仓库给出的三项递推，v_C/u_C→L/2、v_E/u_E→G/2。相应代数逼近为

b_A=(8/3)(q1+q5)v_E/u_E+(3/4)(q1−q5)sqrt3 v_C/u_C。

它和原 Rodrigues b_R 逼近完全相同的两嵌入目标向量。没有把一个嵌入的关系传播到另一个嵌入。

令 b_t=t b_R+(1−t)b_A，t为整数。误差取 epsilon_t=|t|epsilon_R+|1−t|epsilon_A，完整条件证书为

Theta_t=N d_K(b_t) epsilon_t (6||q||_1+epsilon_t)。

对 b=(A+B sqrt3)/D，设 s1=gcd(A,B)、s2=|A²−3B²|/s1，则真实分母理想范数为

N d_K(b)=[D/gcd(D,s1)] [D/gcd(D,s2)]。

因此这里使用的是整个数域的真实分母理想，未把两个有理坐标的 LCM 冒充该范数。

Apéry 误差由精确 Casoratian 恒等式

v_(n+1)u_n−v_n u_(n+1)=B^n/(n+1)²

及已验证可向后归纳的 u_(j+1)/u_j 下界给出无限尾和上界。Rodrigues 误差重建自原 R7–R8 有理证书。所有最优候选比较均使用精确有理证书；浮点对数只负责展示。

参数：q=(1,−2),(1,−1),(2,−3)；m=1,…,6；n_C=4m、n_E=12m；t=−64,…,64，共2,322个混合候选。q=(1,−1) 是可直接由正性排除的退化方向，作为控制用例，不作为困难关系方向。所有 q 都是固定测试输入，**未称其满足原关系**。

18组中，排除端点 t=0,1 的混合均没有优于较好的原方法。下列为 q=(1,−2) 的自然对数完整证书；目标是严格小于0。

| m | Rodrigues | Apéry | 最好非平凡混合 | 整数 t |
|---:|---:|---:|---:|---:|
| 1 | 92.8113 | 79.6784 | 122.4904 | -46 |
| 2 | 200.6224 | 173.2572 | 283.5639 | 14 |
| 3 | 305.4621 | 271.0297 | 463.5579 | 12 |
| 4 | 378.8093 | 395.6355 | 590.1142 | -6 |
| 5 | 488.4840 | 473.2461 | 759.4286 | -41 |
| 6 | 579.7384 | 587.2755 | 917.8797 | -8 |

此外，36个100位数值交叉检查确认两嵌入归一化和精确误差界相容；数值检查仅作回归，不作为尾和上界的证明。

有限混合失败不能排除大整数系数、代数整数系数、其他阶数配比或其他构造。它支持的结论只限于上述测试范围。

## 6. 联合约消仍需付出的费用

允许系数在 O_K 中时，可对 b_A+t(b_R−b_A) 做局部 CRT 约消。设 y=b_A、delta=b_R−b_A。在一个离散赋值环中，若 v(y)<0 且 v(delta)>v(y)，这个主极点对所有整 t 都不可消；反之，存在局部整 t 使结果整。证明是比较 y 与 t delta 的赋值，或取 t 接近 −y/delta。

对可消的各处，CRT 可以合并有限个同余条件，但不会免费提供各实嵌入都小的 t。解析误差仍须乘实际 |sigma(t)| 和 |1−sigma(t)|。这正是后续大系数融合必须额外证明的内容；没有从 CRT 本身推出正预算。

## 7. 本次结果的用途与界限

可保留的正向产物是第2–3节的同对象组合引理及其接口核验：原周期、关系下非零、Schur率、全嵌入上界和完整有限处公式已经属于同一个新辅助数。未解决的是充分强的实际共同理想约消，或该新族更强且足以配合成本的解析界。

本次不建议把该新族升级为主证明，也不建议扩大已失败的小系数网格扫描。原 Rodrigues、原 Mellin、共同周期 holonomy 各自的开放性保持不变；特别是返回 cusp 的局部全纯性并未因此变成一个通过全部 CDT 能量与费用的全局证书。

## 8. 复算

Python 3.10+，结构核验另外需要 SymPy。执行：

```bash
python fusion_check.py
python saturated_schur_check.py
```

`fusion_results.json` 保留所有18组的端点、最好非平凡混合、精确代数系数、误差和完整证书。`saturated_schur_results.json` 保留实际多项式、矩阵规模、整数化参数、边界矩和核验范围。报告与程序是本次本地生成文件；未推送远端。
