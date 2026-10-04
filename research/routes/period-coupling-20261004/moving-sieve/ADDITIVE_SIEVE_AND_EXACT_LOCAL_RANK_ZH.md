# 大素数加性筛：半分母保留，精确局部 monodromy rank 由指数降为二次

2026-10-03。冻结上一包。本稿给一个新的、比完整 Euler 乘积短得多的 moving auxiliary，随后精确量化其 finite-jet 可观测性。原猜想仍未解决。

## 1. 构造与全部嵌入的算术界

沿用 K=Q(√3)、κ=ρ√3、H₀=Fh₀，

h₀(q)=g₄(q³)−κg₃(q⁴)，gχ(q)=Σ χ(m)qᵐ/[m²(1+qᵐ)]。

给定 N，置 Z=N/3，并取

T_N={p>3: √Z<p≤Z，χ₁₂(p)=1}，P_N=∏_{p∈T_N}p，ε_p=χ₋₄(p)=χ₋₃(p)。

定义加性筛

h_N^add=h₀−Σ_{p∈T_N} ε_p p⁻² h₀(qᵖ)，H_N^add=Fh_N^add。       (1)

这只有 1+|T_N| 个 sources。因为任意两个不同筛素数满足 3pq>N，Euler 乘积 ∏(1−ε_p p⁻²T_p) 与 (1) 的前 N 个 q 系数完全相同。F、q(x) 及其逆的整数 unit 性质使前 N 个 x 系数也完全相同。

所以只须保留 inert 素数和 ≤√Z 的素数幂。若 Bκ∈O_K，则它们清除后的共同前缀整性在 K 的全部素理想上成立。整数共同分母的精确斜率是

log den_{≤N}(H_N^add)=N/3+o(N)，                           (2)

共同分母理想的 log absolute norm 是 2N/3+o(N)。上界由未删积分指标的 m² 直接给出；下界仍由每个充分大的 inert p≤Z 在 x^{3p} 的首个 p⁻² 单位系数给出。固定小素数坏集不影响斜率。

(1) 在每个固定 |q|≤R<1 上、所有数域嵌入下都有统一范数界。更强，它与 H₀ 的差趋零：h₀(q)=O(q³)，故

sup_{|q|≤R}|σ(h_N^add−h₀)| ≤ C_{R,σ} Σ_{p>√Z} p⁻² R^{3p}
 =O_{R,σ}(R^{3√Z}/√Z)。                                  (3)

在假定原 period 关系 G=κL 后，每个 paired source Fh₀(qᵖ) 在原 target 全纯，因此 (1) 亦全纯。其 target 值为

C_N=C₀(1−Σ_{p∈T_N} ε_p/p)，C₀=π²(ρ/9−1/16)。             (4)

没有把 (2) 当成某个固定 germ 的永久 type。

## 2. 一个新的全阶 Fricke Fourier 恒等式

置 z=−1/(24τ)、Q=e^{2πiz}、A(Q)=θ₃(4z)²。已证 F(τ)=−4iz A(Q)、x=1/3−(4/3)Q²+… 。在原关系下令

R(Q)=H₀(τ)/A(Q)=C₀+Σ_{n≥1}r_n Qⁿ。

定义 σ_{χ,2}(n)=Σ_{d|n}χ(d)d²，及 a=8ρ/3。则全阶精确成立

r_n = [σ_{χ₋₄,2}(n)−1_{2|n}σ_{χ₋₄,2}(n/2)
       −a(σ_{χ₋₃,2}(n)−1_{2|n}σ_{χ₋₃,2}(n/2))]/n²。      (5)

尤其 r₁=1−a、r₂=a。已知 ρ>4/9，故 a>1，两者均非零。

### 自足的 Fricke 证明

对 primitive odd quadratic χ、导子 f=3 或4，令

E_{χ,1}(z)=Σ_{m,k≥1}χ(m)k²q^{mk}，
E_{1,χ}(z)=cχ+Σ_{n≥1}σ_{χ,2}(n)qⁿ。

绝对收敛格点和 Lχ(z)=Σ'χ(m)/(mz+n)³，按 n 求和给

Lχ(z)=C E_{χ,1}(z)，C=(−2πi)³。

换格点后，对第二坐标按 mod f 分组，用 Gauss 和 τ(χ)=i√f，可得

E_{χ,1}(−1/(fz))=−τ(χ)z³E_{1,χ}(z)。                    (6)

这里 cχ=2f³L(3,χ)/(Cτ(χ))；其具体值在下列差中消去。式(6)的符号可直接由 χ(−b)=−χ(b) 跟踪。

D_q²gχ=E_{χ,1}(z)−8E_{χ,1}(2z)。另一方面 R=−4iz·h₀(−1/(24z))，Bol 二阶链式法则给

