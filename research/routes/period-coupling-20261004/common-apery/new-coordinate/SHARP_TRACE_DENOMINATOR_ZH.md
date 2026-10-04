# 三次 trace 的真实共同分母：粗 type 2 的主斜率是锐的

2026-10-03。对象仅为本包的原始 C4/E3 三枝 trace 及其整有理重参数化；不涉及任意改造后的辅助函数，不给 finer-τ 判据的普遍下界。

令 H(x)=V(x)−ρ√3 U4(x)，ρ∈Q 固定，V=B_E(y(x))，U4=(R/h)B_C(z(x)²)。已有全阶身份给

y∈x³Z[[x]]，y=x³+O(x⁴)，z²∈x⁴Z[[x]]，R/h∈Z[[x]]。

令 x_j(u) 是已审 cubic 的三条原点 Puiseux 枝，

T(u)=Σ_{j=1}³ H(x_j(u))∈Q(√3)[[u]]。

下述分母结论只用形式级数，独立于尚未闭合的全局解析 trace 问题。

## 1. 通用 Apéry recurrence 的一个全素数引理

设 A,B,λ∈Z，B≠0，并有整数解 a_n 与有理解 b_n 满足

(n+1)² c_{n+1}−(A n(n+1)+λ)c_n+B n² c_{n−1}=0，
a_0=1，a_1=λ，b_0=0，b_1=1。

另设 lcm(1,...,n)² b_n∈Z。这些假设对本包 C=(10,9,3) 和 E=(12,32,4) 均已成立。

对每个 p∤B，有

a_{p−1}²≡B^{p−1}≡1 (mod p)，
p² b_p a_{p−1}≡B^{p−1} (mod p)。

因此 v_p(b_p)=−2。

证明：在 F_p 中令 d_n=B^n a_{p−1−n}，0≤n≤p−1。由原 recurrence 在 n=p−1 的式子和 a_p 整性，d_1=λd_0。反射后的 recurrence 与 a_n 完全相同；n+1<p 时可逐步除以(n+1)²，得 d_n=a_{p−1}a_n。取 n=p−1 即得首个恒等式，尤其 a_{p−1} 非零。

离散 Wronskian 满足

b_{n+1}a_n−b_n a_{n+1}=B^n/(n+1)²。

取 n=p−1，乘 p²，再模 p；b_{p−1} 是 p-整，得到第二式。整个证明没有假设 a_{p−1} 单位后再循环使用该假设。

## 2. trace 的 p 次系数确有两层 p 分母

排除 2、3 及 ρ 分母的有限坏集。V 的 x^k 系数在 k<3p 时 p-整，在 k=3p 时唯一可能非整的贡献是 b_p(E)y(x)^p 的首项。故

p²[x^{3p}]V≡p² b_p(E) (mod p)。

U4 的系数在 k<4p 时 p-整，所以其在 x^{3p} 处不能抵消这两层分母。

每个 x_j(u) 的 u-valuation 为1/3，且首项是三个立方根单位乘 u^{1/3}。于是 Newton sum N_k(u)=Σx_j(u)^k 满足

N_k∈Z[[u]]，ord_u N_k≥ceil(k/3)，[u^p]N_{3p}=3。

整性也可直接由 cubic 的 monic coefficients 位于 Z[[u]] 及 Newton identities 推出。故 T 的 u^p 系数只取用 k≤3p 的 H 系数，并且

p²[u^p]T≡3 p² b_p(E)≡3/a_{p−1}(E)≠0 (mod p)。

该右端是有理 p-adic unit，因而在 Q(√3) 的每个 p 上方素理想也为单位。对所有足够大的 p，T 的 p 次系数在每个 𝔭|p 处都有恰好两层 rational-p 分母。结果与固定 ρ 的值无关。

## 3. 共同分母理想的精确主斜率

设 D_n(T)={a∈O_K: a[u^j]T∈O_K, 0≤j≤n}，K=Q(√3)。固定一次整体清 ρ 分母，不影响渐近。

上界：T 的 n 次系数仅用 H 的前3n项，所以 lcm(1,...,n)² 清所有前 n 项，给 log N D_n≤4 log lcm(1,...,n)+O(1)=4n+o(n)。

下界：对每个足够大的 p≤n，第2节证明 p² 整除真正共同分母。因此 log N D_n≥4Σ_{p≤n}log p−O(1)=4n+o(n)。

合并得到

log N D_n(T)=4n+o(n)。

在任意更一般数域 K 包含系数的情形，常数相应为2[K:Q]。这是共同 germ coefficient ideal 的定理，不是最终 Padé 数分母。

## 4. genus-zero 整重参数化不改变 prefix ideal

已审 u(v)=v/(v⁴−2v³+2v²+2v+1) 属于 vZ[[v]]，导数为1。逆式 v=u(v⁴−2v³+2v²+2v+1) 由整数形式隐函数递推给 v(u)∈uZ[[u]]。

因此对于每个 n，前 n 个系数的变换由 Z 上的单位下三角矩阵实现，逆矩阵也整。故 D_n(T(u(v)))=D_n(T(u)) 精确成立，不仅渐近相同。

特别，原三枝 trace 及该有理重参数化不能把真实共同分母主斜率从 type 2 降下来。对于固定纯 LCM array 的单行表示，p 次项也迫使至少两列 β_h≥1：当 p 足够大，每个固定 β_h 的 LCM 在 index p 至多提供一层 p，而 β_h<1 的列不提供。这里没有声称加入 n^e 因子的类型也受同一 componentwise 结论，更没有声称所有 mixed-family finer τ≥2。

## 5. 核验与下一步接口

独立脚本 independent/check_trace_denominator.py 对 C/E 的25个 prime cases 核验反射、Wronskian residue，并独立核验4个 Newton 首项；这些只是精确回归，定理本身由上文全素数证明给出。结果为 PASS，见 independent/trace-denominator-results.json。

该结果把下一步正向预算的责任落在合法解析覆盖、更多有效行、实际 finer τ、或不同 period-preserving 构造；不能继续把同一原始三枝 trace 的大素数两层分母当作尚待大幅抵消的未知量。
