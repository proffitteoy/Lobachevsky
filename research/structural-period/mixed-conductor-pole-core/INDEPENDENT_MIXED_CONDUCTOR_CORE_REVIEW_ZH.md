# Mixed conductor 支撑分类与实际常数归约的独立审读

2026-10-01。结论：**通过，无须修改绑定源稿。** 精确支撑分类、shell 极点赋值、lower-conductor 实际常数分解、Laurent 尺度与充分选参下的 conductor-prime 整性均成立。本文独立核对其证明及实现；这些结果不包含 good-prime 问题、正内容、全部实嵌入的净预算或原猜想证明。

## 1 绑定版本与核验范围

被审正文：

`../lobachevsky-mixed-conductor-pole-core/MIXED_CONDUCTOR_SUPPORT_AND_ACTUAL_CONSTANT_CORE_ZH.md`

15280 bytes，SHA256：

`f3cc4b17cdec3ed7ffaf2ed8f315656787a4d3ff853f5bd19f538eb072f233bb`

作者标准库 QA：`check_mixed_support_and_core_exact.py`，13861 bytes，SHA256：

`bd8d4395c6c8ffac911f36ca336b236fede569e6d56d8006a841a4b75a79ee36`

作者结果 `exact-checks.json` 的 SHA256：

`3f60f0cf12cb19ed4e4051d5ad50a35ad4995b56a5a5f1fd5241793a85662b8c`

作者 `PROVENANCE.json` 的 SHA256：

`9c02c202129d8f25f10f3e19d31b480f68d83a95c97565d30249c369fa2e79fd`

原 manifest 的8项输入／输出已逐一核对字节数与 hash。完整阅读作者脚本后重跑，输出与冻结 JSON 逐字节相同。另写独立 Fraction／cyclotomic-power-basis 检查，不导入作者 QA，不用数值实 period，不改任何冻结源文件。

本次延续已完成的 pure-conductor 独立审读，但 mixed proof 另行审核，尤其不将 Volkenborn 的归一化和本次 bounded measure 的归一化混用。

## 2 审定主结论

固定原整数方向 q。令 M=Pm，P=p^a，a≥1，m>1，(p,m)=1。将原 q 反对称扩展为模 M 的整数 Q_u，并置

    Q′_v=∑_(u≡v mod m)Q_u。

对源稿定义的 bounded measure η_q，PZ_p 的 restriction 为零当且仅当 Q′=0，也当且仅当 c(Pn)=0 对全部整数 n 成立。m=2 时此条件自动满足。

当 m≥3，令 ζ_m=ζ_M^P、

    α=(ζ_m−ζ_m^(-1))/(ζ_M−ζ_M^(-1))。

在所选 p 处规范 v(p)=1，则 v(α)=0。q′ 是 Q′ 在模 m 的 primitive 上半圆整数指标上的限制；它可以为零，不要求它满足任何实零关系。

对原未归一化 rational family

    R_ij^(M)(t)=t^(d+i+j)D_N^(M)(t)^6/D_J^(M)(t)，
    D_n^(M)(t)=∏_(k=1)^n(t+(Mk)²)，J=N+h，
    r_ij=d+i+j+5N−h，h≥1，N,d≥0，0≤i,j<h，

实际常数 A_ij^(M,q)=ℳ_(M,q),0(R_ij^(M)) 满足

    A_ij^(M,q)=αP^(2r_ij)A_ij^(m,q′)+E_ij，
    v(E_ij)≥2(a−1)min(r_ij,0)。                    (2.1)

m=2 时 lower term 省略。若 Q′=0，也可将 lower term 省略，因为相应 lower actual constants 确为零；这是代数系数的消去，不是对未知 period 的假设。

令

    C_J=v_p((2J)!)+2 floor(log_p(mJ))。

则保守但合法的全参数界为

    v(A_ij^(M,q))≥min{2ar_ij−C_J，2(a−1)min(r_ij,0)}。 (2.2)

Q′=0 时可以直接使用更强的 shell 界。因此：

- Q′=0、r_00≥0 时全部 A entries 整
- Q′=0、r_00=−1 时 v(det A)≥−2(a−1)，无需乘 h
- Q′=0、a=1 时所有参数的 A entries 整
- 一般 q 在 r_00≥0、2ar_00≥C_J 时全部 A entries 整

以上均不使用 Ξ_q=0。原单一反设仍只在另一项已审实正定论证中用于定位同一个 A。

## 3 反对称下标和完整支撑判据

### 3.1 下标没有扩大关系空间

原 Q_u 只支撑 (Z/MZ)×。u primitive mod M 蕴含其 mod m 的像 primitive，所以 Q′ 支撑 (Z/mZ)×。变换 u↦−u 对每个 fiber 双射，给

    Q′_(−v)=−Q′_v。

