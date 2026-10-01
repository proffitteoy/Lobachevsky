# 实际 residue、忠实六维商与正规闭包算术连接：独立审查

日期：2026-10-01（UTC）。本稿记录独立审查，不修改主证明。

## 结论和审查对象

**下列三稿在其明确范围内通过。** 真实的结论是 normal-closure 差函数进入固定六维模块、该模块的忠实 quotient 和完整 origin 正则平面、以及固定 Q(z) 的实际 jump/connection 算法。它们没有确定原 Y 的全部 scalar stabilizer，没有证明原 Y 全模块秩为6，也没有取得最终算术预算。

冻结来源：

- `EULER_NORMAL_CLOSURE_RESIDUE_INTERFACE_ZH.md`：`73970f075dbf426a272ab319bb845c0129a74748cbf4bf08bec1a792819a685f`
- `EULER_UNIVERSAL_RESIDUE_SIX_ZH.md`：`cbd0ca86fbe0ca8a1edc0c2beb5ea749c8ebf1b92ad945b6bcce0cd709eb9474`
- `EULER_ARITHMETIC_NORMAL_CLOSURE_ZH.md`：`0e1139e73405ee6c97b3cdcc380f7b6fddb534f3df639f0b1b3b730266ac29d0`

本审另证明一个更锐的 canonical 特例：原 G_c 及二倍平均 G_av 的**整个循环模块**在 target 无 simple-pole forcing，所以相关 normal-closure 差函数实际在 homogeneous rank4 内。这里的 rank4 仍不是原 Y 全模块的秩。

本审不使用未审的混合词、高log算术或一般半参数分类稿。直接平均新闭路另有独立、自足审查，不以此三稿作必要前提。

## 1. module-wide 量词与闭周期 intertwining

设 θ=x d/dx，L₂=θ²−x(θ+1/2)²。对同一 twisted closed Euler contour，积分全导数为零，直接给

θ T_β f=T_β θf，
θ T_β(uf)=x(θ+β)T_β f。

此处 T 表示相应的实际闭周期算子；对 origin 指定 Taylor germ，它与已归一化 open T 相同。由这两个恒等式逐次得

L₃T_β f=θ T_βL₂f，
L₄T_(1−β)T_βf=θ²T_(1−β)T_βL₂f。

L₃=θ³−x(θ+1/2)²(θ+β)，L₄ 如已审 homogeneous 稿。闭轮廓积分的端点相消，无任意积分常数；固定基行、其冗余列及其每一实际返回分支都由同一恒等式覆盖。因而可以对 full module 运用 residue 结论，而不是把 mixed 分支错误地当作重开的 Taylor Hadamard 乘积。

## 2. pole eigenspace 的实际像恰由 residue 控制

forcing 行 h 的有限 target monodromy 为 S，S^M=I。完整原 Eichler 展开加有理 L₂ 给：target 上每个 h 分支至多 simple pole，非整数指数严格大于−1，且没有 log。第一次 full target 矩阵为

B₁=[[I,0],[X−z⁻¹I,z⁻¹S]]。

由于 z≠1，其 z⁻¹-eigenspace 完全来自第二块 ker(S−I)，且在抽象空间中半单。对应标量积分不是自动为零：Cauchy residue 给其实际像

Res_(u=1)(u^(β−1)h_w(u))·(x−1)^−β

乘同一个已知归一化因子。因此整个 eigenspace 的**实际**像至多一维；residue 全零时就是零空间。这是直接缩圈计算，也与 DR Lemma6.11(i) 一致，不借用其不可约满秩定理。

第一次实际 target 的1-eigen germs 全纯：colliding exponent 由 λ 移成 λ+1−β，simple pole 给−β，全部严格大于−1；固定远端部分解析。单值性消掉 log，而严格大于−1 排除负整数 Laurent 幂。于是第二次 ker(B₁−I) 的 K 列确为真实零 period。

两步的局部 Jordan 计数如下：非共振有限相位恢复为原 M 次根；ρ=z 的中间 J₂(1) 在下一步成为 J₂(z)，再由已证零 K-eigenline 降成半单；唯一可能的最终 J₂(1) 来自上述至多一条 z⁻¹ pole line。故整个实际第二模块的 target unipotent image 至多一维。

若该 pole line 非零，其实际函数 (1−x)^−β 在 origin 全纯，其互补 Euler 的归一化 origin period就是 k_β(x)。其继续生成不可约的完整 Gauss 二维空间，且 target jump 非零，故已经用尽唯一 unipotent image。因此对**所有实际 period 分支**，

Im(B^M−I)⊂C·k_β(1−x)⊂V_k。

这不是只对最初 Taylor germ 的断言。V_k 对全部继续稳定，所以逐个共轭生成元和 telescoping 给正规闭包结论。

## 3. 六维微分空间及完整 origin 正则平面

直接核算 v=θ²u（u∈V_k）满足

[(θ−1)²−x(θ+β)(θ+1−β)]v=0。

