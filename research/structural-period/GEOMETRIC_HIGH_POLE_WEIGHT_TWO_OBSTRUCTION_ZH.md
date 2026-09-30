# 高极点归一化的统一 weight-two 格：无限移动素数反例

相关：[Cartier 下一层](GEOMETRIC_CARTIER_NEXT_REDUCTION_ZH.md)、[素数窗口](GEOMETRIC_PRIME_WINDOW_BOUND_ZH.md)、[简单极点归一化](GEOMETRIC_SIMPLE_POLE_NORMALIZATION_ZH.md)、[高极点统一格反例](GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_ZH.md)。各稿有对应独立审定。

2026-09-30。独立新稿，已独立审核通过，见 GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_REVIEW_ZH.md。针对候选

A_{n,t,a}/b_{n,t} ∈ [C_M L_{2Ln}² α^t]^{-1}O_K

（固定 C_M、全部 n、t≤2n），本稿给出 M=4 和非一维 M=8 的无限素数反例。不是从有限 prime 扫描猜测，也不是排除不同归一化或完整关系方向可能有进一步 gcd。

## 1. 共用的局部输入

取任意充分大奇素数 p，n=(p+1)/2，因此 n<p≤2n。

v_p binom(2n,n)=1。

原简单极点完整余项 A_{n,0,a} 的赋值至少−1：中央 b_n 的一个 p 抵消径向可能的 p^{-2}；非径向频率分母 p 单位，弦积分最多一层 p。这是已核 PRIME_WINDOW_BOUND 的证明，也可直接从已核 simple-pole normalized 格得到。

若 m=Ln=hp+u、u<t<p，则 binom(m,t)含恰一个 p；γ_{t,k} 在 k≤u 时含p，而 k>u 时

γ_{t,k}≡binom(k−1,u)/(2(t−u)binom(t,u)) modp。

所有 B_{n,k,a} 至多 p^{-1}（p²>2Ln+2）。因此 binom(m,t)A₀ 和 k≤u 的全部边界项都是 p 整；完整 p^{-1} 层仅由 k>u 的边界和决定。此处没有误用只适用于 p>2n 的旧 Top。

## 2. M=4：最短的确切反例

L=2，m=p+1，t=2，u=1。三角形为 x+y≤1，H₂=2xy，弦上 H=2v(1−v)，α=2。直接 beta 积分给

B_{n,k}=2^{2n−k}(2n−k)!²/(4n−2k+1)!。

完整 Euler–Stokes 和为

A_{n,2}=binom(m,2)A_{n,0}−(m−1)B_{n,1}/4+B_{n,2}/4。

前两项 p 整；事实上 B₁=2^p(p!)²/(2p+1)! 本身 p 整。而

B₂=2^{p−1}(p−1)!²/(2p−1)!，

Wilson 分块给

p B₂≡1 modp。

因此

**p A_{n,2}≡1/4 modp，v_p(A_{n,2})=−1。**

另一方面

b_{n,2}=binom(p+1,2)binom(p+1,(p+1)/2)/4^n

具有 p 赋值2。故

**v_p(A_{n,2}/b_{n,2})=−3。**                         (M4)

对 p≥5，L_{2m}=L_{2p+2} 只含一个p，α=2是单位。任意固定 C₄ 只能覆盖有限个素数，因而候选 weight-two 格已被无限族严格否定。

## 3. M=8：完整非一维圆分族也有真实第三层

现在 L=4，m=2p+2，t=4，u=2，p>4。令 X_a=±√2，s_a=√2/2，α_a=2−X_a，w=v(1−v)，β_a=(3X_a−4)/2。弦多项式为

H(v)=4s_aw(1+β_aw)，g(v)=α_aw。

F=H^{2n}=H^{p+1}。第1节说明完整 p A_{n,4,a} 只来自 k=3,4，并有

p A_{n,4,a}≡(pB₃+3pB₄)/24 mod𝔭。                   (Boundary)

使用无 p 次根的 Cartier 算子 𝒦_p，满足

𝒦_p(H(v)^p ω)=H^{σ_p}(v)𝒦_p(ω)。

对 k=3,4，H/g^k 是仅在0、1有极点的有理函数，极点阶小于p，且在∞无多项式部分；Cartier只保留其 simple-pole residues。直接展开 w=v(1−v) 得

𝒦_p((H/g³)dv)=(4s_a/α_a³)(2+β_a)dv/w，
𝒦_p((H/g⁴)dv)=(4s_a/α_a⁴)(6+2β_a)dv/w。

乘回 H^{σ_p}=4s_a^p w(1+β_a^p w) 后已是多项式，可以逐项积分；∫w=1/6。因此 (Boundary) 精确化简为

**p A_{n,4,a} ≡
 s_a^{p+1}(1+4X_a)(8+3X_a^p)/(6(2−X_a)^4) mod𝔭。**    (M8-leading)

代数化简使用 α²=4α−2、β=1−3α/2；中间括号

α(2+β)+3(6+2β)=3(1+4X)。

右侧在每个 𝔭|p 都非零，除固定素数2,3,23,31之外，因为

N(1+4√2)=−31，N(8+3√2)=46，N(2−√2)=2，s²=1/2。

故对全部充分大 p（无需选 residue class），

v_𝔭(A_{n,4,a})=−1。

共同系数

b_{n,4}=binom(2p+2,4)binom(p+1,(p+1)/2)/4^n

同样恰含两个p。因此

**v_𝔭(A_{n,4,a}/b_{n,4})=−3，对每个 𝔭|p。**          (M8)

而 2m=4p+4<p² 对充分大p成立，L_{2m}²只含p²，α_a^4是单位；任何固定 C₈ 不能补足无限多个第三层。

## 4. 结论范围

这是完整代数和的真实第三层，不是把三套 Lcm 相乘后误以为必然存在第三层。两个例子都先合并 Euler–Stokes，再证明其它项 p 整、唯一剩余 Cartier 层非零。

两个反例的原未归一化 A 都只有 p^{-1}，第三层来自除以 b_{n,t}；不可把它倒说成原 A 有 p^{-3}。在所示子列每个 n 只标记一个移动 p，其额外成本仅 O(log n)，因此单凭反例不能否定某个渐近指数预算。原关系证明仍可直接使用未除 b 的同一个 a=-E。

它否定“对所有 M,n,t 的归一化 weight-two 统一格”这一具体候选。它没有否定：

- 只对特定 κ 或 t 子列的改进整数格；
- 特定关系方向可能出现额外相消；
- 不同权重、不同辅助数或保留未归一化 b_{n,t} 的方案。

但今后不能仅凭 period 的 weight2 就假定每个移动素数的归一化分母最多两层。这里多出的一层来自真实共同 period 系数中两个 p 因子，与边界仅一个 p 分母同时出现。
