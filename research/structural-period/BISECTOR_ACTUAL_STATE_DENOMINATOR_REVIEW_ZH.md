# 实际 circle/Beta state 全 prime 分母常数：独立审读

2026-10-01。审读 BISECTOR_ACTUAL_STATE_DENOMINATOR_ZH.md。
SHA256：78a4e5589a12e2b9700297486e88d4ae6171fd75ec74655276ae6d335f8bedfb。

**结论：全部通过，无需数学修订。** 本审覆盖 actual S-vector、Beta-normalized state、固定非零原方向的 fixed-size increment block，不覆盖原 P 系数的另一个定理、完整 A_n 或增长尺寸 Hankel cofactors。未修改被审源，

## 1. 全 n 的 circle slope 符号

对 I₀ 的归一 mean，log 导数为

2c/U−(c−1/2)E_c[t/(4−Ut)]−(1/2)E_0[t/(4−Ut)]。

两个 expectation 中的函数都在[0,1/(4−U)]，故下界为2c/U−c/(4−U)，在 U<8/3 时严格为正。这里没有错误地把分母 normalization 的导数漏掉。

I₁ 换元后的 density log 导数为 g(t)=−(1−t)/[2(U+Vt)]。两个 normalized expectations 的差至多1/(2U)，所以 log mean 导数≤−3c/V+1/(2U)，在 U>4/(6c+1) 时严格负。c≥1 给包含 U=1 的共同区间；端点的符号可由区间内部严格单调和连续性得到。

U=1 时原 S_c=1/binom(2c,c) 使两 normalized means 相同。故中间区间的符号确为 sign(U−1)。外侧使用的 full-circle mean 独立展开得

μ=−20+6(4+2U)−2(8U+U²)+4U²=2U²−4U+4。

U≤4/7 时 μ>4U²；U≥8/3 时 μ>4V³/27。full mean 是两区间 means 的正权平均，所以另一侧区间的一次 mean 严格超过 μ。Jensen 对 c≥1 的凸函数 x^c 给源文的严格高次 mean 比较。无需假定外侧仍有前述 monotonicity。

由真实两个 circle moment 方程，相减得到

s₂=(1/E_(1,c)−1/E_(0,c))/(μ₁−μ₀)，μ₀<U<μ₁。

因此 sign s₂=sign(U−1)，在所有 c≥1、U≠1 时确为非零。该论证是全参数积分不等式，不是通过有限 n 拟合 leading degree。

## 2. small mixed-Hermite helper 的存在与精确 degree

完整 μ_T source 在原 f 的两个根为零，因此 f|Ptilde^[ell]。原 log derivative 在这些 roots 有 ell 阶零点。在 z=±1，X 的二重 ramification 给 even ell 的 B^(ell/2)；odd ell 的 leading odd Laurent local term在 reciprocal 两支相消，升至 ell+1 阶，故 B^ceil(ell/2) 正确。

首一 modulus f^(ell+1)B^b 的取余保持上述 Q=1+D(P) jets，并给 degQ≤2ell+2b+2。因此 Q=f^ell B^b S^[ell]，S^[ell] even、degree≤2。

P^[ell] 在 f 两根为零，使角 primitive 在两区间端点均消失；在 X=±2 由 sinψ=0 消失，在 X=0 则由 P odd 消失。所以两区间 Q 积分的右端确为各自正角长度。

even ell=2c 时 helper 就是原 P_c。M>3 下 U≠1，上一节 s₂≠0，故 degP_c=6c+1、degH_ell=6c−1。M=3 时 S_c 为非零 constant，故 degP_c=6c−1、degH_ell=6c−3。

odd ell 时 f^ell 在 I₀、I₁ 变号，B^b 的符号两边相同。若 S^[ell] 为 constant，则 Q 两区间符号相反或全零，不可能两积分都为正。因此 X² coefficient 非零，得到 degH_ell=2ell+2b−1=3ell。没有隐藏的 degree 降阶。

## 3. Frobenius reduction 与 iff degree criterion

固定 cutoff C 后，只研究 n/p≤C，并取 p 足够大使 p²>6n+2。原截断长度2n内所有含 p 的 denominator 恰为 j=lp，一次 p 清除后留下长度 ell=floor(2n/p) 的完整 source。

因为 p odd，(−1)^(lp+1)=(−1)^(l+1)，且 prime-field 常数经 p次幂不变，得到精确

pPtilde^[2n]=B^((p−1)/2)(Ptilde^[ell])^p mod𝔭。

提取 f^pB^((p−1)/2) 并对余下 Z^a 取首一 remainder，确恢复原完整 pP_n，而非只验证某组局部 jets。D 作用时共同因子被杀，只余 R'，因此 pS_n=0 iff R'=0。

residue field perfect，导数零的 polynomial 正是 p次幂 H^p。因 f、B 在 good primes 处 squarefree 且互素，其根 multiplicity 判断给

(H−Ptilde^[ell]/f)^p 被 f^(2a)B^a 整除
iff H−Ptilde^[ell]/f 被 f^ceil(2a/p)B^ceil(a/p) 整除。

写 n=cp+t，0≤t<p，可直接分别检查 t≤(p−1)/2 与 t≥(p+1)/2，得

ceil(2a/p)=ell，ceil(a/p)=ceil(ell/2)，
6a/p≤2ell+2ceil(ell/2)。

故 H 的 degree 限制落在该 modulus 的唯一 remainder 范围；它必须恰为 H_ell。反向若 p·degH_ell<6a，则 H_ell^p 正是唯一 R。于是源文 (Degree) 确为必要且充分，而非只给充分方向。

