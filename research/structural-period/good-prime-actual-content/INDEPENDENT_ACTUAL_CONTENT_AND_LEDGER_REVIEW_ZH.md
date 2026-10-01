# 实际常数平方节点内容及全局账目的独立审读

2026-10-01。结论：**绑定源稿按其明示范围通过，无须修改。** good-prime 实际常数内容、精确 Newton 除法费用、导数损失、simple-pole 费用、determinant 换基、conductor stripping、全嵌入精确尺度及渐近常数均成立。该结论不是负净预算或原猜想证明；全部实嵌入的足够强解析主率仍须另证。

## 1 绑定版本和独立性

被审正文：`../lobachevsky-good-prime-actual-content/ACTUAL_SQUARE_BASIS_CONTENT_AND_GLOBAL_BUDGET_ZH.md`，15952 bytes，SHA256：

`e04a398b8d3db314a5d8fd6d8829b25088944c85ab197873feca6bbecb08cbdb`

作者 QA：`check_actual_square_basis_content.py`，11184 bytes，SHA256：

`2fd957524804ae8a91f2e536a16ab5829d3dff88e9889e4462266982c7f155c2`

作者结果 `exact-checks.json` 的 SHA256：

`b1d4fff855173f5608f34954cc9cb01e2a2edf1e2c403b0adf511b62432dd7cd`

已逐一验证作者 manifest 内全部8项文件的字节数和 hash；完整阅读作者脚本后重跑，输出与作者冻结 JSON 逐字节相同。另写标准库 Fraction／cyclotomic-power-basis 实现，不导入作者脚本，不使用数值实 period，也不修改任何输入。完整输入／输出绑定见 `AUDIT_PROVENANCE.json`。

任务继承的已核主线参考为 `d5b0877bccc2f4c27335ce2d60d7e4f4774ecc67`；该事实作为上游提供的背景记录，不冒充本审读重新获取的远端状态。本次审定对象是这里冻结的本地原始文件。没有远端写入。

## 2 精确对象和所审定结论

固定 M≥3、原非零整数方向 q、K=Q(ζ_M+ζ_M⁻¹)。原周期 c(k)∈O_K 为奇函数，c(0)=0。定义

    μ_n=−M^n/(n+1)∑_(b=1)^M c(b)B_(n+1)(b/M)，
    m_e=(2e+1)(−1)^e μ_(2e)，
    H_j=∑_(k=1)^j c(k)/k²。

ℳ_X 定义在 polynomial part 与有限 simple principal parts 的直和上：

    ℳ_X(t^e)=m_e，  ℳ_X((t+j²)^−1)=X−H_j， j∈MZ_(≥0)。

取 h≥1，N,d≥0，J=N+h，D_n(t)=∏_(k=1)^n(t+(Mk)²)，

    A_ij=ℳ_0(t^(d+i+j)D_N(t)^6/D_J(t))，
    Δ=det A，  0≤i,j<h，
    T=max{MJ,2d+4h+12N−3,1}。

对 p∤M，每个 p 上的 place 都规范 v_𝔭(p)=1。审定的充分下界为

    v_𝔭(Δ)≥12h v_p(N!)+4∑_(i<h)v_p(i!)
                   −h v_p((2J+1)!)−2h⌊log_p T⌋。       (R1)

该定理不需要 Ξ_q=0，不需要给真实 period 赋 p-adic 值，也不假设 Δ≠0。若 Δ=0，按 v(0)=+∞ 理解即可。源稿将原实反设用于后续非零性，而未用于证明这个有限处界，逻辑顺序正确。

## 3 平方节点基真正作用于同一个实际矩阵

每个 D_i 是整数 monic polynomial，所以从 1,t,…,t^(h−1) 到 D_0,…,D_(h−1) 的换基矩阵 C 为整数 unitriangular。由 ℳ_0 线性，

    A′=CAC^T， det A′=det A，
    A′_ij=ℳ_0(F_ij/D_J)，
    F_ij=t^dD_N^6D_iD_j。

记 E=d+6N+i+j，C_ij=(N!)^12(i!j!)²。对任意整数 x，

    D_n(−M²x²)=M^(2n)(n!)² binom(n−x,n)binom(n+x,n)。

包括负 x 时两边均由 polynomial identity 定义；广义 binomial 在所有整数上取整数值。因此 F_ij(−M²x²)/C_ij 在 Z 上整数值。这个断言确实包括 t^d、N=0、i=0 或 j=0，也包括 d=0。

