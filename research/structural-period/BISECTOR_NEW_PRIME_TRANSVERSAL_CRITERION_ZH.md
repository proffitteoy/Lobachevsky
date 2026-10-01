# 原 shifted cofactor 新素理想的严格存活判据

2026-10-01。已独立审读通过，范围见配套审读。有限处的全阶条件定理，不是所需全素理想 norm 总估计。

## 1. 同一实际数据，不是假想矩阵替代

固定原 bisector 方向 a_n=A_n(q)∈K、shift m、N≥2。令 L=N−1，

C=(Δ²a_(m+i+j))_(0≤i,j<L)，d=(Δa_(m+i))_(0≤i<L)，
r=−a_m+d^tC^−1d，b=det C，p=−det[[a_m,d^t],[d,C]]。

假定 det C≠0（已审足够大移位保证）。对原系数任一共同清分母整数 D，D a_m、D d、D C 都在 O_K。以下只取 𝔭∤D；因此覆盖所有不在原 moment denominator 支持中的新 primes。比如共同格可取固定方向分母乘 2T L_(3d_max+1)L_(6d_max+1)，d_max=m+2N−2。

## 2. 任意阶、任意 residue characteristic 的判据

设 C mod𝔭 的 rank 为 L−1，z 为其一维 kernel 的任一非零列向量。若

z^t d ≠0 mod𝔭， (Transverse)

则

v_𝔭(p)=0， v_𝔭 den(r)=v_𝔭(det C)>0。 (Exact)

也就是说 det C 的该新素理想整份幂次均存活，没有任何 gcd cancellation。此结论不要求 v_𝔭(det C)=1，不要求 residue characteristic 为奇数。

证明：在 residue field，adj(C) 非零且 rank1。C 对称迫使它的行列空间都为 span(z)，所以 adj(C)=γzz^t，γ≠0。bordered determinant identity 给

p=−a_m det C+d^t adj(C)d。

模𝔭第一项消失，第二项为 γ(z^td)²≠0；因此 p 是 local unit。于是 denominator valuation 等于 v(det C)。整个证明在原 K 的 local DVR 中，无 principal global ideal 假设。

若 rank C mod𝔭=L−1 但 z^td=0，则只能推出 p∈𝔭，不能断言完全约掉 det C 的高阶幂；这仍需要更高 precision。若 rank≤L−2，则 adj(C) mod𝔭=0，故 p∈𝔭，也同样不能据此决定最后 ratio。这样精确区分了首层是否约分与完整 Smith 深度。

## 3. 和增长阶最优滤波的共同算术障碍

在 difference basis，最优 period-preserving square filter 的非首项系数为 −C^−1d。上面的 Transverse 条件给 adj(C)d mod𝔭=γz(z^td)≠0，所以至少一个滤波系数具有恰好 −v_𝔭(det C) 的 valuation。

同一个新 prime 因而同时出现在最优滤波系数以及 actual cofactor ratio 中，并以 det C 的完整幂次存活。重写为“先挑最优多项式，再线性组合 moments”并不能在这些 primes 上避开 cofactor denominator。

需要注意，若直接平方滤波再用逐系数清分母，可能错误支付两倍 pole；真实 quadratic form 的一次 cancellation 已在 bordered determinant identity 中自动发生。正确对象仍是 scalar ratio 的 ideal，而非逐个滤波 coefficient denominator 的乘积。

## 4. 能与不能推出什么

这是每个 N 和每个原数据新 prime 上的严格充分判据。它把未知 gcd 的一个真实部分写成 residue-field kernel 与 border pairing；不依赖数值小量、finite scans 或 genericity assumption。

但尚未证明实际 C_N 中满足 Transverse 的 primes 有足够或不足的总 norm，也没有证明 corank1 在全部或多数新 primes 上成立。不能以“通常如此”“随机矩阵预期”代替这些无限命题。因此此稿没有完成主 conjecture 或完整 denominator bound。

## 阅读导航

[独立审读与准确范围](BISECTOR_NEW_PRIME_TRANSVERSAL_CRITERION_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