θ² 在 V_k 上单射：其核只能是 a+b logx，而这些非零函数均不满足 Gauss 方程。于是 E₆={F:L₄F∈θ²V_k} 的维数确为6。上一节及闭周期 intertwining 给 Y_g−Y∈E₆（g∈N_M）。

origin 的齐次全纯线是 H_β；θ²V_k 的全纯线是 θ²k_β。对后一强迫项，L₄ 的系数递推给唯一 P_β（P_β(0)=0），且

[xⁿ]P_β=h_n Σ_(j=1)^n ((j−1)!)²/(1/2)_j²。

验证：将 p_n/h_n 递推相减，增量为 k_n/(n²h_n)=((n−1)!)²/(1/2)_n²。origin 全纯空间遂恰为 span(H_β,P_β)。复合算子的 origin indicial roots 为0（重4）和1（重2）；有限覆盖不能消掉 log，亦不会新增分数指数全纯解。因此这是完整正则空间，而非只消掉最高 log 的必要条件。

## 4. universal 实际6→4→8→6商

原 f_* 解 L₂f_*=x/(1−x)。其 target 强迫 pole 给非零 log²，故 Δ₁f_*=pH+qτH 中 p≠0。缩放 f_* 并加常数倍 H，可以精确规范 Δ₁f_*=H，同时保留 origin 正则平面 span(H,f_*)。这里允许真实复常数 gauge；没有声称该起始 Taylor 基在 Q 上。

第一次 full 六维的 target K 列 k 为 τH 的全纯输入，故 period 恒零。∞ 列 l=(A₁w,w)、w=(0,−1,2) 满足 w∈ker(A₀A₁−I)。其实际输入是∞的1-eigen branch。齐次指数为1/2，而有界 rational forcing 的1-eigen particular branch 为 O(x⁻¹)，故 F_w(x)/x 无∞ residue。twist 与 moving kernel 的∞指数恰相消，Cauchy 证明 l 也是真实零列。

独立从 full 矩阵和列基(k,l,e₁,e₂,e₃,e₄)计算，商的 C₀,C₁ 与正文逐项相同；列基行列式为2。实际像含不可约 homogeneous rank3，而 L₃T_βf_*=βx(1−x)^(-β−1) 的非零倍数，故再加至少一维。商维数4即真实维数4，无额外 scalar kernel。

第二次两个 K 列的第一步 scalar germs 单值，可能非解析指数为1−β>0，故均全纯。独立按正文八维列基再商，M₀、M₁逐项正确，列基行列式为−1。实际像含已审忠实 homogeneous rank4；L₄作用于 f_* 的 Euler 像得到 θ²k_β 的非零倍数，其继续张成 rank2。因此第二实际像至少4+2=6维，六维上界即忠实维数。

这证明的是**这个 universal residue 模块**，不依赖原大系统的 kernel 是否已算出。M₀ 的完整固定平面确为 span(e₁,e₃)；M₁−I 秩2、平方非零、立方零。脚本已全参数精确重算这些结论。homogeneous rank4 子空间为 span(e₁,e₂,e₄,e₅)。

## 5. 有理常数 gauge 不消去其它未知关系

令 E'_p=E_p−C_p。S 的 Cp τ−CpS cocycle 逐项消去；T^l 的常数差是 CpT−Cp：b=0 时二者完全相同，b≠0 时均为π²有理数。U_l 的新 cocycle 中 a=0 时两个可能含 η 的常数完全相同，a≠0 时都为π²有理数。因此 F' 的全部 A₀、A₁ 确可取 Q 矩阵。

对原 y=0 方向，Eτ−2E2τ=E'τ−2E'2τ+η_a。所以仅 η_c=0 就保留同一个有理指定列 v。此等式不令任何其它 η_a 消失，也没有共轭未知数值关系。F' 的 Taylor 常数仍可含这些 periods；故正文没有获得新的 Q[[t]] 或整数 Taylor 辅助基。冗余行的实际 kernel 即使不在 Q 上定义，也不妨碍下述真实函数 jump 等式。

target 的两行也独立核准。由 H(τ)=iH(u)/τ、u=−1/τ=(logδ−log16)/(πi)+解析项，普通 E' 列的 log² 行为 i(2/3)B₃(a)，2-old 列为其一半。唯一附加首 log 行来自 π²H，为−π；因此 b=−2log16·a+ℓ 正确，没有遗失 log2 或其它 η。

## 6. full local jump 的确定性与 FP 常数边界

仅比较两个首系数，通常不足以识别 E₆ 中的函数；这里需用原二阶方程的特殊局部结构。将 forcing 的 simple pole 减去相同 residue 的 x/(1−x)，其余是解析项及指数>−1的非整数 Puiseux。逐项 Frobenius 求 particular 解后，全部非 finite 的原 scalar germ 只剩固定 universal f_* 的 log²链与 H 的 log链；其余是有限非负 Puiseux。故 a、b 两个首行确定**完整两条 log 系数函数**。

