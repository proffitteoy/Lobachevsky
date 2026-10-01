# RESONANT_INITIAL_TRANSPORT 独立审读

2026-09-30。审读源：PRIMITIVE_RESONANT_INITIAL_TRANSPORT_ZH.md，SHA-256 f02415d2e711041cbca17e02bd77f201155a06bd2197a4b83ecabbb44883808a。裁决：§§1–6 的新数学全部通过；§7 的有限范围与未证边界准确。未将此结论升级为完整 raw 大素数层非零。

## 1. Hermite CRT 与两极点恒等式

独立把 F=Af、G=Af′−Xf、k=2n+1 代入 T_n=F∂+kG。在 f 根 α 处，T_nQ=kAf′Q，而

(T_nQ)′=(k+1)Af′Q′+k(Af″−3Xf′)Q。

在 β=±2 处 T_nQ=−kβf(β)Q(β)。因此源稿所有值、导数数据正确，R个二重节点加2个单节点正好2d个条件，固定 degree<2d Hermite 插值唯一。

Q_0 的导数在 f 全部根为零；Q_1 在 Af 全部根为零。代入 Q_0/k+Q_1/(k+1)，逐节点复核给出准确 CRT 式。展开 k/(k+1)=1−1/(k+1)，得到源稿 B∞、U、V 三式，没有遗漏第三类 pole。

进一步 Q_1=AfZ，而 G−(Af)′=Xf，故

(GQ_1−AfQ_1′)/(Af²)=XZ−AZ′。

商的 degree<d；逐原 circle 区间积分 exact 项无边界，故所得 B 确是旧 𝔄 的逆，不是另一个同 rank 系统。其 Q(n) 恒等式由全部非负整数上的等式延拓得到。

## 2. U 可逆及奇偶保持

UP=0 推出 Q_0(P)=c。值条件使 P−cG 在 Af 的全部 d+1 个不同根为零，degree≤d，故 P=cG。由于 G 首项 −dX^d、deg P<d，c=0。此论证是全参数注入，不是 determinant 样本。

T_n 交换奇偶；逆传递保持奇偶。Q_0 对偶 P 为奇，因此 U 限制到物理偶空间仍为注入，从而可逆。源稿没有把 n=−1 的 determinant 净 pole 阶等同于 V 的秩，限定正确。

## 3. 同一 angular primitive 的增量

从 S_n=W S_(n+1)+T_n(𝒬_n(S_n)) 得 Q_(n+1)−Q_n=−W^nT_n(𝒬_n(S_n))。独立微分复核

D(fW^n Q)=−W^nT_n(Q)。

特征零下 D(X^j) 首项为(j+1)X^(j+1)，所以 D 在多项式空间单射。故源稿 PrimitiveIncrement 的正号正确。仍需径向齐次次数变化与完整弦项，源稿对此没有越界。

## 4. Cartier 初态

令 y²=A、p=2h+1。逐幂核验

W^h S_h dX/y=(yf)^p S_h dX/(Af)。

Cartier 杀 d(yP_h)，并由 dX/y=A^h dX/y^p、deg A^h=p−1 得 C_p(dX/y)=ε dX/y。因此 C_p(S_h dX/F)=ε dX/F。对简单 pole，Cartier 把 residue 取 p 次根，故初态恰为 εF′(α)/F′(α)^p，没有多余 Frobenius 或倒置。

整性来自原 L_(p−1) 系数格；W^h 首项为单位，长除法不增加 p。此步骤在代数闭包核局部 residue 再下降，不使用未知 period 关系的共轭。

## 5. 固定有理插值及运输区间

σ_β 与所有圆分 Galois 元可交换，故节点数据 Galois 相容，J∈Q[X]。最高次项判零用 Σ1/F′=0 正确，即使 F 非首一也只多固定首项系数，不影响零。正负根对称使 J 偶；端点 F′(±2) 为非零有理数，故 J(±2)=ε。

因此同一余数类内 S_h≡J 由 degree≤R 和 R+2 个节点唯一确定。必要的固定坏分母素数已明确排除。

n=h 时 pB(h)≡U，给 γ_(h+1)=UJ 非零；随后 h+1≤n≤p−2 的两个分母都可逆。该递推允许 B(n) 秩下降，不能倒用不可逆 𝔄。跨 n=p−1→p 会重新遇 pole，源稿正确地没有跨越或复制周期。

## 6. 与完整任务的边界

此稿精确计算系数残量的初态和固定维运输；它没有计算 triangle 边界 pairing 的移动素数密度。即使 γ_n≠0，完整 raw A 的双层仍可能抵消。连接 relative forcing 后必须保持同一齐次次数、原 K、完整有限处格以及方向 pairing；当前结论不解决这些剩余条件。

## 最终读回

已读回作者仅状态/链接修订后的终源，SHA-256 9ca730f67515e9bd8f78bbeed7ce9dc8b5cd7cb4ed8feaece2415e9fb6348e85。数学无变动，本审定继续有效；正文与审稿现冻结。
