# 周期向量泛函：精确 translation 修复、全素数标签与最终单变量返回

2026-10-01。新原创数学稿，尚待独立复核。只在本目录写本地报告与原创标准库核验脚本；未修改冻结输入，未远端写入，未执行第三方代码。**原 fixed-M Lobachevsky 猜想未证明；本文没有取得正性、非零 determinant 或衰减/净预算。**

## 0. 实际推进

这里给出一个完整且有限的周期标签系统，而不是再次只宣布 scalar obstruction：

1. 对含整数简单极点的全部有理函数，给出多项式部分、极点部分及 formal period 常数的明确泛函
2. 变量 `x→x+1` 的 translation 缺项可由 M 个“极点余类投影后求导”通道精确表达。缺项全为代数数，**不引入 shifted periods**；旧有限局部 jet 障碍因此不妨碍这一非局部有限周期修复
3. 对每个素数，包括 p|M，给出精确 pole-multiplication 公式。新标签只在 M 个固定 formal period 变量内流动；near、far 和 polynomial correction 全部保留
4. 一般原关系零不产生 prime-invariant scalar quotient，但这不否定向量运算的算术使用：若完整结果已严格返回 `K[X_q]`，在仅 `Ξ_q=0` 下取它的常数项就得到 K 中的数；整个多变量计算的 coefficient-wise 下界可合法传给该常数项
5. 同一 M=12、q=(1,−2) 给出一个原 family 的精确 near/far 标签抵消例子。它说明为何不能仅由当前条件把每个 block 单独当作已证明的代数数，也说明为何不能把“不存在 invariant quotient”误判成“完整向量计算必定无法返回原关系”

尚缺的是对有用 auxiliary family 证明第4项所需的全部有限处下界、最终非零和指定实衰减。本文的 Bernoulli 多项式扩张不是 Fauzan 泛函的原矩，也不继承其正测度或数值常数。

## 1. 冻结来源、去重及固定系数域

已读以下原稿与独立审稿：

- `../lobachevsky-hankel-transfer/FAUZAN_HANKEL_TRANSFER_TEST_ZH.md`
- `../lobachevsky-hankel-transfer/FAUZAN_HANKEL_TRANSFER_INDEPENDENT_REVIEW_ZH.md`

后者 SHA256 为 `2d931f8d9048c41623ad2c829696fe4b8e98f4e08fa15a49e627cf8d0cd07b3d`，明确认证有限 jet、prime block 及 signed-moment 测试的限定范围。

还定向对照了本地 `Lobachevsky/research/structural-period` 中的 `BISECTOR_POLYNOMIAL_PART_ARITHMETIC_ZH.md`、`BISECTOR_POLYNOMIAL_PART_CONDUCTOR_CONTOUR_ZH.md`、`BROWN_BIVARIATE_PERIOD_UNIT_SPACE_ZH.md`、旧 Hankel 路线及关系量词审计。旧稿已有 step-M 的原 period 返回、Abel polynomial part 及范数费用；本文不把这些记为新结果。这里新增的是任意整数简单极点上的有限余类 projection cocycle、全素数向量 pole-multiplication 恒等式及最终返回常数项的精确认证规则。

固定 M≥3，`ζ=exp(2πi/M)`，`K=Q(ζ+ζ^(−1))`，`I={a:0<a<M/2,(a,M)=1}`。先清固定分母，取非零原 `q∈Z^I`。令

    c_q(k)=U_q(k)=Σ_(a∈I) q_a sin(2πak/M)/sin(2π/M)，
    Ξ_q=Σ_(k≥1)c_q(k)/k²。

原目标仍是同一个有理 q 的 `Ξ_q≠0`。U_q 是 M 周期奇序列，值在 O_K：

    sin(kθ)/sinθ₁=(ζ^k−ζ^(−k))/(ζ−ζ^(−1))

是整数 Chebyshev 表达式在 `ζ+ζ^(−1)` 的值；将 k 替为 ak 即可。没有把目标改成 K 系数独立性。

