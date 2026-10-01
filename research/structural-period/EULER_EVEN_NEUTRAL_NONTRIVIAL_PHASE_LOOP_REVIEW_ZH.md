# doubling-invariant neutral 的真实非1相位环：独立审读

2026-10-01。审读 EULER_EVEN_NEUTRAL_NONTRIVIAL_PHASE_LOOP_ZH.md。
最终源 SHA256：98164e6e4a8c59d4cdacee2abcb75ae3bad8336b671e3223258217a6e6577f55。
初审源为 989d3230106c99bf6bfc49cc74a48d3f97870205e84b32c70701fe820e78bae1；最终版明确 §1 的 modular-halving 精确代表，已核对修订及最终哈希。

**最终源全部通过。** 本审独立核对所有 coset matrices、weight factors、原 homogeneous remainder、完整双Euler返回及剩余 M-root。没有修改被审源，

## 1. 方向假设确实额外且明确

c_(2a)=c_a 与奇性共同要求 doubling 轨道和其负轨道不同。若−1∈⟨2⟩，奇性迫全部系数零；否则轨道两两配对，维数恰为 φ(M)/(2ord_M(2))。这要求已经给定的同一原方向满足额外系数恒等式，不允许从未知 η_c=0 做未经授权的字符投影。

一维时该方向是 quotient of order2 的 odd quadratic character。即使该字符由较小 conductor f诱导，其 η也非零：对 primitive χ*，完整 Li₂ Fourier sum等于

(f/M) τ(χ*) L(2,barχ*) ∏_(p|M,p∤f)(1−pχ*(p))，

再乘方向的非零常数。Gauss sum、Re2的Euler product及每个1±p因子均非零。这验证源文的一维范围提醒，不把它当作新的未知关系例子。

2G−G(2τ) 的原 target常数为(2−1)η_c。q首频由2G贡献，保持m₀且系数乘2。该组合的q-coefficient变换 2I−D₂ 在正次幂series上可递归有理逆解，因此不仅不扩K，也保持原实际coefficient-generated field；再经整数H和nome坐标变换仍然如此。

## 2. coset 与 modular-halving 逐项复算

C=A₀A₁的τ矩阵是 U₂T²。奇 M 次幂确为

γ=[[2M−1,2M],[-2M,−2M−1]]。

在2τ坐标中 γ₂=[[2M−1,4M],[-M,−2M−1]]，det=1，且其分母与γ在τ中的分母相同。torsion dual action把(a/M,0)送到(−a/M,0)，因此第一条 F_a(2γτ) 的系数−1准确。

置σ=τ+1/2，δ=[[4M−2,2M+1],[-M,−(M+1)/2]] 的 determinant为1，并直接满足4γτ=δσ。其分母为γ分母的一半，所以H weight cancellation后的比例恰为2。

δ 的 torsion第一坐标精确是

−((M+1)/2)a/M mod1 = −(2^−1a modM)/M。

它不是在普通实数意义下的−a/(2M)（a为奇数时相差半整数）。源稿后续 R 重标记所用的是上述正确 modular halving；最终源已明确写出该代表，并警告不能按普通实数减半理解；此处歧义已解决。

由此 H(γτ)F_a(4γτ)=−2H(τ)F_(Ra)(τ+1/2)+Legendre homogeneous项，R:a↦2^−1a modM。

## 3. q平移恒等式与完整 forcing 结果

把 F_w(τ+1/2) 的 Lambert sum按 m奇偶拆分，直接得到

F_w(τ+1/2)=−F_w(τ)+2F_w(2τ)
 +(1/2)F_(w²)(2τ)−(1/2)F_(w²)(4τ)。

最后两项的系数确为1/2、−1/2，不能错误地当作(1/2)G_(w²)(2τ)。代入前节两个 cosets、并使用 (Ra) doubled回到a，得到

C^M f₂=f₂−4f_(Rc)+homogeneous。

在 Rc=c 条件下及已审 C^Mf₀=−f₀，2f₀−f₂的 forcing确被C^M固定。到此只得到 homogeneous差，源文下一步没有省略它。

