# 同一 x-Hankel 的标准 c2/c3/c4/c6/c5 三角修复

2026-10-03。父任务提出的三角链，经逐项独核后成立。本稿以同目录 ODD_CUSP_TATE_AND_DYADIC_35_REPAIR_ZH.md 的符号、Bernoulli 公式和 Bol 桥为基础。它保留整个前 N 个 x-jets，新增标准 τ=1/2、±1/3、±1/4、±1/6 和 a/5（a=1,2,3,4）指定 lifts 的全阶可填性；原 target 0 保留。需要的唯一 period 关系仍为 G=κL。

这里相对 c3/c5 稿多付一个 O(N) 的共同 level 因子和 O(N) 的复绝对值系数；固定 q-disk 范数仍一致。没有新增2、3以外的 level 素因子，没有结论称所有返回 lifts 都已处理。

## 1. 一个精确的 c2/c6 pole 与 finite-part 公式

对任何奇数 d，置 δ=τ−1/2 或 δ=τ−1/6。两种情形都有 e^{2πi·3dτ}=−e^{2πi·3dδ}。于是

g₄(q^{3d})=−iπ²/(192dδ)+G/2+o(1)。                         (1)

证明：令 ε=−2πi·3dδ，则

g₄(−e^{-ε})=−L(3,χ₋₄)/ε+G/2+o(1)，L(3,χ₋₄)=π³/32。

从原级数减去 polar term 后，余函数为 Σ_{m odd}χ₋₄(m)m⁻²[-1/(e^{mε}−1)+1/(mε)]。方括号在正实轴附近的闭扇形中一致有界并趋于1/2，故 dominated convergence 给 finite part G/2。Γ(iY) 进 cusp 的 ε 也落在这样的扇形里，故该常数适用于 Bol 桥所需路径，不只是径向等式。π³/32 可由奇 character 的三次 Bernoulli Fourier 级数精确求得。

χ₋₄ Euler source 的所有 d 都为奇数，因为 χ₋₄(2)=0。因此其 pole 总系数为

B_N=∏_{ℓ∈S}(1−χ₋₄(ℓ)ℓ⁻³)，
E₄g₄(q³)=−iπ²B_N/(192δ)+A₄G/2+o(1)。                      (2)

注意 exponent 是3，不是2：一次由 source dilation 的 pole 再多给 d⁻¹。

## 2. 第一步：同时消去 c2 与 c6 的 pole

取严格大于 N 的最小3幂 U=3^j，所以 N<U≤3N。令

a=−U B_N，
R₂=a[g₄(q^{3U})−g₄(q^{3D})]。                              (3)

因为 U 奇、D 为偶，(1)给 R₂ 的 pole 为 −iπ²(a/U)/(192δ)，恰抵消(2)。两项 finite parts 都是 G/2，差为0。

在 c2，所有 C-source 都是整数 source cusp，因此有限常数是

A₃(G−κL)/2，

原关系下为0。故 h_N+R₂ 在 c2 有界且有限值0；Bol 桥遂给 F(h_N+R₂) 全阶可填。

在 c6，E 的同一 pole 亦已消，但 C-source 尚有 Tate 部分。它恰是 c3 的相反数，因为 q^{4d} 在1/3与1/6的 residue 分别为 d/3 与2d/3。因此下一步会同时清掉 c3/c6 的剩余 Tate。

R₂ 在 q=1 的值0，且在 c3 的两个 E-source 均为整数 source cusp，故亦为0，不改变原 target 或 c3 Tate。

## 3. 第二步：同一个 C 型差同时填 c3/c6

仍令 C_N=∏_{ℓ∈S,ℓ≠3}(1−ℓ⁻²)，ε=χ₋₃(D)，并加入

R₃=β[g₃(q^{4D})−g₃(q^{8D})]，β=κ ε C_N/2。                 (4)

c3 的精确抵消已在前稿证明。在 c6，所有 C Tate 都同时变号，所以(4)也抵消该处剩余 Tate。它在 c2、c4 和原 target 的两个 source 都取相同的 L/2，所以在那里 finite value 为0；所有差都没有 pole。

因此 h_N+R₂+R₃ 在标准 c2/c3/c6 及原 target 都有界且有限值0，乘 F 后全阶可填。

## 4. 第三步：一个 pole-neutral 的纯三次 E 组合填 c4

直接按 odd m 求和给

