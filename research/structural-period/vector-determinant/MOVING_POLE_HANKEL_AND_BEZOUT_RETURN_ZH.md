# 移动单极点 Hankel 的统一不定性，以及 Bezout 正矩回到同一 τ 的显式输入

2026-10-01。原创续稿，待独立复核。只在本目录写入数学报告与原创标准库精确检查；未远端写入，未运行第三方代码。**一般 Lobachevsky 猜想未证明。**

## 0. 结论先行

对已审的同一个周期泛函 τ_q，本稿选定一个真正增长的 rational/Hankel 输入：

    R_(ij,n)(x)=x^(i+j)/(x−Mn)， 0≤i,j≤n+1。

得到两个新的统一结论：

1. 其 period 依赖为秩1，determinant 自动回到 K[X_q]；全部 polynomial moments 与全素数 clearing 都可明确给出
2. 对每个非零原有理 q，这个矩阵对**所有充分大的 n、任意实 X_q**都是不定的。原因不是原 compact kernel 恰有某个负区间，而是本 τ 的 Bernoulli polynomial extension 自身：奇矩全为0，偶矩最终严格交替符号。原关系 Ξ_q=0、代数平移 X_q↦X_q+a 均不能修复其 period radical 上的正负平方

随后把已有的 Bezout 正测度完整、显式地提升为同一 τ 的另一组 rational inputs。其 moment Hankel 在物理特值正定，在仅 Ξ_q=0 下产生非零代数 determinant，原 period 系数仍恰为1。这个提升说明 positivity 修复**可以保留原 scalar target**，但确实换了输入族，不能称作对移动单极点矩阵的免费修补。

已有 Bezout 正化及其正性不是本稿的新定理。本稿新增的是：当前 τ 的普遍正性障碍、指定移动单极点 family 的 exact radical/成本，以及一个 bounded-degree algebraic representor 将旧正矩逐项实现为当前 τ 的原目标输入。剩下的困难重新落在同一正矩的实际 denominator/content/cofactor 预算；本文没有取得正的净预算。

## 1. 输入与去重

固定对象来自

- `../lobachevsky-periodic-functional/PERIODIC_VECTOR_FUNCTIONAL_AND_RETURN_LEMMA_ZH.md`，修订后独立审定的版本，SHA256 `e3b69f46dd333a53b483f8ef24e7aaa319b8f9e9dd065e20ed0d5231ab644d56`
- 其 `PERIODIC_VECTOR_FUNCTIONAL_INDEPENDENT_REVIEW_ZH.md`（以实际文件名和指纹见本目录 provenance）

本次读过并区别使用本地 `Lobachevsky/research/structural-period` 的：

- `BROWN_CYCLOTOMIC_FIXED_SIGN_CORRECTION_ZH.md` 及独立审稿：固定 degree、全实嵌入的 Bezout 正化，原 period 只增加代数 shift
- `BISECTOR_POLYNOMIAL_PART_ARITHMETIC_ZH.md`：负 polylog 的全 conductor-prime clearing；本稿只把其机制用于实际 μ_j，不冒充新 denominator 定理
- `BROWN_ACTUAL_TOP_RANK_HANKEL_ZH.md`：另一个 full-grid 最高层的真实 rank，并非本稿一极点 Hankel
- 已有 `combined-tail-hankel`、rank-one Schur/cofactor 路线：正 Hankel、二次容量衰减及实际 cofactor 成本早已出现，不把它们重包装为本次突破

以下 M≥3，`K=Q(ζ_M+ζ_M^(-1))`，q 是原本原上半圆方向的非零整数向量；清固定分母不改变问题。令

    θ_a=2πa/M， ν_a=sinθ_a/sinθ₁，
    c(k)=U_q(k)=Σ_a q_a sin(kθ_a)/sinθ₁∈O_K，
    Ξ_q=Σ_(k≥1)c(k)/k²。

