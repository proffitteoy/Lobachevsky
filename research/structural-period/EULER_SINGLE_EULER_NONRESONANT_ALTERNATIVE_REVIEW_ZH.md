# 单次 Euler 非共振替代：完整实际模块独立审读

2026-10-01。审读 EULER_SINGLE_EULER_NONRESONANT_ALTERNATIVE_ZH.md。
SHA256：d834d6f2cb79a5591159d33c6607cbd353d896c83803a40c968da438c484d110。

**结论：通过。** 固定环、target 可填性、明确子群下界及 kernel 单独的精确算术成本均成立。没有 source 修订，本稿确实改用单次 Euler 对象；不冒充原双 Euler 对象的改进，也不认证完整 adelic 净量。

## 1. 原实际输入与非共振条件

已核对 REPORT §6–§7 的实际 canonical 输入，以及 EULER_NONRESONANT_INFINITY_FIXED_LOOP_ZH.md 和其独审；该前置源哈希 18e898b9817d8bad8ad264135853a35c6ab6ed25abc82c30538661a0b935c119 与 review 一致。

在原 η_c=0 下，原 f 的 target 展开无 log、Puiseux 分母为 M，因此实际 S^M v=v。infinity 前置证明使用 G_c 的周期1，把 τ=±1+ε 精确拉回 ε 处；其连接常数仍为原 η_c，而非另一条关系。theta 变换消去该常数后得到完整收敛 x^−1/2·series(x^−1/M)，故实际 (XS)^M v=−v。

因 SX=X^−1(XS)X 且 Xv=v，所以 (SX)^M v=−v 同样在实际原函数空间成立。这里没有把 forcing 的 −I 恒等式当作整个原 Eichler 模块上的等式；只在由实际 v 生成的相应 cyclic 空间使用。

β=a/b 既约时 z 的精确阶为 b。z^M∈{1,−1} 当且仅当 z^(2M)=1，即 b|2M。因此 b∤2M 恰等价于同时排除 target 的 z^M=1 和 infinity 的 z^M=−1。β=1/4 对奇 M 有 z^M=±i；β=1/3 则在且仅在 3∤M 时符合本稿的同时条件。β=1/2 对奇 M 的 infinity 共振确为 z^M=−1。

此条件是本构造的充分条件；没有从 inverse 失效反推共振情形不存在任何其他固定环。

## 2. target 的完整向量返回

从完整一次 Euler 矩阵 B₁=[[I,0],[X−q,qS]]，q=z^−1，指定 e=(v,0) 满足

B₁^j e=(v,(1−q)Σ_(ell=0)^(j−1)(qS)^ell v)。

S 的 v-cyclic 空间被 S^M−I 消掉。qS 不含特征值1，因为 z^M≠1。L=lcm(M,b) 同时给 S^L v=v、q^L=1；故有限几何和在该 cyclic 空间为0，准确得到 B₁^L e=e。

这一等式在实际 V⊕V 中已成立，强于仅 period scalar 相等。因此所有一次 target Pochhammer 项、包括有限部，已经一并返回，不需任何 period-row 满秩假设。

## 3. infinity 的精确三角化

直接乘完整 B₁B₀，令 r=b−Xa：

a'=Xa+(S−I)b=SXa+(S−I)r，
b'=(X−q)a'+qSb，
r'=b'−Xa'=q(b−Xa)=qr。

所以正文 C=SX（不是 XS）的约定及 r'=qr 均正确。初始 r₀=−v，而 (S−I)v=(C−I)v，因此每一步 a_j 都在 C 的 v-cyclic 空间内。递推精确为

a_j=C^jv−Σ_(ell=0)^(j−1)C^(j−1−ell)(C−I)q^ell v。

该有限和可先乘 C−q 验证多项式恒等式，随后才在 cyclic 空间取逆。由于 C^M v=−v，C 的该空间所有特征值 λ 满足 λ^M=−1；q^M≠−1 等价于所需 C−q 可逆。得到

a_j=(C−q)^−1[(1−q)C^j+(C−I)q^j]v。