以下更一般地允许任意 `c:Z/MZ→K`。记 `V=K^M`，标准余类基为 `δ_h(k)=1_(k≡h mod M)`，h=0,…,M−1。原 U_q 是 V 的一个指定向量。

## 2. 全部整数极点，包括0与负极点

定义带定向的有限 harmonic sum：

    H_(r,c)=Σ_(k=1)^r c(k)/k²，                    r≥0；
    H_(r,c)=−Σ_(k=r+1)^(−1)c(k)/k²，              r≤−1。

空和为0，特别 `H_(0,c)=H_(−1,c)=0`。因此

    H_(r,c)−H_(r−1,c)=c(r)/r²   (r≠0)，
    H_(0,c)−H_(−1,c)=0。                              (2.1)

若 c 为奇序列，则 `H_(−m,c)=H_(m−1,c)`，恢复旧稿所需反射端点规范。未把0处的 `c(0)/0²` 当作数值。

取自由多项式环

    A=K[X_0,…,X_(M−1)]， X_c=Σ_h c(h)X_h。

这些变量只用于精确系数 bookkeeping，不是假定真实 periods 独立。真实复值的唯一指定 specialization 是

    ev(X_h)=Σ_(k≥1,k≡h mod M)1/k²，
    ev(X_c)=Ξ_c。

全部级数绝对收敛。它们不是 p-adic 数值，也没有在这些真实数上定义 Galois 作用。

令 R 属于 K 上含有限多个整数简单极点的有理函数空间，唯一分解为

    R(x)=P(x)+Σ_(r∈Z) a_r/(x−r)，
    aug(R)=Σ_r a_r。

下面各泛函都对 R 线性；高阶极点不属于当前定义域，不能先产生高阶极点再暗用本公式。

## 3. 一个明确的 polynomial extension

为避免舍弃 polynomial quotient，固定以下有理 Bernoulli 矩。令 B_j(x) 由

    t e^(xt)/(e^t−1)=Σ_(j≥0)B_j(x)t^j/j!

定义，约定 B₁=−1/2。对 c∈V 定义

    μ_j(c)=−M^j/(j+1) Σ_(h=1)^M c(h)B_(j+1)(h/M)，
    Λ_c(x^j)=μ_j(c)。                                  (3.1)

h=M 代表余类0。此定义完全在 K 内，有限维标签为 c，polynomial degree 没有限制但每个输入只使用有限个明确矩。

其生成函数的解析 germ 为

    F_c(t)=Σ_(j≥0)μ_j(c)t^j/j!
          = [Σ_(h=1)^M c(h)e^(ht)]/(1−e^(Mt)) + mean(c)/t，
    mean(c)=M^(−1)Σ_hc(h)。                            (3.2)

右侧唯一的 t⁻¹ 项被精确删除，不把它当作通常收敛的无限和。由 Bernoulli 定义直接展开即可证明 (3.2)。当 mean(c)=0 时它就是可去奇点的解析继续。

完整泛函现在定义为

    Φ_c(R)=Σ_r a_r(H_(r,c)−X_c)，
    τ_c(R)=Λ_c(P)+Φ_c(R)。                             (3.3)

它对任何固定 c 都属于 `K[X_c]`，且

    τ_c(R)=A_c(R)−aug(R)X_c，
    A_c(R)=Λ_c(P)+Σ_r a_r H_(r,c)∈K。                 (3.4)

特别 τ_c(1)=μ₀(c)，没有把常数矩未声明地置为0。另一方面，(3.1)是本文选择的具体 extension，不声称等于 Fauzan 的 polynomial functional、原 compact moments 或已知正测度。若要替换这个 extension，后面的 polynomial correction 和分母必须同步重算。

## 4. 有限周期 translation 修复

### 4.1 三类固定标签算子

对权重标签定义

    (T_s c)(k)=c(k+s)， (P_p c)(k)=c(pk)， (Jc)(k)=c(−k)。

T_s 是 M 周期的置换。P_p 对 p∤M 是置换，对 p|M 是明确的0/1矩阵，仍保持 O_K^M；不需要扩大 conductor 或系数域。直接逐坐标有

    T_s P_p=P_p T_(ps)， P_pP_l=P_(pl)。               (4.1)

