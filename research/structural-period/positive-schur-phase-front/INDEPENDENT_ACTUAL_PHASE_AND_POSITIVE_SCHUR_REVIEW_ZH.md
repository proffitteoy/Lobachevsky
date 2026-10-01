# 实际 phase 指数与保正 Schur 归约的独立审读

2026-10-01。结论：**绑定源稿在其明示范围内通过，无须修订。** 新增 actual Fourier-tail Laplace 下界确实补足真实 norm 指数；Γ 的严格单调性和唯一临界值成立；PSD Schur lemma 不要求 cross block 绝对小，能够保留 exact correction、恢复核心 positivity 与半秩因子。h/64、约h/128、adaptive phase front 及预算系数均核对正确。

这里的 phase 严格属于 relative-Gram norm／diagonal。Γ>0 既不证明 determinant 发生相消，也不证明 signed scattering eigenvalues 增大。当前所需细谱隙仍未证明。以下给出原对象上的完整逻辑核对，而非从 finite QA 推断全参数结论。

## 1 绑定版本与独立核验

被审正文：

`../lobachevsky-positive-schur-phase-front/ACTUAL_PHASE_FRONT_AND_POSITIVE_SCHUR_MULTISCALE_ZH.md`

14930 bytes，SHA256：

`6db6062af32c1ab1219be0820a2728ce2634f3b8d15b5e4c27f54621c0fca954`

作者脚本 SHA256：

`dce15aa6a73bde9b2f826b197d6c09519a190740fbae101da61748b1647cb0a9`

作者结果 SHA256：

`f1345b58440ac1268d5318d6e5ff7900a5ba429084139508a4aa186582417e02`

本次完整阅读正文、脚本、manifest，并沿已审链复核 relative normalization、端点 factorial 和 paid positivity。没有沿用旧稿曾撤回的“仅由 limsup 得精确率”措辞；本稿另给真正 lower bound，下面单独审查它。

独立 QA 使用 formal polynomial identities、带严格余项的 rational log/sqrt intervals、原 finite Fourier numerator 的 tail certificate，以及有大 cross entries 的 exact Schur examples。未导入作者代码，未近似任何真实或 p-adic period，未用浮点 eigenvalues。没有修改冻结输入或远端写入。

## 2 真实 signed Laplace 下界成立

固定 M,q,σ，a_σ=1，N/h→λ>1/2、d=O(√h)、d≥0。记 λ_h=N/h、z_h=k_h/h。此前已审精确换元给 relative diagonal 的 numerator：

    N_h(z_h)=∫_0^∞[w_σ(Mhx)/(Mh)]x^(2d)
       ·Π_h(x)/(x²+z_h²)²dx，
    Π_h(x)=∏_(l≤N)(x²+(l/h)²)^4
                         ·∏_(l≤N+h)(x²+(l/h)²)。

它与 γ_(h,k) 使用同一 (Mh) 尺度。原 upper estimate 是

    hK_(λ_h)(x)≤logΠ_h(x)
       ≤hK_(λ_h)(x)+8ε_N+2ε_(N+h)。                 (R1)

误差全 x uniform，为O(logh)。因此新 lower proof 没有更换测度或 normalization。

### 2.1 Saddle 处是原权的真实正贡献

a_σ=1 的 nonzero finite Fourier leading coefficient 不可被其它频率取消。选其 tail orientation ε_σ，存在固定 c,Y>0，使

    ε_σw_σ(y)≥cy e^−2πy/M，y≥Y。

目标 f_λ(x)=K_λ(x)−2πx 严格凹，f_λ′(0+)=3π>0，所以唯一 maximum x_*(λ)>0，且 T(λ)>K_λ(0)。

任取足够小的固定 saddle 邻域 J⊂(0,∞)。在 J 上，Mhx→∞ 一致，故原权的 tail lower bound 一致适用；z_h 始终位于固定 positive compact 区间，(x²+z_h²)^−2 有统一 positive lower bound。x^(2d) 的 log 绝对值至多常数·d=o(h)。由(R1)以及 λ_h→λ 的连续性，正贡献满足

    liminf h^−1log(positive contribution on J)
       ≥inf_(x∈J)f_λ(x)。