因此 lower primitive 上半圆的 q′ 确为整数。若 m=2，唯一 primitive residue 同时等于自身的负数，故 Q′_1=−Q′_1=0。m=2 不能套用 α 的公式，因为 δ_m=0；源稿已明确分支，处理正确。

q′ 是已给 q 的确定性系数归并。引入它来计算代数 moments 和 finite harmonic sums，不等于增加“Ξ_(m,q′)=0”或其它 conjugate relations。

### 3.2 restriction 的球权公式

对0≤b<P，把 b+PZ_p 通过 x=b+Pu 识别为 Z_p。若更细球的 u 地址为 ℓ+p^sZ_p，直接使用原 weight 有

    η_q(b+Pℓ+Pp^sZ_p)
      =δ^(-1)∑_v A_v(b) ω_v^ℓ/(1−ω_v^(p^s))，
    A_v(b)=∑_(u≡v mod m)Q_u ζ_M^(ub)，ω_v=ζ_M^(Pv)。 (3.1)

分母是局部单位，因为 ω_v 的阶为 prime-to-p 的 m>1。这个推导只用整数指数和有限球权；没有将 prime-to-p 根的 x↦ω^x 当作 Z_p 上连续 character。

不同 ω_v 的 measures 线性独立。取 p^s≥φ(m)，前 φ(m) 个地址的球权给一个 Vandermonde，列的额外因子 (1−ω_v^(p^s))^(-1) 非零。故 restriction 为零当且仅当全部 A_v(b)=0。

如果其中至少一项非零，再限制到任何更细球只会把各系数乘以非零 ω_v^ℓ，并把根替换为 ω_v^(p^s)。后者仍不同，因为 p 与 m 互素。因此该余类内不存在更小的零 restriction 开球。这里“支撑”指 measure 的 restriction 是否恒零，不是只看某一个球的总 weight 是否恰为0。

### 3.3 cyclotomic 支撑判据

以模 m 的 canonical residue v 写

    F_v(Y)=∑_(k=0)^(P−1)Q_(v+mk)Y^k。

则 A_v(b)=ζ_M^(vb)F_v(ζ_M^(mb))。b=0 给 F_v(1)=Q′_v。b≠0、v_p(b)=s<a 时，ζ_M^(mb) 是 primitive p^(a−s) 次单位根；由于 F_v∈Z[Y]，

    A_v(b)=0 ⇔ Φ_(p^(a−s)) | F_v。                 (3.2)

因此消去只依赖 s，而非具体 b 或某个未指定 embedding。此处使用的是明确整数多项式在代数根处的精确零，完全不同于对实 period 的数值零作 Galois 传播。

特别 PZ_p 消去当且仅当 Q′=0。c(Pn)=δ^(-1)∑Q′_vζ_m^(vn) 与有限 Fourier 反演证明其等价表述。

当 p∤M，P=1，每个 fiber 只有原单个 Q_u。非零 q 因而给整个 Z_p 的支撑。这只排除了“存在零邻域，可直接定义加权 integrand 为0”的移除方式；它不排除其它 regularization 或直接代数相消。

## 4 shell 的平移符号与极点常数

令 Ω=Z_p\PZ_p。所有 ±Mk 都落在 PZ_p，而 Ω 中 v_p(x)≤a−1，故

    I_Ω(R)=∫_Ω d/dx[xR(−x²)]dη_q，
    Y=∫_Ω x^(-2)dη_q

是对合法连续函数的 bounded-measure 积分。把 integrand 在 PZ_p 定义为0后仍连续，因为两部分开闭。范数界立即给 v(Y)≥−2(a−1)。

对连续 f，finite geometric weights 与整数 M 平移给

    ∫f(x+M)dη_q−∫f(x)dη_q=−∑_(r=0)^(M−1)c(r)f(r)。 (4.1)

独立核对符号：有限窗口平移后产生

    [ζ^(u p^R) f(p^R+r)−f(r)]/(1−ζ^(u p^R))。

用 f(p^R+r)→f(r)，主项为 −f(r)；求和并除 δ 得到 (4.1)。即使 m=2 时 δ 可能不是单位，它只是固定非零因子，余项仍趋于0；并不造成平移公式失效。

令 f_j 在 Ω 上为(x−j)^(-2)，在 PZ_p 为0。Ω 对 M 平移不变。与 pure-conductor 桥相似地，有限奇周期端点给

    ∫f_j dη_q=∫f_(−j)dη_q=Y−H_j^Ω，
    H_j^Ω=∑_(1≤k≤j,P∤k)c(k)/k²，j∈MZ_(≥0)。       (4.2)

这里的公式来自 measure 平移的函数值，而不是 Volkenborn 平移的导数；两种归一化没有混用。0及P倍数处由零 germ 处理，不出现0/0。

