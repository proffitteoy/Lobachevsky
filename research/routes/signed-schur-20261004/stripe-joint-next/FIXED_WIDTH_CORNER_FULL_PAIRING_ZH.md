# 首个增厚带内角 r=1：十二维固定配对、真实 boundary 消失及有限例外

2026-10-04。固定 p=12m+1 素数、m≥3、k=m+1、L=12k=p+11。处理原 signed stripe 的两个 offset A∈{1,7}，Q=1−zt+t²，z=±√3。排除 p=241。

这是 r=0 两维模型之后的首个增厚角，保持同一 D、E、B⁰ 和同一个 Schur 辅助数。结论对所有这些 m 成立，不是由 k4 的回归推出。

## 1. 精确第一单位空间

对链 j,−j，d=12|j|、m_j=L−d，leading 形式在径向上的两个 spike 为

Σ_u Q_u[δ_(r+s=p−d−A−u)+(1/4)δ_(r+s=2p−d−A−u)]。     (1)

中心链及 |j|=1 在前 p 个单项式上是完整 p 维 moment ring

F_p[t]/(t^p−1/4)，形式 coeff_(t^(p−1))[t^(d+A−1)Q fg]。

t 与 Q 在该 ring 中均为单位，后者恰因 Q(1/4)=(17−4z)/16≠0。coefficient-pairing 本身非退化，所以这个 p 维块为单位。中心额外十二项的 kernel 恰由

G_p t^a=(4t^p−1)t^a，0≤a≤11，                       (2)

生成；|j|=1 没有额外 kernel。

对于 |j|≥2，chain 长度小于 p，其单位块由下列 coordinate blocks 给出：

- head：0≤r≤p−d−A（上端为负时为空）
- 仅 |j|=2 另有 tail：p−A−13≤r≤p−13

两块正交、均反三角，head反对角为1、tail反对角为1/4。其余径向坐标完全在第一 radical。|j|≥3 的 tail 为空。此分解直接来自 (1) 的支持，不用选择未知 kernel 基。

## 2. 十二维角在第二 p 层也是 radical

令 f_a=t^a，0≤a≤11，角向量为 G_pf_a。原始层恒等式已在 FROBENIUS_CORNER_RAW_PAIRING_ZH.md 证明：

D(G_pf_a,G_pf_b)≡9D(f_a,f_b) modp，
pD(G_pf_a,u) modp=D^[1](f_a,u)。                    (3)

单 pole 只能位于 head 或 tail 的已列单位坐标：对非中心 chain，两个可能径向位置是

p−d−A−a−u，p−A−a−u，u=0,1,2。

前者不超过 head 末端；后者一旦落入 V，就在 |j|≤2 的 p-ring/tail 中。故 (2) 与所有其余第一 radical 的 p¹ 配对均为零。角本身 self-pairing 原本整，亦无 p¹ 层。因此整块十二维角都属于第二 radical。

## 3. 第一单位逆的明确解

写 A₀ 为 §1 全部单位块的 leading matrix。对固定 a，令 F_a=pD(G_pf_a,U) modp。中心 chain 上 F_a=0，因为两个积分分母相等时，G_p 的双 pole 项精确相消。

对非中心的每个单位对链，A₀⁻¹F_a 的径向向量是

x_(d,a)=[−e_a+4e_(p−d+a)]/d。                     (4)

其中不属于该 chain 单位块的坐标删去。所有分母 d=12|j| 都是 p 单位。

证明：把 (4) 乘 (1)。低项产生 p−d−A−a−u 的 spike，系数 −Q_u/d；高项利用第二 spike 的 1/4，产生 p−A−a−u 的 spike，系数 +Q_u/d。未落在单位块的候选坐标恰在 leading radical，故删去不改变乘积。其符号也与两个单 pole 的另一个分母分别为 p−d、p+d 相符。

## 4. 完整有效 self-pairing 是固定十二阶矩阵

令 N=a+b+A+u。这里 1≤N≤31<p。低、高项的交叉 pairing 总需 p+N 等于 p 或2p，故为零。

每个正负 chain 对由 (4) 对 effective correction 贡献

(2/d²)Σ_u Q_u[δ_(N=p−d)+4δ_(N=d)]。

在 N 的上述窗口中，d 的所有可能项恰转成 N≡1 mod12 或 N≡0 mod12，并且 d²≡N²。因此消第一单位块后的角配对为固定矩阵

H_A[a,b]=Σ_(u=0)^2 Q_u ρ_(a+b+A+u)/(a+b+A+u)²，0≤a,b≤11，
ρ_N=9−8·1_(12|N)−2·1_(N≡1 mod12)。               (5)

A1 的 N1 项由 |j|=m 的一维 head 产生；A7 的 head 在 |j|=m−1 截止。这一点使 (5) 对两个 offset 都成立，不能在 A1 漏掉 N1。

## 5. 对全部实际边界的下一层 cross 同时消失

原始 pE(G_pt^a,B) 只能在下面的一个位置非零：

- A1：a0，对应边界 chain |j|=m，值1
- A7：a6，对应边界 chain |j|=m−1，值1/13

第一单位块的 Y₀ 位于径向 c=p−d−A。式 (4) 在 c 上的系数正是 −1/d；它分别等于 1（d=p−1）和 1/13（d=p−13）。两者与原 pE 完全抵消。

因此第一 Schur 消元后的角–boundary cross 含 p²，不只含 p。随后消其它 radical 的 p-unit 块时，角对它的 cross 也含 p²，故不会改变 (5) 的 modp 值，也不会重新产生一个 p¹ boundary cross。

## 6. 两个固定 norm 证书，真正支付此角

对 A1、A7 分别计算 (5) 的 QQ(√3) 精确 determinant，两个都非零。完整分数与 norm numerator 分别保存在

- FIXED_THICK_CORNER_A1_DETERMINANT.json（norm numerator 1037 bit）
- FIXED_THICK_CORNER_A7_DETERMINANT.json（norm numerator 1424 bit）

记这两个明确整数为 N₁、N₇。矩阵所有分母素数≤31，因而对 p≥37、p∤241N₁N₇，两个嵌入、两个 source 的 H_A 都为单位。

于是消完第二 p-unit 层后，这十二维角是真实 p²H_A 单位块。与剩余 radical 的所有 cross 都含 p²，所以它可以在 O_𝔭 上继续消元，给整体 p²D 恰十二个 h=2 的 Smith 档。其 boundary cross 也含 p²，故对 scaled top 的修正含 p²，不增加共同分母费用。

这不是假设剩余全部 radical 单位；其它臂的更深配对仍完整保留。结果只把这个显式十二维角全阶支付掉，例外素数全部保存在固定 norm 中。在全素数 upper 里，例外及未处理素数继续使用原完整理想。

## 7. 一个固定支持回归

check_thick_corner_first_pairing.py 只取 m3,p37,k4，两个既定 offset。它从原 moments 构造第一单位层，验证显式解 (4)、角对其它 radical 的 p-cross 为零、全部 boundary p-cross 抵消以及 (5)。没有求201阶 matrix inverse，也没有扫描 primes；两次合计不到半秒。

compute_fixed_thick_corner.py 只计算两个固定十二阶矩阵的 algebraic determinant，用于上述一次性有限例外证书。全阶 m 量词来自 §§1–5 的显式支持与配对计算。
