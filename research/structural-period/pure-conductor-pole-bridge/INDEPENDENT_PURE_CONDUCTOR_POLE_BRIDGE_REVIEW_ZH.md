# Pure conductor 可去极点桥与实际常数清分母的独立审读

2026-10-01。结论：**通过，无须修正原稿。** 本审读认证指定 pure-conductor prime 上的可去 Volkenborn 极点赋值、实际代数常数项估值及其明确充分参数区间。另给一个原整数 q 方向中的精确反例，说明不能直接删除该区间。未认证其它素数、整体内容、全部实嵌入净预算或原猜想。

## 1 绑定对象和独立性

被审稿为 `../lobachevsky-pure-conductor-pole-bridge/PURE_CONDUCTOR_POLE_ASSIGNMENT_AND_CONSTANT_CLEARING_ZH.md`，7777 bytes，SHA256：

`aaa29b5789b4fe967af8305772dfe51710687fd7d6562f03f784bca23915a75e`

原 QA 脚本 `check_pure_conductor_bridge_exact.py`，5014 bytes，SHA256：

`9e323454b667f9b6369862d4acefba21988e4c1bd87bd6ed1cd8adad430a6342`

原结果 `exact-checks.json`，1080 bytes，SHA256：

`e6afad43462ad774c847a7ea99e80d1f7484c577337040d64639c987cc3c6feb`

已逐项核对原 manifest 的 8 个输入／输出条目，字节数与 hash 全部一致。先完整阅读脚本，再重跑作者的原创标准库 QA；其 JSON 与冻结结果完全一致。独立检查使用另写的标准库脚本，不导入作者实现，也不求任何实 period 数值。

被审稿沿用的 Hermite 对象与有限处稿分别绑定 `076fc53d…e10b`、`45fab2b0…948e`。后者只作已审多项式接口；本次对新增 rational-pole 桥另行验证，不由前次 polynomial content 结论推定其成立。

## 2 精确审定结论

设 M=p^a≥3，原整数方向 q 给出 O_K 值的 M 周期奇函数 c，c(0)=0；固定 p 处，规范 v(p)=1。用原定义

    ℳ_X(t^e)=m_e=(2e+1)(−1)^e μ_(2e)，
    ℳ_X(1/(t+j²))=X−H_j，j∈M Z_(≥0)。

可去局部函数

    f_j(x)=c(x)/(x−j)，x∉MZ_p；在 MZ_p 上定义为0，
    g_R(x)=−x c(x)R(−x²)，x∉MZ_p；在 MZ_p 上定义为0

满足

    I_V(g_R)=ℳ_(X_p)(R)，X_p=I_V(f_0)。                (2.1)

对实际未归一化输入

    R_ij=t^(d+i+j)D_N(t)^6/D_(N+h)(t)，
    D_n(t)=∏_(k=1)^n(t+(Mk)²)，h≥1，N,d≥0，0≤i,j<h，
    ℳ_X(R_ij)=A_ij+X B_ij，r_ij=d+i+j+5N−h，

有 B_ij∈Z，且

    v(X_p)≥−2a+1，
    v(A_ij)≥min{−a+(a−1)min(0,2r_ij+1)，−2a+1}。    (2.2)

因此 d+5N−h≥−1 时

    v(A_ij)≥−2a+1，v(det A)≥−(2a−1)h。              (2.3)

a=1 时 (2.3) 的 entry 和 determinant 界对全部 N,d,h 成立。M≥3 意味着此特例的 p 为奇素数；p=2 的所有允许 a≥2 仍由一般结论覆盖。

这些估值不使用反设 Ξ_q=0。原反设只在其它已审步骤中把真实正定矩阵定位到 A，从而证明 det A≠0。这里没有把该数值反设解释为 X_p=0。

## 3 局部函数存在性和积分交换

M=p^a 至关重要：c 可在 Z_p 上按 x mod M 定义为 locally constant。MZ_p 是开闭集，c 在其上恒零，故把加权 integrand 在这整个球上定义为零，确实得到局部解析 germ；没有将未加权 R 的极点删除。

在任一非零余类 b+MZ_p，设 v_b=v_p(b)<a。若 j∈MZ，则 v_p(b−j)=v_b，故 x−j 在该球内不为零。令 ε=M/b，则 v_p(ε)=a−v_b≥1。所有相关 rational functions 展开为 u 的幂级数后，其系数估值线性趋于正无穷。

交换级数与 Volkenborn 极限不能只引用通常的有界测度定理，因为 Volkenborn functional 并非这种测度。可直接使用统一幂和界：

    v_p[p^(−R)∑_(u=0)^(p^R−1)u^n]≥−1，所有 R≥1、n≥0。 (3.1)

对整数幂和按 R 分块归纳即得 p^(R−1) 整除性；n=0 实际更强。固定 n 后极限为 B_n，故 pB_n∈Z_p。若级数系数满足 v(a_n)≥κ+nλ、λ≥1，则被截断后的 normalized sums 一致具有尾界 κ+(L+1)λ−1。此界趋于正无穷，因此允许逐项积分。

