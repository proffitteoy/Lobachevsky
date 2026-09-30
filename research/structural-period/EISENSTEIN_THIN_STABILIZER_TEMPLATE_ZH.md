# 只填合法 cusp 的薄 stabilizer 模板

相关：[逐素数 profile](EISENSTEIN_PRIME_DENOMINATOR_PROFILE_ZH.md)、[积分链成本](EISENSTEIN_INTEGRATED_PROFILE_ZH.md)、[实际薄群模板](EISENSTEIN_THIN_STABILIZER_TEMPLATE_ZH.md)、[完整审定](EISENSTEIN_PROFILE_TEMPLATE_REVIEW_ZH.md)。

2026-09-30。本稿构造实际 holomorphic 模板，而非将导数上界冒充可达值。条件是假设指定复嵌入的 η_c=iΣc_aD(ζ_M^a)=0。其余嵌入没有自动获得同一条件。

## 0. 已闭合核心

取 J 为 M 与 2 的公倍数，J>1。群

Γ_J=⟨A=T²=(1,2;0,1), C=S T^(2J)S⁻¹=(1,0;−2J,1)⟩

固定实际标量 B_c(τ)，不是仅固定某个 weight1 线丛截面。它是两 cusps、一 funnel 的自由 Fuchsian 群；填入两个合法 cusp 后的曲面 Y_J 是圆盘。t=λ/16 下降为实际 holomorphic φ_J:D→C，且

φ_J(0)=0，|φ_J′(0)|>1。

更明确地，令 θ=π/(2J)，有

**log|φ_J′(0)|≥θ sinhθ>0。**                 (LB)

原点 t=0 在此圆盘中只有一个 lift；t=1/16 也只有一个 lift，阶数为 J。整条合法 Θ 积分链可下降到同一个 Y_J。若还要加入全模曲线 Taylor 基 β_i，可取 J=2M。

尚未证明完整 CDT 不等式。直接长积分链的指定 τ♯ 约为 2log q，并不趋零；其共同 LCM 部分趋 1/m₀>0。能量与全部地方仍须计入。

## 1. 两个生成元的 scalar 固定性

原函数 B=A_theta G_c 的 q=e^{2πiτ} 展开为整数次幂，因此 B(τ+2)=B(τ)。这一步无条件。

在 u=−1/τ 下，既有精确 S 式为

B(τ)−η_c A_theta(τ)
  =(i/2)A_theta(u/4)[−3C_c−R_c(u)+4R_c(u/2)]。

这是实际标量等式。η_c=0 时右端在 u→u+2J 下不变：R_c(u/2) 的分数指数要求 M|J，A_theta(u/4) 的半指数要求 2|J。故 B(Cτ)=B(τ) 在该 cusp 邻域成立；两侧均在 H 全纯，恒等定理将其延至整个 H。没有遗留 (cτ+d) 因子。

同时 Γ_J⊂Γ(2)，所以 t(Cτ)=t(τ)、t(Aτ)=t(τ)。t′(τ) 在 H 不为零，故 B 关于 t 的导数、U=B/t^s 及 ΘU 也被 Γ_J 固定。

## 2. 群、基本域和填后拓扑

可以取标准基本域：−1<Reτ<1，且在两个圆

|τ−1/(2J)|=1/(2J)，|τ+1/(2J)|=1/(2J)

之外。竖直边由 A 配对，两圆边由 C 配对。J>1 时圆边与竖直边严格分离；两圆只在 0 相切，竖直边在 ∞ 形成另一 cusp。剩下的两段实边经侧配对构成同一个 funnel end。Poincaré 侧配对或标准 ping-pong 给自由生成；也可先由 Γ_J⊂PSL₂(Z) 得离散性。

因此 H/Γ_J 是 genus0、两 punctures、一 funnel 的 pair of pants。两个 cusp 的 primitive stabilizers 分别为 ⟨A⟩、⟨C⟩，宽度为 2、2J。没有额外 cusp 类被填入。

