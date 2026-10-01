# 非共振 infinity 固定环：完整实际 period-row 独立审定

2026-10-01。结论：通过；原稿保持不变。

被审文件：`EULER_NONRESONANT_INFINITY_FIXED_LOOP_ZH.md`。
SHA256：`18e898b9817d8bad8ad264135853a35c6ab6ed25abc82c30538661a0b935c119`。

核心结论成立：奇数 M、原 canonical 奇 primitive 方向、仅原 η_c=0，且有理 β 满足 z^M≠−1 时，N=lcm(2M,ord z) 给出同一实际指定函数的 (BA)^N Y=Y。证明使用完整实际函数与两次闭 Euler 行；没有仅凭局部指数或形式符号宣布固定。

## 1. 同一 η 与完整 infinity 输入

G_c(τ)=Σc_a[F_a(τ)−2F_a(2τ)] 的周期1直接来自 q=e^(2πiτ) 的实际级数。因此 τ=±1+ε 的 G 值严格等于 ε 处，连接常数就是原 η_c，不需另一个关系。

原已审 S 恒等式的 G 版本给正文(1.1)。theta 变换可单独校验：θ₃(±1+ε)=θ₄(ε)，而 θ₄(ε)²=(-iε)^−1θ₂(−1/ε)²。因此 η_c=0 后的(1.2)连同符号 i 正确。这是收敛函数恒等式，消除的是全部 logarithmic 系数，而非只消首项。

记 T=−1/ε，Q=e^(πiT)。θ₂(T)² 为 Q^(1/2) 乘收敛整幂级数，R_c(T/2) 的最细指数为 Q^(1/M)。又 λ(±1+ε)=1−1/λ(T)，Q 是 1/x 的单值解析单位倍。因此 f∞ 是 x^(−1/2) 乘 x^(−1/M) 的收敛幂级数。允许若干首系数为零，不影响后续有限轨道恒等式。

对实际 row 的 C=A₀A₁，τ 变换矩阵为 U₂T²，固定−1。直接代入 τ=−1+ε 得 ε↦ε/(1+2ε)，故 T↦T−2。M次后所有 Q^(1/M) 项复原，Q^(1/2) 乘 (−1)^M=−1。因此在整个实际函数解析继续意义下 C^M f=−f。另一共轭 infinity word 利用 A f=f 具有相同性质。

于是实际 C-cyclic 空间 V∞ 被 C^M+I 消掉。该多项式在特征0无重根，故此空间上 C 半单。这里没有把完整 torsion 自由符号空间上的关系冒充实际函数关系。

## 2. 完整矩阵、三块压缩和 Chebyshev

从已审 D₀、D₁ 代入 κ=(X−z^−1)c+(z^−1S−I)d，直接展开得到正文(2.1)。特别 B 的第三块中为

F_s=(X−I)²+sX，G_s=(X−I)(S−I)−sI，s=2−z−z^−1。

因 Xv=v，g_j=(BA)^jB 从 e 出发的三块满足(2.2)。可对 j 归纳，保持 X、S 非交换；不能把 C=XS 换为 SX。初值 B e=(v,0,sv)，其中第二块为零。Chebyshev 递推随后逐项给出

D(C)b_j=s[C^(j+1)−U_jC+U_(j−1)]v。

这首先是多项式恒等式，推导阶段不要求任何逆算子存在。

条件 z^M≠−1 同时排除 z 与 z^−1 为 V∞ 上 C 的特征值，故仅在 V∞ 上 D(C) 可逆。M奇还使该条件排除 β=1/2。因此可用非退化 Chebyshev 根式。j=N−1 时 U_j=0、U_(j−1)=−1、q_j=1，且 C^N v=v。因 b_j 本就属于 V∞，合法推出 b_j=0，继而 a_j=v、κ_j=0。

若选择冗余原行，这些等式在原函数 kernel 商上理解。闭 Euler 积分对恒零输入为零，且该 kernel 随解析继续稳定，所以这一商操作与实际两次 period-map 相容；没有另行假设 full period-row 满秩。

## 3. 三块返回之后的最后完整 target period

这一步不可省略。三块返回不自动说明四块坐标返回。

设返回四块为(a,b,c,d)。a=v、b=0 的第二次 origin period 恰为指定 Y。剩余项是第二次 target period，其输入为实际第一行函数 h=Pβ(c,d)。由于

h 经 target 继续之差=Pβ(0,κ_j)=0，

h 在该 target corridor 单值。

原完整 F 的 target 局部项为非负 Puiseux 幂乘有限 log 多项式，包括 H、τH 的 log 项；不存在负幂 pole。第一次 Euler 的局部碰撞项指数变为 λ+1−β>0，可能的共振只增加 log；固定远端积分为 analytic。因此第一 Euler 实际空间仍没有负整数 pole。单值 h 的非整数幂和 log 项必须消失，剩余可去奇点，即 target 全纯。