不能到这一步就对 F_ij/D_J 用 bounded measure。源稿没有这样做，而是先除法，再分别处理 principal parts。这个区别是本次新界合法的关键。

## 4 连续节点除法引理的完整证明

设 W/C 在 Z 上整数值，deg W≤D，P_s(x)=(x−b)_s，s≥1，b∈Z。有限差分系数 a_k=Δ^kW(b) 属于 CZ，且

    W(x)=∑_(k=0)^D a_k(x−b)_k/k!。

对 k<s，这些项的次数小于 s，只进入 remainder；对 k≥s，精确有

    (x−b)_k=P_s(x)(x−b−s)_(k−s)。

所以 polynomial quotient 的精确表达式为

    Q(x)=∑_(k=s)^D a_k/[s! binom(k,s)] · binom(x−b−s,k−s)。  (R2)

若 D<s，则 Q=0。其余情形中，对任意 prime p，Legendre 公式每个 floor 差为0或1，且 r>⌊log_p k⌋ 时均为0。因此

    v_p binom(k,s)≤⌊log_p k⌋≤⌊log_p D⌋，
    binom(k,s) | lcm(1,…,D)。

于是

    (s!L_D/C)Q ∈ Int(Z)。                            (R3)

这里证明的是整个 quotient 的整数值性，不是选取几个点作推测。由非负整数在 Z_p 中稠密以及 polynomial 连续性，(R3) 也给其在 Z_p 上的整数值性。

### 4.1 为什么乘 x 后的 quotient 完全正确

先在 t 中写 F=D_JQ+U，deg U<J。取

    W(x)=xF(−M²x²)，s=2J+1，b=−J，D=2E+1。

因

    (x+J)_(2J+1)=x∏_(k=1)^J(x²−k²)，
    D_J(−M²x²)=(−1)^JM^(2J)∏_(k=1)^J(x²−k²)，

W 关于 P_s 的 quotient 正好为

    (−1)^JM^(2J)Q(−M²x²)。                          (R4)

余项 xU(−M²x²) 的次数≤2J−1<2J+1，故没有未支付的额外 polynomial correction。这个次数检查也解释了为什么 d=0 无须 numerator 自身在0有零。

由 (R3)–(R4)，对 p∤M，

    v_p Q(−M²x²)≥v_p(C_ij)−v_p((2J+1)!)−⌊log_p(2E+1)⌋。

x↦x/M 是 Z_p 的自同构，故同一界用于 Q(−x²)。仅这里去掉 M^(2J)；p|M 时绝不如此操作。

## 5 导数损失、p=2 和 bounded measure 的应用

对任意 Z_p 整数值 polynomial G，deg G≤D′，其 Newton coefficients 在 Z_p。生成函数直接给

    d/dx binom(x,k)=∑_(j=1)^k (−1)^(j−1)binom(x,k−j)/j。

因此 L_(D′)G′ 在 Z_p 上整数值，亦即导数至多损失 ⌊log_p D′⌋。此证明包括 p=2；没有除以未付费的2，也没有借用偶对称带来的额外消去。

将上一节的局部 normalization 施于 G(x)=xQ(−x²)，其次数≤2r+1，r=E−J≥0。已冻结有限处输入为

    ℳ_0(Q)=∫G′(x)dη_q， ||η_q||_𝔭≤1， p∤M。

这里被积分的是 polynomial。bounded measure 的非 Archimedean 范数界随后给

    v_𝔭ℳ_0(Q)≥v_p(C_ij)−v_p((2J+1)!)
                     −⌊log_p(2E+1)⌋−⌊log_p(2r+1)⌋。  (R5)

r<0 时 Q=0，源稿已明确将该分支分开，未对负数取对数。证明只用了 p∤M 处的已核 bounded-measure 表示，没有把全部 rational function 塞进存在真 poles 的积分。

## 6 Residues 与 finite harmonic endpoints 的独立核对

设 s_k=−(Mk)²。直接相乘可得

    D_J′(s_k)=(−1)^(k−1)M^(2J−2)(J−k)!(J+k)!/(2k²)。

它与 M^(2J−2)(2J)! 的商之倒数为

    M^(2J−2)(2J)!/D_J′(s_k)
       =(−1)^(k−1)2k² binom(2J,J−k)∈Z。

因此源稿的整除方向正确。由平方节点整数值性，F(s_k)∈C_ij Z。对 ρ_k=F(s_k)/D_J′(s_k)，p∤M 时得

    v_p(ρ_k)≥v_p(C_ij)−v_p((2J)!)。

