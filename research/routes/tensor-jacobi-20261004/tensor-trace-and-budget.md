# 两层 tensor Jacobi 的真实余式、精确 Schur 率与整数 Legendre 版本

2026-10-04。新族，非旧 Green、非角权插入；不沿用旧 CJ、旧高 prime 或旧饱和格抵扣。全部结论来自全阶证明。唯一回归检验为符号参数下 k=2。基础 period 与实际辅助数接口见 `period-foundations.md`；进一步逐行共同因子见 `row-sharp-common-factor.md`，最终完整上界为244.664974464493…而不是本篇较弱的256.664974464493…上界。

## 1. 参数、两层空间和首个严格结构

令 a>0，dμ_a(u)=a u^(a−1)du，dμ= dμ_a(u)dμ_a(v)。物理 a=1/12；整数实现最终取 a=1。f_n 是 monic shifted Jacobi：

    f_n(u)=(-1)^n (a)_n/(n+a)_n · 2F1(-n,n+a;a;u),
    f_n(1)=n!/(n+a)_n,
    H_n=∫f_n²dμ_a = a/(2n+a) · [n!/(n+a)_n]²,   H_0=1.

对 k≥2，令 V_k={total degree≤k}，L=V_(k−2)，W=L^⊥∩V_k。W 的 monic 正交基恰为两层

    f_j(u)f_(k−j)(v),  j=0,…,k;
    f_j(u)f_(k−1−j)(v), j=0,…,k−1.

dim W=s=2k+1。边界 B=(1,u,…,u^k,v,…,v^k)。trace 为代入 v=1/u 后按 Laurent 单项式还原到 B。其核在 V_k 内恰为 (uv−1)V_(k−2)。因此若 P∈W 且 trace P=0，则 P=(uv−1)Q、Q∈L，

    0=⟨P,Q⟩=∫(uv−1)Q²dμ,

强迫 Q=P=0。故 trace:W→span B 严格可逆，全 k 成立。

注意 correction g(P)=trace(P)−P **并不**在 W 上注入。四个 endpoint f_k(u),f_k(v),f_(k−1)(u),f_(k−1)(v) 的 g 都为零。删去它们，余下 mixed 两层维数

    d=(k−1)+(k−2)=2k−3.

mixed tensor 与整个 additive boundary 正交，因此 mixed correction 注入：若 g(P)=0，则 P 是 additive，且与自身正交，故 P=0。实际内部 D 是 d×d，边界仍为 s×s，不可把零列放进 D。

## 2. 余式 determinant 的精确 Christoffel 恒等式

令 C_k 为上述 monic 两层列的 trace 在 B 中的坐标矩阵，D_k=|det C_k|。令 Π_L 为 product measure 下到 L 的正交投影。则

    D_k = det_L[Π_L(1−uv)Π_L] >0.                     (2.1)

这给一个有限、精确、无猜测的 determinant 公式；它不被声称一般能简化为一元乘积。

证明：比较 V_k 的两套基

    A=[monic product basis of L, monic two-shell basis of W],
    K=[(1−uv)·monic product basis of L, B].

二者到单项式基的变换 determinant 绝对值都为1：K 的理想列首项为 −u^(i+1)v^(j+1)，恰覆盖所有 mixed 单项式，B 覆盖所有纯单项式。K→A 的左上块是 (1−uv) 在 L 上的 compression 的 monic 坐标矩阵；逆矩阵的右下块恰是 C_k，因为 inverse 的 B 坐标就是模 uv−1 的余式。Jacobi complementary-minor identity 给 (2.1)。

等价地，D_k 是 L 上权 (1−uv)dμ 的 moment determinant 与 dμ moment determinant 之比。

### 可直接计算的稀疏矩阵

在 orthonormal product 基中，令 J 是 u 的一元 Jacobi 矩阵，n=k−2，T_n={(i,j):i+j≤n}。则

    D_k=det(I−P_(T_n)(J⊗J)P_(T_n)).                  (2.2)

J 对角为

    b_i=1/2·[1+(a−1)²/((2i+a−1)(2i+a+1))],

其中 b_0=a/(a+1)，遇可消奇点按连续值取；off-diagonal J_(i−1,i)=sqrt(A_i)，

    A_i=i²(i+a−1)² / [(2i+a−1)²(2i+a)(2i+a−2)].

固定 a 时 b_i→1/2、sqrt(A_i)→1/4。

## 3. 不需谱渐近的严格粗负率

因为 1−uv≥1−u，压缩仍保 Loewner 次序。按 v-degree 分块，后一 compression 的 determinant 是一元 characteristic polynomial 在1的值的乘积，因此

    D_k ≥ ∏_(r=1)^(k−1) f_r(1).                     (3.1)

