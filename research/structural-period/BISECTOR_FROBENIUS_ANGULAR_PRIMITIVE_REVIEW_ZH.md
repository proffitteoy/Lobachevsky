# 实际 angular Frobenius 层与 double-p increments：独立审读

2026-10-01。审读 BISECTOR_FROBENIUS_ANGULAR_PRIMITIVE_ZH.md。
最终源 SHA256：940d1fee7b02296a0bb24a39c5d060106528f8ef36499d3bcb3b6a23e2ff1653。
初审源为 48c92d9417f9407a9d9a00403f2a551e78967284a53eb744a1d5a36bfa9d86dc；最终版本修正了下述一般 Cartier-functional degree 边界，已核对修订与最终哈希。

**最终源全部通过。** 已独立读取本目录 REPORT 与 review、Beta increment/state 与各自 review，以及 ACTUAL_INCREMENT_OBSERVABILITY 与 review。以下审查作用于原 μ_T source 的完整 remainder 和实际输出，不把孤立 Beta 因子或一般向量的非零当作原数据非零。没有修改被审源，

## 1. 完整原 Hermite remainder 的 Frobenius 层

p≥7、p∤2T、(p−1)/2<n<p，故 p<2n<2p，lcm(1,…,2n) 的 p-valuation 为1。因此由已审原格，pP_n、pQ_n、pS_n 都在每个 𝔭|p 整。

原 truncated logarithm 乘 p 后仅 j=p 留下，且 (−1)^(p+1)=1。两条 Laurent 支同时保留给

pPtilde=−[z^(Tp)−z^(−Tp)]/[2T(z−z^−1)]
=−C(X)^p(X²−4)^((p−1)/2)/(2T) mod𝔭。

这里 (z−z^−1)²=X²−4，符号为源文的 B 而不是 4−X²。不能把源换成仅 primitive 根的插值源。

原 monic modulus 恰为

f^(2n+1)B^n = [f^p B^((p−1)/2)]·[Bf²]^a，a=n−(p−1)/2。

C/f 在原整数环中，首一除法与 local reduction 交换。若先对 (C/f)^p 除以 Z^a，所余 R 的次数小于 deg Z^a，再乘共同因子，其次数小于完整原 modulus。因而得到的确是原 pP_n 的唯一 remainder，不是只验证局部 jets 的另一候选。

## 2. D 作用与实际 pS 的非零性

D(P)=XP+B P'。在 char p 中，f^p 的导数为0，而 1+2·(p−1)/2=p，所以

D(f^p B^((p−1)/2))=0。

乘积法则即给源文 pQ_n=−f^p B^((p+1)/2)R'/(2T)。pQ_n=W_U^n(pS_n) 是实际 polynomial 等式；因 residue polynomial ring 是整环，可以由 pS_n=0 推出 R'=0，不需要在除式中把 f、B 逆掉。

R 为 odd，且 a≤(p−1)/2，所以 degR<6a≤3p−3。导数为0只允许 p 的倍数次幂；其中小于3p且为奇数的次数仅 p。因此 R=bX^p，包括 b=0，而没有漏掉 X^(3p) 或偶次项。

## 3. 两端 congruences 与固定 U+2 例外

对原根 X=±√U，取对应 z^T=1。直接微分 Chebyshev 商得到 C'(±√U)=−2T/V。除以 f'=2X 并在 quotient 中用 X^−1=X/U，得到

C/f=−TX/(UV) mod f。

在 X=±2，C(2)=T、C(−2)=−T，而 f=V，故

C/f=TX/(2V) mod B。

这两条是原 K-polynomial congruences，半角根只是验证工具，没有永久扩域。U、V 在每个 good 𝔭 都是 units，且 p≠2，使 X 在上述两个 quotient rings 中为 unit。

R≡(C/f)^p；Frobenius 保持 T、2 的 prime-field 值。因此若 R=bX^p，就同时有

b=−T/(U^pV^p)，b=T/(2V^p)。

它们迫 U^p=−2；在 residue field 中等价于 (U+2)^p=0，因而 U=−2。排除 Norm(U+2) 的 rational-prime 因子便在每个上方素理想排除这种情况。所有原角的 U+2 都是非零代数整数，所以总排除集合有限且只依赖 M。

因此 pS_n 在每个 𝔭|p 均整且至少一个坐标为 unit。这不是仅在 selected embedding 或 selected ideal 上的论证。

## 4. Beta 两个窗口的精确 valuation

n<p、p≥7 给 6n+2<p²，所有阶乘 valuation 只有第一层。且 n>p/2 时 floor(2n/p)=1、floor(n/p)=0，所以

v_p(B_n)=floor((6n+2)/p)−floor((3n+1)/p)−2。

