# 有限 dyadic/cyclic 协议的奇导子界：独立审读

2026-10-01。审读 EULER_DYADIC_INFINITY_ODD_CONDUCTOR_BOUNDARY_ZH.md。
SHA256：1c698dded706d2569833677d945b9b65a90be7de96f6810b5cef38b5f7b28378。

**结论：在正文明确的实际原输入及非共振cyclic-power协议范围内，通过。** 源保持不变，不覆盖任意mixed word，也不排除Euler真实period kernel造成额外周期缩短。

## 1. 最大非零尺度的唯一首项

取λ_J≠0的最大尺度J。原η_c=0后的完整∞恒等式是

f=iθ₂(T)² Σ_j2^jλ_j[−3C_c−R_c(T/2^j)+4R_c(T/2^(j+1))]。

同一个原 c 的 cusp series R_c 的首指数为a₀/M，系数非零；a₀是原最小上半primitive支持。J尺度最后一项给

Q^(1/2+a₀/(2^JM))，

其 coefficient含非零2^Jλ_J及原首 coefficient，故非零。

同尺度的负项首增量为2a₀/(2^JM)；任何较小尺度j<J的正项首增量也至少为这个量。要由更小尺度出现相同指数，必须有一个比a₀更小的原支持/正指数，这被首项定义排除。因此不是只说“最大尺度通常主导”，而是严格比较了所有可竞争的首指数。

θ₂²=4Q^1/2(1+O(Q²))，其额外幂为正整数（实际首修正为2）。常数−3C_c项产生的half-mode及后续整数位移不可能与上述增量0<a₀/(2^JM)<1/2相同。原η log-mode已被同一η_c=0移除。

因此 lower scales、同scale其它项及homogeneous half-mode均不能取消该唯一非half首项。Σλ_j=1只负责保留原η coefficient，不参与这条导子论证。

## 2. 既约分母保留完整 M

J≥1时指数可写为

λ=(2^(J−1)M+a₀)/(2^JM)。

对任意p|M，分子模p等于a₀，非零；因为gcd(a₀,M)=1，整个M的各prime-power因子都保留在既约分母中。J=0时指数为(M+2a₀)/(2M)，M奇且a₀为unit，同样与M互素。

在原row convention中一次infinity monodromy对应T平移−2，所以Q的分数指数乘e(−λ)。该非零项若经n次返回，必有nλ∈Z，故M|n。结论不要求其它项也具有同样精确2-primary分母；它们可以导致额外dyadic阶，但不能去掉已经出现的primitive odd因子。

这里证明的是实际原 f 的周期下界，不是forcing符号上的 nominal level。不同dyadic组合可能消去half-mode或部分2-power，如前一已审特殊doubling-invariant例；这与M仍存在完全相容。

## 3. target 的相同导子约束

target theta₃²的leading coefficient为1。最大尺度的R_c(T/2^(J+1))给非零首指数a₀/(2^JM)，其更小尺度竞争项首指数严格较大。

constant/homogeneous analytic部分只有整数幂，不能取消该分母含M的非整数首项；原η_c=0已去掉target log。因此实际finite target周期同样必须被M整除。源文没有声称其全部2-primary部分对任意λ都精确为2^J。

## 4. 限于已证非共振 cyclic-span 构造

前置Euler固定环构造在实际original cyclic span上取逆，并选原周期与参数分母的公倍数。因此该方法产出的infinity指数N必满足M|N；相同方法的target整阶幂也保留M。

该推论没有倒置：不能由原输入的M因子断言任意Euler实际period kernel均不能缩短周期。正文明确保留此可能，也不覆盖任意mixed-word的额外固定返回。

若只选base A以及这类target、base infinity powers，多个同类powers可按指数gcd合并，得到G=⟨A,B^K,(BA)^N⟩，其中M|K,N。gcd仍保留M，不可能通过同类powers的Bezout组合去掉它。

## 5. root相位需要完整core，而非只有winding

K,N至少为M≥3。标准folding保留宽K的B-cycle及base A-loop，额外路径标签A(BA)^(N−2)连接v₁和v_(K−1)。K≥3使端点不同，N≥3避免短path退化；内部交替边无额外同字母fold。

因此完整core只有一个纯A-cycle、一个纯B-cycle。core外添加的trees不会产生新的有限cycle，所以所有有限宽origin cusps都属于base A-cycle轨道。

所有生成元B-winding为0 modM，故M-root下降；前述全cusp列表进一步保证其在所有origin填点取1，而非只知道沿闭路无root monodromy。target宽K是M倍数，也允许root全纯延拓。不填∞，内部没有新pole。

由此M-root确全局省去其它M次单位根对应的值。在同一物理t=λ/16坐标，M≥5时可用已审two-puncture R<e；M=3的数值例外被正文正确保留。没有把此下界子群的cusp列表冒充完整scalar stabilizer的列表。

## 6. 认证边界

本定理排除的是继续用有限dyadic输入和同一target/infinity cyclic-power协议消掉primitive odd因子的尝试。它不否定前稿的真实−1相位，也不否定该协议之外的新mixed返回。

若要突破剩余root-M界，仍需证明额外实际word、period-kernel缩短机制、改变真正奇导子的输入或其它超出当前协议的结构。该短稿没有产出新的容量或算术净量。