同一已审泛函的 polynomial moments 与 pole values 为

    μ_j=τ_q(x^j)=−M^j/(j+1)Σ_(h=1)^M c(h)B_(j+1)(h/M)，
    τ_q((x−r)^(-1))=H_r(q)−X_q。

负/零极点沿前置稿规范；本稿所用 moving pole 是正整数 Mn，修复族另合法使用 r=0。取真实特值时 X_q=Ξ_q。辅助系数允许属于 K，但从未把原有理 q 的目标改成任意 K 线性独立性。

## 2. 本 τ 的 polynomial moments：奇矩消失、偶矩交替

### 2.1 奇矩恒为0

c 是周期奇序列，c(0)=0。Bernoulli 的对称式 `B_k(1−x)=(-1)^kB_k(x)` 由生成函数直接得到。h 与 M−h 配对，给

    μ_(2j+1)=0， j≥0。                                (2.1)

相同事实也可从明确的偶生成函数看到：

    Σ_(j≥0) μ_j t^j/j!
      =Σ_(a active) q_aν_a/[2(cosh t−cosθ_a)]。        (2.2)

(2.2)由 `Σ_(k≥1)sin(kθ)e^(kt)` 的几何和，在 Re t<0 先求和再延拓到0；因 θ_a≠0，不存在0处极点。

### 2.2 全 q 的最终交替定理

设 a 为最小活跃上半圆下标。定义有理 M 周期序列 v(k)：当 k≡a′ mod M 时为 q_(a′)，当 k≡−a′ 时为 −q_(a′)，其余为0。令 Q=max|q_a′|。

对 j≥1，Bernoulli Fourier 系数的直接分部积分给

    B_(2j+1)(x)=(-1)^(j+1)·2(2j+1)!/(2π)^(2j+1)
                    Σ_(k≥1) sin(2πkx)/k^(2j+1)。

这里绝对收敛。该式也可通过对 Bernoulli polynomial 的每个非零 Fourier coefficient 分部积分 2j+1 次得到；边界由 Bernoulli 对称和递推处理，不需要数值 period 输入。有限正弦正交再给

    μ_(2j)=(-1)^j M^(2j+1)(2j)!/[(2π)^(2j+1)sinθ₁]
                      ·Σ_(k≥1) v(k)/k^(2j+1)。        (2.3)

v(k)=0 对 k<a，v(a)=q_a≠0。置 s=2j+1，尾项相对首项满足

    |Σ_(k>a)v(k)/k^s| / (|q_a|/a^s)
      ≤(Q/|q_a|)(a/(a+1))^s[1+(a+1)/(s−1)]。          (2.4)

由一项加积分估计 `Σ_(k>a)k^(−s)` 即得。右侧严格趋0，并对 j 单调递减。取任意明确整数 j₀≥1，使 (2.4) 右侧<1，则对所有 j≥j₀：

    μ_(2j)≠0， sign μ_(2j)=(-1)^j sign(q_a)。          (2.5)

j₀可只用有理数幂与比较计算，不需要近似任何 Lobachevsky 值。更精确地，

    μ_(2j)=(-1)^j[q_a/(sinθ₁·θ_a)](2j)!θ_a^(−2j)
                ·[1+O_(M,q)((a/(a+1))^(2j))]。       (2.6)

这是一条 polynomial-moment 的渐近式，不是原猜想的 period 非零结论。

### 2.3 后续使用的有限 representor

令 t=#supp(q)。由 (2.2) 令 s=cosh t_var−1，对不同 active a 得分母 `d_a+s`，`d_a=1−cosθ_a>0` 互异。前 t 个 s 系数是

    (-1)^k/2 ·Σ_a q_aν_a d_a^(−k−1)， 0≤k<t。

若全为0，Vandermonde 迫全部 q_aν_a=0，矛盾。s 与 t_var² 的变量变换是非零对角的三角变换，故存在

    0≤j_*≤t−1， λ=μ_(2j_*)∈K×。                      (2.7)