这些是有限标签空间上的算子，不是对未知实际数值施加的 Galois 自同构。

对有理函数定义变量平移 `S_s R(x)=R(x+s)`。另设 proper-part 余类投影

    Π_h R=Σ_(r≡h mod M) a_r/(x−r)。

投影不作用于 P。有 `Π_h S_s=S_s Π_(h+s)`，所以只需要 M 个周期通道。将 r=0 项删去以后，定义代数缺项

    D_c(R)= [d/dx Σ_(r≠0)c(r)a_r/(x−r)]_(x=0)
          =−Σ_(r≠0)a_r c(r)/r²∈K。                   (4.2)

它是 M 个余类投影导数的固定线性组合。投影依赖全部 pole/residue 数据，故不是“原点的固定有限个普通局部 jet”。它正好位于旧 no-go 未排除的范围。

### 4.2 极点部分的真实单位平移

由 (2.1) 直接得到，对所有 R，包括带零极点的 R，

    Φ_c(S_1R)−Φ_c(R)=D_c(R)。                         (4.3)

周期标签 X_c 完全不变。对 r=0 项，左侧是 H_(−1,c)−H_(0,c)=0，与 (4.2) 删除该项一致。

更一般，S_s 的缺项是精确有限和

    Φ_c(S_sR)−Φ_c(R)
      =Σ_r a_r[H_(r−s,c)−H_(r,c)]∈K。               (4.4)

这里保留跨过0时的缺项规范；没有遗漏边界常数。

### 4.3 多项式部分的平移及 mean correction

由 (3.2) 有

    F_(T_(-1)c)(t)=e^tF_c(t)+c(0)e^t
                    +mean(c)(1−e^t)/t。

因此对每个多项式 P，

    Λ_c(P(x+1))
      =Λ_(T_(-1)c)(P)−c(0)P(1)+mean(c)∫₀¹P(t)dt。   (4.5)

最后一项不能在一般周期状态下删掉。结合 (4.3)，完整公式为

    τ_c(S_1R)=τ_c(R)+D_c(R)
       +Λ_(T_(-1)c)(P)−Λ_c(P)−c(0)P(1)
       +mean(c)∫₀¹P(t)dt。                            (4.6)

全部新增项属于 K。特别变量平移在最终 period 方向上仍只含 X_c。

**关键区别。** (4.6) 不要求 `Ξ_(T_s c)=0`，也不要求把任何 shifted period 引入原假设。T_s 只用来组织可明确计算的 polynomial/derivative 状态。把“变量平移”误认成“必须把零关系的 period 标签按 T_s 平移”，会人为添加一个不需要的强假设。

因此至此确实得到有限状态修复：M 个 Λ 通道、M 个 Φ 通道和 M 个 pole-projection 导数通道，外加普通代数 evaluation/integration。这里“有限”指周期功能类型，不是声称任意多极点有理函数的所有数据可压成固定长度数值状态，或有固定次数的局部 jet。

## 5. 全素数 pole multiplication：near、far 和 quotient 都在

定义保持整数极点的放大算子

    M_pR(x)=p^(−1)R(x/p)。                             (5.1)

它将 e_r=(x−r)⁻¹ 送到 e_(pr)，并保持 residues a_r 与 aug；多项式部分变成 `p^(−1)P(x/p)`。这不同于把 R(px) 的非整数极点直接忽略。

由有限求和，把 k=pl 的项逐个抽出，得到对所有整数 r（正、负、0都包括）

    H_(pr,c)=p^(−2)H_(r,P_pc)+C_(p,c)(r)，              (5.2)

其中

    C_(p,c)(r)=Σ_(1≤k≤pr,p∤k)c(k)/k²， r≥0；
    C_(p,c)(r)=−Σ_(pr<k≤−1,p∤k)c(k)/k²， r≤−1。

这是有限的 K 中数，不是某个 p-adic infinite constant。另设

    Z_(p,c)=X_c−p^(−2)X_(P_pc)，
    E_(p,c)(P)=Λ_c(p^(−1)P(x/p))−p^(−2)Λ_(P_pc)(P)。  (5.3)