缩小 J，可让右边任意接近 T(λ)。这是真实 signed Fourier 权取定号后的贡献，不是对 absolute weight 的 lower bound 冒充 actual lower bound。

### 2.2 负物理紧区间不能抵消主指数

负贡献只可能来自原物理变量 y≤Y，即 normalized x≤Y/(Mh)。K_λ′(x)≤5π，所以该区域内

    K_(λ_h)(x)≤K_(λ_h)(0)+O(1/h)。

最终 x≤1，且 d≥0，因此 x^(2d)≤1，不产生额外 positive exponent。原 Fourier upper bound 与(R1)给负积分至多

    exp[hK_(λ_h)(0)+O(logh)+O(1)]。

这里无需把 λ_h 替换为 λ 后声称O(logh)误差；只需除以h再用连续性。由于 T(λ)−K_λ(0)>0，取 saddle 邻域的损失小于此差的一半，正贡献最终指数压过全部负部分。

所以 oriented numerator最终为正，且

    lim h^−1log|N_h(z_h)|=T(λ)。                    (R2)

共同 paid positivity 并非这个单个 diagonal lower bound 的前提；它在后面的全矩阵 PSD Schur 步骤中才额外需要。

## 3 Denominator、全部 nodes 与 norm 的真极限

已审 factorial formula 对全部 N<k≤N+h 给

    logγ_(h,k)=hW_(λ_h)(k/h)+O(logh)+O(d)，

uniform 包括两个 endpoint layers。因为1/h≤k/h−λ_h≤1，额外 log(k/h−λ_h) 的最坏损失也是O(logh)；其余 z^(2d) 因 z bounded away from0 只贡献O(d)。

W_λ(z) 在闭 strip λ≤z≤λ+1 上连续，端点使用0log0=0。因此 k_h/h→z 时，(R2)和 denominator给

    lim h^−1log|R_(σ,h)[k_h,k_h]|=T(λ)−W_λ(z)。      (R3)

最靠内的 k=N+1 满足 z_h→λ，给 right side Γ(λ)。实 symmetric matrix 的 operator norm至少是任意 diagonal绝对值；再结合既有 trace-based uniform upper estimate，就得到

    lim h^−1log||R_(σ,h)||=Γ(λ)。                   (R4)

这次 equality有完整 lower proof，不是把一个 limsup改写成等号。d、q、M只进入o(h)费用与固定 coefficients，因而 a_σ=1 时该 phase function在当前 family与normalization内是 universal。

高频 embeddings仍可使用既有 negative upper exponent；本稿没有替它们额外声称未证明的全频 exact phase formula。

## 4 Stationary 分支与 Γ′ 的精确代数化简

设 r=(λ+1)/λ，v=λ²/x_*²。原 stationary equation 等价于

    4 arctan√v+arctan(r√v)=π。

先在这个真实角度分支上工作，再用 tangent formula，得到

    r=4(1−v)/(6v−v²−1)，
    rv²−(6r+4)v+r+4=0。                             (R5)

不能仅解 quadratic 而不选分支。λ≥1/2 时1<r≤3；角度和随 v 严格递增。r=3 时 v=1/3；r趋1时 v趋tan²(π/5)=5−2√5。因此 actual branch 为

    1/3≤v<5−2√5<3/5。

Envelope derivative合法，因为 maximum唯一、interior且 second derivative严格负。直接求导给

    Γ′=4log(x_*²+λ²)+log(x_*²+(λ+1)²)
                         −8log(2λ)−2log(2λ+1)。

指数化、代入v,r后先得到

    expΓ′=(1+v)^4(1+r²v)/[256v^5(r+1)²]。

令 D=6v−v²−1、R=4(1−v)。两个完整 polynomial identities 是

    D²+vR²=(1+v)^4，
    D+R=(3−v)(1+v)。

故 source 的简式

    Γ′=log[(1+v)^6/(256v^5(3−v)²)]                 (R6)

成立。内部 ratio的log derivative分子为 v²+10v−15；在[1/3,3/5]严格负。在v=1/3时 ratio恰为3/4，所以

    Γ′≤log(3/4)<0。

独立 QA 比较了完整 formal polynomial coefficients，而非只采样99个v点。

## 5 两端、唯一临界值与额外有理区间核验