于是固定 polynomial

    B_*(x)=x^(2j_*)/λ

满足 `τ_q(B_*)=1`，且完全不含 period。后面用它实现一个明确的代数 correction。λ的 inverse 可能有固定 q-dependent prime denominators，不能在输入系数账中省略。

## 3. 第一候选：移动单极点的增长 Hankel

取 n≥1，`r_n=Mn`、`h_n=n+2`，定义

    R_(ij,n)(x)=x^(i+j)/(x−r_n)， 0≤i,j≤n+1，
    G_n(X_q)=(τ_q(R_(ij,n)))， F_n(X_q)=det G_n(X_q)。

每个输入只有一个整数简单极点，但极点位置、矩阵大小和 polynomial quotient 次数都随 n 增长。对 k=i+j，

    x^k/(x−r)=Σ_(l=0)^(k−1)r^(k−1−l)x^l+r^k/(x−r)，

所以

    m_(k,n)=Σ_(l=0)^(k−1)r_n^(k−1−l)μ_l
                   +r_n^k(H_(r_n)−X_q)。             (3.1)

k=0时首和为空。最大 polynomial degree 为 `2n+1`，最高使用 μ_(2n+1)，pole cutoff 为 Mn；没有未记账的 quotient。

令 `v_n=(1,r_n,…,r_n^(n+1))^T`，则

    G_n=C_n+(H_(r_n)−X_q)v_nv_n^T。                   (3.2)

因此 F_n∈K[X_q]、degree≤1。前置的 scalar-return 引理适用，但 degree恰1及常数项非零不能仅由 rank1 声称。

### 3.1 整数 unimodular 的 period radical

将 monomial basis 换成

    1，(x−r_n)，(x−r_n)x，…，(x−r_n)x^n。

这是 determinant1 的整数三角换基。真实 congruence 后的矩阵是

    G_n ~ [[H_(r_n)−X_q, b_n^T], [b_n,C_(rad,n)]]，
    b_n=(μ₀,…,μ_n)^T，
    C_(rad,n)[i,j]=μ_(i+j+1)−r_n μ_(i+j)， 0≤i,j≤n。 (3.3)

无论 C_rad 是否可逆，adjugate 公式都给

    F_n(X_q)=(H_(r_n)−X_q)det C_(rad,n)
                 −b_n^T adj(C_(rad,n))b_n。           (3.4)

这保留了真正的有限 rank/连接结构，未捏造非零 cofactor。

### 3.2 全参数不定性

对 radical 中的 polynomial `f_j=(x−r_n)x^j`，0≤j≤n，平方值精确为

    τ_q(f_j²/(x−r_n))
       =μ_(2j+1)−r_n μ_(2j)=−r_n μ_(2j)。             (3.5)

由 (2.5)，当 n≥j₀+1 时，j=j₀、j₀+1 给一正一负。故

    G_n(X) 对所有实 X、所有 n≥j₀+1 都是不定矩阵。     (3.6)

结论不使用 Ξ_q=0。特别在原反证假设下，它仍不定；改变 X 为 X+a（任意固定代数或实 a）只改变 (3.3) 左上角，不能修复这两个 radical 平方。

不定性不等于 determinant 为0；本文没有用 (3.6) 宣布 F_n(0) 必消失。准确失败项是：该 family 不能从正 Gram 得到非零性或 Vandermonde-square 正积分。

## 4. 不是一个可由固定 polynomial multiplier 消掉的偶然符号

**定理。** 在指定实嵌入，对任意非零实系数多项式 A(x)，二次型

    P↦Λ_q(A(x)P(x)²)

不可能在全部实多项式 P 上半正定，也不可能半负定。

证明：若 A 的偶部非零，设其最高偶次项为 d_(2l)x^(2l)。由 (2.6)，固定各阶 μ_(2j+2k) 的比值是有符号的 polynomial-in-j 主项，最高 k=l 压过所有较低偶次项；因此

    Λ_q(Ax^(2j)) ~ d_(2l) μ_(2j+2l)