对 j>0，直接求导得

    d/dx[x/(j²−x²)]=1/2[(x−j)^(-2)+(x+j)^(-2)]。

因此 I_Ω((t+j²)^(-1))=Y−H_j^Ω。p=2 时1/2保留在恒等式中，两个积分相等使其精确消去。j=0时导数为x^(-2)，同样给Y。

若 Q′=0，core measure 为零且 H_j^Ω=H_j，于是该 shell functional 的 polynomial 与所有指定 pole assignments 都与 ℳ_(M,q),Y 完全匹配。Y的定义仍是局部积分；未要求它代数或等于真实 Ξ_q。

## 5 lower conductor 的尺度和实际常数分解

m≥3 时，ζ_M 在 residue field 中的阶恰为m。因m>2，ζ_M−ζ_M^(-1) 的 reduction 非零；ζ_m 的差亦然。因此δ、δ_m皆为单位，v(α)=0。α本身是实 cyclotomic coefficient，lower K_m 自然嵌入 K_M。

b=0的球权公式严格给

    (P·)^*(η_q|_(PZ_p))=αη_(m,q′)。                 (5.1)

这里没有1/P。该等式比较的是 bounded measures 的有限球权，不是除以p^R的 Volkenborn 平均。

在x=Pu下，链式求导满足

    (d/dx)[xF(−x²)]_(x=Pu)=(d/du)[uF(−P²u²)]。

所以 polynomial part 为

    A_(M,q)(F)=I_Ω(F)+αA_(m,q′)(F(P²t))。          (5.2)

另一方面，c(Pk)=αc_(m,q′)(k)，故有限 harmonic sums 精确分裂成

    H_j=H_j^Ω+αP^(-2)H_(j/P)(q′)。                 (5.3)

在一个 simple pole 上，R(P²t) 的 residue 还带P^(-2)；把它与 (4.2)–(5.3) 核对，再由 polynomial／principal-part 直和的唯一性扩展，得到

    A_(M,q)(R)=αA_(m,q′)(R(P²t))+I_Ω(R)−YB_M(R)。 (5.4)

这是实际常数 identity。末项−YB_M不能省去：I_Ω把极点赋成Y−H_j^Ω，而A在定义上已将formal X取0。源稿正确保留了这一项。

(5.4) 并不要求 lower actual constant 非零，也不要求 lower real period 为零。对 q′=0，lower actual constant 按代数定义为0，formal period coefficient B 本身仍是另一个对象，不可混为一谈。

## 6 Laurent 因子和误差估值

实际输入的无穷远展开为

    R_ij^(M)(t)=t^r F(M²/t)，
    F(z)=∏_(k≤N)(1+k²z)^6/∏_(k≤J)(1+k²z)∈Z[[z]]。

B_M是t^(-1) coefficient，于是

    r<−1 ⇒ B_M=0，
    r≥−1 ⇒ B_M=M^(2r+2)[z^(r+1)]F(z)。             (6.1)

特别r=−1时B_M=1。这个陈述不要求单个residue整；只用整体Laurent展开的整数系数。

尺度核对为

    R_ij^(M)(P²t)=P^(2r)R_ij^(m)(t)，
    B_M=P^(2r+2)B_m。                               (6.2)

第二式比第一式多P²，是t^(-1)／residue的尺度，不应擅自改成同一个幂。

对非零余类b+PZ_p，设v_b<a、Z=(x−b)/b。提取每个factor的b²后，

    R_ij^(M)(−x²)=b^(2r)U_b(Z)，U_b∈O_(K,p)[[Z]]。

因为Mk/b有正赋值，每个denominator常数项(Mk/b)²−1是单位。代入Z=(P/b)u有严格收敛。链式求导给

    d/dx[xR_ij^(M)(−x²)]=b^(2r)((1+Z)U_b(Z))′。

求导只乘非负整数，且外面的b与dZ/dx=1/b精确消去，因此没有额外的b^(-1)费用。这里利用的是明确的整数系数Taylor展开；不能把这种结论无条件推广到任意integer-valued polynomial或有pole的core。

由于η是范数≤1的bounded measure，得到

    v(I_Ω(R_ij))≥2(a−1)min(r,0)。                 (6.3)

再分三段核对YB_M：

- r<−1时B_M=0
- r=−1时B_M=1，由v(Y)≥−2(a−1)覆盖
- r≥0时v(YB_M)≥−2(a−1)+2a(r+1)=2ar+2≥0

所以E=I_Ω−YB_M满足相同的(6.3)，即(2.1)。这三段也说明不能仅以“B整”替代精确幂因子后仍声称同样强的误差界。

