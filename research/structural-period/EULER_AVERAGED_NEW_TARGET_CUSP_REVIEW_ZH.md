# 同 period 二倍 oldform 平均：独立审查

日期：2026-10-01（UTC）。审查对象：`EULER_AVERAGED_NEW_TARGET_CUSP_ZH.md`，SHA256 `90c1591a59892f866fb4731b1aa220d929f8e3ec3d29ccf2186be5b94c61bb84`。

## 裁决与边界

**通过。** 对非零 canonical primitive 方向，只假设指定嵌入的原一条 η_c=0，平均 G_av=(G_c(τ)+G_c(2τ))/2 的互补双 Euler 输出，确被 A、B^(2M)、B A B^(2M) A⁻¹B⁻¹ 固定，相应三个 cusp 均可填。新增闭路不属于旧群；填后圆盘的容量严格大于**同一新宽度 N=2M**的旧两 cusp 圆盘。

这不证明主猜想，也没有获得正的完整 adelic/CDT 净量。首频、实际系数域的可用上界、good-prime 分母率及半参数缩放成本均按正文保留。没有把原函数或完整 Euler 模块的秩称为 4；本审的新增闭路证明不依赖三份 rank6/normal-closure 稿。

初审时核对了 q 的潜在歧义：G 的 q=e^(2πiτ)，H 的 nome r=e^(πiτ)，q=r²。按此规范正文 Bernoulli 符号正确。作者已补写该规范、G(4/3)=G(1/3)、算术结论的 β∈Q 限定及实际零 K 列的 Jordan 表；最终哈希如上。解析部分适用于全部实数 0<β<1，K[[t]] 及有限处分母结论限于有理 β。

## 1. 原目标族的完整局部形状

对奇分母 cusp a/d，q→ζ_d^a，所有 1+(ζ_d^a)^m 均不为零。径向逼近中这些分母有统一正下界，所以 m⁻² 求和允许支配收敛，G 有有限极限，特别无 ε⁻¹ 项。完整 Eichler/Bol 变换（已审 full REPORT §6 的精确 S/T 恒等式）给常数加 ε 乘收敛 cusp 级数的完整形状，而非仅一次渐近估计。

Γ(2) 的 target 类由偶分子、奇分母 cusp 构成，倍乘 τ 仍保持奇分母。因此此断言覆盖 G_c 及 G_c(2τ) 的**所有 Γ(2) 返回分支**。乘 H 后，原 target 非有限部分只有一条 Legendre log 链；log 系数函数是 H(1−x) 的常数倍，其首系数非零。其余为非负有限 Puiseux，既无 log²，也无负幂。原点的完整有限 torsion 表示则给非负 Puiseux 加至多 log²，足以合法收缩下述 Euler origin 轮廓。

这一步没有把已继续的分支当作重新起算的 Taylor 函数。实际基行 F 始终取完整 monodromy 空间，所有算子均作用于同一 full period row。

## 2. 2/3 常数与同一 η 的严格取消

在 τ=2/3，q=e^(4πi/3)。按 m mod 3，q^m/(1+q^m) 的值依次为 1/2、1/2−i√3/2、1/2+i√3/2。与 α_x(m)=e(mx)−e(−mx) 配对，并用 Σ cos(2πmy)/m²=π²B₂({y})，恰得

G_x(2/3)=η_x+π²[B₂({x−1/3})−B₂({x+1/3})]。

1/3 的第二项反号，而 2τ=4/3≡1/3 mod 1（这里只用 G 的周期1）。故平均的常数严格为 η_c。分段式 3R=2x（x≤1/3）及 3R=2−4x（x≥1/3）直接展开 Bernoulli 多项式即得，包括 x=1/3 的接点；全区间的二倍分布恒等式也已逐段符号核验。

这里取消的是一个有理 Bernoulli seed；没有令其它 η_a 或它们的 Galois 扭曲为零。原 target τ=0 处的平均极限同样为 η_c。

## 3. 精确 full period 行，而非有限部猜测