完整 identity 是

    τ_c(M_pR)=p^(−2)τ_(P_pc)(R)
       +Σ_r a_r C_(p,c)(r)+E_(p,c)(P)
       −aug(R)Z_(p,c)。                               (5.4)

证明：代入 (5.2)，然后逐项比较 polynomial parts 与 period coefficients。特别右侧第一项带 `−p⁻²aug(R)X_(P_pc)`，最后一项带相反的 `+p⁻²aug(R)X_(P_pc)`；两者**精确相消**，剩余 `−aug(R)X_c`。

真实 specialization 下，绝对收敛给

    ev(Z_(p,c))=Σ_(k≥1,p∤k)c(k)/k²。                   (5.5)

它一般不是 K 中的数。不能把 (5.3) 的 Z_(p,c) 冒充已证明具有高 p-adic 赋值的代数常数，也不能只保留 near 项而删除它。本文没有模仿一个未经证明的 Tate-algebra distribution。

### 5.1 所需 formal variables 的数量始终有限

在 A 上可明确实现

    σ_p(X_h)=Σ_(j mod M:pj≡h mod M)X_j，
    σ_p(X_c)=X_(P_pc)。                                (5.6)

所有 σ_p 的矩阵条目是0或1，包括 p|M。权重平移同理给 `X_h↦X_(h−s)`。因此常数标签不因无限多个素数而无限增长。

如果只用 coprime primes 和原 odd primitive directions，标签空间可以缩到 `W_q=span_K{P_u c_q:u∈(Z/MZ)^×}`。要一并处理坏素数或更多标签操作，使用 V=K^M 始终安全。本文不把更小 state dimension 当作已证明的最优值。

## 6. 原零关系到底给哪种 quotient

在 formal ring A 中，原假设只允许最终使用 `X_(c_q)=0`。若要求 σ_p 本身在 quotient `A/(X_(c_q))` 上良定义，则必要且充分

    X_(P_pc_q)∈(X_(c_q))
      ⇔ P_pc_q∈Kc_q。                                (6.1)

原因是两边都是一次齐次多项式，除数只能是常数。对 p∤M 和原有理 q，回到有理方向坐标后就是旧审稿的 `P_pq∈Qq`，标量只能±1。

更完整地，所有指定 σ_p 下稳定、且包含原 ideal 的最小线性生成 ideal 是

    I_sat=(X_w:w∈span_K{P_(p₁)…P_(p_s)c_q})。          (6.2)

证明只需把每次 image 加入生成元；反向包含由该 span 的不变性成立。把原一个关系换成 I_sat，便暗中把全部这些 orbit periods 同时置零；它不是原假设的合法推论。

这说明一般没有所需 invariant scalar/eigenfunctional quotient。但本稿不在这里停止，也不把 (6.1) 重说一次当作全部结果：**运算中的 invariant quotient 不是原单关系算术返回的必要条件。** (5.4) 展示了保留全部变量直到完整相加、然后严格返回原一变量的可行方式。

## 7. 最终单变量返回引理：仅一个零关系足够做什么

### 定理（formal return / constant-term certificate）

设 `c≠0`，`A=K[X_h]`。通过精确代数运算形成的某个完整表达式 F 已独立证明满足

    F∈K[X_c]，即 F=f(X_c)，f(Y)∈K[Y]。               (7.1)

若仅假定 `ev(X_c)=Ξ_c=0`，则

    ev(F)=f(0)=F(0,…,0)∈K。                           (7.2)

这里最后的“把所有 formal variables 置零”是**提取已返回表达式的常数项算法**，不是对真实其它 periods 作零假设。

固定一个有限 place 𝔭|p，令 v_𝔭(p)=1；对 K 系数多项式用全部 coefficients 的最小赋值定义 v_𝔭^G。若已证明

    v_𝔭^G(F)≥L_𝔭，

则

    v_𝔭(f(0))≥L_𝔭。                                  (7.3)