由 gamma 公式/Stirling，

    log D_k ≥ −log2·k²+O_a(k log(k+1)).              (3.2)

这里是正确的 −log2 因子，不是 −2log2。

## 4. 精确 trace determinant 二次率：自含 moment 与尾控制

记 G=Σ_(m≥0)(−1)^m/(2m+1)² 为 Catalan 常数，

    I=∬ log(1−uv)dω(u)dω(v)
     =−4log2+8G/π,                                 (4.1)
    dω(u)=du/[π sqrt(u(1−u))].

则

    log D_k = (I/2)k²+o_a(k²).                      (4.2)

证明不调用多元 Szegő 黑箱。令 C_n=P_(T_n)(J⊗J)P_(T_n)，N_n=(n+1)(n+2)/2。固定 m 的 finite-band path expansion 中，距三条边 O(m) 的指标只有 O_m(n)；远离坐标轴时递推系数趋于常数。因此

    (1/N_n)Tr C_n^m → ∬(uv)^m dω(u)dω(v).           (4.3)

剩下 −log(1−t) 在 t=1 的尾。C_n 的每个归一化特征向量 ψ 给 λ=∫uv|ψ|²dμ；标量 Jensen 及 uv≤u 给

    Tr C_n^m ≤ Tr P_(T_n) u^m P_(T_n).

因而 log 展开 m>M 的正尾至多为 triangle reproducing-kernel 的 u-marginal 对

    g_M(u)=−log(1−u)−Σ_(m=1)^M u^m/m

的积分。该 marginal 是

    ν_n=(1/N_n)Σ_(i=0)^n (n−i+1)e_i(u)²dμ_a(u),
    e_i=f_i/sqrt(H_i),

并由同样 fixed-moment path argument 弱趋 dω。

现在对权 a u^(a−1)(1−u)^β 的 monic Jacobi norm 作 β 微分。由于 monic polynomial 的 β 导数次数低于 i，交叉项被正交性消去。norm 的 gamma 公式直接给

    ∫−log(1−u)e_i²dμ_a
      =2ψ(2i+a)+1/(2i+a)−ψ(i+1)−ψ(i+a)
      →2log2.                                      (4.4)

加权 Cesàro 后 ∫−log(1−u)dν_n→2log2；多项式部分由弱收敛收敛。因此

    limsup_n ∫g_M dν_n = ∫g_M dω →0  (M→∞).

这正是所需一致尾控制。结合 (4.3) 得 (1/N_n)logdet(I−C_n)→I，且 N_n=k²/2+O(k)。

最后 (4.1) 可一重积分验证：对固定 u，arcsine 的 v 积分是 2log((1+sqrt(1−u))/2)。再令 u=sin²θ，并用 ∫_0^(π/4)logcos t dt=−(π/4)log2+G/2，得到 I。

## 5. 真正 Schur 上界：绝对率与相对率必须分开

令 A 为 boundary B 的 product Gram，D 为 d 个 mixed corrections 的 Gram，E 为交叉块，S=A−EᵀD⁻¹E。所有 corrections 都是真的 uv−1 倍数，因此也是真 R=1+XY 倍数，其中 u=X²、v=Y²。

两层正交 trial 的 Gram H_W 对角；每个 trial 是其 trace 减 correction，endpoint correction 为0也无妨。Schur 的最小残差原理给

    S ≤ C_k^(−T) H_W C_k^(−1),
    det S ≤ det H_W / D_k².                        (5.1)

精确有

    det A=∏_(r=1)^k H_r²,
    det H_W=H_k²∏_(r=1)^(k−1)H_r⁴,
    det S/det A ≤ [∏_(r=1)^(k−1)H_r / D_k]².        (5.2)

故绝对实际 Schur determinant 上界为

    log det S ≤ −(4log2+8G/π)k²+o(k²),              (5.3)

相对 boundary Gram 上界为

    log(det S/det A) ≤ −(8G/π)k²+o(k²).             (5.4)

不使用 (4.2)，仅 (3.1) 已给绝对率6log2，相对率2log2。两者均严格为正衰减常数。

## 6. 整数 Legendre 实现、poly 逆恢复及实际内部 Arch 率

取 a=1，令 L_n(u)=P_n(2u−1)=c_n f_n(u)，c_n=binom(2n,n)。所有 raw tensor、余式、correction 都是整数多项式。不再声称 a=1/12 的 exact selfadjoint；使用 a=1 的精确正交结构，再以统一多项式范数比较回真实密度。

### 6.1 trace 逆的多项式范数，而非仅 determinant 非零

若 P∈W，写 P=B−(1−uv)Q，其中 B=trace P、Q∈L。对一元 degree≤n 的 q，Legendre reproducing kernel 给 ||q||∞²≤(n+1)²||q||²。取 δ=1/[2(n+1)²]，最后 δ 长度区间的质量至多总质量一半，故

    ∫(1−u)q²du ≥ [4(n+1)²]⁻¹∫q²du.