另一方面，c(k)∈O_K 直接给

    v_𝔭(H_(Mk))≥−2⌊log_p(MJ)⌋。

所以

    v_𝔭(−∑ρ_kH_(Mk))≥v_p(C_ij)−v_p((2J)!)−2⌊log_p(MJ)⌋。 (R6)

这个估计逐项支付所有未消去 pole 的费用。源稿没有假定 near-pole classes 上的额外相消，也没有把它们误认成连续 integrand。k≤N 或 k≤max(i,j) 时 numerator 的实际零只让某些项消失，不会损害该界。

唯一 polynomial／principal-part 分解给

    A′_ij=ℳ_0(Q_ij)−∑_(k=1)^Jρ_kH_(Mk)。

因为 2E+1≤2d+12N+4h−3≤T，2r+1≤T，MJ≤T，且 v_p((2J)!)≤v_p((2J+1)!)，(R5) 与 (R6) 合并恰得源稿 (5.4)。在 determinant 的每个 Leibniz 项中，i! 与 j! 分别遍历全部行、列，故总额为4∑v_p(i!)，得到 (R1)。没有丢失 h，也没有误把 entry 换基因子写成 determinant 的额外分母。

## 7 Conductor 接口和全有限处整性

源稿引用的 pure 与 mixed β_p(r) 均是 r 的单调不减函数，所以 r_ij≥r_0=d+5N−h 给

    v_𝔭(Δ)≥hβ_p(r_0)≥−b_p，b_p=max(0,−hβ_p(r_0))。

Mixed 的 Q′ 必须是原 antisymmetric coefficient 的准确 fiber sums；Q′=0 和 m=2 分支可删去 lower core，不依赖任何 lower real period 为零。一般 mixed 充分条件由

    a(5λ−1)>(λ+1)/(p−1)

等价改写为 λ>[a(p−1)+1]/[5a(p−1)−1]≤1/2。故固定 mixed M、N/h→λ>1/2 时最终 b_p=0；pure conductor 只需 O(h)。所有这些结论都只是足够的安全界，不是实际内容的必要条件或最优值。

定义源稿的正有理数 S、S_good 和 C_cond。每个 p∤M 由 (R1) 给 v_𝔭(Δ)≥v_p(S_good)，每个 p|M 由 conductor 界清掉负赋值。因此

    Z=C_cond Δ/S_good∈O_K。

S、S_good 可小于1，这不影响该结论。清除所有有限处负估值是数域代数整性的判据；规范 v_𝔭(p)=1 后，这里不需要额外补乘 ramification index 或 residue degree。

非零性另用已审 paid positivity：选定 d=O_(M,q)(√h) 的充分常数，并使用其整体符号约定，只有在指定实 embedding 的反设 Ξ_q=0 下才获得 Δ>0。于是同一个 Z 非零，其 norm 是非零整数，log|Norm Z|≥0。源稿没有将该反设传播至其它 embeddings。

## 8 精确尺度、conductor stripping 与渐近常数

源稿定义

    Ā_(σ,ij)=(Mh)^−2(d+5N−h+i+j+1) σ(A_ij)。

每个 determinant permutation 的尺度指数均为

    2h(d+5N−h+1)+4∑_(i<h)i=2h(d+5N)。

所以 (7.4) 是精确恒等式，包括 N=0 及部分 entry 缩放指数为负的情况。又

    −log S_good=−log S+∑_(p|M)v_p(S)log p，

conductor stripping 项在 (7.5) 中确实应取加号。这个费用不能因选参使 conductor entries 整而免费删除。

独立 Stirling 计算给

    12h log(N!)+4∑_(i<h)log(i!)−h log((2J+1)!)
       =10Nh log h
        +h²[12λ logλ−10λ−1−2(λ+1)log(2λ+2)]+o(h²)。

主项保留实际 N 的 10Nh log h，因而不需要 N/h→λ 的收敛速度。对 fixed p，Legendre 主项分子为

    12Nh+2h(h−1)−h(2N+2h+1)=10Nh−3h。

各 factorial floor 误差及 −2h⌊log_p T⌋ 均为 O_p(h log h)，故 (8.2) 成立。d=O(√h) 的额外尺度费用 O(h^(3/2)log h)=o(h²)。这些核对恰给源稿 (8.1)–(8.3) 的所有常数和符号。

ψ(T)=log lcm(1,…,T) 在该式中仍是实际 arithmetic term。审定过程中没有使用或暗中假定 ψ(T)∼T；源稿也没有凭该常数账声称负净预算。

## 9 全嵌入、满秩 correction 和 signed Heine 上界