Q′=0且r_00=−1时，只有A_00可能具有负界；所有i+j≥1的entries都整。Leibniz每项至多使用A_00一次，故v(det A)≥−2(a−1)，不是−2(a−1)h。独立QA专门检查了这个边界。

附带，(6.1)也足以验证源稿记录的pure-conductor精化接口：r≥0时v(X_pB_M)≥−2a+1+2a(r+1)≥1，而原Volkenborn Taylor项至少−a，故实际A至少−a。此接口不重写原已冻结pure-conductor稿。

## 7 lower core 的费用与充分选参

p∤m，所以已审lower-conductor certificate中的H̃_m和m均是局部单位。其全部entry的安全分母只剩

    v_p((2J)!)+2v_p(lcm(1,…,mJ))
      =v_p((2J)!)+2 floor(log_p(mJ))=C_J。

该certificate对polynomial quotient的成本已与degree脱钩，因此这里不会暗中引入d的额外分母。乘αP^(2r)并结合shell界，得到(2.2)。当r_00≥0且2ar_00≥C_J时，两个项都整，全部A entries整。

若N/h→λ，d≥0，则r_00≥(5λ−1)h+o(h)。用

    v_p((2J)!)≤2J/(p−1)，floor(log_p(mJ))=O_(m,p)(log J)

可得严格充分条件

    a(5λ−1)>(λ+1)/(p−1)，
    λ>[a(p−1)+1]/[5a(p−1)−1]。                    (7.1)

分母为正，阈值严格大于1/5，且不超过1/2。极大值在a=1、p=2处取得。对固定mixed M及其有限个conductor primes，λ>1/2因而足以使所有这些处最终整。

“最终”中的h起点可以依赖M、p及收敛到λ的速度；源稿没有声称对所有M共同的同一h起点。已审d=O(√h)与此充分结论兼容，但改变λ、N、d会改变实侧kernel、其它素数及高度。不存在免费选参或由conductor-prime整性直接推出全place负预算的推论。

这些条件只用于此证书，是充分选择。没有将它们当成原Milnor单一Q方向目标的必要条件，也没有借它们排除不满足条件的其它路线。

## 8 边界例和结论使用方式

独立复核源稿的M=6、p=2、q_1=1、h=1、N=d=0：

    A_00=−H_6=−459/400，v_2(A_00)=−4。

这里a=1但Q′=(1,−1)非零，故shell整性不意味着完整A整性。lower core项必须保留。源稿已作此区分。

同样，p∤M时的full support只阻止本次zero-neighborhood removal；不阻止其它regularization、pole-correction或对A的直接有限算术分析。本审读接受的scope亦限于此。

形式X=0的代数A、局部shell常数Y、原真实Ξ_q是三个不同定义的对象。这里仅使用对A的恒等式和估值；没有设Y=0，没有把Ξ_q=0传播到lower period，也没有对原数值零施加Galois操作。

## 9 独立原创QA和发布判断

独立脚本：`check_mixed_core_independent.py`。仅用Python标准库，以Q(ζ_M)的完整cyclotomic power basis进行精确运算；c序列从完整反对称Fourier numerator／δ直接计算，未使用作者的sine-recurrence实现。实际rational quotient用无穷远反向级数递推，residue用精确factorial公式，lower c另由其Q′和δ_m独立构造。

覆盖M=6,10,12,14,15,18,20,21,24,28,30,36,40,45，共29个mixed conductor-prime组合、62个去重后的原整数q测试方向。包含p=2、m=2、a>1、Q′=0与非零、负r以及r_00=−1的determinant边界。

计数结果：

- 62项反对称lower索引，55项α及逆的局部整性证书，335项原c(Pk)=αc′(k)
- 1110项finite-ball fiber identity，293项完整residue support测试
- 186项finite harmonic分解
- 各1922项Laurent精确尺度、实际core误差界、实际A entry界
- 1178项充分条件下的actual-entry整性
- 32项polynomial shell/core有限同余，32项正负shell-pole有限同余
- 26项r_00=−1时的determinant界，20项阈值的有理数恒等式

合计9095个计数检查，全部通过。cyclotomic坐标的逐系数p-adic下界只被用作所有p上places的安全证书，不冒充精确ramified valuation。有限quadrature误差按polynomial精度p^R及pole Lipschitz界p^(R−3(a−1))核对，不作实period数值近似。

作者原QA也全部复现，包括2496项actual core误差、2496项actual A界、1997项整性entry，以及support与translation检查。结果文件分别为`independent-exact-checks.json`和`author-qa-rerun.json`，输入核验与完整hash绑定见本目录`AUDIT_PROVENANCE.json`。

复现命令：

    python check_mixed_core_independent.py

正文的全参数证明承担定理；有限QA只核对实现、符号、下标、尺度和边界。绑定源稿可以按其现有scope通过独立审读，无须修补。