这同时验证被审稿第2、4、5节的存在性与交换步骤，包括 p=2、B_1=−1/2。没有漏掉 Bernoulli 分母。

## 4 平移符号与有限端点

对本次局部解析函数，有限和严格给

    p^(−R)∑[f(x+1)−f(x)]=(f(p^R)−f(0))/p^R。

右边趋于 f′(0)，所以

    I_V(f(x+s))−I_V(f(x))=∑_(r=0)^(s−1)f′(r)。        (4.1)

由于 f_j 在 MZ_p 恒零，该球内所有导数均为0；其余球上

    f_j′(r)=−c(r)/(r−j)²。

对正 j=Mk，有 f_j(x+M)=f_(j−M)(x)，于是

    I_V(f_(j−M))−I_V(f_j)
      =−∑_(r=1)^(M−1)c(r)/(r−j)²
      =∑_(l=j−M+1)^(j−1)c(l)/l²
      =H_j−H_(j−M)。                                 (4.2)

中间的正号来自 c(j−l)=−c(l)。两个缺失端点的 c 值为0，不涉及 c(0)/0²。迭代得到 I_V(f_j)=X_p−H_j。

负极点用另一种平移直接核对：f_0(x+j)=f_(−j)(x)，(4.1) 给

    I_V(f_(−j))−X_p=−∑_(r=1)^(j−1)c(r)/r²=−H_j。     (4.3)

故正、负极点同值，而不是互为相反数。对 j>0，

    −xc(x)/(j²−x²)=(f_j(x)+f_(−j)(x))/2。             (4.4)

p=2 时这个 1/2 仍被保留；由 (4.2)–(4.3) 两个积分完全相等，它在等式中精确消去。若 j=0，左式直接等于 f_0，也得到正确赋值 X_p。与已审 polynomial identity

    m_e=−I_V[x c(x)(−x²)^e]

合并，即在整个指定简单极点定义域证明 (2.1)。

## 5 常数和余类 Taylor 界

### 5.1 X_p 的固定界

余类分解必须带 1/M：

    X_p=M^(-1)∑_(b=1)^(M−1)c(b)b^(-1)
            ∑_(n≥0)(−M/b)^n B_n。                   (5.1)

内和 n=0 项整，n≥1 项估值至少 n(a−v_b)−1≥0，所以 v(X_p)≥−a−max v_b=−2a+1。此推导同时覆盖 ramified K 值，因为 c(b)∈O_K，规范始终是 v(p)=1。

有限 harmonic sum 的安全界 v(H_j)≥−2(a−1) 也成立：若 p^a|k，则 c(k)=0；否则分母最多损失2(a−1)。不能用形式为0的项引入假分母。

### 5.2 显式 U_b 验证

令 e=d+i+j，J=N+h，r=e+6N−J。先消去 D_N 与 D_J 的共同因子，可把被审稿隐含的单位级数写成

    U_b(Z)=(-1)^(e+1)(1+Z)^(2e+1)
       ·∏_(k=1)^N[((Mk/b)²−(1+Z)²)]^5
       /∏_(k=N+1)^J[((Mk/b)²−(1+Z)²)]。             (5.2)

于是

    g_R(b+Mu)=c(b)b^(2r+1)U_b((M/b)u)。              (5.3)

每个分母的常数项 (Mk/b)²−1 是单位，因为 v(Mk/b)≥1；其其它系数整，所以其逆的 formal power-series 系数都整。分子也整。因而 U_b∈O_(K,p)[[Z]]，并非只知道它在整数点取整数值。

(5.2) 还直接核对了 (−1)^(e+1)、指数2r+1以及 D_N^6 中取消一个因子后的剩余幂5。符号不影响估值，但影响 (2.1) 的精确赋值，故不能省略其来源。

应用第3节的交换论证，I_V[U_b((M/b)u)] 整。除以 M 并遍历余类即得

    v(ℳ_(X_p)(R))≥−a+min_b(2r+1)v_b
                  =−a+(a−1)min(0,2r+1)。            (5.4)

这一步正确处理了 r<0；没有把负幂 b^(2r+1) 当成整数。q 引起的局部零、额外正赋值或求和相消只能改进安全界。

## 6 从局部赋值返回实际代数常数

对任意整数分子和 monic 整数分母，在无穷远展开的 Laurent coefficients 都整。简单 principal parts 的 residue 总和等于 t^(-1) 系数，因此本族的 B_ij∈Z。无需假定每一个 residue 本身整。

由精确恒等式

    A_ij=ℳ_(X_p)(R_ij)−X_p B_ij                      (6.1)

及两个独立的局部下界，即得 (2.2)。这是一项合法的常数项估计，不要求 X_p 代数，也不把未知实 period 放入 p-adic 域中。

