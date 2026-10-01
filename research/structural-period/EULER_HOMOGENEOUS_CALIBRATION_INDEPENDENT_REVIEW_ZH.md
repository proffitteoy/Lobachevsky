# Homogeneous 双 Euler 校准的独立数学审查

审查日期：2026-10-01（UTC）。仅审短稿，不改源稿或 repository，也不重审主 REPORT §7。

## 结论

**通过。** 在主 REPORT §§1–2 固定的 full-convolution 路径、行向量作用和归一化约定下，短稿的实际 period 零子空间、4→3→6→4 两次商、最终实际 rank 4、指定 Taylor 向量，以及 β=1/2 时与 Brav–Thomas d=16,k=8 的显式有理相似全部正确。有效范围确为所有实数 0<β<1，没有 β=1/2 等内部例外。

未发现需改正的矩阵、符号、参数或数学结论。短稿唯一值得补写的证明环节，是先证明第一次三维商是实际完整的 3F2 解空间，再据 target 单值性与非负指数证明其全部 1-eigenspace 全纯；不能把“exponents 为 0、1、1−β”孤立当成无 log 的证明。下面给出不循环、无需假设 period 独立性的补证。

审查对象 SHA-256：

`aec44e9e853a0d7deb380da081ef82c8162b63f83efba2d9364a6934b6b1d07b`

## 1. 来源与核验方式

- 原短稿：`EULER_HOMOGENEOUS_CALIBRATION_ZH.md`；仅参考主 `EULER_FULL_MONODROMY_ZH.md` §§1–2 的 full-convolution convention。
- Dettweiler–Reiter 原 PDF / 所读文本：`../euler-hadamard-convolution/dettweiler-reiter-0305311.pdf`、同名 `.txt`。实际阅读 §2.1（pp6–7，full 矩阵及 K/L 定义）、§3.2（pp11–12，Theorem 3.3 的 twisted evaluation）、§6.1（pp18–20，Pochhammer 与 Euler integral）、§6.2（pp21–22，Theorem 6.8 的额外满秩条件）。本审没有把 Theorem 6.8 的满秩条件偷用到任意标量 period row。
- Heckman 所读讲义 `../euler-hadamard-convolution/heckman-tsinghua2015.pdf`、同名 `.txt`，§3.2，Theorems 3.8–3.9，pp62–64。实际使用的是 Theorem 3.8 的 rank-one difference / disjoint spectra 不可约判据。
- Brav–Thomas, *Thin monodromy in Sp(4)*, arXiv:1210.0523v1，原 PDF https://arxiv.org/pdf/1210.0523v1 ，实际阅读 Theorem 1（p2）及 p4 矩阵与表格。共享目录未找到该 PDF，依主审指示在线读取原文。p4 的 U、T 与短稿逐项一致；(1/2,1/2,1/2,1/2) 一行确为 d=16,k=8、Z*Z。
- 全部符号计算用审查者自行编写的 SymPy 小脚本完成，没有运行来源不明脚本。计算只复核下面的公开代数等式，不代替解析性证明。

## 2. 第一次真实零 period 及 4→3

令 F=(H,τH)，H(0)=1，z=exp(2πiβ)。按主稿 convention，full 矩阵直接展开为

B₀ = [[1,2,0,0], [0,1,−2,0], [0,0,1,0], [0,0,0,1]]，

B₁ = [[1,0,0,0], [0,1,0,0], [1−z⁻¹,2,z⁻¹,0], [0,1−z⁻¹,−2z⁻¹,z⁻¹]]。

因此 span(e₄) 是共同不变子空间：B₀e₄=e₄、B₁e₄=z⁻¹e₄。注意它在卷积后并非 target 的 1-eigenline；所用的 target invariance 是卷积前输入函数 τH 的性质。

标准 Legendre normalization 下，τH=i H(1−x)，故其 target germ 全纯。对 x≠1，u^(β−1)(x−u)^−β 在 u=1 的充分小邻域也全纯。故该输入沿 target 的小圈积分为零；Pochhammer commutator 的另外两段相消，于是第四个 scalar period 恒等为零，而非只在某个 x 消失。此处真正证明了 span(e₄)⊂ker(period row)，不只是发现抽象不变线。

删去该实际零列后得到短稿的 C₀、C₁，无误。归一化 origin integral 保留 e₁，给出

y₃=T_βH=Σₙ≥₀ [(1/2)ₙ²(β)ₙ/(n!)³]xⁿ
   = ₃F₂(1/2,1/2,β;1,1;x)，且 y₃(0)=1。

### 三维商没有额外 scalar kernel

直接计算

rank(C₀C₁−C₀)=1，
charpoly(C₀)=(X−1)³，
charpoly(C₀C₁)=(X+1)²(X−z⁻¹)。