填这两个 punctures 得到一张 genus0、一个非退化边界端的曲面 Y_J，双全纯于 D。它不是有限指标模曲线覆盖；funnel 使面积无限。两个 parabolic 的乘积迹为 2−4J，因此凸核边界 geodesic 长度为

L_J=2 arcosh(2J−1)。

一手参照：Martin–O’Brien–Yamashita，arXiv:1801.01167v1，2018-01-03，§3 讨论两 parabolic 群与其迹参数；本稿另给上述实际基本域以固定 cusp/funnel 拓扑，不从“离散”一词跳到填后拓扑。

## 3. 哪些点被填入，为什么所有分支合法

在 ∞ cusp，r=e^{πiτ} 是局部参数，t=r+O(r²)，B 为 Taylor 级数。在 0 cusp，u=−1/τ、z₀=e^{πiu/J}，有 t−1/16 为 z₀^J 乘单位，η=0 后 B 的有限 Puiseux 展开变成 z₀ 的全纯级数。

故 B 与 t 均延至 Y_J；选择圆盘坐标 z，使原 ∞ cusp 为 z=0，记下降后的 t 为 φ_J(z)。它在整个 D 是 holomorphic，而非仅 meromorphic：H 内 lambda 从不等于 ∞，两个填点的 t 值也都有限。

更重要的是：

φ_J⁻¹(0)={0}，且此零点简单；
φ_J⁻¹(1/16)={a_J}，且 φ_J−1/16 在 a_J 的阶为 J。

理由是 lambda 在 H 不取 0、1，故这些值只来自填入的两个 cusp。这回答了“其它返回 lifts 会不会有 log”的问题：本曲面根本没有填入其它 lifts。不能把它替换成 C_y 去掉全部候选坏点后的通用覆盖，后者会把同一个底面原点的其它 monodromy 分支也填入。

## 4. q-disk 映射与严格正的真实容量

包含关系 ⟨A⟩⊂Γ_J 给出

H/⟨A⟩≅D* → H/Γ_J。

在 r=0 补入原 ∞ cusp 后，得到 holomorphic F_J:D→D，F_J(0)=0、F_J′(0)≠0，且

φ_J(F_J(r))=t(r)，t′(0)=1。

F_J 不是 automorphism。最直接的理由：对任意 τ∈H，r(τ) 与 r(Cτ) 都被 F_J 映到同一点，而有 τ 使这两个 r 不同；例如下一节的显式圆边配对。故 Schwarz 引理严格给 |F_J′(0)|<1，进而

|φ_J′(0)|=1/|F_J′(0)|>1。

F_J 只有原点一个零：Γ_J 的 ∞ cusp 不可能由 H 内的点达到；源中只补入了 r=0。因此 F_J(r)/r 是零点自由的 holomorphic 函数。

## 5. 一个明确的下界：Herglotz 核差

将圆盘旋转规范为 F_J′(0)>0。由 Schwarz 引理及零点自由性，可写

F_J(r)=r exp(−g(r))，Re g≥0，g(0)∈R，

g(0)=−log F_J′(0)=log|φ_J′(0)|。

取 θ=π/(2J)、R=e^(−θ)。矩阵 C 将 τ₊=(1+i)/(2J) 映到 τ₋=(−1+i)/(2J)，故 r_±=R e^{±iθ} 满足 F_J(r₊)=F_J(r₋)。于是

g(r₊)−g(r₋)=2iθ+2πi n，n∈Z，

从而其模至少为 2θ。

Herglotz 表示 g(r)=iβ+∫(ζ+r)/(ζ−r)dμ(ζ)，μ正、μ(T)=g(0)。对 |ζ|=1，核差的模为

2|r₊−r₋|/[|ζ−r₊||ζ−r₋|]。

写 c=Reζ，分母平方是

4R²c²−4R(1+R²)cosθ·c+(1+R²)²−4R²sin²θ。