证明：常数项就是 F 的一个 coefficient。整个论证没有对真实超越数定义 p-adic valuation，也不需要把 X_c 补成某个整基，不会引入未记账的 Fourier determinant 逆。

若 F 的构造使用 division，必须先证明最终是 polynomial 并保留 division 带来的全部 coefficient denominators；不能对一个含未知 period 分母的 rational function 直接使用本引理。

补充充分条件：更一般地，若已证 F∈K+(X_c)，即 F=a+X_c G，则在原关系下 ev(F)=a=F(0,…,0)。同样的 coefficient-wise 下界直接约束 a。这里只扩展形式常数返回的充分条件；不声称它刻画所有可能存在额外数值关系的情形。

### 本文完整泛函直接满足返回条件

对固定 c 和一组 `R_ij`，

    F(X)=det(τ_c(R_ij))=det(A_c(R_ij)−aug(R_ij)X_c)

自动属于 K[X_c]。可以在局部证明中反复用 (4.6)、(5.4) 把每个 entry 展开成向量状态；只要所有 far/poly correction 保留，exact identity 保证最终返回同一个 F。

因此，向量 coefficient-wise 估计原则上可以在仅 Ξ_q=0 下给原辅助数的有限处下界。**还没有证明任何对本题有用的这样的下界，更没有证明 determinant 非零或有合适实衰减。** 本定理给的是正确的验收接口，不是一项已经闭合的算术预算。

### 两个不能混淆的失败模式

- 若模理想 (X_c) 化简后仍有未被其他已证关系消去的非恒定标签，本引理不能保证其取值在 K 中；不能仅凭原零关系对它作代数数范数。K[X_c] 返回是充分条件，不是必要条件：例如 1+X_c X_w 即使不属于 K[X_c]，在原关系下仍等于1
- 若在 intermediate stages 先把 X_c=0 并要求所有 σ_p 继续作用于 quotient，(6.1) 仍可能失败。应在完整 formal ring 中运算，再在最后经 (7.1)–(7.2) specialization

(7.2) 也不意味着原数值零可 Galois 传播。得到代数数 f(0) 以后，对它取共轭完全合法；这些共轭的大小仍须另行控制，不能声称对应的真实 `Ξ_σ` 都为0。

## 8. 原 M=12 的最小单极点返回检查

沿用已审测试 `M=12,q=(1,−2)`，方向顺序为(1,5)，p=5，`q′=P₅q=(−2,1)`。一个周期的原权重为

    (c(0),…,c(11))
    =(0,−1,3√3,−2,3√3,−1,0,1,−3√3,2,−3√3,1)。

取最简单的输入 `R=e_1=(x−1)⁻¹`，没有 polynomial quotient。直接精确算得

    H_(5,c)=−284/225+15√3/16，
    H_(1,P₅c)=−1，
    C_(5,c)(1)=−11/9+15√3/16。

(5.4) 在这里就是

    τ_c(e_5)
      =(−1−X_(c′))/25
       +(−11/9+15√3/16)
       −[X_c−X_(c′)/25]
      =−284/225+15√3/16−X_c。                         (8.1)

这不是有限 n 扫描，而是一个完整输入的精确恒等式，作为一般定理的最小 pole 数实现检查。原假设 Ξ_q=0 时，最终值就是右端的明确 K 数。

然而若 `x=Ξ_(1,0), y=Ξ_(0,1)>0`，原假设 x−2y=0 给 `Ξ_(q′)=−2x+y=−3y≠0`。因此 near 和 far 各自确有不消失的其它 period，不能仅由这些条件把它们当作已证明的代数数；它们在 (8.1) 中的相消是该表达式严格返回的部分。非零本身不意味着非代数。此处只用原一个关系和单项正性，未对未知数值施加 Galois。

这个例子没有声称原关系实际存在；它是同一反证假设下的 conditional bookkeeping test，也不证明本泛函具有正矩或任何指数收益。

## 9. 全部 coefficient denominators 的安全证书

这里只给可审查的充分 clearing，不宣称最优，也不把大 factorial 费用藏掉。