N=lcm(2M,b) 给 C^Nv=v、q^N=1，括号恰变成 C−q。因此 a_N=v、r_N=−v、b_N=0，严格得到 (B₁B₀)^N e=e。

与双 Euler 的三块压缩不同，此处两块就是完整一次 Euler 坐标，已经没有额外待处理的 target 块。自动下降真实 period kernel，绝非只在 forcing 商上返回。

## 4. target 可填性和 infinity 用途

η_c=0 后原 f 在 target 的 Puiseux 指数 λ≥0 且无 log。一次 Euler 的局部 collision 部分指数为 λ+1−β>0；固定远端部分对 target 坐标 analytic。因此没有负幂。即便中间 connection 公式在某些指数碰撞处出现 log，完整 B₁^L e=e 已排除其非平凡 unipotent monodromy，有限 L 覆盖后剩下的局部 germ 全纯。

原点指定函数则由 Taylor 定义直接 ordinary holomorphic，B₀e=e。infinity 只用作固定环，不在此填入内部；正文没有把 infinity 的指数符号偷换成可填性证明。

## 5. 子群及 root 相位边界

G_single=⟨A,B^L,(BA)^N⟩ 确是实际 scalar 稳定子的下界。M 奇时，若 b 偶则 L 偶且 N=L；若 b 奇则 L 奇且 N=2L，故 N=L 或2L 的陈述正确。

前置 folded-core 论证只要求原 B-cycle 长度至少3；把长度换成 L 后仍适用。它包含原 L-cycle、base A-loop，以及从 v₁ 到 v_(L−1) 的交替新路径 A(BA)^(N−2)，无额外折叠。唯一纯 A-cycle 是 base loop，唯一纯 B-cycle 是宽 L 的原圈。

因此全部有限宽 origin cusp 都来自同一 base A-cycle，root 相位为1。所有生成元 B-winding 都是 L 的倍数，且 M|L，所以原 M 次 root 也下降；填入宽 L target cusp 不会妨碍该 root 全纯。这只证明此特定下界子群未突破省点障碍，不声称完整 scalar 稳定子也只有这些 cusps。

## 6. kernel 算术逐 prime 复核

既约 β=a/b、p|b 时，a+bj 全为 p-unit，因此

v_p((a/b)_n/n!)=−n v_p(b)−v_p(n!)
=−n[v_p(b)+1/(p−1)]+s_p(n)/(p−1)。

p∤b 时 −a/b∈Z_p，广义 binomial 整性给 u_n=(−1)^n binom(−a/b,n)∈Z_p。因此分母仅支持 p|b，且各 p 的分母 valuation 随 n 递增。无论对第 n 项还是前 n 项共同分母，其指数增长常数均为

C_single(b)=b ∏_(p|b)p^(1/(p−1))。

互补参数的分母仍为 b，b−a 与 b 互素，所以两个精确 valuations 相加，双核常数严格为 C_single²。

β=1/4 时 v₂(u_n)=−3n+s₂(n)，其它 prime 整，故 8^n u_n∈Z、指数成本8。β=1/3 时 v₃(u_n)=−(3n−s₃(n))/2，指数成本3^(3/2)，整数缩放9足够而非声称最小实数成本恰9。β=1/2 的单核成本4也正确，但不满足本稿 infinity inverse 条件。

## 7. Taylor 域与完整费用的区别

每个 u_n 都是非零有理数，所以在固定物理变量下，原系数与新系数逐项可互相乘以有理数恢复；由所有 Taylor 系数生成的数域确实相同。矩阵为计算而加入 z 不强制扩大指定 Taylor 域。

对完整新系数，正确等式仍是

v_𝔭(B_(c,n)u_n)=v_𝔭(B_(c,n))+e_𝔭 v_p(u_n)。

本稿只精确计算第二项。它没有给第一项统一下界、证明无抵消，或计算全 prime 的最小共同分母；核成本减半不能推出完整 adelic 成本减半。若实际作变量缩放整数化核，archimedean 坐标也须同步缩放，不能两头取利。

综上，单 Euler 合法固定环与 kernel 单独算术结论均通过。没有新的 CDT 正净量、完整 scalar 稳定子分类或对旧双 Euler 全 word 障碍的解决。