只要 z≠1，两组谱不相交，Heckman Theorem 3.8 即给出 <C₀,C₁> 在三维商上不可约。实际 period map 的 kernel 是不变子空间，而其 e₁ 像 y₃ 非零，所以该 kernel 必为零。此论证只使用已证明的零列和归一化 Taylor period，不预设三列独立。

于是三列正好是 y₃ 解析继续的完整三维空间，且全都满足

L₃ = θ³ − x(θ+1/2)²(θ+β)，θ=x d/dx。

也可直接核 e₁ 的 orbit span：设 Nᶜᵢ=Cᵢ−I，则

det[e₁,Nᶜ₁e₁,Nᶜ₀Nᶜ₁e₁] = 2(z−1)²/z² ≠0。

## 3. target 的完整 1-eigenspace 确实全纯

C₁ 满足

(C₁−I)(C₁−z⁻¹I)=0，z⁻¹≠1。

故 C₁ 可对角化，1-eigenspace 的维数恰为 2；其显式基就是

v₁=(−2z/(z−1),1,0)ᵗ，v₂=(1,0,1)ᵗ。

L₃ 在 x=1 是正则奇点，指数为 0、1、1−β。上一节已证明矩阵商与实际完整解空间相同。因此 C₁ 的不变向量给出的 scalar germ 是单值的：其 log 项必须消失；它不能有极点，因为任何非零 Laurent 展开的最低整数阶必须是 indicial root，而整数 indicial roots 只有 0、1。由 0<β<1，第三个指数不为整数且为正。

所以全部二维 1-eigenspace 都有 target 全纯 germ。这里没有以“整数指数”替代无 log，也没有忽略 0 与 1 的整数共振。

## 4. 第二次真实零 period、显式变基及 6→4

第二步输入 twist 为 u^(1−β)，moving-point 参数是 z。对应 full 矩阵恰为

D₀=[[C₀,C₁−I],[0,I]]，D₁=[[I,0],[C₀−zI,zC₁]]。

由于上一节的全纯性，第二步 target Pochhammer period 在每个 v∈ker(C₁−I) 上恒等为零，故

W={0}⊕ker(C₁−I) ⊂ ker(second period row)。

同时 D₀|(W)=I、D₁|(W)=zI，故这是合法的实际不变零 period 子空间。

把短稿所列基向量作为列组成 S，完整矩阵为

S =
[[0,0,1,0,0,0],
 [0,0,0,1,0,0],
 [0,0,0,0,1,0],
 [−2z/(z−1),1,0,0,0,1],
 [1,0,0,0,0,0],
 [0,1,0,0,0,0]]，det(S)=1。

因此“商去前两列”的精確意义是：对行 period Q 改为 QS、对 monodromy 改为 S⁻¹DᵢS，再取右下 4×4 块。直接核验得

S⁻¹D₀S =
[[1,0,0,0,0,0],
 [0,1,0,0,0,0],
 [0,0,1,2,0,0],
 [0,0,0,1,−2,0],
 [0,0,0,0,1,(z−1)/z],
 [0,0,0,0,0,1]]，

S⁻¹D₁S =
[[z,0,0,1−z,−2,0],
 [0,z,0,0,1−z,z−1],
 [0,0,1,0,0,0],
 [0,0,0,1,0,0],
 [0,0,0,0,1,0],
 [0,0,1−z,2−2z,(z²−6z+1)/(z−1),1]]。

右下商块逐项等于短稿的 M₀、M₁。又 S⁻¹e₁=(0,0,1,0,0,0)ᵗ，所以指定 Taylor 向量在四维商中严格仍为 e₁，并无未说明的 connection 常数。

矩阵只需 z≠0,1；z=exp(2πiβ) 自动不为零。解析的全纯性与 Euler endpoint 归一化另使用 0<β<1。故整个指定实参数区间成立，而不应将此解析结论仅凭矩阵分母推广到区间外。

若坚持先对第一步 full 4 维全部再次做 full convolution，则原始第二步是 8 维。第一步第四列恒零，故再次 Euler 后第 4、第 8 列也恒零；先商去 span(e₄,e₈) 正好得到这里的 full 6 维。这个交换顺序只用积分线性性（亦符合 DR Proposition 2.2 的 functoriality），没有遗漏任何非零 period。然后再商 W 即为所列 4 维。最终八维 homogeneous full row 的核正好是上述两条显然零列与 W 的任意两条提升所张成的四维空间；这与原可约 forcing row 的未知核完全不同。

## 5. 实际 rank 4、最小算子与指定 Taylor germ

归一化两次 Euler transform 给出

