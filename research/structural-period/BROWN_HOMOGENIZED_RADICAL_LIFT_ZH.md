# 齐次化 tensor 空间的显式 integral radical lift

2026-10-01。已独立审读通过。依赖 BROWN_HOMOGENIZED_POLE_TENSOR_SMITH_ZH.md 的 T=2D 移动窗口。此补充只证明 lift 与一阶 B tail；不宣称实际 A₁ 单位。

令 m=Hp−b，1≤b≤D，p>4(J+D)，s=D+1。保留 period coefficient 的符号，原 X^i 径向基的 period pairing 可写为

K(f,g)=[z^(2D)](1−z)^m f(z)g(z)。

因为 2D<p，模 p 的截断幂级数等于 (1−z)^(−b)。因此每个

f(z)=(1−z)^b h(z)，deg h≤D−b，

均在 radical 中：K(f,g)=[z^(2D)]h(z)g(z)=0。已证 rankK=b，故这就是全部 radical。

于是整数 saturated lift 可直接选

Z_rad={R^b X^i:0≤i≤D−b}，
Z=Z_rad⊗{angular j:0≤j≤D}。                         (1)

饱和性来自 (1−z)^b z^i 在其最小次数系数处为1的三角 minor。H 为 p-unit，所以张量不会引入额外 radical。

将 (1) 代入实际 bilinear moments，恰好把共同 homogeneous degree 参数从 m 改成

m′=m+2b=Hp+b，

而 radial index 范围成为0≤i,k≤D−b，有效 pole t=2D−i−k 满足2b≤t≤2D。所有条件均是原同一个 scalar moment family 的合法整数多项式。

再选择一个 p-整补空间，使 B 的 reduction 在补空间非退化；这在 p 为奇数时由对称形式基本分解得到。已证 B 的余下全部 Smith 指数为1，因此在这种基中

B=diag(B₀,pB₁)+off-diagonal 可用整 congruence 清除，
B₀、B₁ 均为 p-unit。

若 γ_(H−1,p) 为单位，则 A 的对应高块为 p⁻²unit，交叉块至多 p⁻¹；剥去它时，Schur 修正对 pA_rad 的 reduction 为0。因此实际第一 Schur reduction 精确为

A₁ mod𝔭 = p ZᵗÃZ mod𝔭。                            (2)

同时 B 底块的 p⁻¹ reduction 仍为单位：消去 A 高块对它造成的修正至少为 p²。故正 tail 不会出现大于1的指数，无论 (2) 的 rank 如何。

(1) 给出的只是可计算的实际 lift；(2) 仍须实际 boundary/Cartier 项才能确定 rank。共同 m′ 虽简化了 Pearson 参数，但尚未给出该 rank 的新定理。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_RADICAL_LIFT_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
