# Dense critical 实际 block independence：独立复核

2026-10-01。结论：PASS，源稿无需修改。

源：`BISECTOR_DENSE_CRITICAL_BLOCK_INDEPENDENCE_ZH.md`

源 SHA256：`7e5bcdc70ae83e8b4d34c648c1eb00fdd5c87b67de8fc25f6063c333c7241da9`

使用已审 dense scalar-filter 的完整 residual，以及最终 telescoper 源 `6d51d0b07a57e37b4e539db28687993f9f4a81d8e0dcb61f00a7c38f541d82c2` 的共同 normalized K-linear projection。后者给实际 H、D 的共同特殊化 recurrence，不能以 generic order 直接替代。

## 1. r=4 的合法 prime progression 与 gauge

p≡−1 mod lcm(4,2M) 是与模数互素的固定 progression，故有无限 primes。N=(p+1)/4 为整数，L=4N=p+1 是 2M 的倍数，所以 ζ^(2aN)=1。此处不能只要求 p≡−1 mod M 而忽略 gauge；源稿使用的较强 progression 正确。

充分大 p 有 p>2N、p²>L+N。四项 Lucas 公式在 r=4 下仍成立，且 N+1≡5/4 mod p，因此排除 p=5 后 a_L≡(N+1)² 为 unit。由 g_N|a_L，真实共同 content 也是 p-unit。

ζ^p=ζ⁻¹，故在 gauge=1 的子列上

H_N(X_a)=Q_N(ζ^a)≡(N+1)²V_a。

每个 primitive a 的 V_a 只在固定 conductor primes 上可能非单位。排除它们后所有 embeddings 的 H 都是 p-unit，因而 scalar resultant/Norm 也为 p-unit；没有把未知 resultant denominator 隐藏到该 residue 中。

## 2. 完整 harmonic residue 与所有 prime ideals

D_N 此时正好是未除 content 的原 B_a。乘 p² 后，全部 finite tail 中只有 k=p 可以留下 residual，且 j 只可能为 p 或 p+1。j=p 的 sine index 为零，j=p+1 的 sine quotient 为 −1，配合 B_a 的外部负号给正 a_L。因此

p²D_N≡(N+1)²，p²D_N/H_N≡V_a⁻¹。

这包含完整 tail，既无漏掉的 gauge factor，也无 filter endpoint 差项。

这些 primes 在实圆分域 K 完全分裂且不 ramify，所以 v_𝔭(p)=1。p²D_N/H_N 在每个 𝔭|p 为 unit，遂给精确 v_𝔭(D_N/H_N)=−2，而不仅是一个 denominator 上界。

若 D_N=bH_N 在某个完整 tail 恒成立，则 b=D_N/H_N∈K。固定代数数 b 只能在有限多个 rational primes 上有分母，而该 tail 包含无限多个上述 N(p)，每次产生新的 p-pole，矛盾。因此实际两条解不能最终成比例。

## 3. 原全部 rational q 的非恒定性

保留原 ν_a 后，同样 residual 为 S₀(q)=Σq_aν_a/V_a。已审 cotangent independence 给每个原非零 rational q 的 S₀(q) 非零。排除它的固定 Norm 及 q 固定分母的有限 primes 后，F_N(q) 在每个 𝔭|p 都有 −2 pole，故不能最终恒为固定代数数。

这个断言使用原同一个 q，而不是逐字符投影未知 Clausen 关系。它也没有把所有角的系统不经证明合为一个维数十的系统；源稿明确保留这一界限。

## 4. 每个充分晚 block 的实际 rank two

对固定 primitive a，已审实 recurrence 的 coefficients 在 K(N)，宽度至多十。先删掉恒零的外端项并平移，再取实际最高 shift。其 leading rational function 非零，只有有限 integer zeros/poles；超过这些异常 index 后即可向前唯一传播。所需性质是这一实际特殊化 recurrence 的 forward uniqueness，不需要 generic endpoints 在所有 roots 上都保持，也不需要 backward inverse。

宽度不能为零，因为 H_N(X_a)>0 对所有 N 成立。若某一足够晚的长度 d block rank≤1，则以首项 b=D_N/H_N 定标，D−bH 在连续 d 项为零；共同 recurrence 将其向前传播成整个 tail 的零解。上一节的无限 moving-prime poles 排除了此事。

所以每个充分晚 block 都 rank=2，并反过来保证 d≥2。每个 block 中至少一对 columns 的二阶 minor 非零，但这对 columns 可以随 N 改变。M 固定时 primitive angles 有限，可取统一的 N₁(M)，并统一用长度十的 block 容纳各角的非零 minor。

## 5. 审定边界

这是实际完整 H、D 的 tail independence 和逐晚 block rank-two 定理。它没有指定一对固定 shifts 的 minor 永不为零，没有给 minor 的可用 height/content 上界，也没有证明全部 H 与完整 numerator 的 gcd 受控。

即便 recurrence coefficients 的高度是 polynomial in N，也不能据此把迭代 Casoratian 的 denominator 视为小量。源稿未作这种推断，也未给出新的 winning norm balance。

源哈希在复核结束时核对；未修改 GitHub 内容。
