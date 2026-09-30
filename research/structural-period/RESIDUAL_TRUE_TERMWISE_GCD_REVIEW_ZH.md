# 真实 termwise gcd 全素数估计的独立严审

相关：[求和后2部](RESIDUAL_SUM_DYADIC_ZH.md)、[G₂同对象识别](RESIDUAL_G2_IDENTIFICATION_ZH.md)、[完整dyadic矩阵](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)、[大素数真实tail](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)、[真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)。各稿有对应独立审定。

2026-09-30。审定 [RESIDUAL_TRUE_TERMWISE_GCD_ZH.md](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)，初始 SHA256：8e79f4d0382b4aea2d9bb49332a54a95a57ef5393eed1f3dd18ced5a66e2d6b8。全文通过，前置[比例大素数审定](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_REVIEW_ZH.md)同时完成。结论是反设固定 G=a/q 下，同一真实展开除去全部 termwise gcd 后的非零整数有严格正二次增长。最后求和额外消去仍未被控制。

## 1. 真实项与有理 gcd

精确连续 Pascal–Cauchy 公式给正文 C_p、b_p 及两份 Vandermonde，所有 tail 使用真实 qT_(i+1)，未再以 envelope 代替。对每个有限 B，非零项有限且为非零有理数，Γ_B=∏p^(min_I v_pΞ_I) 是正有理数；每个 Ξ_I/Γ_B 都为整数。真实 minor 已由已审 Selberg 定理非零，故 Z_B=q^Sm/Γ_B 为非零整数。Γ_B可以含负素数指数，不影响这个定义。

## 2. 好前缀块的精确单位层

对奇 m≤p−2，A_m在p处整，A₁=1；相邻前缀差为一个p单位，所以连续两个不能同为零。前J个至少J/2为单位，不使用随机性或未知模p分布。

I_(m,k) 的整数点数恰为p^k；2i+1从mp^k到(m+2)p^k−2逐个奇数变化。因m≤p−2，上端小于p^(k+1)，故最高分母层恰k。该最高层的奇商只有≤m的奇数，有限和正是χ₄(p)^k A_m；其余分母层至少高两个赋值。若2k>s_p，则主赋值s_p−2k<0，无法与整数a抵消，得到每点真实 tail 的精确赋值。

各块起点为(p^k−1)/2+b p^k，b=(m−1)/2，因此模p^k完全对齐。这一性质在后续同集合构造中确被使用。

## 3. 对全部小 p 的容量

令e=floor(log_pX)、z=X/p^e。z≥4时J=floor((z−1)/2)，各完整块均位于允许区间，且最后m≤p−2。好块容量≥(z−3)p^e/4≥X/16。

z<4且p≤B时e不能为1，因为X/p>4，故可取k=e−1≥1。全部(p−1)/2个候选块至少一半好，容量≥(p−1)p^(e−1)/4≥p^e/6>X/24。

X/24>B/6>S，因而每个奇p≤B都有足够可选点。有限的p|q可用一个依q的统一大B阈值保证2k>s_p；其余p自动成立。没有把固定p结论误当移动p统一性。

## 4. 同一集合的全部 Vandermonde 层

J′个好块给每个modp^k residue恰J′个点。S≤J′p^k允许每类取floor(S/p^k)或ceil(S/p^k)；额外residue取连续循环段，保证所有ν≤k的投影仍均衡。故每层collision数都达到最小Φ_(p^ν)(S)。

同一residue在不同块的差是p^k乘一个绝对值<p的非零整数，赋值恰k。不同residue之间不可能增加ν>k碰撞。又S<J′上界所给的p^(k+1)，F_S在ν>k也没有内容。因此同一个I_p确满足 v_pV(I_p)=v_pF_S，并且其全部tail同时处于前节的精确单位层。这没有把不同层的最优集合拼成不存在的集合。

## 5. 外部权差及全小素数求和

每一奇prime-power层，长度B的奇等差计数最多差1，Π贡献最多差2；长度S计数差≤1；floor(i/Q)+floor((U₀−i)/Q)只差≤1。所有因子<7B，所以 |b_p(i)−b_p(i′)|≤4floor(log_p(7B))。

I_p与I_top的Vandermonde赋值相同。I_top各最高指数e_i≤e，而k≥e−1，所以tail差≤S(s_p+2)。将两个外部权和任意一一配对，得到正文(5.2)的真实上界，方向正确：用一个实际项上界最小项。

固定0<ε<1，小p用(5.2)，其余用已审大p结果。Σ_(p≤εB)L_p logp的第一层为θ(εB)，全部ν≥2层≤Σθ((7B)^(1/ν))=O(√B logB)。有限q项≤Slogq。故总误差的limsup/B²≤6ρε；再令ε→0，得到(7.3)。这是真正控制完整小p总和的极限顺序，没有遗漏在p=o(B)区域集中的质量。

## 6. dyadic 上界的独立复算

q偶时a奇，各qT均2单位，I_top达到已知C_S。q奇时相邻tail之和为2单位，两者的mod2状态交替。最后2S个允许点恰可取一个奇偶类的S个单位tail，形成步长2集合I₂。

写K=S(S−1)/2。v₂V(I₂)=K+v₂F_S。精确Pascal公式的阶乘线性部分为−K，恰抵消V的新增K，因此

v₂Pascal(I₂)=v₂F_S+Σ[s₂(i)+s₂(U₀−i)]−Σs₂(2B+a)。

从而≤v₂F_S+O(SlogB)。Cauchy部分相对C_S只多K；合计 g₂−C_S≤K+v₂F_S+O(SlogB)≤S²+O(SlogB)。这是一个真实项的上界，不是把所有项的共同下界倒过来使用。

## 7. 常数、结论与剩余机制

已审BUDGET的L下界配合(7.3)，再减最多ρ²log2的dyadic增量，得到 L(1/20)−log2/400。已检查并重跑 [verify_true_gcd_constant.py](residual-minor-constants/verify_true_gcd_constant.py)：在已审L有理包围基础上，以100项atanh级数严格包围log2，得

0.20010895929<L(1/20)−log2/400<0.20010895932。

固定q的Slogq=O(B)不会改变B²主项。因此正文(0.1)严格成立。它排除同一展开仅剥去“所有真实terms共有”的因子后得到小整数；尾自身真实赋值与dyadic部分已被纳入，不再只是旧envelope结论。

但总和的 v_p(ΣΞ_I)−min_Iv_pΞ_I 可以另有内容，本篇没有界定它。也没有证明G有理、否定Catalan无理性或否定其它辅助数。完整范围准确，全文通过。

最终读回：正文仅修改审定状态及审稿引用，最终 SHA256：2d5756e30d62c41b63be64df7a0fdbc81976f9145cf35d7be9ca7bdb45af9fd8。数学未变，全文通过并冻结。