y₄ = T_(1−β)T_βH
   = Σₙ≥₀ [(1/2)ₙ²(β)ₙ(1−β)ₙ/(n!)⁴]xⁿ
   = ₄F₃(1/2,1/2,β,1−β;1,1,1;x)，y₄(0)=1。

其显式阶四 annihilator 为

L₄ = θ⁴ − x(θ+1/2)²(θ+β)(θ+1−β)。

对商矩阵，已核

charpoly(M₀)=(X−1)⁴，
charpoly(M₀M₁)=(X+1)²(X−z)(X−z⁻¹)，
rank(M₀M₁−M₀)=1。

同一 disjoint-spectra 判据直接证明四维商不可约，包括 z=−1 时的重根情形。实际四维 quotient period map 非零（e₁ 映到常数项为 1 的 y₄），故其 kernel 为零。于是最后的 rank 确为 4；不能再商去任何 scalar period 关系。

此外 e₁ 的 cyclic orbit 有显式证书。令 Nᵢ=Mᵢ−I，则

det[e₁,N₁e₁,N₀N₁e₁,N₀²N₁e₁] = −2(z−1)⁵/z² ≠0。

故指定 y₄ 的解析继续张成四维。如果存在阶数 <4 的 C(x)-系数线性微分算子消去此指定 germ，它也消去其所有解析继续，与该四维跨度矛盾。因此 L₄ 是最小阶算子（在 C(x)⟨d/dx⟩ 中相差非零有理函数因子的意义下）。这不只是说存在某个 rank4 companion equation。

另外，短稿的局部矩阵检验全正确：

(M₀−I)³=−4(z−1)/z · E₁₄≠0，(M₀−I)⁴=0；
rank(M₁−I)=1，(M₁−I)²=0。

## 6. 半参数 Brav–Thomas 的严格矩阵校准

令 z=−1，则 M₀ 的三条超对角为 2、−2、2，M₁ 最后一行为 (2,4,−4,1)。短稿的

P = [[0,0,−1,0],[0,0,0,−2],[0,8,−16,0],[−4,−8,8,0]]

满足 det(P)=64，且逐项核验

PM₀ = U_BT P，PM₁ = T_BT P，

U_BT = [[1,1,0,0],[0,1,0,0],[16,16,1,0],[0,−8,−1,1]]，
T_BT = I+E₂₄。

这正是 Brav–Thomas 原文 p4 的 d=16,k=8，而不仅是局部特征值匹配。BT 使用 R=TU；此处 P(M₁M₀)P⁻¹=TU。短稿计算的是 M₀M₁，其与 M₁M₀ 相似，故其 charpoly=(X+1)⁴ 与 BT 参数标签一致，乘积次序无矛盾。

若也追踪指定向量，则 Pe₁=−4e₄（BT 坐标）。由于 P 有理可逆，群确与该表一行的 Z*Z 同构。该等式是有理相似，不声称 P 属于 GL₄(Z) 或原给定格与 BT 标准整格逐字相同。

## 7. 精确保留意见与适用边界

1. 无结论级数学疑点。建议在短稿添入第一次商的不可约/忠实性论证，以及由 C₁ 单值性、正则奇点与指数共同推出 target 全纯性的两三句话，以填平最容易误读的省略。
2. “z≠1 即可”的说法适用于显示的线性代数；其实际 Euler 全纯/缩圈证明仍须保留当前 0<β<1 假设。短稿目前没有越界宣称，因此不构成错误。
3. β=0、1 不在范围内：此时 z=1，归一化、显示的 v₁ 与不可约谱判据均退化，不能直接用连续极限声称同样 rank4。
4. 本审仅建立 homogeneous 输入 H 的实际 period kernel：第一次恰为 span(e₄)，在其三维实际像上第二次恰为 W。它不计算原可约 forcing 系统的 kernel，更不从 free 群推其指定 inhomogeneous 向量 stabilizer。

**最终评级：数学通过；推荐补写上述简短逻辑桥接，而无需更改任何已显示矩阵、Taylor 向量或半参数相似矩阵。**

## 8. 补桥终版读回

2026-10-01，由主审 独立审定 读回。最终正文 SHA256：`b326b4cd8addd638493f7bdd2891b91ac3a20d7cf4875e3eb8326906f2967b95`。与初审 `aec44e9e853a0d7deb380da081ef82c8162b63f83efba2d9364a6934b6b1d07b` 快照作精确逐行 diff，仅改状态/链接，并加入本审 §2–3 已完整核准的三维商不可约与实际 period 忠实性、target 单值及非负指数桥接。全部显示矩阵、参数、相似矩阵和实际向量未改。

此处由主审直接复算并读回。补桥数学通过，最终正文与本审稿冻结。