Euler 的局部 colliding 操作对这两条固定链线性；远端固定轮廓只给解析函数。有限 Puiseux 的共振按§2的实际零 K 商处理，L∈MZ 后其全部有限相位消失。因此 Q(D₁^L−I) 的完整实际函数确在 universal 两维 vanishing span(J₅,J₆) 内。这是局部链及真实积分的识别，不是从“六维 membership + 两个首系数”作不合法推断。未知的解析有限部常数保留在 Q 中，但在这一 jump 内不产生额外方向。

两次 Euler 对 a log²δ+b logδ 的首 nonfinite 部分为

δ[−ga log²δ+g(2a−b)logδ]。

第一 target 跳跃附加的常数项给 R_e=(0,−2t₀a/(z−1))；再对第二 row 的 target 跳跃取差，恰给 U₁ 的第二块2t₀R_a/(1−z)。因此算术稿(2.2)–(2.3)逐项正确。

在 universal gauge Δ₁f_*=H 下，原 f_* 的首系数为

a_*=i/(4π²)，b_*=1/(2π)−i log16/(2π²)。

由此直接得到正文 J₅=2igδ/(1−z)+O(δ²)、J₆=gδ(logδ−1−log16)/(π(1−z))+O(δ²logδ)。这也独立校准其 lower-log/constant 项；没有用任意 connection 常数替换真实积分。

## 7. seed、正规闭包 equivariance 与固定 S

将 universal 基统一乘π²。对 target^L jump，δlogδ 与 δ 的首系数分别为2Lt₀Q₂、L²t₀²Q₂+Lt₀Q₁。以上三角非退化 J₅/J₆规范给

(E_L)_5=(1−z)[2iL²U₂+L U₁/π]，
(E_L)_6=4iL(1−z)U₂。

log16、g 和π因子确按正文抵消。由 a∈iQ^N、ℓ/π∈Q^N 及 full 矩阵在Q(z)，两行都在Q(z)。结合上一节完整函数识别，Q(D₁^L−I)=Ψ₆E_L 是实际等式，不只是匹配首 jet。

继续这条等式沿γ，立即得

c(γ B^Lγ⁻¹)=M_γ E_L D_γ⁻¹v。

再从 D_gD_h−I=(D_g−I)+D_g(D_h−I) 得 c(gh)=c(g)+M_gc(h)。故算法与分解无关，作用对象是同一指定函数。自由积 Z*(Z/MZ) 的 normal form 只负责判定正规闭包与产生分解，没有以有限长度搜索代替全词证明。

origin 原 Y 全纯，universal 模块忠实，故完整可填条件确为 c₂=c₄=c₅=c₆=0。低 log 条件没有省略。有理 β=a/b 时，z 为 b 阶根单位，1/(1−z) 的分母支持只在 b；Bernoulli、torsion 参数和 oldform 仅给6M的固定坏素数。清除方向 c 的一次固定分母后，所需矩阵、逆和 seed 在固定 O_(Q(z))[1/(6Mb)] 中。此结论没有为原 Taylor 函数免费提供整格，也没有去掉 Euler 的 b-处线性成本。

## 8. 新的 canonical rank4 精化

此项是本审补证，不改变前三稿的有效六维上界。

对 canonical G_c，所有 target 返回 cusp 都有奇分母；对 G_c(2τ) 亦然。按独立平均审查§1，它们的整个原循环模块至多有 Legendre log¹，且完整 log 系数为齐次解。施 L₂ 后 target forcing 没有 simple pole：解析部分仍解析，正分数幂只产生指数>−1的非整数项。因此前述实际 residue eigenspace在 forcing 的**全部 target 分支**上为零。

由§2，整个 K(h) 实际模块的 target monodromy已经满足 B^M=I（原 canonical），平均族用N=2M。因其正规闭包也作用平凡，闭周期 intertwining给

L₄(Y_g−Y)=0，g∈normal-closure(B^M)，

平均族相应换为 B^N。故差函数实际落在 homogeneous rank4。六维坐标中 c₃=c₆=0 自动成立，origin 可填的完整条件相应缩为 c₂=c₄=c₅=0，正则方向只有 span(e₁)。

这并不使任意 mixed word 自动可填；也不表示整个 Y 是 homogeneous 解。它仅把特定正规闭包的差函数模块从6维锐化为4维。直接平均所给的新闭路已有独立 actual-period 证明；没有反过来以该闭路验证此接口。

## 来源与复算

Dettweiler–Reiter, *On the middle convolution*, arXiv:math/0305311v1（首次2003-05-22），https://arxiv.org/abs/math/0305311 。实际核读原文 PDF 对应文本的 full 矩阵、Theorem3.3、Euler/period 定义及 Lemma6.11（印刷p23）；Theorem6.8 的满秩假设明确不用于本可约输入。DR∞ residue与有限点 residue均按实际标量闭周期另作上文计算。

已审 full REPORT 与 HOMOGENEOUS_CALIBRATION 仅按冻结 manifest使用。独立精确 SymPy 复算，核6→4→8→6矩阵、列基行列式、origin kernel、target nilpotence及 BA 代数；源复算与证据指纹保留于本轮来源记录。
