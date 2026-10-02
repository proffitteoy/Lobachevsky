# 原 ray 函数的实际局部 monodromy 与可达亚纯叶：已证范围及精确缺口

2026-10-02。新的本地条件性推导，未远端写入。两份输入尚待独立审稿；下面使用其 transfer、渐近式及四点集合时均以它们成立为前提，不把 pending input 升格为已核准定理。

## 0 直接回答

**尚未找到让当前整个 Q-trace 函数包穿过所需屏障的实际好叶。也不能据此断言所有好叶都不存在。** 本轮获得以下更窄、可检验的实际信息：

1. 在 r_B，以及原零关系下 a 的首个内部 saddle 点 r_1 或 r_2，非亚纯性可以加强为**真正的单 logarithm 类**。局部形式为 A(t)+L(t)log t，其中 L(t) 有明确非零的 t² 首项。这不是仅由“可能奇点”作判断
2. 这些点的局部 monodromy 是 rank-one unipotent 型。单点绕行任意整数次不改变 L；有限 ramification 只把其乘以正整数。因此“多绕同一点／提高该点 ramification”这一路径已被排除
3. 实际 Pearson source channels 在 r_0=1/16 有精确的广义超几何表达。它们及 source 参数导数都只有 A(t)+t^(2d−3/2)B(t)，所以**source 部分确实可由二重 ramification 清掉**。但这不是完整 a 的结论；同次 ramification 后尚存的障碍落在 homogeneous moment sector 或其 extension
4. 在 Q-trace 包内，坏类不能靠不同 trace 行相消。某个屏障的好叶问题精确等价于相应实际 conjugate component 的一个 monodromy-orbit 核条件
5. **全局换叶仍未计算。** 需要的矩阵包括 0 的 monodromy，而不只是四个非零点。初始 germ 在 0 全纯，不代表绕行后得到的每张叶也在 0 全纯

因此本轮排除的是局部绕行／局部分歧的补救方案，提供了 source 的一个真实有限分歧机制，并把全包问题收缩为具体的 connection-matrix/orbit 计算；没有取得新的 CDT 正余量，更没有证明原猜想。

## 1 冻结输入与不变的算术账目

已重新读取并 SHA256 校验：

- `/workspace/shared/lobachevsky-ray-connection-germ/ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH.md`，`2a8ef38f8c27de414a63667c62b03efe09d87550671da1864d59605904b73812`
- `/workspace/shared/lobachevsky-multivalent-cdt-test/MULTIVALENT_CDT_MARGIN_AND_REGISTERED_VALUE_BOUND_ZH.md`，`9f69297e8a83699aa12f7d03cff50deb173eb752bfdbf0bbfabbf8eb4c39aa64`

沿用 a、b、g_σ 及精确连接恒等式

    a^σ + Ξ_σ b = g_σ。

每个 Ξ_σ 都是自己的真实 series period；仅原指定的 Ξ_id=0 可作为反设。绝不从这一式假设其余 Ξ_σ=0。

沿用

    r_B=Λ_B^−1 < r_1=Λ_1^−1 < r_2=Λ_2^−1 < r_0=1/16，
    Q_M=M^8 ∏_{p|M}p^ceil(8/(p−1))，
    α_σ=10+σ(ζ_M+ζ_M^−1)，g=[K:Q]，m=g+1，
    B_*=max(2M,13+2d)，τ=(1−m^−2)(2B_*+4d)。

d 仍是为当前原 q 及全部 embeddings 选定的充分大固定整数，可能依赖 q；本轮没有把它改成 1 或 2。所有缩放奇点仍为 r/(Q_M α_σ)。本轮没有改善 D_n、Q_M、α 的 archimedean 代价或 τ。

## 2 从实际 transfer 得到单 saddle 的局部 rank-one 结构

这是使用冻结输入第 9 节的条件性推论，不是由数值拟合猜测 monodromy。

设 normalized generating state Z(z) 满足

    [Q(θ−1)I − zP(θ)]Z = p(z)，θ=z d/dz，
    deg Q=s，deg P≤s，P_s=Q_s T_∞。

在 r∈{r_B,r_1,r_2}，T_∞ 的对应 eigenvalue 简单。因此最高阶 θ 系数

    C_s(z)=Q_s(I−zT_∞)

的 determinant 在 r 有简单零，且 C_s(r) 的 corank 为 1。其逆的极部是 rank-one/simple-pole。

