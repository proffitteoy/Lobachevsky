# 奇 level 任意 word 的完整 origin 可填准则：消去全部未知 Euler finite parts

2026-10-01 03:51 UTC。已独立审读通过。此稿不给出新的合法word；它把剩余长word问题降为明确有限forcing/原period行，而非无限Euler有限部分条件。已冻结三段词分类不变。

## 0. 对同一指定对象的完整有限判据

取奇M≥3的canonical输入f=Fv，F为REPORT §6的**未平移**普通/2-old行

F=(π²H,π²τH,{HE_p(τ)},{HE_p(2τ)})。

A₀,A₁是其完整原monodromy，π为原系数列映到实际forcing W的线性映射：L₂(Fq)=Φπ(q)，其中Φ忠实。W的origin/target矩阵记X,S，P=M⁻¹ΣX^j。β任意0<β<1，z=e(β)，Y=Qe。

给定任意word g，计算其完整原双Euler坐标

w=D_g e=(a,b,c,d)，
κ=(A₀−z⁻¹)c+(z⁻¹A₁−I)d， δ=(A₁−I)κ， Y₁=A₁−I。

记Hc、Tc为原行前两列π²H、π²τH的坐标行；f₂为F在origin的x⁰log²x行，普通p列(2/3)B₃(b)，old列(8/3)B₃(b)，两齐次列为0。

**准则。** Qw在origin经有限覆盖全纯，当且仅当以下有限条件全部成立：

(OC1) P(S−I)π(b)=0，
(OC2) π(δ)=0，Hc(δ)=Tc(δ)=0，
(OC3) 4f₂a−Tc(Y₁b)=0，
(OC4) 2Tc(a)−4f₂a+Hc(Y₁b)=0。                 (0.1)

OC2等价于实际原函数Fδ=0，不要求冗余torsion坐标δ字面为0。所有forcing条件都在实际W上判零，不能以自由symbol非零代替。

本判据不需要额外未知Euler period；完整原矩阵仍含有限η_a/π²，必须严格保留原单一η_c=0协议，不能把它们任意分别置零。

## 1. 已审 odd-center 接口及 target simple pole

令 k=π(κ)。若Qw可填，完整forcing最高log必要条件给R=P(S−I)k=0；已审 odd-center论证将origin logarithm的第一对坐标

p=P(S−I)π(b)+(T/M)(S−I)k，k

送到一次实际Euler period Pβ(p,k)，并证明此period必须为常数。由于(SX)^M=−I_W，target局部注入迫p=0、Sk=k。因此OC1成立。

现在Sk=k意味着Φk在target单值。其所有target指数≥−1，所以仅可能有一个simple pole和analytic部分。闭target Pochhammer对analytic部分为0；对R_k/(u−1)的残数，精确给某非零常数乘

R_k(x−1)^(-β)。

p=0时，Pβ(p,k)=P_(β,1)k必须为常数，而0<β<1，所以上式只有R_k=0才可能。故Φk在target事实上**holomorphic**，且Pβ(p,k)=0。于是完整forcing返回K(h)_g的origin所有log都消失。

这里保留了此前Θ²允许的常数例外，并进一步以实际target residue证明它在当前odd-center设定不能非零。没有把S-fixed meromorphic forcing的target period一概判零。

## 2. 三次log消失强制原κ的target period全零

令f_κ=Fκ，其forcing为Φk。上一节说明Φk在target holomorphic。Legendre L₂的target局部leading部分为δ∂²_δ+∂_δ，指数0二重，故其inhomogeneous analytic rhs存在analytic particular solution；因此f_κ的局部形式是

analytic函数 + α H_target(x)log(1−x)，

其中H_target是唯一target-holomorphic Legendre齐次解，比例于τH。不存在fractional项或log²。因此其target差

Fδ=(B−I)f_κ

是τH的某个常数倍。

记t=2πi，F在origin的x⁰部分为f₂L²+f₁L+f₀，其中

f₁=−2log16 f₂+ell， ell=−iπ Tc，
f₀=(log16)²f₂−log16 ell+hrow， hrow=π²Hc。

第一次/第二次闭Euler的差分公式给完整三次log常数

c₃=f₂Y₁b/(3t)+[f₁−2d₀f₂]δ/(6t²)，
d₀=2ψ(1)−ψ(β)−ψ(1−β)。                         (2.1)