记 z=e(β)、C=(zA₀−I)/(z−1)。origin 缩圈给

P₀=T_βF C。

按已审 full B₁，Δ₁P₀=P₁(A₀−z⁻¹I)。C=z(A₀−z⁻¹I)/(z−1)，在该矩阵可逆时即得 P₁=zΔ₁T_βF/(z−1)。两侧在 0<Reβ<1 的 Euler 可积带中解析，故离散的谱共振点也由解析延拓覆盖。这核准正文 (3.1)，不引入自由 connection 常数。

对原 target 首 log 行 b，双 Euler 把 b logδ 变为 −g b δlogδ，其中 g=sin(πβ)/π。可由一次 multiplier Γ(β−λ−1)/(Γ(β)Γ(−λ)) 在 λ=0 的导数，以及第二次整数共振的有限部直接核准。第一次 fractional 跳跃的乘数为 z⁻¹−1，因此第二个原 period 块的相反补项正为 +g b。再次收缩 origin，得到完整 Q 的首 δlogδ 行

g ((−bC,b)(B₀−zI)/(1−z),0)。

远端固定积分轮廓在 target 解析，不贡献 log；这不是删除其未知解析常数，而是说明它们不进入这一实际 jump。

## 4. BA 向量公式的无交换性推导

设 s=2−z−z⁻¹，w=A₀⁻¹A₁⁻¹v，且 A₀v=v。直接解 full D₁、D₀ 的分块三角系统得 D₀⁻¹D₁⁻¹(v,0,0,0) 的前两块

a=(1−s)v+s w，d=sA₁⁻¹v。

记 E=(B₀−zI)/(1−z)，则

E(a,d)=(zv−(z−1)w,d)。

利用 bA₁=b、bv=0、Cv=v，得到

(−bC,b)E(a,d)=(z−1)bCw=z bA₁⁻¹v−bw=−bw。

故 (3.3) 精确成立，无需假设 A₀、A₁ 交换。另用独立符号脚本在非交换的参数矩阵族上核过所有分块公式。

SL₂ 与系数列的反变约定给原返回 Möbius 变换 U₂⁻¹T⁻²，其作用将0送至2/3。因此 §2 正好消去 bw；不是另一个 cusp，也没有换成另一 η 关系。

## 5. 为何消掉此首 log 确已消掉全部障碍

不能单凭首项为零断言可填。此处充分性来自已核完整局部类型：

- 原 J₂(1) 经第一次实际零 K 商成为 J₁(z⁻¹)，再经互补 Euler 至多成为一个 J₂(1)
- 原非平凡有限相位 ρ≠z 经两步仍是半单 ρ
- ρ=z 的中间共振至多给 J₂(1)，下一步所产生的 J₂(z) 被实际全纯 K-eigenline 商去一阶，故最终仍半单
- 原 target 1-eigen 全纯列的 K period 恒零，不能将这条事实替换成抽象 middle-convolution 秩公式

每次 K 列为零均由 target 单值性、非负局部指数及 Cauchy/Pochhammer 缩圈证明。固定远端部分解析。唯一可能的最终 log 系数函数是 homogeneous 双 Euler 的 target vanishing 解，首项为非零倍 δ。因此其 δlogδ 首系数消失等价于**整条**log 系数消失，不存在藏在 δ²logδ 的第二个独立方向。

全部剩余相位为 N 次根，局部无负指数。故 B^N 固定返回枝，且有限覆盖后的单值有界 germ 可填。共轭后即得正文新增 C，而不是仅得到最高 log 的必要条件。

## 6. 非零、域、精确宽度及分母

平均写成同型 Lambert 和时，新系数为

α_av(n)=α_c(n)/2+2·1_(2|n)α_c(n/2)。

所以首频仍为 m₀，系数 α_c(m₀)/2 非零；Euler 的 Taylor multiplier 也逐项非零。分布式 G_w(2τ)=2Σ_(z²=w)G_z(τ) 逐系数成立。在2M层，原 M 层项不能取消非零 primitive-2M 支持：偶 M 时两个平方根皆为 primitive-2M，奇 M 时恰有一个。不同原 root 的 primitive 平方根不重合。target 有非零 primitive 分数项，其 Euler multiplier −g/(λ+1) 不为零，所以实际宽度确为2M；使用安全宽度2M也不需要任何额外假设。