最终严格交替符号。A 的奇部不贡献这些平方。

若 A 是非零奇多项式，则两个 monomial 的对角平方 `Λ_q(Ax^(2j))`、`Λ_q(Ax^(2j+2))` 都为0。但

    Λ_q(Ax^(2j+1))=Λ_q((xA)x^(2j))

由上一情形对充分大 j 非零。所以在 span{x^j,x^(j+1)} 上出现 `[[0,b],[b,0]]`，有正负值。证毕。

因此，对固定极点 r 和非零固定 polynomial multiplier B，radical 上出现的 `A=B(x)(x−r)` 仍不能使整个无限 polynomial space 正化。本文没有排除随 n 改变、degree/height也增长的专门有限截断修补；那需要重记 degree、分母及真实矩。也没有把 u 变量上的既有 Bezout 正化误当作 x 变量上的 polynomial multiplier：两个 functional realization 不同。

## 5. 第一候选的全部有限处成本

这里可以比前置泛函的通用 factorial certificate 更直接。原 c_q 的 Fourier 字母全部是 primitive M 次根。Eulerian recurrence 从 `Li₀(z)=z/(1−z)` 出发给

    Li_(−j)(z)=A_j(z)/(1−z)^(j+1)， A_j∈Z[z]。

原 mean0 解析 germ 的第 j 阶导数就是

    μ_j=1/(ζ−ζ^(−1)) Σ_a q_a
            [Li_(−j)(ζ^a)−Li_(−j)(ζ^(−a))]。

令 `c_M=Φ_M(1)`。利用 `c_M/(1−ζ^a)∈O_(Q(ζ))` 以及 `M/(ζ−ζ^(−1))∈O_(Q(ζ))`，得到

    M c_M^(j+1) μ_j∈O_K。                            (5.1)

第二个整性可由 ξ=ζ² 的阶 N|M 及 `N/(1−ξ)=−Σ_(k=1)^(N−1)kξ^k` 直接核验。此处继承旧 Abel polynomial-part 稿的已审机制，未把它当成新定理。

H_(Mn) 被 L_(Mn)² 清入 O_K；r_n 的所有幂都是整数。因此可取

    E_n=M c_M^(2n+2)L_(Mn)²，
    E_n G_n(X)∈Mat_(n+2)(O_K[X])，
    E_n^(n+2)F_n(X)∈O_K[X]。                         (5.2)

这是覆盖全部 p、全部 prime powers 与 conductor primes 的证书。逐 p 成本显式为

    v_p(E_n)=v_p(M)+(2n+2)v_p(c_M)+2⌊log_p(Mn)⌋。

当 M 非 prime power，c_M=1，但 M 和 LCM 成本仍在。其 determinant clearing 对数上界为

    (n+2)log E_n=[2M+2log c_M]n²+o(n²)。              (5.3)

(5.3)仅是当前证书的成本，不是最简 denominator ideal 的下界。该 family 的正性已经失败；我们没有再用未证小量或未证 nonzero 来伪造一个净预算。

## 6. 能否保留原 target 作正化：给出实际 τ 输入，而不只引用一句 Bezout

现成的全 q Bezout theorem 采用 compact variable u。记 active factors

    Φ(u)=Π_active(1−2cosθ_a u+u²)，
    Q(u)=Σ_active q_aν_a Φ(u)/(1−2cosθ_a u+u²)，
    R_q(u)=Q(u)/Φ(u)。

已有审定证明 `gcd(Q,Φ)=1`。取 `UQ≡1 mod Φ`、`deg U<deg Φ`，再取一个固定整数 C，使

    S=U+CΦ

在全部实嵌入及0≤u≤1严格为正。于是

    w⁺(u)=(-log u)Q(u)²S(u)/Φ(u)>0

除有限零点外成立。定义固定 polynomial

    W(u)=[Q(u)²S(u)−Q(u)]/Φ(u)∈K[u]。                (6.1)