λ=1/2 时 x_*=√3/2。代入 I 原函数，stationary equation使所有含πx项消去，得到

    Γ(1/2)=(3/2)log3−2log2>0，

因为(3√3/4)²=27/16>1。

λ=1时 v=4−√13、x_*²=(4+√13)/3，同样的消去给

    Γ(1)=log[(7+√13)^4(16+√13)²/(2^8·3^9)]。

√13<11/3后，ratio严格小于

    2^12·59²/3^15=14258176/14348907<1。

Γ连续严格递减，因而 source 的唯一 λ_c∈(1/2,1)成立。λ=1/2在这里是显式函数的 endpoint；没有因此把 arithmetic certificate 的适用区间扩展到 λ=1/2。

独立 QA 还用有明确尾项的 rational log series 与 rational sqrt enclosure核验五个λ值。这里不使用浮点：对1≤x≤2，z=(x−1)/(x+1)，

    logx=2∑_(j=0)^(n−1)z^(2j+1)/(2j+1)+R_n，
    0≤R_n≤2z^(2n+1)/[(2n+1)(1−z²)]。

其它positive x用2的整数幂缩放，负 coefficient按 interval方向处理。sqrt用有理二分，明确验证 lower²≤radicand≤upper²。实际计算使用(R5)的小根 v=2(r+4)/(6r+4+sqrt((6r+4)²−4r(r+4)))，再令 X=λ²/v。stationary equation给

    Γ=4λlog((X+λ²)/(4λ²))+(λ+1)log(X+(λ+1)²)
                                      −(2λ+1)log(2λ+1)，

所以这些interval不需要任何浮点π或arctan值。

这个可复现 certificate另外给出

    Γ(7/8)>152178423/2500000000>0。

因此本审读附带得到更紧的 λ_c∈(7/8,1)。它不是主稿必须采用的修订，也不是对真实 period作近似；只是显式 universal phase function的一项额外严格有限点证书。

## 6 Phase 结论的准确含义

由(R4)：

- λ>λ_c 时，norm exponentially small，非零 period的actual node dominance可继续使用
- λ=λ_c 时，norm=e^o(h)，不能据此认定有界、趋零或趋无穷
- 1/2<λ<λ_c 时，norm确实 exponential growth，全块small-norm domination不再适用

这不决定 signed scattering eigenvalues。例如 source 的 P与S满足

    P=[[L+e,L],[L,L+e]]，e=L^−2，
    (SP)²=e(2L+e)I。

P的最大eigenvalue为2L+e，趋无穷；SP eigenvalues却趋0，且det(I−SP)=1−e(2L+e)→1。该精确matrix例与原family分开标识，说明norm phase不能直接改称determinant／resonance phase。

## 7 PSD Schur lemma 与大 cross block

设 P=[[A,W],[W^T,C]]>0，δ=||C||<a/2、a=|η|>0。因为 C≤δI，原positive Schur complement给

    A≥WC⁻¹W^T≥δ⁻¹WW^T，
    WW^T≤δA。

T=C−ηS_O是实 symmetric matrix。S_O²=I，所以T作为−ηS_O的norm perturbation可逆，||T⁻¹||≤1/(a−δ)。由quadratic forms，

    −εA≤WT⁻¹W^T≤εA，ε=δ/(a−δ)<1。

所以保留全部correction的

    A_eff=A−WT⁻¹W^T

满足(1−ε)A≤A_eff≤(1+ε)A，特别A_eff>0。W的绝对norm无需小；A很大时W也可以很大。独立QA刻意使每组W至少一个entry>1，且其构造允许cross entries随参数增长，避免只重复此前absolute-cross-small例子。

需要强调，这是PSD提供的quadratic-form relative estimate，不是entrywise positivity。η仍是固定真实period定向后的scalar，A_eff依赖η；它没有成为独立于period的原moment functional。

## 8 Core envelopes 的费用完整保留

正envelope core为

    E_core=A+aI−W(C+aI)⁻¹W^T。

因为0≤(C+aI)⁻¹≤a⁻¹I，且WW^T≤δA，

    (1−ε_0)A+aI≤E_core≤A+aI，ε_0=δ/a。

令 E_tilde=A_eff+aI。由前节relative estimate，

    (1−ε)E_core≤E_tilde
                   ≤[(1+ε)/(1−ε_0)]E_core。        (R7)