对全纯 h，第二次闭 target Pochhammer 确实为零：在固定 x≠1 的局部，target loop 可缩，输入在该点无 monodromy；moving loop仅带核的标量 monodromy，commutator 的正反路径贡献相消。此论证消掉完整函数 period，不是仅其局部 residue，也不假设未知全局有限部自动为零。

故 QD_(g_j)e=Y。再用 g_j=(BA)^N A^−1 及 A Y=Y，得到完整 scalar 固定式(BA)^N Y=Y。

## 4. β=1/3 与算术账本

对任意奇 M，z 为三次单位根时 z^M 永不等于−1，所以 β=1/3、2/3 均可用；N=2lcm(M,3)。三倍乘法公式或逐项乘积直接给

k_n=(3n)!/[27^n(n!)³]。

其3处 valuation 为 −3n+O(log n)，其余素数处为非负。核整数化的 scale27 也把对应 archimedean 坐标半径除27；不能把两种规范的好处叠加。这里“整数kernel”只指核乘子，不额外宣称原 f 的全部 Taylor 系数已成整数。

原首层 witness 位于 n=2m₀p。p 充分大时分子 (3n)! 的 p 估值为6m₀，(n!)³同为6m₀，而27为 p 单位，故 k_n 是 p 单位。原 p² witness 和已审 good-prime 率不因新固定环降低。矩阵使用 z 不改变指定有理 Taylor 乘子；实际 Taylor 系数仍在原 K。不得从 z 所在计算域另行收费，也不得凭此减少原有限处成本。

## 5. 子群、完整 cusp 列表与 root 相位

旧 H₀=⟨A,B^M⟩ 的 folded core 为 B 的 M-cycle 加 base A-loop。word (BA)^N 在首个 B 后的 A 即不可读，故确不在 H₀。

加入该 word 后依次折叠首 B、末 A、倒数第二个 B，剩余新增路径正是从 v₁ 到 v_(M−1)、标签 A(BA)^(N−2)。M≥3 时两端不同；端点的新增 A 入/出边与原图不冲突，内部交替边也无进一步折叠。图的 rank 为3。

检查纯字母 cycle：唯一 A-cycle 是 base loop，唯一 B-cycle 是原 M-cycle。完备 Schreier 图在 core 外只附树，不能增加周期轨道。因此所有有限宽 origin cusp 只有该一个轨道、宽1；所有有限宽 target cusp 只有该一个轨道、宽M。这个全轨道结论比仅检查新增 word 的 winding 强，足以支撑省点证明。

所有生成元的 B winding 均为0 mod M，所以 w=(1−16t)^(1/M) 下降。填入上述两个 cusp、保留 infinity 不填后，w 全纯；origin cusp 只有 base 轨道，root 值为1。故 ψ=(1−w)/16 真正全局省去全部非平凡 M次根对应点。

因此奇 M≥5 保留已审的 |t′(0)|≤25π/32<e 预算。M=3仍有省点结论，但该统一数字的 M≥4 假设不满足；正文已正确保留这一例外。

## 6. 严格增容为何成立，以及它没有给出的结论

旧填后曲面把 rank2 的两个生成元分别填掉，因而单连通。新 core 的三个自由生成元可取 A、B^M、(BA)^N；填前两个后基本群为 Z。两者均因上述 root 省点而双曲。

旧到新曲面的自然映射在两个填点合法延伸：origin 的局部宽均为1，target 的宽均为M。提升到新曲面的 universal disk 得到保 base 的 holomorphic disk map。旧填后曲面的 t 只有一个零点，新 universal cover 中该 origin 点因 deck 群 Z 有无限多个 lifts。故该提升不能是 disk automorphism。Schwarz 引理严格不等式遂给新 base conformal radius 严格增大。

这不是新 radius 的数值求值，也没有改变原有限处账本，尤其没有证明任何 CDT 正净量。新增 word 虽严格超出旧两生成元群，实际选取的新群仍只有平凡 origin root 相位。

## 7. 独立精确核算

独立 infinity-loop 复算脚本及输出（指纹见本轮来源记录）记录：

- 保持 X、S 非交换，只施加 Xv=v，对 j=0,…,8 验证三块式与望远镜多项式恒等式
- 对一组非交换 X、S，从完整四块 D₀、D₁ 与一般输入直接核验压缩公式
- 对 M=3,5,7,9,11 及四种分母的20个实例独立折叠生成元图，均得 rank3、唯一宽1的 A-cycle、唯一宽M的 B-cycle

这些有限检查仅辅助检错；全参数证明如上。