g₄(i)=G/2+iπ²/16，g₄(−i)=G/2−iπ²/16。

定义

K_N=∏_{ℓ∈S,ℓ≠2}(1−ℓ⁻²)，η=χ₋₄(U)∈{±1}。

在 τ=1/4，原 E source 的 Tate 系数（以 iπ² 归一）为 −K_N/16：因为 g₄(q^{3d}) 的系数为 −χ₋₄(d)/16，再乘 Euler 系数后字符平方变1。C-source 与延迟 D-source 均为整数 source cusp，Tate 为0。

R₂ 贡献 −aη/16，R₃ 贡献0。因此当前 c4 Tate 恰为

t₄=−(K_N+aη)/16。                                          (5)

置

Ψ=g₄(q^{3U})−4g₄(q^{9U})+3g₄(q^{27U})，
b=−(ηK_N+a)/8，R₄=bΨ。                                   (6)

Ψ 的 c4 Tate 为 −η(1+4+3)/16=−η/2，所以 t₄+b(−η/2)=0。

同时，Ψ 的总 period 系数为1−4+3=0，而 c2/c6 的 polar 系数比例严格为

1−4/3+3/9=0。

所以 Ψ 在 c2/c6 有界且 finite part0；在 c3、原 target 各项均为同一 G/2，finite value也为0。用 Bol 桥，它作为实际合并 germ 单独在这些已填 cusps 全阶可填。因此这一步不会破坏它们。

至此 h^std=h_N+R₂+R₃+R₄ 已在原关系下填好标准0,c2,c3,c4,c6。反向 numerator 的有限 Tate 变号，所有 pole 抵消不变，因此同样覆盖直接趋近 −1/3、−1/4、−1/6 的指定 lifts。

## 5. 最后按同一固定二维逆矩阵清 c5

沿前稿 §4–5，v₄=(-3,1)/20，J(x,y)=(y,−x)。令 t^(35) 是前稿(7)已含 R₃ 的 c5 Tate 向量。乘 U mod5 的置换记 P_U；由于 U=3^j，P_U=J^{-j}。则 h^std 的完整 c5 Tate 向量为

t^std=t^(35)+a(P_U−J^k)v₄+bP_U(−2I+4J)v₄。                 (7)

这里 Ψ 的三个 residue 分别是 U,3U,9U，而 P₃=−J、P₉=−I，故 I−4P₃+3P₉=−2I+4J。还可核出 (−2I+4J)v₄=(1/2,1/2)。

令 u=J^{-k}t^std，并定义

b₁=−2u₁−6u₂，b₂=−2u₁+4u₂，
R₅=b₁[g₄(q^{6D})−g₄(q^{3D})]+b₂[g₄(q^{12D})−g₄(q^{3D})]。   (8)

固定2×2矩阵恒等式使所有 a/5 的 Tate 同时消失，剩余有限常数仍为 A₃(G−κL)/2。另一方面 D 是至少4的2幂，所以(8)在 c2/c3/c4/c6 及原 target 的所有 E-source 都为整数 source cusp，每个差的 finite value0且无pole。故不破坏前面已经填好的标准 lifts。

最终

h_N^std,5=h_N+R₂+R₃+R₄+R₅，H_N^std,5=Fh_N^std,5           (9)

在所列全部指定 lifts 上全阶可填。

## 6. 精确的算术与几何账本

- 同一个实际 Hankel。全部新增 source 首阶>N：D>Z=N/3，U>N。所以0≤n≤N时，[x^n]H_N^std,5=[x^n]H_N。此前实际 x-Hankel 的非零性与完整分母账本逐字保留。
- level 只引入2/3幂，但不再是固定倍数。旧 L_N=24lcm(P,D)，新 level 可取 L_N'=24lcm(P,4D,9U)。因 p≥7，P含3恰一次，故 L_N'=12U L_N=O(N)L_N。与纯 c3/c5 修复的固定×4不同，不能省略这一新的多项式费用。
- 系数至多 Oρ(N)。有0<K_N,C_N≤1，|B_N|≤∏ℓ(1+ℓ⁻³)<2，故 |a|≤2U、|b|≤(1+2U)/8。前稿的 Tρ 给

  ||t^std||∞≤Tρ+3|a|/10+|b|/2=Oρ(U)，

  从而 |b₁|+|b₂|=Oρ(U)。这些是所有数域嵌入的绝对值界。