将 (Z,θZ,…,θ^(s−1)Z) 化为一阶 companion system，并为右端的 polynomial boundary 增添常数坐标。因为 r≠0，θ 与普通导数的转换在该点可逆，所得到的一阶 system 具有形式

    dW/dt = (R/t + A(t))W，rank R≤1，A 在 t=0 全纯，

其中 t=1−z/r。这里“rank-one”是 residue 的严格结论；没有把 2M+3 个原 state 坐标冒充独立函数数。这里只先得到 rank(T_r−I)≤1；非平凡 unipotent 性还须由该点实际出现的非零 logarithm 认证。

### 2.1 所用局部引理及证明

对于上述一阶 system，若 rank R=1，则至少有 dim(W)−1 个线性独立的局部全纯解。

证明：写 W=Σw_n t^n。初始条件是 Rw_0=0，给出 codimension-one 的空间。若 ρ=tr R 不为正整数，则所有 nI−R（n≥1）可逆，递推直接给出 dim(W)−1 个收敛的全纯解。若 ρ=N∈Z_{>0}，仅第 N 步可能出现一个线性兼容条件，而该步又有一维自由核；所以解空间维数仍至少为 dim(W)−1。Fuchs 递推的通常 majorant 收敛证明适用，因为之后逆矩阵为 O(1/n)。rank R=0 时更是 ordinary point。

所以局部 monodromy T 满足 rank(T−I)≤1，其 determinant 是 exp(2πiρ)。若一个实际解确有 logarithm，则唯一可能的非平凡 eigenvalue 也为 1；此时

    T=I+N，rank N≤1，N²=0。

局部 logarithm 的 coefficient 是全纯解。理由是所有全纯解都被 T 固定；在非平凡情形，fixed subspace 与上述至少 codimension-one 的全纯解空间相同，故 im N 也在其中。实际标量解于是只有

    meromorphic term + holomorphic term × log t

这一种非亚纯型，不含 log²。

### 2.2 恢复实际 fixed-d scalar 不破坏该结论

冻结输入恢复 u_d 时使用 rational functions of coefficient index k。因此在 generating germs 上，可分解为 polynomial-in-θ 运算和有限个 P(θ)^−1 运算，加 polynomial boundary。

在 r≠0，每个 P(θ) 都是 ordinary differential operator。局部全纯输入有全纯 particular solution；其 homogeneous solutions 也全纯。它们不会把全纯方向变成新的独立坏方向。更正式地，把每个逆算子实现为在 r 处 ordinary 的有限阶微分 extension；原全纯解均有全纯 lift，新增 homogeneous kernel 也全纯，故全纯解空间的余维仍至多为一。

唯一例外方向若含 meromorphic pole，对它作一次普通积分可能产生一个 logarithm；若原来已有 A+L log t，L 全纯，则普通积分仍只有单 log，且新的 log coefficient 仍全纯。所有这种非全纯项仍由原唯一例外方向决定。多次因式分解后同样成立。因此上述 rank-one/single-log 结论合法传到本稿的实际 a、b、g_σ，而不是只停留在 gauge 后的前五个坐标。

## 3 实际 leading logarithm，不只是径向发散

冻结输入给

    b_k ∼ C_B k^−3 r_B^−k，C_B>0。

由 elementary Abelian harmonic estimate，令 z=r_B(1−t)，t↓0，则

    d²/dt² b(r_B(1−t)) ∼ C_B log(1/t)。

同时 b、db/dt 的径向极限有限。第 2 节的局部结构排除 essential singularity、多 log 和多个独立非整数指数。非整数 Frobenius 项的二阶导数是幂型而非 logarithmic divergence；所以这个实际解必属于单 log 情形。有限 b、b′ 又排除 L 的常数项与一次项。因而精确有

    b(z)=A_B(t)+L_B(t)log t，
    L_B(t)=−(C_B/2)t²+O(t³)，t=1−z/r_B，         (3.1)

其中 A_B、L_B 在 0 全纯。符号亦可由恒等式核验：

    [w^n](1−w)²log(1−w)=−2/[n(n−1)(n−2)]，n≥3。

由于 g_σ 在 r_B 全纯，初始实际叶上

    a^σ(z)=A_σ(t)−Ξ_σ L_B(t)log t，
    −Ξ_σL_B(t)=(Ξ_σ C_B/2)t²+O(t³)。             (3.2)