若 t=#active，则 `deg W≤4t−4`。已有 positive measure 的 period identity 是

    w⁺(u)=(-log u)[R_q(u)+W(u)]。

这些是既有 Bezout 正化，本文没有重新声称发明此正性。

### 6.1 同一 τ 内的精确 lifting

写 `W(u)=Σ_(l=0)^e W_lu^l`，定义

    a_k=Σ_(l=0)^e W_l/(Mk+l+1)²∈K，
    R_k⁺(x)=−1/(x−Mk)+a_k B_*(x)， k≥0，              (6.2)

其中 B_* 是 (2.7) 的固定 degree polynomial、τ_q(B_*)=1。故

    τ_q(R_k⁺)=X_q−H_(Mk)(q)+a_k。                    (6.3)

这一步是本文新增的 compatibility construction：没有改 τ 的 Bernoulli moments，没有给未知 period 引入归一化因子，也没有把 Ξ_q 换成 Ξ_q+a₀ 后再当作零。

由 c 的 M 周期性，绝对收敛直接给

    Ξ_q−H_(Mk)=∫₀¹u^(Mk)(−log u)R_q(u)du。

因此 (6.3) 在 X_q=Ξ_q 处恰等于

    m_k⁺=∫₀¹u^(Mk)w⁺(u)du。                         (6.4)

这个修复确实改了 growing rational input family：每个 entry 的 pole 是 M(i+j)，另加一个明确的 bounded-degree polynomial。它不是在 (3.3) 左上角加常数，亦不是一个固定 x-polynomial multiplier；所以不违反第4节的障碍。

### 6.2 正定、原单关系非零与真实 rank-one period

取0≤i,j≤n，`h=n+1`：

    G_n⁺(X)=(τ_q(R_(i+j)⁺))=A_n⁺+X·11^T，
    A_n⁺[i,j]=−H_(M(i+j))+a_(i+j)∈K，
    F_n⁺(X)=det G_n⁺(X)∈K[X]。                       (6.5)

由 (6.4)，G_n⁺(Ξ_q) 是函数 `1,u^M,…,u^(Mn)` 在正测度 w⁺du 下的 Gram，对所有 n 正定；同一结论在每个真实 transported embedding 的相应 Ξ_σ 处成立。

所以仅在原指定假设 `Ξ_q=0` 下，

    A_n⁺=G_n⁺(Ξ_q)>0， F_n⁺(0)>0， F_n⁺(0)∈K×。       (6.6)

没有令其它 Ξ_σ 为0。F_n⁺ 的 degree 事实上恰1，因为在物理特值的正定 matrix 上，rank-one determinant lemma 给

    F_n⁺(X)=det G_n⁺(Ξ_q)
        ·[1+(X−Ξ_q)·1^T G_n⁺(Ξ_q)^(-1)1]。            (6.7)

括号中一次系数严格正。式(6.7)是实际连接/finite-rank 表示，不把其中未知 period 当作代数数；完整 F_n⁺ 的系数之所以在K，是 (6.5) 的独立代数定义。

## 7. 正化族的实际成本与尚缺之处

设固定正整数 E_W 清除 W 的全部 K-coefficient 分母。原 c 已整。置

    N_n=2Mn+e+1， C_n=E_W L_(N_n)²。

则

    C_n A_n⁺∈Mat_h(O_K)，
    C_n^h F_n⁺(X)∈O_K[X]。                            (7.1)

这直接覆盖全部 primes。B_* 的固定 denominator 在 rational inputs 中真实存在；(6.3) 已证明其与 μ_(2j_*) 精确取消，所以 (7.1) 可以合法采用 output certificate。若在 vector/local proof 中拆开估计 B_*，必须记入该固定分母，随后证明相消，不能仅称“固定”便删除其随 determinant size 重复的费用。

(7.1) 的普通清分母对数为

    h log C_n=4M n²+o(n²)。                            (7.2)