- 固定 q-disk 范数仍一致。新增项至多 O_{R,ρ}(N R^{3D}+N R^{3U})=O_{R,ρ}(N R^N)，所以它们在 |q|≤R<1 上一致有界且趋零。不把此界外推到已填 cusps 或 x-disk。
- 后续高度仍须支付。B_N 的 denominator 需要∏ℓ³，而不是原∏ℓ²；新增系数的算术高度仍可为 exp(O(N))。这里只因修复全部位于 N 以后，它们不进入所用真实有限 Hankel。任何更长前缀或不同最终标量须重新核算。

## 7. 使用限制

修复后的标准 c4 在旧 x 坐标投到 x=∞，不能未经坐标更换或合法 meromorphic-map 接口就装入要求 φ:D→C 全纯的旧 map。原先已核 y=x/(1−x) 虽有限化 c4，却把旧 c6 的 x=1 送到∞；本稿刚填 c6不意味着该坐标可免费同时使用全部增益。真实选择的 map、坐标、pole费用及边界增长仍须完整计算。

本稿是对实际有限前缀完全不可见、但能改变具体 continuation data 的严格构造。它既不给全覆盖上所有 cusps 的共同可填性，也不把有限 level 的 holomorphic modular source 误当作 Eichler primitive 全局单值性；返回支仍必须单独检查。

## 8. 修复后 target 的真实 ramification 仍至少为 P

必须区分“在有限 cover 的指定 cusp 上全阶全纯”与“在 base x-plane 填去整个 branch point”。这里可以精确证明一个未消失的指数级障碍。

p>3，故2、3都在S中。E 筛真正出现的最大 dilation 为

d_E=∏_{ℓ∈S,ℓ≠2}ℓ=P/2，

其 Euler 系数 μ(d_E)χ₋₄(d_E)/d_E² 非零。C 筛最大 dilation 则为

d_C=∏_{ℓ∈S,ℓ≠3}ℓ=P/3<d_E。

在原 target 令 z=−1/(24τ)、Q=e^{2πiz}、A(Q)=θ₃(4z)²。已独立推导的 Fricke–Bol 恒等式之 E 单项给

R_E(z):=F(τ)g₄(q³)/A(Q)=linear polynomial in z + Σ_{n≥1}e_nQ^n，
e_n=[σ_{χ₋₄,2}(n)−1_{2|n}σ_{χ₋₄,2}(n/2)]/n²，e₁=1。

这里单项允许非零 linear polynomial；不能先假定单个 E-period 已消。其二阶导数公式不依赖任何 period 关系。严格 dilation 公式为

F(τ)g₄(q^{3d})/A(Q)=d R_E(z/d)。

因而最大 E-source 在 Q^{1/d_E} 的系数恰为

μ(d_E)χ₋₄(d_E)/d_E ≠0。                                   (10)

其他 E-source 的 dilation d<d_E，其正 Fourier 指数最小为1/d>1/d_E；所有 C-source 的 dilation≤d_C<d_E，也不能贡献这个指数。新增 repair scales 均≤max(9U,4D)=O(N)，而 d_E=exp(N/3+o(N))；所以对所有充分大的p，它们也不可能贡献 Q^{1/d_E}。这是实际指数的唯一性，不只是“最大level很大”的表示论判断。

在原关系下，所有 linear-z 项的总和仍为0，因为原 target period 为0且全部新增修复 period-neutral。于是(10)确为修复后 target 全纯 Puiseux 展开的首个非整数正指数，未被 logarithm 混淆。乘回 A(Q)=1+O(Q²)不会消它。

已核 x−1/3=−(4/3)Q²+O(Q⁴)，所以这个非零项在 base x 坐标中有指数1/(2d_E)。任何使该 scalar germ 全纯单值的有限 cover，其 ramification index 必须被

2d_E=P

整除。因此修复后实际 scalar ramification 至少为P，且 log P=N/3+o(N)。这里没有重求全部 common ramification 的精确值。

这给出构造的严格边界：同一个实际 x-Hankel 确实获得更多选定 cusp 的可填性，但 target 的指数级 scalar branching 完整保留。不能从所列标准 lifts 变好直接宣称 base x-plane 的全局解析域/负 capacity 已取得；任何解析 Hankel 估计仍须在承载这个真实 ramification 的 maps 上完成。