固定 C 只涉及有限 ell 和有限原角。helper 的 char0 leading coefficients 已证非零，清固定分母并排其 norms 的有限 prime 因子，便在每一个 𝔭|p 保持相同 degree；不是仅在某个 selected ideal 保持。

## 4. sharp prime bands 和 M=3

M>3 时，odd ell 的 degree=3ell 从不满足严格 inequality，所以 t≥(p+1)/2 时总有一层 pole。even ell=2c≥2 的 degree=6c−1，代入 inequality 恰为

6t>2p−3。

所以其余 pole 区间是6t≤2p−3；c=0 且 ell=0 时原 LCM 格使 S 整。offsets 和严格/非严格符号均正确。

M3 的 even ell degree=6c−3，使 inequality 化为0<6t+3，恒成立；odd ell仍不成立。这与 S_n=1/binom(2n,n) 的第一层 carry pattern 一致。

若 pS=0，实际 S 整；原 normalized full-circle mean 的整数线性式等于1，保证 S 至少一个坐标为 unit。若 pS≠0，原格的一次 p 上界给最小坐标 valuation 恰−1。故这些 bands 精确决定 vector denominator，同时排除了 integral S 仍有 positive content 的潜在遗漏。

## 5. 全 primes 的极限与 uniform tail 控制

对固定 C，p≥n/C 的 bands 只有有限个；每个 pole rational prime 在全部上方 ideals 恰一层，其 norm contribution 为 h log p。PNT 对每个固定 band 给长度乘 n 的极限。

c=0 的 pole 范围是 n<p≤2n，贡献1。c≥1 两段分别给

1/c−1/(c+1/3)，以及1/(c+1/2)−1/(c+1)。

精确 offsets 只改变每个固定 band 的 O(1) 个端点整数，至多 O(log n) 费用，所以不影响 leading constant。

小 primes p<n/C 不能直接忽略。原2T L_(2n)界给第一层总贡献≤h θ(n/C)=hn/C+o(n)。第二层及更高 prime powers 的总量至多 O(√n log n)=o(n)；固定坏 prime 集合由同一格只贡献 O(log n)。这些上界不依赖已经计算的单个 band pattern。

因此先 n→∞、后 C→∞，所得上下界收敛到同一个绝对收敛级数。此顺序不要求所有 cutoff 的坏 prime 集合有统一大小，也不依赖有限测试外推。

第一组和经 x=y³ 化为 ∫₀¹3y²/(1+y+y²)dy，其值为3−(3/2)log3−π/(2√3)。第二组和为2log2−1。加上首项1，确得

c_S=3+2log2−(3/2)log3−π/(2√3)
=1.8314762460006173…。

M3 的 exact integer denominator 为 binom(2n,n)，由 Stirling 给 log4，无需用 M>3 的 bands 常数。

## 6. Beta numerator/circle denominator 不会暗中抵消

原 circle mean1 的 integer coefficient identity 不只在 large primes 有效：在任意 prime ideal，S 的两个坐标不可能同时有 strictly positive valuation。因此其最小 valuation 永远≤0。

在 U、V 为 units 的地方，β_n=U^(2n)V^(3n)/B_n，且 B_n∈Z_(>0)。所以

denominator_exponent(β_nS_n)
=v_p(B_n)+denominator_exponent(S_n)

确实是等式。若只知道 S 的 denominator 而不知道这条 primitive/integral-mean约束，不能如此相加；当前原对象恰提供了所需依据。

U、V 非units只在固定导子 primes。那里 B_n 与 S_n 的负 valuations 都是 O(log n)，而 U、V 的正 numerator content 只能取消它们，故不产生 linear correction。Stirling 独立计算给

logB_n=n(6log6−4log2−3log3)+O(log n)=nlog108+O(log n)。

由此 state 常数为 h(log108+c_S)=6.5136074731248375…h。固定非空角集合的共同 denominator 在 large-prime bands 中取相同 exponent 的最大值，并非把角数再乘进去；small-prime upper bound仍统一，所以堆叠不改变该常数。

M3 同理得到 log108+log4=log432。

## 7. fixed-size actual block 与 inverse 新 primes

已审 O_n∈GL_D(K(n))，D只依赖固定 M,q。det 非零 rational function 只能在有限整数 n 为零，所以充分大 n 可逆。

固定 K(n) rational functions 在整数 n 处的代数分母，可用固定 integral basis 和非零 denominator polynomial 的 field norm 清除。其 norm 是固定次数的整数 polynomial 值，绝对值至多 polynomial(n)，因此可选 rational integers d_n,e_n，logd_n、loge_n=O(log n)，使 d_nO_n、e_nO_n^−1 都 integral。这里确实计入 inverse determinant/numerator 的新 primes，没有把它们漏掉。

若 Y=OZ，则 d_n den(Z)⊂den(Y)，反向 e_n den(Y)⊂den(Z)。取 norm 得两者 log norm 相差至多 h·max(logd_n,loge_n)=O(log n)。因此 actual increment joint block 继承同一 leading constant。

这不证明单个 increment 都有相同下界，也不适用于矩阵尺寸随 n 或 N 增长。M3 使用真正的一维 state 与一项非零 scalar observation，不能用退化二维矩阵代替。

## 8. 认证边界

以上精确计算的是 actual coefficient/state vector 和 fixed-size 输出 block 的完整 denominator ideal asymptotic。没有给完整 A_n、P_n 的另一新增命题或 growing Hankel inverse/cofactor 的最小 ideal；后者都须另有冻结源和独审。

尤其 state 较低的常数不能直接替换完整 algebraic remainder 中 P_n 所贡献的分母，也不能跳过 period extension 把这个结果当作原 norm 已获胜。