令 x=(3n+1)/p，则是 floor(2x)−floor(x)−2。

在 p/2+C<n<5p/6−C，C≥3 保证 3/2<x<5/2。x<2 时差为3−1−2=0；x≥2 时为4−2−2=0。因此内部 2p/3 附近没有遗漏的新跳跃；两个真实 offsets +1、+2 恰相容。

在 5p/6+C<n<p−C，则 5/2<x<3，差为5−2−2=1。U、V 都是 units，故前窗 β_n unit，后窗 pβ_n unit。结合实际 pS primitive，前窗 pz_n、后窗 p²z_n 分别 primitive。p 不分歧，所以此处 valuation 的 −1、−2 也正是 normalized 𝔭-valuation，没有漏乘 ramification index。

## 5. 全固定方向、每个 block 和所有素理想

使用已审的同一原方向 q 的 actual O_n，不重新假设其状态坐标数值独立。其 entries 和 determinant 为 K(n) 有理函数，存在固定 Q(n)∈Z[n] 清 entries 的分母，F=det(QO_n)∈O_K[n] 非零。

排掉 Q、F 的适当非零系数 norm 的有限 prime 因子，可使每个 residue field 上的 QF 非零，次数由同一个固定 B 控制。任意 B+1 个互异 modp 的连续 seeds 中，总有一个避开 poles 和 determinant zeros；这个 seed 可依赖 𝔭。

在该 seed，O_n 是 local-unimodular，把 primitive pZ_n 或 p²Z_n 送到 integral 且非零 mod𝔭 的真实增量列。至少一个实际增量精确有 valuation −1 或 −2。其余 indices 不必同阶，源文也没有作此宣称。

所需 D−1 个 shifts、B+1 个 seeds 都是固定长度；取 L>B+D 并把 block 完全放在相应 interior 窗口，所有 states 仍在同窗。固定 C 与 L 仅依赖 M,q，p 足够大时 seeds 互异 modp。这证明每个足够长 block，不仅某个窗口中的一次出现。

M=3 使用已审一维实际 state（s₂恒0）及非零标量观测行；新 pS primitive 证明照常适用，Norm(U+2)=3 也在既有有限坏集合内。没有将退化的虚假二维 observability 用在该导子。

## 6. 完整 A_n 的 radial 与 angular Cartier 项

原完整 formula(3.2) 的第一项有 1/j 与 polynomial integral 两个分母来源。m=3n+1<3p 且实际积分次数<6p<p²，所以每层只有一次 p；j 不被 p 整除的项乘 p² 后消失，只剩 j=ell p、ell=1,2。

对 q(v)=1−Vv+Vv²，在 char p 中

q^(ell p−1)=q^F(v^p)^(ell−1)q^(p−1)。

q^(p−1) 的次数为2p−2，指数≡−1 modp 的项仅 v^(p−1)。该系数为判别式的 (p−1)/2 次幂：

[v^(p−1)]q^(p−1)=(V²−4V)^((p−1)/2)=(−UV)^((p−1)/2)。

独立验证：一般 q=1+bv+av² 的该系数在 modp 为 Σ_(j=0)^((p−1)/2) binom(2j,j)a^j b^(p−1−2j)；利用 binom((p−1)/2,j)(−4)^j≡binom(2j,j)，即为 (b²−4a)^((p−1)/2)。Cartier extraction 遂把 radial 项精确变成源文的小积分；ell≤2 时该积分分母仅到3，p≥7 无问题。

第二项不能删掉。原 P_n 系数先乘 p，再化到实际 G；原 angular polynomial 对 P 线性，故 p² 倍 angular integral 正是 C_p[Phi_G]。f|G 保证两个端点消失，除以 v(1−v) 后仍是 residue polynomial。整体符号仍为负，完整 Full-A 两项的尺度和符号正确。

一般 C_p 定义需排除 degree=p²−1：该次数可贡献 k=p，导致 p∫ 不整。最终源已按审读意见正确改为 degree≤p²−2。实际所有相关次数≤6n<6p，且 p≥7，本来就不受该边界影响。该唯一文字层面的定义缺口已修复，没有未解决的例外。

## 7. 认证范围

本定理确证新的实际 Frobenius/angular 层、全角 pS primitive、以及每个固定非零原有理 q 在所有充分大 good rational primes 的全部上方素理想上的 bounded-block single/double-p pivots。不运输未知 period 关系，不依赖有限 QA 样例。

这些是实际局部层结论，不给低 height 同时 CRT 系数，不控制所有 Hankel numerator primes，不给最后 Smith 层或原 norm 反证。完整 A_n 的公式保留 angular 项，不能用 isolated Beta 的 valuation 替代全输出。