source 两端常数的方向均正确。取determinants后，log difference绝对值≤常数·nδ/a，当δ/a→0时成立。outer actual/envelope ratio的log绝对值≤常数·hδ/a。a固定非零但未知，threshold和constants可以依赖它；本稿未猜测uniform有效period下界。

当hδ→0时，这些费用为o(1)，不是未付h²误差。若η=0，根本不执行这项除法，而原continuous/envelope ratio已为1。

## 9 h/64 与约h/128 的完整常数

θ=1/64时，既有outer potential derivative lower bound积分给

    W_λ(λ+θ)−W_min(λ)
      ≥1/16+(25/64)log2>31/96。

source 的log3 upper bound可直接重建：2atanh(1/2)前三项为1+1/12+1/80，其剩余项严格小于1/336，总和为923/840。log2>56/81沿用正series的前两项。因此

    Γ(λ)≤Γ(1/2)<12043/45360，
    31/96−12043/45360=5209/90720=κ_0>0。

outer block于是有limsup exponent≤−κ_0。floor处理也正确：第一个outer node的offset严格大于1/64。所有product/factorial endpoint errors和d=O(√h)只增加o(h)。高频a≥2的upper exponent更小，所以相同安全cutoff也适用。

对每个固定非零period，outer δ/a最终趋零且hδ→0。PSD lemma给真正positive A_eff，原alternate S_I不变。以good/bad coordinate projections分拆后，matrix determinant lemma给

    |det(A_eff−ηS_I)|/det(A_eff+aI)
       =∏_(j≤r)|1−ζ_j|/(1+ζ_j)，
    r=rankΠ_bad≤ceil(floor(h/64)/2)。                (R8)

所以r≤h/128+1/2，是“约h/128”，不能在odd core时无条件写成floor(h/128)。source采用正确的ceiling及asymptotic写法。ζ=1的singular分支允许ratio为0；取finite cancellation log前须另有actual Δ≠0。

## 10 Adaptive phase front 与慢收敛参数

定义 gap G_λ(r)=W_λ(λ+r)−W_min(λ)。它对r严格递增，且G_λ(0)=0。在r=1/64处，uniform gap已经超过所有Γ的upper bound。所以Γ>0时，有唯一θ∈(0,1/64)满足G_λ(θ)=Γ。

固定r>0时，gap的λ derivative是

    ∫_0^r[8/(2λ+s)+2/(2λ+1+s)]ds>0。

Γ又严格递减，所以θ在positive branch严格递减，并在λ_c处趋0。Γ≤0时定义θ=0，没有强行寻找不存在的positive root。

finite h始终用λ_h，保留 W_(λ_h)(k/h)<T(λ_h)+h^−1/4 的nodes。被消去的每个node都有

    h[T(λ_h)−W_(λ_h)(k/h)]≤−h^3/4。

此前uniform diagonal estimate中的剩余log费用为O(logh)+O(d)=O(logh)+O(√h)。求trace只增加O(logh)。因此

    ||P_OO||≤exp[−h^3/4+O(√h)+O(logh)]，
    h||P_OO||→0。                                  (R9)

没有假设 λ_h−λ=O(1/h)，因为每个finite-h threshold先用实际λ_h计算。

由T、W的连续性和gap严格单调性，相应real cutoff趋于θ(λ)，离散计数相差至多1，所以n_h/h→θ(λ)。在critical λ=λ_c 时这仅给n_h=o(h)。慢速λ_h收敛可能控制其具体增长率，source没有擅自宣称某个固定h幂次。

## 11 多轮消元的范围与停止边界

每次update把new positive Gram夹在旧inner Gram的(1±ε)倍之间，因此任意principal subblock也满足同一matrix order。有限多轮中，原来exponentially small的下一层block仍小；exact corrections不丢失。

更一般，多层若要保持o(1)预算，足够要求累计outer/core log费用趋0，例如相应∑n_jε_j与∑|O_j|δ_j/a趋0。仅说每一步可逆或每个ε_j<1，不能自动保证无限增长层数没有累计费用。source的“误差总和可控”是这一类条件性允许，未声称任意无限次消元均免费。uniform exponential或(R9)类型误差即使累计至多h个node-elimination步骤，也仍可满足所需控制。