所以当 Ξ_σ≠0 时，这个坏类确实是非零 logarithm；当 Ξ_σ=0 时，该叶确实全纯。原单关系仅证明 id 的后一种情况。

同理，若 Ξ_σ=0，且其首个活跃 Fourier index a_σ 为 1 或 2，冻结输入的实际 Laplace 渐近式

    a_k^σ=g_{σ,k} ∼ C_{σ,d} k^−3 r_{a_σ}^−k，C_{σ,d}≠0

给出

    a^σ(z)=A_{σ,a}(t)+L_{σ,a}(t)log t，
    L_{σ,a}(t)=−(C_{σ,d}/2)t²+O(t³)，t=1−z/r_{a_σ}。 (3.3)

这里没有把某个 Ξ_σ≠0 的 a^σ 在后面的 continuous 点也直接认作 g_σ；那需要继续计算 b 与 g_σ 各自的连接系数。

### 3.1 单点绕行和 ramification 的明确失败

对任何整数 n，

    T_r^n(A+L log t)=A+L log t+2πi nL。

故 L 完全不变。局部坐标 t=u^e h(u)，e≥1、h(0)≠0 时，

    L(t)log t = eL(u^e h(u))log u + holomorphic term。

非零 L 不会变成零。因而 (3.2) 的非零 Ξ_σ 分支，以及 (3.3) 的实际首个连续分支，均不能由该点局部绕行或任意有限 ramification 清除。

**范围：这里只排除单个局部 monodromy generator 的幂，或确实仅由该 generator 生成的 continuation 子群。不能扩大为任意 global word。**

## 4 16 点的实际 source channels：可以二重分歧，但只认证到 source

这里给出一项无需原 period 为零的精确计算。令 ξ=x/M，并令

    S_{ξ,d}(z)=Σ_{k≥0} [(4k+1)!/(k!)^12(k+1)^(2d)]
       ·[(1−ξ)_k(1+ξ)_k]^6/[(1−ξ)_{2k}(1+ξ)_{2k}] z^k。 (4.1)

它正是 source r_{k,2k}(x) 乘 γ_k 后的 generating function，补了无害的 k=0 常数 1。实际 v_j 通道为 c(j)(S_{j/M,d}−1)，实际 derivative 通道为 c(j)M^−1 ∂_ξ S_{ξ,d}|_{ξ=j/M}。

利用二倍与四倍 Pochhammer 恒等式，逐 coefficient 精确得到

    S_{ξ,d} = _{16+2d}F_{15+2d}(A;B;16z)，

其中保留重复参数亦合法：

    A = {1/2,3/4,1,5/4,
         (1−ξ) 重复6次，(1+ξ) 重复6次，1重复2d次}，
    B = {(1−ξ)/2,(2−ξ)/2,(1+ξ)/2,(2+ξ)/2,
         1重复11次，2重复2d次}。

其参数 excess 严格为

    ΣB−ΣA = 2d−3/2。                              (4.2)

对 0<ξ<1，所有初始 denominator parameters 正，且 (4.2) 不为整数。广义超几何方程在 16z=1 的 Pochhammer 局部结构于是给出，在任何可达叶上

    S_{ξ,d}(z)=A_ξ(t)+t^(2d−3/2)B_ξ(t)，t=1−16z， (4.3)

A_ξ、B_ξ 在 t=0 全纯，并可在 ξ 的小邻域中共同全纯地选择。由于 exponent 与 ξ 无关，∂_ξ 不产生 log t。因此两个真实 source channels 都具有同一无-log 结构。

这里参考的 primary source 是 Beukers–Heckman, “Monodromy for the hypergeometric function nFn−1”, §2，尤其 local exponents (2.6)–(2.8) 与 Proposition 2.8：
https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
本稿仅用非整数 excess 的局部解析解结构；未把其不可约假设不满足的全局 reflection-group 分类套到这些可约、重复参数上。

因为 d≥1，2d−3/2≥1/2。代入 t=u² 后，(4.3) 的非整项变成 u^(4d−3)B_ξ(u²)，故**在 16 点的每一张 source 叶上，二重 ramification 后全纯**。source quotient 的局部 monodromy 平方恒等。

### 4.1 为什么这还没有给 a 的好叶

a 不是 source 坐标本身。其前五矩满足由这些 source 强迫的非平凡 system；homogeneous moment sector 仍包含 b 及其它 continuation 方向。quotient 上的二阶 monodromy，不排除 full extension 内的 unipotent 部分。