D_Q²R = [E_{1,χ₋₄}(z)−E_{1,χ₋₄}(2z)]
        −a[E_{1,χ₋₃}(z)−E_{1,χ₋₃}(2z)]。               (7)

例如 χ₋₄ 项的常数由 (−4i)·9·8·(−2i)/576=−1 与括号次序反转给出；χ₋₃ 项为 a。target 全纯性排除积分后的 z 线性项；常数是 C₀。逐项两次积分即得(5)。

此处原始 Lambert/Eisenstein 实现可核对 Zagier《Integral solutions of Apéry-like recurrence equations》§6：
https://people.mpim-bonn.mpg.de/zagier/files/tex/AperylikeRecEqs/fulltext.pdf
一般 primitive-character Eisenstein Fourier/Fricke 框架亦见 Matthew P. Young《Explicit calculations with Eisenstein series》：https://arxiv.org/abs/1710.03624 。本稿常数由上述格点和推导，不依赖外部归一化猜测。

## 3. 所有 primitive p、2p 特征都真正出现

在 target，以 Q^{1/P_N} 为局部参数，由精确 gauge 公式有

H_N^add/A(Q)=R(Q)−Σ_{p∈T_N}(ε_p/p)R(Q^{1/p})。           (8)

对于任意 p∈T_N、任意非零 residue u mod p，Dirichlet 定理提供任意大的素数 ℓ，满足 ℓ≡u mod p、ℓ≡1 mod12。由(5)，
r_ℓ=(1−a)(1+ℓ⁻²)≠0，r_{2ℓ}=a(1+ℓ⁻²)≠0。

于是 source p 中所有 primitive 2p-th monodromy eigenvalues（奇指数）及 primitive p-th eigenvalues（偶指数）都出现。不同 p 的这些 eigenvalues 互不相同；其它 sources 不能抵消这些 fractional exponent classes。

共同 invariant 和 order2 eigenvalues 也出现。为严格排除它们被平均抵消，注意(5)的 divisor recurrence 给

r_{pn}=(ε_p+p⁻²)r_n−ε_p p⁻² r_{n/p}，                  (9)

其中 r_{n/p}=0 当 p∤n。对 Q-loop 的 finite cyclic group 平均(8)，所得 Q、Q² 项分别是 β_Nr₁、β_Nr₂，

β_N=1−Σ_{p∈T_N}(p⁻¹+ε_pp⁻³)。

算术级数素数定理及分部求和给 Σ_{T_N}1/p→(1/2)log2，故 β_N→1−(log2)/2>0。乘回 A(Q)，它是 Q² 的整数 unit；odd component 的 Q 项仍非零。even component 若常数非零则非零，若常数为零则 Q² 项非零。

因此对所有充分大的 N，绕原 x-target 一周的 monodromy T，其作用在这个单 germ 上的线性轨道维数精确为

dim_C Span{T^jH_N^add:j∈Z}=2+2Σ_{p∈T_N}(p−1)。          (10)

这里是 C-linear orbit span，不是分支的个数，也不是 K(x)-线性独立的函数数。在旧 K₀ target 坐标 Q 上，半圈不存在，相应 rank 是 1+Σ(p−1)。

由于真正出现 primitive p 与2p eigenvalues，实际 scalar Puiseux ramification 恰为 2P_N。即使没有最高 d=P_N 的 source，这个 lcm 也不会消失。

## 4. 两种复杂度的精确分离

由 split density 1/2：

log P_N=N/6+o(N)，
Σ_{p∈T_N}p = Z²/(4log Z)(1+o(1))，
rank_x = N²/(18log N)(1+o(1))。                         (11)

所以加性筛保住同一半分母与统一 q-disk norm，并把完整乘积的潜在指数级 branch orbit 包改成一个精确二次级局部轨道。分歧仍指数大。不能将分歧指数直接当成微分阶数；也不能反过来从二次 rank 推出容量改善。

任何 C(x) 系数标量线性微分算子若 annihilate H_N^add，其阶数至少是(10)：同一算子 annihilate 整个 local monodromy orbit，而 ordinary solution space 的维数不超过阶数。这个局部下界不依赖全局零点估计。

若某构造要求用前 N jets 完整辨认整个 monodromy orbit，那么其 jet evaluation map 在 rank>N+1 时必有核。因此这个“完整 orbit 的 N-jet恢复”方案不能同时使用 cutoff Z~N 和线性分母收益。这是一个有明确范围的 observability 障碍；单一被选 branch 的特殊函数结构可能允许更经济的构造，本稿未排除。

## 5. 有限精确检查

check_fricke_additive.py 检查(5)前两项与独立 target ODE、128个 divisor recurrence identities、N=99/180/300 时加性与乘积前缀完全一致、各筛 p 的整性、以及 eigenvalue support 集合计数。数值示例只用于 regression；(1)–(11)均由全阶推导证明。