因为h=L₂f在origin的常数行是2f₂，所以f₂经过π下降，而且f₂X=f₂。OC1遂给f₂Y₁b=0。又πδ=0给f₂δ=0。于是

c₃=ell(δ)/(6t²)。

实际可填给c₃=0，而Fδ已是τH的倍数，ell在该一维方向非零，因此Fδ=0。亦即κ的原target branch已holomorphic且单值。

闭target Pochhammer对其全纯integrand直接缩圈为0，得到实际函数恒等式

P_(β,1)κ=0。                                      (2.2)

这消掉的是整条target Euler period，特别包括全部E_nκ；不是只消它的leading logarithmic系数。

## 3. 为什么OC2是有限的实际函数判据

若πδ=0，则Fδ属于Legendre二维齐次解空间。其origin没有log²，所以f₂δ=0。其log¹和constant系数分别为ell(δ)和−log16 ell(δ)+hrow(δ)。因此

Fδ=0 ⇔ πδ=0且Tc(δ)=Hc(δ)=0。

这利用真实齐次解的两条独立局部行，完全绕开冗余原torsion行可能存在的kernel。没有对full坐标施加不必要的字面零条件。

## 4. 剩余二次/一次log：所有digamma及log16精确消去

在OC1、OC2下，forcing完整origin返回无log：k是S固定且holomorphic，p=P(S−I)πb=0，因此实际N_h像为0。于是Qw的log⁴系数为0，其余log系数满足齐次L₄的三角递推。

由OC2，(B₁−I)(c,d)=(0,κ)在第一次target period中恒为0；其所有局部r_j,target κ均为0。故第二次origin log²/log¹只需第一对(a,b)的局部行。

记bβ=m'β(0)，bγ=m'_(1−β)(0)为已规范origin Pochhammer乘子的对数导数。已审有限差分式直接给

c₂=f₂a+f₁Y₁b/(2t)，                            (4.1)

其中所有乘f₂Y₁b的项因OC1为0。把f₁=−2log16f₂+ell代入得

c₂=f₂a−Tc(Y₁b)/4。

故c₂=0恰为OC3。

在c₂=0时，完整c₁化为

c₁=f₁a+t f₂a+f₀Y₁b/t。                         (4.2)

注意这里是**t f₂a**，不是f₂a。推导：第一次r₁含2bβf₂a及(bβ/t−1/2)f₁Y₁b；用f₁Y₁b=−2tf₂a，两项的bβ部分相消，剩t f₂a。第二次的2bγc₂也为0。

再用f₀表达及OC3，所有log16项相消：

t c₁=t ell(a)+t²f₂a+hrow(Y₁b)
      =π²[2Tc(a)−4f₂a+Hc(Y₁b)]。

所以c₁=0恰为OC4。这里完全没有残余digamma、trigamma或未求出的E₀。

## 5. 完整充分性，不只是三个常数的必要检查

若OC1–OC4成立，OC2先使κ原target-holomorphic，故k=S固定且target无pole。OC1与(1.1)使N_h实际像为0，forcing返回在origin无任何log。

L₄Qw=Θ²K(h)_g的rhs无log且x⁰常数为0。因此log⁴函数为0，log³函数满足齐次L₄，其原点常数由(2.1)为0，故整条函数为0；随后log²同理由OC3消失，再随后log¹由OC4消失。每一步使用L₄的唯一ordinary analytic齐次解由常数项确定，绝非未经认证的有限jet断言。

所有原分支及闭Euler返回只有非负Puiseux/log，故不存在另漏的负幂主部。有限ramification后全部剩余Puiseux holomorphic。充分性完成。

必要性已由§§1–4证明。

## 6. 算术与建设性使用范围

对任意参数化word，可在固定完整原模块和实际forcing quotient中递推(a,b,c,d)，将OC1–OC4作为有限线性/多项式行测试。原矩阵系数在明确有限η域；常数gauge可改写为Q矩阵，但local行中的原η不得免费消失。

如果只允许原η_c=0，合法建设性做法是证明这些表达由该关系和已知distribution/cocycle恒等式推出，或选择严格period-neutral修正并在同一原协议中核算。仅数值近似为0或任意添加η关系都不合格。

这不声称已找到新word，也不计算任何新容量。它将odd-level的未知Euler-FP障碍完整消去，但剩余实际finite-forcing kernel、原η线性行及几何/算术成本仍须实解。

## 阅读导航

[独立审读与准确范围](EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