表达 G_c(q²) 只含原 K 的系数，因此有理 β 时 Y_av∈K[[t]]。这给不扩域的实际系数域上界，不声称每个方向都生成整个 K，更不能把2M级辅助表示的域强加给指定函数。

乘2后，原 d_floor(n/2)² 证书仍有效。对足够大 p∤2M 的 good prime，所有 j<m₀ 有 α_av(pj)=0，而

α_av(pm₀)=σ_p(α_c(m₀))/2

是 p-unit（删去固定有限坏素数）。故在 r、t 坐标中的第一个 p² 分母仍在 n=2m₀p，并不会被新 q² 项抵消。互补 Euler 在此系数上的 multiplier 是 p-unit，旧证明遂给 good-prime 率1/m₀。参数分母素数及 β=1/2 时16倍坐标缩放的成本没有消失。

## 7. 群、曲面和容量范围

自由群中的折叠 core 为两条各长 N 的 B 圈，旧基点的 A-loop，以及从第一圈 B 后顶点到第二圈的 A 桥。第二个 B 圈不在旧 core，故 C∉⟨A,B^N⟩。秩为3。A-cycle 恰一个，B-cycle 恰两个；N≥6 时无 AB 的闭周期，所以 ambient Γ(2) 的第三 cusp 类型没有出现。

这是有限生成、离散、无挠的无限指标 Fuchsian 子群。三个 cusp 与自由秩3给 2g+f=1，故 g=0、f=1；填这三个且仅这三个 cusp 后为圆盘。旧圆盘到新圆盘的自然映射漏去新增 cusp，基点局部坐标均简单，严格 Schwarz 引理确给同 N 容量严格增加。不能据此比较旧宽度 M 与新宽度2M。

新圆盘上 t 只有一个简单零点，1−16t 有两个 N 重零；无极点。圆盘单连通，故存在全局 N 次根 w，w(base)=1。若 w 是别的 N 次单位根，则 t=0，与唯一零点及根的基点值矛盾。因此仍全局省去这些 root 相位。受限 two-puncture 上界在此确可用，而不是从某条坏路径强迫全部分支省点：R≤25π/32<e。半参数整数 binomial² 规范给 R/16≤25π/512<1。

## 来源及可复算材料

已审 full `EULER_FULL_MONODROMY_ZH.md`（SHA `14332ae6b83acb824aafcda36894bdafe069bffbef26b50d23e73f653581c559`）及 homogeneous calibration 只按其已冻结范围使用。另读取 `EISENSTEIN_MODULAR_INPUT_ZH.md` 的双 nome、cusp 展开及整数逆坐标，和 `EISENSTEIN_MULTILEAF_TEMPLATE_ZH.md` §6 的受限 TP 推导。

一手原文 Dettweiler–Reiter, *On the middle convolution*, arXiv:math/0305311v1（2003-05-22），实际阅读原文 PDF 对应文本 §2.1、Theorem3.3、§6.1–6.2，特别 Lemma6.11；官方版本页 https://arxiv.org/abs/math/0305311 。不把 Theorem6.8 的不可约满秩结论用于此可约输入。

本审另编写独立精确符号复算脚本；其输出及所有来源哈希列于独立 manifest。数值/符号检查只是公开等式的复算，解析证明及全参数量词由本文给出。

## 终版状态行读回

作者仅把源稿第三行改为已通过审读并指向本审查。恢复该一行后逐字重建的 SHA256 正好为本审对象 `90c1591a59892f866fb4731b1aa220d929f8e3ec3d29ccf2186be5b94c61bb84`，故数学正文没有任何改动。最终源 SHA256 为 `85e441df53d2676acf8b7548d735d9f1f1637f0225ce130c62c6bcbd0e9170b8`，同样通过。