源稿重新定义

    Ξ_σ^an=∑_(k≥1)σ(c(k))/k²，

是合法的 absolutely convergent 实级数。σ 只作用于原代数 coefficients；新的 Fourier weight 可由这些 transported coefficients 独立构造并重新应用已核积分恒等式。未对未知 period 当作 K 元素实施 σ。

因为 G_σ(Ξ_σ^an)=σ(A)+Ξ_σ^anB，实际矩阵必须为 continuous Gram 减去 Ξ_σ^anB，故 (9.1) 的负号正确。对 E_h=D_J/D_N，

    B=V diag(β_k)V^T，
    β_k=s_k^dD_N(s_k)^5/E_h′(s_k)， N<k≤J。

精确恒等式

    ∏_(N<k≤J)E_h′(s_k)
       =(−1)^(h(h−1)/2)(det V)²

给出 (9.2) 的符号及非零性。其它 embeddings 的 correction 是满秩，不能当作秩一端点修正。原单一零关系不能消掉这些 Ξ_σ^an。

连续部分虽然可以变号，但所有绝对 moments 都有限：0附近无实际 pole，无穷远指数尾压过任意固定次数；离散部分只有 h 个原子。故 signed Heine identity 可由行列式展开与有限 Fubini 严格推得，再取绝对值获得源稿 (9.3)。该式是合法上界，而不是其归一化 h² 主率的计算。

一个后续研究接口：若 Ξ_σ^an≠0，(9.3) 右端只取全部 h 个负节点的贡献恰为

    |Ξ_σ^an|^h |det B|。

因此 total-variation 方法不能省略它。但这是 majorant 的下界，绝不能反向当成实际 |σ(Δ)| 的下界，因为实际 signed determinant 仍可能存在抵消。本审稿没有借此宣称任何路线不可能成功。

## 10 独立原创精确 QA

`check_good_content_independent.py` 仅用 Python 标准库。它递归生成 Φ_M，在 Q(ζ_M) 的完整 integral power basis 中计算，c(k) 从原整数 q 的正弦比 recurrence 构造，moments 从精确 Bernoulli 定义构造；不导入作者实现。

覆盖 M=3,4,5,6,7,8,9,10,12,15,16,18,20,21,24,30，38个原整数 q 方向，418组实际矩阵。参数包含 N=0、d=0、zero quotient、h=1、negative r_0、mixed／pure conductors、good p=2；最大 T=180，逐例测试全部 p≤T+7 的 good primes。全局整性另以完整 power-basis 坐标清分母检查，未仅依赖有限 prime 列表。

重要计数：

- 627组一般 integer-valued quotient 的完整 Newton-coefficient 整性证书，627组 derivative 证书，627组完整 polynomial division identity
- 2090组平方节点 quotient 证书、2090组平方节点导数证书、2090组完整 principal-part 重建
- 8664组 residue denominator 精确恒等式和整除检查
- polynomial part、pole part、actual entry 各36351个局部下界
- 6427个 determinant 局部下界，其中165个 good p=2 检查
- 418组 unimodular determinant equality、418组 period matrix 满秩公式、418组全部有限处的整性
- 76组实际矩阵的精确尺度恒等式

原矩阵的 polynomial quotient 独立采用无穷远反向级数算法；平方节点变换矩阵采用 long division；两者通过 determinant 精确相等进行交叉核验。Newton 整数值测试检查所有必要 finite differences，因而在每个有限测试实例上是完整 polynomial certificate，而非只验几处函数值。

cyclotomic power-basis 坐标的局部下界只是所有 p 上 places 的安全整性证书，没有冒充指定 ramified place 的精确数值。有限 QA 不承担全参数定理；一般证明在第3–9节。

复现：

    PYTHONDONTWRITEBYTECODE=1 python check_good_content_independent.py

结果保存在 `independent-exact-checks.json`；作者复现输出保存在 `author-qa-rerun.json`。

## 11 审定范围和停止点

源稿可按当前文字通过独立审读。此次真正完成的是实际代数常数 A(0) 的一个充分 good-prime content certificate，以及与既有 conductor 界相容的完整 norm ledger。它既非最优性结论，也非全系数 Gauss 内容的必要条件。

下一项尚缺工作是同一 normalized determinant 在全部实 embeddings 的严格 h² 上界，包含非指定 embeddings 的 full-rank period correction，并与 lcm、conductor stripping、λ 和 M 的全部已列常数比较。现有结果只匹配 h²log h 尺度，不能据此宣布剩余预算为负或一般 Ξ_q≠0。