准确地说，若 π 表示到实际 source sector 的投影，则

    π(T_16²−I)=0，

但本轮没有证明

    (T_16²−I)v_a=0。

所以二重 ramification 后剩余的 variation 位于 ker π；这只定位了缺口，没有清掉它。

此外，a_σ≥3 时已有的首项 k^(1/2−2d)16^k 只识别 leading half-integral behavior，不能排除更高阶 t^N log t。例如 t^(1/2)+t²log t 具有同样“首项可二重分歧”性质却仍有 log 障碍。对完整 a 的 16 点，需要实际 local connection computation，不能复制 (4.3) 的 source 结论。

## 5 保持原 Q-trace 包时，真正的换叶判据

原包是

    f_0=1，f_{j+1}=C_M Σ_σ α_σ^j a^σ(α_σQ_M z)，0≤j<g。

在任何共同 continuation 路径上，这仍是同一个 constant Vandermonde linear transformation。它可逆，所以全部 trace 函数亚纯，当且仅当全部实际 conjugate components 亚纯。

在单个缩放屏障 s=r/(α_σQ_M)，其它 components 的 systems 都是 ordinary；其任何所选叶在那里全纯。因此该点的 log coefficient vector 恰为

    C_M (1,α_σ,…,α_σ^(g−1))^T · L_{σ,r}(1−z/s)。

它为零当且仅当 L_{σ,r}≡0。不能靠不同 trace 行相消，也不能把同变量坐标投影当作额外自由参数。

取一个 regular basepoint，记 v_σ 为原实际 germ 的状态，ρ 为 monodromy representation。对第 2–3 节已认证的 single-log local sector，可写

    T_r=I+h_r⊗ℓ_r，ℓ_r(h_r)=0。

归一化 h_r 后，ℓ_r 就是 logarithmic connection coefficient。沿某个 actual global word w 换叶之后，亚纯的精确条件是

    ℓ_r(ρ(w)v_σ)=0。                              (5.1)

原 period identity 在每一条路径上保持，但应写为

    ℓ_B(ρ(w)v_{a^σ})
      =ℓ_B(ρ(w)v_{g_σ})−Ξ_σ ℓ_B(ρ(w)v_b)。        (5.2)

仅在已核准的初始路径上，第一个右项为零。未经计算，不得在任意 w 上继续删去它。

若一个 pullback 在 u 处取到 s，局部 multiplicity 为 e，那么共同 meromorphic 条件要求该实际 lift 对应的 (5.1) 成立；因 N²=0，T_r^e−I=eN，e 不会放松零条件。

因此真正能越过先前两点避值界的机制，必须是一个使 (5.1) 成立的实际 global connection cancellation，或者在 16 点证明完整 a 的 finite-order local monodromy。当前两份冻结输入都没有这些矩阵数据，本轮也没有得到这样的 word。

### 5.1 原点不能被从全局账本中删去

初始 a、b 在 0 是 Taylor germs，只说明 T_0 固定初始向量。绕过一个非零 saddle 后获得的向量可能不再由 T_0 固定。因此诸如 T_B T_0 T_B 或其共轭的 words，不能简化成 T_B 的幂。

所以即使某条路径的图像未达到 r_1，也不能仅凭“盘内只有一个非零屏障”断言其所有换叶都保留同一个 L。必须控制 0 的 monodromy，或明确限制到已切开 0、且仅允许一个局部 generator 的区域。

本轮的局部 obstruction 没有偷偷作这一全局升级。

## 6 一个精确反例，说明为什么局部信息不够判死整条路

本节不是原 ray 的替代对象；它仅检验一种可能的错误推理。

令

    F(z)=log(2sqrt(1−z)−1)，F(0)=0，
    H(z)=−θ^−2F(z)=−Σ_{n≥1}[z^n]F·z^n/n²。

初始平方根为 sqrt(1)=1，log 从 log 1=0 延拓。F 的所有非零 Taylor coefficients 为负，因为 2sqrt(1−z)−1=1−h(z)，h(0)=0 且所有非零 coefficients 为正。故 H 的 coefficients 全正。

r=3/4 是第一个坏点，且有精确分解

    F(z)=log(1−4z/3)+log 3−log(2sqrt(1−z)+1)。

后两项合在一起在 |z|<1 全纯，因此这里不仅是 formal local asymptotic。