对 v 积分，因此 ∫(1−uv)Q²≥[4(n+1)²]⁻¹||Q||²。P⊥Q 给

    ||Q||≤4(n+1)²||B||,
    ||P||≤[1+4(n+1)²]||B||.                        (6.1)

这是完整的实际函数范数恢复。

设 E_0 是四个 endpoint 的 span，P 是 mixed trial 线性组合。P⊥全部 additive boundary；于是 ||g||²=||B||²+||P||²，与 ||B||² 相差至多 polynomial(k) 因子。再取 e=−projection_(E_0)B，将 (6.1) 用于 P+e。因 P⊥e，得到 ||e||≤poly(k)||B+e||，故 B 与其 E_0^⊥ 投影也在 polynomial(k) 范数内等价。

因此以 monic mixed correction 为内部时

    log det D_monic
      =2log D_k+log det A−log(H_k²H_(k−1)²)+O(klogk)
      =(I−4log2)k²+o(k²).                          (6.2)

raw integer columns 的缩放乘积为

    T_k=c_(k−1)² ∏_(r=1)^(k−2)c_r⁴,
    log T_k=4log2·k²+O(klogk).

于是实际 raw 内部 Gram 的单 embedding 率为

    log det D_raw=(8G/π)k²+o(k²).                  (6.3)

在 product measure，完整 Gram 的 determinant 还精确等于 det A 乘 mixed trial norms 的乘积，因为 [B,g]→[B,P_mixed] 是 determinant ±1 的列变换，后者正交。结合 (6.2) 将 (5.3)、(5.4) 上界提升为对应等式二次率。

### 6.2 转回原 signed 密度，不换 period

原 N12 rho_q 在两嵌入满足 W·XY/4≤rho≤4W，W=|q_1|+|q_5|。u=x^12,v=y^12 的 dxdy=(1/144)u^(−11/12)v^(−11/12)dudv，且 XY=(uv)^(1/2)。因此真实测度至少 W/576 倍 uniform dudv；上界通过 degree≤k 的 tensor Legendre sup 核给至多 C W(k+1)^4 倍 uniform polynomial Gram。

该 Loewner 比较同时适用于 boundary、corrections、完整 Gram；Schur 的最小残差表达保留比较。因此每个 determinant 只改变 O(klogk)，以及显式 rank·logW。两个 embedding 均满足

    log det D_raw,σ=(8G/π)k²+o_q(k²),
    log Norm detD_raw=(16G/π)k²+o_q(k²).            (6.4)

在指定关系 ξ_q=0 的 embedding，代数辅助数 b 正是实际正 Schur determinant，故

    log b=−(4log2+8G/π)k²+o_q(k²).                 (6.5)

其他 embedding 的去-period block 为 S_σ−ξ_(q,σ)J，J 是原固定显式 period 矩阵，||J||=O(k)，并非一般 rank one。由 0<S_σ≤A_σ 与 ||A_σ||=O_q(k)，得到 |det(S_σ−ξ_(q,σ)J)|≤exp(O_q(klogk))。唯一的是 period 标量 ξ_q，没有引入新 period，未沿用 CJ。

## 7. total-degree moment LCM、完整 all-prime 安全账

### 7.1 一条普适整数引理

若正整数 A,B 满足 A+B≤M，则

    AB | D_M D_floor(M/2),  D_n=lcm(1,…,n).         (7.1)

逐 prime 证明：设 v_p(A)≥v_p(B)。第一指数≤floor(log_p M)；又 p^v_p(B)≤min(A,B)≤floor(M/2)，第二指数≤floor(log_p floor(M/2))。故所有 prime 的 exponent 均被覆盖，包括2、3及分裂/惯性类型，无局部遗漏。

### 7.2 安全 degree 常数

raw tensors 与 g 的 (u,v) total degree≤k，即 (x,y) total degree≤12k；g=Rp、R=1+(xy)^6 给 totaldeg p≤12k−12。原 rho 的每个 summand 是 w(xy)^a/Q(xy)，a∈{0,6}，Q=1−zxy+(xy)²，总次数4，且 Q|R。

D 项 R²p_i p_j (xy)^a/Q 与 E 项 Rp_i B_j (xy)^a/Q 的 total degree 均≤24k+8。因此积分单项式给 1/(A B) 且 A+B≤24k+10。统一下方 clearer 可取

    ell_k=D_(24k+14) D_(12k+7),
    log ell_k=36k+o(k),                            (7.2)

而非 D_(24k+O(1))²。