## 4. 同一η消除全部 homogeneous差

G在τ平移整数下周期1。对j=0,1，原cusp恒等式直接给

HG_c(2^j(−1+ε))
=i2^j θ₂(T)²[−3C_c−R_c(T/2^j)+4R_c(T/2^(j+1))]，

其中唯一去掉的 log项来自同一个η_c；未新增 η_(Rc) 假设。线性组合2f₀−f₂的 constant half-mode也由2−2=0消掉，恰得源文的 −R(T)+5R(T/2)−4R(T/4)。

因此 f_*=o(Q^1/2)。C在此只平移T，故 C^Mf_*−f_*仍是o(Q^1/2)。它已经是Legendre homogeneous解，而任意非零此类解的∞leading形状含 Q^1/2 logQ 或 Q^1/2，不能为该小阶。于是差严格为0，得到完整原函数 C^Mf_*=f_*。

## 5. 实际精确 target/infinity 阶

最小上半支持 a₀若偶，则a₀/2是更小的unit且c_(a₀/2)=c_a₀，矛盾，所以a₀奇。

target处最高尺度G(2τ)的非零首指数为a₀/(2M)，其更低尺度首指数更大，无法取消。gcd(a₀,2M)=1，因此原函数的实际target阶恰2M，η_c=0已去log。

infinity处R(T/4)的唯一首非half指数为(M+a₀)/(2M)，且系数非零。M、a₀都奇使分母约去2；与M互素性又保证剩余分母恰M。结合完整C^M固定，实际∞阶恰为M，而非只给一个上界。

## 6. 完整双Euler固定环及−1 root相位

b奇、b∤M给z^M≠1和z≠z^−1。实际C-cyclic空间由C^M−I消掉，所以(C−z)(C−z^−1)在该空间可逆。已审full四块Chebyshev递推取j=N−1、N=lcm(M,b)，给完整三块a=v、b=0、κ=0。

最后两块不能直接忽略。其第一次actual target period的跳跃为Pβ(0,κ)=0；dyadic原模块target无pole，一次Euler后单值target germ仍全纯。第二次闭target Pochhammer因此实际恒零，补齐完整scalar固定 (BA)^N Y_*=Y_*。

原A固定；原f_*的B^(2M)固定通过同一实际target-return integral也给双Euler固定，base有限cusps可填。N/M=b/gcd(M,b)是大于1的奇数，故N为M的奇数倍，2M-root沿新word的相位恰为−1。这是实际同一ordinary Taylor germ的非1相位返回，不是free-symbol通道。

## 7. 粗 M-root天花板没有被打破

G=⟨A,B^(2M),(BA)^N⟩的modM winding为0；mod2M则不为0。N≥3M，所以其folded core的交替桥无短长度退化。唯一纯A-cycle是base，唯一纯B-cycle为宽2M圈。

因此所有有限宽origin cusps对M-root仍phase1，target宽2M也可延拓该root。不填∞时，M-root全局省去其它M次单位根值。非零doubling-invariant odd空间排除M=3,5，故M≥7，已审two-puncture bound的M≥4条件确满足。

于是同一物理 t=λ/16坐标的R≤25π/32<e继续成立。新−1相位只打破2M-root，不自动打破M-root，更不等于CDT改善。

## 8. 算术与范围

固定整数neutral组合不新增指数分母。原首个good odd-p的p² witness出现于n=2m₀p；G(2τ)的对应首坏频更晚，原2G的leading multiplier2在good odd primes为unit，所以同一首层率1/m₀保持。

一般β的双kernel精确局部斜率仍为既有公式。对β=1/3且3∤M，新的q-series在奇数index恰为原G的2倍，原奇-p Lambert无界子列证明照常给实际原radius1，因此3处双kernel实际成本log27。对与M相交的其它参数primes，本稿只写kernel成本，不能自动借用p∤M的exact-radius结论。

本构造只对明确给定的Rc=c方向成立，不推广至任意关系、不投影未知η、不宣称full stabilizer或CDT正净量。