从而

    [z^n]H(z)∼n^−3(4/3)^n。

H 具有与 ray b 一样的正系数／n^−3 leading type，并在 r 有非零 t²log t 类。它也是 rational G-function：

    F′(z)=−2/(3−4z)−1/[(3−4z)sqrt(1−z)]

是 algebraic，积分保持 holonomicity；12^(N+1) L_N³ 清掉 H 的前 N 项，且半径为 3/4。

然而绕 z=1 一周后，平方根变号。在 r 附近 continuation 的 logarithm argument 是 −2sqrt(1−z)−1，其值在 r 为 −2，非零，所以 F 的新叶在那里全纯。恒等式 θ²H=−F 沿路径继续成立；θ² 在 r≠0 是 ordinary differential operator，故 H 的这张叶也全纯。

于是以下推理是错误的：

    正 rational G-function + 首项 n^−3 + 初始非零 log
    ⇒ 所有可达叶仍有非零 log。

这个明确反例甚至具有真正能被远处 square-root monodromy 删除的第一 log 屏障。它不证明原 ray 有同样机制，只证明原 ray 的实际 connection matrices 不能省略。

## 7 对当前 CDT 路线的结论

- 先前 direct-avoidance pullback obstruction 仍有效，其 q-dependent τ、Q_M、α 都未改变
- 单个已知坏 saddle 的局部绕行和有限 ramification 不会提供越障机制
- 16 的 source 部分有真实二重分歧机制，但没有完整 a 的认证，不能据此构造共同 meromorphic pullback
- 即使未来清掉完整 16 点本身，也还不够：上一稿第 6 节选择的两点屏障都来自 B、1、2 三个 saddle 簇，不含 16。要突破该两点导数界，仍须认证其中至少一个所选 saddle 的实际可用叶；16 的 monodromy 可能参与换叶，但只删掉其值本身不行
- 一般 global words 的实际核条件 (5.1) 尚未解决，尤其涉及 0、其它 saddle 以及 16 的 homogeneous extension
- 不得把没有找到 such word 写成“全局所有叶不可能”，也不得把 source 的有限 monodromy 写成全包已取得好叶

本轮停在一个明确的、比原先“只有可能奇点”更细的接口：需要对原函数的 cyclic continuation space，求出足以评估 (5.1) 的 connection/monodromy matrices，并核对其对全部 trace components 及 pullback 每一个 preimage 的实际作用。没有这一步，继续提高 valence 或只修改局部分歧次数不构成新的数学进展。

## 8 检查范围

同目录 `check_actual_sheet_access.py` 的 3,347 项 exact Fraction 检查通过：冻结输入绑定、source hypergeometric coefficient 恒等式、参数 excess、log 首项符号、明确反例的正 coefficients 和 prefix denominator，以及 elementary local transvection 公式。

这些有限检查不是 global monodromy 计算，也不代替本文的全参数局部证明。本文不声称已有原 ray 的全局 monodromy 表、可用的共同跨障 pullback、CDT 正余量或原猜想证明。

## 9 独立 period 几何附录

配套新推导位于 `/workspace/shared/lobachevsky-sheet-access-b-geometry/EXACT_PERIOD_AND_SHEET_ACCESS.md`。它直接从实际 B_k residues 得出一个十二变量 rational constant-term kernel，并保留全部 d 的 differential/integral operators。该推导不依赖冻结稿的 transfer 极限主张。其普通 Morse 点恰成三对，产生 Λ_B、Λ_1、Λ_2；一个保持实际 contour/form 的 involution 交换每一对。16 不在该 chart 的内部非零 critical values 中，所以相关 singularity 必须来自 boundary/extension，而不能由同一内部 saddle 模型免费解释。

该附录同时指出 matched Morse contribution 随 d 的首项比值为 M^(2d−4)u^(d−2)，在三个 saddle 上非零；不能仅靠选择 d 消掉一个已非零的 matched saddle 类。d=1 的 inverse-parameter operator 有明确的初始 coefficientwise 规范，附录没有把它自动识别为所有 global sheets 上的无额外 extension 等价。

该几何推导仍未计算不同 vanishing cycles 的全局 intersection matrix、0 与 16 的动作，也没有计算原 a 的 extension。故它与第 5 节的 orbit criterion 相容，但不是该 criterion 的解。该附录的 120 项 exact coefficient checks 已通过，和本稿的 3,347 项为不同检查集。