设输入所有 `P` coefficients 和 residues a_r 都在 `d_R^(−1)O_K`，c(h)在 `d_c^(−1)O_K`。设 `deg P≤d`，所有极点 |r|≤N，N≥1。令 `L_N=lcm(1,…,N)`。

由有限和定义，`d_c L_N² H_(r,c)∈O_K`。Bernoulli recurrence 逐阶归纳给

    (j+1)! B_j∈Z。

展开 Bernoulli polynomial 后，

    μ_j(c)=−1/[M(j+1)]
       Σ_(h=1)^M c(h)Σ_(k=0)^(j+1)
          binom(j+1,k)B_k h^(j+1−k)M^k。

因此对 j≤d，可取

    D_poly(M,d)=M L_(d+1)(d+2)!，
    d_c D_poly μ_j(c)∈O_K。                           (9.1)

更紧的实际 certificate 可直接取 (3.1) 在全部 δ_h、j≤d 上的有理分母 lcm；本文不借优化掩盖尚缺预算。

完整 formal τ 的安全 coefficient-wise clearing 是

    C_R=d_R d_c lcm(L_N²,D_poly(M,d))，
    C_R τ_c(R)∈O_K[X_0,…,X_(M−1)]。                  (9.2)

若 P=0，可去掉 D_poly。对于共同使用一个 C_R 的 h×h determinant，`C_R^h` 清掉全部 coefficients；不能因为 M,q 固定便把这项 h 次费用写成 O(1)。

对 (5.1)，residues 不变、极点界变成 pN；polynomial coefficient `x^j` 乘 p^(−j−1)，所以额外的安全分母是 p^(d+1)。右侧的 p⁻²、Z_(p,c)、E_(p,c) 都必须按其实际式子保留。对 p|M 不使用 permutation inverse，且 (9.1) 明确记录 M 的成本。

最终若只获 (9.2)，只是传统清分母上界。要像所读新来源那样获得 determinant 的净收益，还需逐个有限 place 证明正、负 Gauss 赋值下界，并保留 positive content；本文没有提供这些额外下界。范数论证还需要最终 f(0)≠0、其他 embeddings 的真实界以及指定嵌入的小量。

## 10. 可检验的下一项命题及准确停点

现有 scalar no-go 已被拆成两件不同的事情：

- translation 的固定有限局部 jet 确实失败，但有限 residue-class 非局部导数通道给出了精确修复
- 一般 prime-invariant scalar quotient 确实不由原关系产生；完整 vector computation 却可保留全部标签，并通过 exact return 获得同一个原关系下的代数辅助数

一个足够明确的下一项输入是：选定全部 `R_ij,n`，证明完整 `F_n=det τ_q(R_ij,n)` 的非零常数项；并对其向量展开中所有 near、far、polynomial coefficients 给同一完整 `v_𝔭^G(F_n)` 下界，再与真实实衰减及其它 embeddings 相加。缺任何一项都不能宣称完成范数矛盾。

本文没有强迫其它 orbit periods 为0，没有假定它们代数独立，没有声称 formal σ_p 就是数值 Galois，也没有从 signed moments 推出正性。固定原目标、全部 polynomial/pole corrections 和坏素数成本都保留。原猜想仍未证明。

## 11. 原创精确实现检查

`check_periodic_functional_exact.py` 只使用 Python 标准库 `fractions`、`math`、`json`，没有调用或执行来源项目。`exact-checks.json` 保存了输出。

共2,382项一般实现断言通过，覆盖 M=3、12 的各标准余类状态、r=−9,…,9 的端点与 prime-tail 分拆、p=2,3,5,7（含坏素数）、标签半群关系、degree≤8 的 Bernoulli mean-correction/分母，以及同时有 polynomial part 和负/零/正极点的完整 translation/prime 恒等式。另以 Q(√3) 的两个有理坐标独立核验第8节的单极点常数和 formal label cancellation。

这些只是有限实现 QA；全 M、q、r、p 的结论来自正文显示证明。未计算任何周期近似值，未扫描 positivity、增长 determinant 或 asymptotic n，也没有把有限断言当成 conjecture 证据。