其极小点 c=coshθ cosθ∈(0,1)（θ≤π/4），极小分母为 (1−R²)sinθ。因此核差上界精确为

4R/(1−R²)=2/sinhθ。

由 2θ≤(2/sinhθ)g(0)，得到 (LB)。这是真实下界，不依赖上界是否可达，也不使用有限参数扫描。

## 6. 积分链与代数基在这个曲面上的合法性

对 INTEGRATED_PROFILE 的 U=B/t^s（s=0或1），原点 U=O(t)，所以 U(φ_J)·dφ_J/φ_J 在唯一的 t=0 lift z=0 全纯。除此以外 φ_J 无零点；在 a_J 处 φ_J≠0，U 也已全纯。因此该微分在整张 D 全纯，其从 0 出发的原函数就是 J₁ 的延拓。递归时每个 J_j 在 0 仍取 0，故 J_j·dφ_J/φ_J 同样全纯。整条积分链确共用此实际薄群模板。

若加入 β_i∈K(X(4M))^I 的整数 Taylor 基，A=T² 固定它们；取 J=2M 后，C∈Γ(4M)，亦固定它们。β_i 仅在 cusps 有极点，故下降到 Y_J 后至多在两个填点有有限极点；原点已由基的选择消去极点。CDT 允许 meromorphic，因此这些行也合法。

相反，外加 ℓ_r(t) 或 Li_s(t^r) 不自动合法。事实上 t(H)=C\{0,1/16}，填后 φ_J(D)=C；所以 φ_J 必命中 μ_r。纯函数的额外 singularities 必须另行删去其实际 preimages 或缩小圆盘，不能把它们和完整 Y_J 免费合并。

## 7. 闭单位盘条件与真正能量

CDT 要在闭圆盘邻域 holomorphic。取 0<ρ<1，使用 φ_{J,ρ}(z)=φ_J(ρz)。只要 ρ>|a_J|，仍包含目标填点；因 |φ_J′(0)|>1，可同时取 ρ>1/|φ_J′(0)|，保持正的 log 导数。所有所选合法行的拉回在闭圆盘内 meromorphic。

须真正比较

m[log(ρ|φ_J′(0)|)−τ_eff] > E_{J,ρ}，
E_{J,ρ}=∫∫log|φ_J(ρz)−φ_J(ρw)| dμ(z)dμ(w)。

E_{J,ρ} 有限：φ_{J,ρ} 在闭盘邻域 holomorphic，非恒定，差的对角线及其它零集的 log 局部可积。但本稿未给能保证反证的上界；ρ→1 时也不能未经证明交换极限。数域情形再需其它地方模板与权重。

## 8. Hempel–Smith 的参数规范，避免倒数错误

已阅读 Joachim A. Hempel、Simon J. Smith，*Uniformisation of the twice-punctured disc — problems of confluence*，Bull. Austral. Math. Soc.39 (1989),369–387，DOI10.1017/S0004972700003294；在线日期2009不是原发表年份。已目视核对印刷 p370。

其模型是 D\{±p}，其式(1.4)定义 proximity parameter R(p) 为

ρ_p(z)=1/[|z−p| log(1/(R(p)|z−p|))]+o(1)。

注意这里 R 在对数分母的乘积中；不是 log(R/|z−p|) 的规范。若 z−p=c r+O(r²)，r=e^{πiτ} 为宽度2的 cusp 参数，则 |c|=1/R(p)。将 p 送到 0 的圆盘 automorphism 导数为 1/(1−p²)，所以本稿真实容量正是

|φ_J′(0)|=(1−p_J²)R(p_J)，

其中 p_J 由围住两 punctures 的 geodesic 长度

L(p_J)=2arcosh(2J−1)

确定。该论文主体定量渐近针对 p→0，而本问题 J→∞ 对应大 geodesic 长度；不能把它的小 p 渐近直接用于全 J。已核其一般规范及 Schwarzian/accessory 参数式，尚无满足本问题全部预算的全 J 定量估计。