顶部仍可安全沿用原已证逐 boundary 行 clearer。L=12k，n=L+1，h=6，取

    e_k=lcm(D_(n+h),12D_(2k)),
    c_j=e_k D_(n+12j+h),
    C_k=c_0∏_(j=1)^k c_j²,
    log C_k=60k²+o(k²).

条件保持：每个整数 g 被 R 整除且每变量 degree≤L，故 g/Q 每变量 degree≤L−2，恰满足原 top-row 定理。全部 s=2k+1 个 top 行保留。

原 algebraic block Γ=[B_q^0,Eᵀ;E,D] 顶部按 c_j、底部 d=2k−3 行按 ell_k 清整，故

    b=Z/[C_k det(ell_k D)],  Z∈O_K.

结合 (6.4)，实际 denominator ideal 的完整安全 upper 为

    log Norm den(b)
      ≤2logC_k+2d logell_k+log NormdetD
      ≤[264+16G/π]k²+o_q(k²).                     (7.3)

没有删除 detD 的未知 numerator primes，没有挪用旧族 high-prime 共因子，也没有隐藏 scalar 整化费用。整数 Legendre 已免去 raw trial 系数的有理分母。

### 7.3 利用 total-degree 的更小顶部 clearer：最终安全账

顶部不必停在旧60。对行 degree d=12i，置

    S_i=L+d+14,
    c'_i=D_(S_i) · lcm(D_floor(S_i/2),12D_(2k)),
    C'_k=c'_0∏_(i=1)^k(c'_i)².                     (7.4)

它确实清全部 E 与原 B_q^0，不能只凭 E 的 total-degree 猜测 B_q^0。

E 的逐源 integrand 为 x^d g(x,y)(xy)^a/Q(xy) 或其 y 版本。g/Q 总 degree≤L−4，a≤6 故 integrand 总 degree≤L+d+8；moment 分母 A+B≤L+d+10<S_i。引理 (7.1) 表明 D_(S_i)D_floor(S_i/2) 已足够。

为核原 B^0，令 α_n=U_(n−1)(z/2)，α_0=0；α_(n+12)=α_n，α_(n+6)=−α_n。置 H_l(m)=Σ_(n=1)^m α_n/n^l。source shift a∈{0,6}、ε=1 或−1；boundary 乘积给两个指数 r,s，均12的倍数。幂级数加部分分式精确给

    B_source^0(r,r)=−ε H_2(r+a),
    B_source^0(r,s)=ε[H_1(s+a)−H_1(r+a)]/(s−r), r≠s.  (7.5)

对 a=6、r=s=0 的 base，真实积分是 −ξ+H_2(6)，故 (7.5) 包括固定 shifted finite part，并未漏记 source 常数。

固定本行 degree d，另列 degree≤L。若 r≠s，则 H_1 的最大指标≤d+L+6<S_i，且 |r−s|=12m、1≤m≤2k；外分母由 lcm 的 12D_(2k) 付清，H_1 由 D_(S_i) 付清。若 r=s，则只能是 constant–constant 或 x^d–y^d，指标≤d+6；由于 d≤L，

    d+6 ≤floor((L+d+14)/2)=floor(S_i/2).

因此两个 LCM 都各支付 H_2 的一层分母。这逐源证明 c'_i 清整个原 B^0，两个 sign/shift、2与3及全部大素数均覆盖。

因为 floor(S_i/2)≥6k+7，D_(2k) 整除该 LCM，且

    D_floor(S_i/2) | lcm(D_floor(S_i/2),12D_(2k))
                   | 12D_floor(S_i/2),

PNT 给

    log c'_i=(3/2)(L+d)+o(k)   （对0≤i≤k统一），
    log C'_k=54k²+o(k²).                           (7.6)

以 c'_i 替换 top row clearers，底部仍取 (7.2)，完整整矩阵恒等式为

    b=Z'/[C'_k det(ell_k D)],  Z'∈O_K.

因此本文最终 all-prime 安全 upper 改为

    log Norm den(b)
      ≤[252+16G/π]k²+o_q(k²)
      =256.66497446449310048… k²+o_q(k²).           (7.7)

这里108来自 top Norm，144来自 d=2k−3 个 bottom clearers，16G/π来自同一实际 raw integer D 的 Norm。先前 (7.3) 是可独立采用的较弱基线，最终使用 (7.7)。

## 8. 数值与边界

    8G/π                 = 2.33248723224655…
    I                    =−0.440101490…
    absolute decay       = 4log2+8G/π = 5.105075954…
    relative decay       = 8G/π       = 2.332487232…
    all-prime safe upper = 252+16G/π  =256.664974464…

精确数值见同目录 JSON，以该机器高精度结果为准。新安全分母系数较旧族下降，解析衰减也从旧 CJ 降低；不能据此宣称更接近解决猜想。256.665 仍远大于5.105，没有正预算，没有不可约性/无理性终局。