这同样不是最简 content/ideal 的下界。

为直观检查此 certificate 的能力，把正测度推到 y=u^M∈[0,1]，总质量 m₀⁺>0。用 monic shifted Chebyshev polynomial 的上界 `sup_[0,1]|p_j|≤2^(1−2j)`，Gram determinant 的最小 monic norm 乘积给

    0<det G_n⁺(Ξ_q)≤(m₀⁺)^h·4^(−n²)。                (7.3)

这是本 positive Hankel 的 elementary bound，不是未证 asymptotic equality。

其它 embeddings 的 A_n⁺ entries 由有限 harmonic sums 与固定 W coefficients 一致有界，故普通 Hadamard 界给 `|σF_n⁺(0)|≤exp(O_(M,q)(n log n))`。令 r=[K:Q]，在 Ξ_q=0 的范数反证中，仅把 (7.1)–(7.3) 合并，得到的指数证书为

    [4Mr−log4]n²+o(n²)>0。                            (7.4)

所以**这组给出的证书不能形成矛盾**。这不是实际 denominator 或 determinant rate 的最优下界，也不证明任何更精细 vector/Smith/content 方法必然失败。真正剩余的是旧正化 Hankel 的实际 positive content、cofactor/normalization 或更强的可审查容量预算。本文只证明了同一 τ 可以诚实承载它，没有消除这些成本。

## 8. M=12、q=(1,−2) 的精确小规模诊断

只用 Q(√3) 的有理二坐标运算，无周期近似值。

由同一 μ 定义，

    μ₀=−2+3√3， μ₂=14−24√3， μ_(odd)=0。

第一候选 n=1、r=12 的两个 radical vectors 为 `(x−12)` 与 `x(x−12)`。其平方值为

    24−36√3<0， −168+288√3>0。

这是同一3×3矩阵、任意 X 下的精确不定证书，不依赖有限搜索。脚本另外检查 n=2 的 congruence 与 determinant 仍为一次。

Bezout correction 可明确取

    Φ=1−u²+u⁴， Q=−1+3√3u−u²，
    U=1/12+(√3/8)u−u²/24−(√3/8)u³，
    S=U+Φ。

直接 polynomial division 给 `UQ≡1 mod Φ`。利用 √3<2，U 的两嵌入 coefficient absolute-sum 都≤5/8，而 Φ≥3/4，所以 S≥1/8，两嵌入均成立。完整 correction 是

    W=25/12−(75√3/8)u+(749/24)u²−(49√3/8)u³+u⁴。

可取 E_W=24；且

    B_*=1/μ₀=(2+3√3)/23。

因此这里 (6.2) 的 polynomial part 甚至只有 degree0，但其 23 分母与 μ₀ 的相消在脚本中明确核验。

原创脚本检查 corrected n=0,1,2 的完整 determinant coefficient、degree1、scalar return 与 `24·L_(24n+5)²` 的全 coefficient clearing。所有大有理系数保存在 `exact-checks.json`，正文不把它们的有限非零当成一般证明；一般正定与 (6.6) 来自全参数积分论证。

## 9. 交付和边界

- `check_vector_determinant_exact.py`：原创 Python 标准库，含 Q(√3) 运算、Bernoulli moments、polynomial Bezout、exact determinants 与 denominator checks
- `exact-checks.json`：上述有限 QA 的完整输出
- `PROVENANCE.json`：输入与交付物指纹

本次统一新结论是 canonical τ polynomial extension 的符号障碍，以及其在一个 explicit growing family 上的不可由 target shift 修复的不定性。积极接口是明确构造 (6.2)，它保留原单一 Ξ_q，在同一 τ 中实现已经知道如何正化的矩；这不等于新完成了旧 cofactor/finite-prime 问题。

没有未知 period 的数值 Galois 传播，没有 orbit vanishing，没有把原有理关系改成任意 K 系数独立性。原猜想及有用的正净预算均仍未证明。
