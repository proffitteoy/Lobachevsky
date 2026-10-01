# 五个实际 dense auxiliaries 独立复核

结论：PASS（下述冻结版本与范围）。2026-10-01。

源文件：BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_ZH.md
SHA256：43570a1483c8c5ded9b609ea8eb3e4539e3af67091a6ecb8eb2a28be57548428。

## 修正记录

初稿 odd projection 的展开式误印一个负号。因为 conjugate(δ)=−δ，实际恒等式是 ℓ(y/δ)=(y+conjugate(y))/δ²。作者已仅修正此号；定义 ℓ、W_1=H′ 及其余 W_j 不变。此审查不覆盖旧 hash 的错误展开式。

## 完整实际函数与原 period

monic integer long division 保证 P_j∈Z[t]，deg P_j≤j−1。R 的 simple residues 乘 (2N−k)^j；微分 partial fractions 并平移 k 后，Li₂ coefficient 的 Fourier convention 为 z^(−k)，有限 harmonic tail 的符号为负。P_j′ 的次数至多2，所以完整 Abel tail 仅涉及 Li_0、Li_−1、Li_−2，其分母至多 (1−z)^3。这里没有丢弃 polynomial part。

z^(2N)Q_j=θ^j H_N(X) 来自逐项 θ z^(2N−k)=(2N−k)z^(2N−k)。θX=δ、θδ=X、δ²=X²−4 依次给出全部五个 W_j。even j 的 coefficient 在 K，odd j 的 coefficient 在 δK，故 odd j 必先除 δ 再应用同一个 ℓ。修正后的各式产生原 Ξ(θ_a)=Im Li₂(ζ^a)/sin θ_a，无额外 π² 实部污染。实际 B 必作同一 gauge 与 projection。

Φ_M(1)/(1−ζ^a) 及 Φ_(M/gcd(M,2))(1)/δ 都为整数，故所写 C_M L_(4N)^2 对所有 embeddings 同时清分母。原 q 的固定有理分母另清；原 ν_a 权重仍需保留。五项局部生成单位 ideal 不等于已完成所有 embeddings 上同一 scalar 的隔离，原文对此限制正确。

## 大素数结论

由 exact coefficient ratio 得 θ³(θ−5N−1)²−z(θ−4N)³(θ+N+1)²；常数端及 degree 4N 的末端均满足该有限 polynomial ODE。最高普通导数项为 z^5(1−z)。

p>5N 且 p∤M 时，每个理想处 primitive ζ 的阶仍为 M≥3，故 z、1−z、δ 都为单位；a_0=binom(5N,N)^2 也是单位。若五阶 ordinary jet 全零，逐次微分 ODE 递推出 degree 4N 内全部导数为零。因 4N<p，Taylor factorial 全为单位，推出非零 polynomial 恒零的矛盾。乘 z^(2N)、变量 X 的局部导数 δ/z，以及 W_j 与 H 的 jets 的三角变换都可逆。因此五个 W_j 在每个理想处生成单位 ideal。g_N|a_0，primitive normalization 不改变这个结论。

## 范围

批准完整五项原 period identity、统一分母清除与 p>5N、p∤M 的局部单位 ideal。未证明小素数精确 valuation、全局 Bezout 高度、同一 scalar 隔离成本或最终范数胜出。