对fixed z处在positive diagonal band内部，(R3)给指数增长；在累积relative error趋零的同类updates中，该diagonal仍增长。任何包含它的outer block norm至少为其diagonal，因此small-outer-norm PSD lemma无法越过整个positive band。这是该方法的停止边界，不是否定其它能处理大block的方法。

这些操作始终是fixed-h Schur elimination。actual algebraic Loewner matrix的generator、outer determinant、Schur denominators及Vandermonde费用仍按先前exact identities跟踪；没有新增cross-h closed recurrence或factorial-content invariant。

## 12 Core gap 必要性、奇异分支与临界尺度

原指定零关系加共同paid positivity保证Δ≠0，故所有σ(Δ)≠0。在这个分支中，outer blocks最终可逆，core非奇异，(R8)的active factors均严格正，才可使用finite log sums。若不处于该分支，ζ=1或singular core应单独处理，不能对0取finite log。

当前arithmetic/envelope lower budget仍为(gK+o(1))h²。由(R7)及outer ratio费用，实际cancellation量等于新core factors的log deficit之和加o(1)。因此沿这一固定certificate要取得negative h² budget，至少要补偿该正量，且真正需要超过完整log envelope，而不是只超过其lower bound。

统一cutoff下，总factor数≤m_eff(h/128+1/2)。平均值论证给 source (7.1)中的128gK/m_eff。adaptive θ>0时，factor数≤(m_effθ/2+o(1))h，给2gK/(m_effθ)。这两式都是必要输入，不是足够条件或已知resonance。

critical θ=0时，factor数o(h)。若所需Ω(h²) aggregate deficit真能成立且active count非零，则最大log deficit为ω(h)，最小relative gap≤exp(−ω(h))。没有收敛速度时不能进一步写成某个确定h^α。m_eff=0、或者最终无active factors时，不能除以0；当前已付归约的cancellation为o(1)。

原Xi_id=0始终只用于指定embedding，其它zero periods仅按实际分支删除。没有通过Galois或p-adic操作传播未知period零关系。

## 13 Exact Schur correction仍可决定任意细gap

source 的2×2 example满足δ<1/2、c=√δ/2、q=δ/[4(1+δ)]、τ≥0。positive Gram的determinant为

    δ(1+q+τ)−δ/4=δ(3/4+q+τ)>0。

actual Schur core精确为τ，而删掉correction会留下q+τ。δ=2^(−2h)、c=2^(−h−1)、τ=2^(−h²)时，全部数据有理。独立脚本使用精确Fraction值。

所以PSD、relative closeness、交替S及algebraicity本身仍允许零gap或任意超指数小gap。该matrix例不保留原cyclotomic moment identities，source没有把它当成原q-family反例。下一步确须使用原finite Fourier／periodic arithmetic数据，而不能从abstract PSD lemma直接推出或排除共振。

## 14 独立 QA 与审定停止点

独立精确检查共1526项通过，包括：

- formal phase-branch、Γ′及core-width identities
- 5组带证明余项的rational phase intervals、4组positive front brackets
- 60组原finite Fourier leading coefficient／tail-radius certificates，以及M=12的实际sign-changing weight校验
- 48组cross entries>1的relative PSD bound、48组positive effective Gram与envelope比较
- 48组exact actual/envelope Schur factorization及恢复的半秩factor identity
- 8组两轮消元与直接Schur complement的exact一致性和relative费用
- 1024组h/64与half-rank rounding、50组adaptive margin幂次支配检查
- 80个zero／superexponential core-gap例及40个大norm、小signed spectrum例

作者405项结果逐字节复现。3份来源manifest的102条声明、89个唯一文件全部核对。完整输入／输出hash和计数见同目录JSON回执及SHA256SUMS。

复现：

    PYTHONDONTWRITEBYTECODE=1 python check_phase_positive_schur_independent.py
    PYTHONDONTWRITEBYTECODE=1 python verify_input_integrity.py

有限QA不承担真实Laplace limit或adaptive asymptotics；这些证明在第2–12节独立核对。绑定稿确实推进了可安全消去的region和保正core结构，但没有证明所需fine gap、新uniform arithmetic content、negative budget或原conjecture。当前版本可通过。