当 r_00≥−1，所有 r_ij≥−1，且2r_ij+1≥−1；(5.4) 至少为−2a+1。因此 determinant 的每个置换乘积都有估值至少−(2a−1)h，求和不会降低，得到 (2.3)。当 a=1 时 a−1=0，负 r 不再降低 (5.4)，所以全部参数的结论成立。

B 整还使同一 entry 的 affine coefficients 一起满足该界。不过这只是附加结论：常数估计的合法性已由 (6.1) 直接证明，无须先证明 det(A+XB) 的全部系数具有某种正内容，也不能由最高系数单位否定 det A 的单独内容。

该证书针对原未归一化对象。以后若除以 M、factorials 或其它整数，必须另行减去它们的局部估值，不能沿用这里的数值界当作无代价结论。

## 7 原整数方向中的精确区间反检

下面不是修正，而是验证原稿为何保留充分区间。取

    M=9，I=(1,2,4)，q=(1,−1,1)，ζ=ζ_9。

对 z=ζ^k，其 numerator 因式分解为

    (z−z^(-1))−(z²−z^(-2))+(z⁴−z^(-4))
      =z(1−z)(1+z³+z⁶)，                            (7.1)

这里使用 z^9=1。故 c(k) 仅在 k≡3、6 mod9 非零，分别为 C、−C，其中

    C=3(ζ³−ζ⁶)/(ζ−ζ^(-1))=3(1+ζ²+ζ^(-2))。

取 h=2、N=d=0，则 r_00=−2，

    R_00=1/[(t+81)(t+324)]，
    A_00=(H_18−H_9)/243
        =C(1/144−1/225)/243=C/97200。               (7.2)

Φ_9(1+T) 是3-Eisenstein，故 v_3(ζ−1)=1/6；由 ζ³−1=3π+3π²+π³ 得 v_3(ζ³−1)=1/2。因此

    v_3(C)=1+1/2−1/6=4/3，
    v_3(A_00)=4/3−5=−11/3<−3=−2a+1。              (7.3)

独立 QA 在 Q[z]/(z⁶+z³+1) 中核对全部9个 residue 的 numerator identity，并用 π=z−1 的精确坐标算出同一估值。该例属于原整数 q 方向；未引入任意 K 线性独立性假设，也没有假设这个 q 的实 Ξ_q 为零。

它反驳“无参数条件时所有实际 A_ij 仍满足固定界−2a+1”，但不证明 r≥−1 是最优条件，更不排除 r<−1 时某些方向／参数仍然满足更强界。这个区分与被审稿原文一致。

## 8 独立精确检查和覆盖边界

独立脚本为本目录 `check_pure_conductor_bridge_independent.py`，结果为 `independent-exact-checks.json`。仅用 Python 标准库 fractions、math、collections、json；不导入作者 QA，也不安装／执行第三方代码。

检查 conductors M=3,4,5,7,8,9,16,25,27，包含 a=1、p=2、a>1 和非单位余类。主体采用辅助的整数奇 residue-basis 权 c_s=1_(s mod M)−1_(-s mod M)。这些权是一般 O_K 值奇周期权的 O_K 线性基；它们用来检查这个局部线性恒等式的各系数，不被冒充原 q，也不增加任何原数值零关系。第7节另独立使用一个真正的原整数 q。

主要计数：

- 414 项正／负 removable-translation 有限同余，69 项有限 X_p 下界，69 项 harmonic 下界
- 1449 项实际常数 entry 估值，1449 项独立 Laurent 整数 B 核验，4347 个精确 partial-fraction identity 点
- 956 项充分区间或 a=1 的 fixed entry clearing；184 项一般 determinant 界，133 项 fixed determinant 界
- 4370 个余类 Taylor 系数估值，115 项局部级数赋值同余，230 项局部积分界
- 原 q 的9个 support 恒等式和1项边界估值

合计13795个计数检查组，全部通过。余类级数不是未经控制的数值近似：截至L时，g_R尾界为

    −a+min_(c(b)≠0)[(2r+1)v_b+(L+1)(a−v_b)−1]，

X_p尾界为

    −a+min_(c(b)≠0)[−v_b+(L+1)(a−v_b)−1]。

脚本对 V_L−A−BX_L 使用这两个界的相应较小值，逐条核对严格 p-adic 同余。作者原脚本亦精确复现：60 translation、10 finite-X、160 harmonic、720 actual-entry 和650 fixed-clearing 检查。

复现命令：

    python check_pure_conductor_bridge_independent.py

通用定理的证据是第3至6节的全参数推导；有限 QA 只检查实现、符号、端点和边界例。

## 9 发布判断

原稿可按绑定版本通过本次独立审读，不需修补。得到的是同一 rational family 在 pure-conductor prime 的实际常数项局部清分母，充分区间内 logarithmic 成本至多 (2a−1)h log p。

其它 primes、mixed-conductor 的单独桥、正内容、所有实嵌入、选参后总预算仍不由本稿解决；如果为满足 r_00≥−1 而改变 N/h，必须计入其它费用。实 Ξ_q 与 X_p 保持两个不同定义的常数，任何数值识别或零关系转移都未建立。
