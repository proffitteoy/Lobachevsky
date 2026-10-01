# Dense-pole scalar filter：独立复核

2026-10-01。结论：PASS，源稿无需修改。

审查源：`BISECTOR_DENSE_POLE_SCALAR_FILTER_ZH.md`

源 SHA256：`2d7c82e7a650d7e8c34deb03e9a9f2997d284fc3e450e9601d384a938eba36cd`

复核对象是本稿新定义的 dense-pole R，不与先前 Hermite state 或 polynomial-part A 混同。以下直接核验完整函数、原 ν 权重及所有 prime residual，而非仅抽取某个系数族。

## 1. Residues、reciprocity 与原 period

在 t=−j 取 residue，denominator 的导数为 (−1)^j j!(L−j)!，两组 numerator 分别给 (N+j)!/j! 与 (L−j+N)!/(L−j)!，故 (a) 的整数公式准确。L 为偶数，交换 j 与 L−j 保持符号，因而 a_(L−j)=a_j。

L≥4N 使 R 为 proper，R′(k)=O(k⁻²)，所以单位圆上的 E 级数绝对收敛。逐个 simple pole 平移求和得到 QLi₂−T，有限 tail 上界恰为 j；没有 polynomial part 或 regularization 差项。

先除全部 residues 的 gcd g 等于把整个 R 除以 g，故其 period coefficient、全部 B_a 与 E 同时除去相同 content。这不是只对部分状态的局部缩放。

## 2. Euler operators 与全部角的 Q 非零

对具有正实 roots 的 degree-L P，zP′/P 在相邻不同 roots 之间导数为 −Σ r/(z−r)²<0。E+i 的新 roots 是该函数等于 −i 的解，包含 (0,r_min) 中的一根及每个相邻区间的一根；L−E+i 的新 roots 对应 L+i，包含相邻区间及最大 root 右侧的一根。旧多重 root 的重数准确减少一，最高系数分别乘 L+i 与 i，均不使 degree 下降。因此每个算子保持全部 roots 为正实数。

总共 4N 个一阶算子作用于 (1−z)^L，使 z=1 的重数准确成为 L−4N：在重数尚为正时，导数项的局部最高贡献非零，最后一步也不能额外留下 root 1。故 B 的其余 4N 个 roots 全部正实且不为 1。

reciprocity 使 B 的 roots 成 reciprocal pairs，并给唯一整数 H，B=z^(2N)H(z+z⁻¹)。H 的 degree 为偶数 2N、leading coefficient 为正、全部 roots 为 r+r⁻¹>2，所以 H(X)>0 对 −2≤X≤2 成立。全部原 Q_a 的非零性因此是结构性证明。

Gauss content lemma 给 content(A)=content(B)，而 reciprocal 整数基与 z^(2N)X^j 的单位三角变换给 content(B)=content(H)。在 z=ζ^a 上，(1−z)²=−zV_a，且 z^(L/2)=1，故 Q(ζ^a)=(−1)^sV_a^s bar H(X_a)。这精确是实数，从而 imaginary part 不会引入 Li₂ 的实 π² 项。

## 3. 同一原 q 的逆 filter 与准确 denominator ideal

实圆分商环中的乘法矩阵是整数矩阵，其 determinant 是非零 Norm。取 adjugate，并按 determinant 的符号调整，得到整数 P 与正 c，P mathcal Q≡c，deg P<h。于是每一个原角均满足 P(X_a)Q_a=c。

因此 Σq_aν_aP(X_a)E_a 的 period 项正好是 cΣq_aν_aΞ(θ_a)=cΞ_q。原 ν_a=sinθ_a/sinθ₁ 全部保留，未知 q 没有变成另一个代数方向，也没有对原 Clausen 关系作共轭。

Chebyshev 的 sin(mθ)/sinθ 对每个正负整数 m 都是代数整数，故 L_L² 同时清掉所有 B_a 的完整有限 tails。P 与 ν 也整，因此相同 L_L² 清掉 mathcal A。

P(S+S⁻¹) 的固定阶解释作用于整条双向 periodic sequence，逐点有 (S+S⁻¹)u_a=X_a u_a。这里没有把 k≥1 的求和 index 平移并删去边界项；完整 tail 仍是源稿显式 B_a。故该 filter 解释没有额外 endpoint 漏项。

对 α=mathcal A/c，令 b=L_L²mathcal A、d=cL_L²。其精确 denominator ideal 为 (d)/((b)+(d))，逐素理想赋值是 max(0,v(d)−v(b))。这与源稿公式一致，保留 c 的全部 numerator primes，并未以 clearing 上界替代实际最小 ideal。

## 4. Resultant、各 embedding 与 coefficient height

Norm(V)=Φ_M(1)，bar H 在全部实 embedding 上为正，因此 c=Φ_M(1)^s Res(Ψ_M,bar H)，resultant 为正整数。V 是 unit 时仅其 Norm 部分消失，不会删除 bar H 的新 primes。

在 z=1 提取总 Euler operator 的最高阶导数项，得到 bar H(2)=L!/[(L−4N)!(N!)⁴g]。其余项在除去 (1−z)^(L−4N) 后于 z=1 消失，故没有缺失常数。

H 的全部 roots>2，且 degree 为偶数，给 bar H(2)≤bar H(X_a)≤bar H(−2)。又 H(−2)=A(−1)/[2^(L−4N)g]，对每个 i 使用 (j+i)(L−j+i)≤(L/2+i)²，再对 binom(L,j) 求和，得到源稿 H_max。

由固定 Lagrange basis，P(X_a)=c/Q_a 的全部 coefficient heights 被仅依 M 的常数乘 max_a∏_(b≠a)|Q_b| 控制。把 V 因子的乘积写为 Φ_M(1)^s/V_a^s 后，正好得到所列 V_min⁻s H_max^(h−1) bound。这个高度账本包括全部 embeddings，不是只计算指定实处。

## 5. 完整共同 content 的大 prime 与尾部

p²>L+N 时所有 factorial 的赋值只有一层。写 a=N mod p、b=L mod p、x=j mod p，三个 binomial 的 carry 精确给

δ+2·1_(x+a≥p)+2·1_(b−x+pδ+a≥p)，δ=1_(x>b)。

p≤L 时所有 residues x 都出现。δ=0 下存在 value 0 当且仅当 b≤2(p−a)−2；否则 x=0 给 value 2。δ=1 若给 value 1，必须同时 x≤p−a−1 与 x≥b+a+1，从而 b≤p−2a−2，与没有 value 0 的条件矛盾。因此最低值严格是源稿的 0 或 2。

p>L 时取 j=N，三个 binomial 顶参数均<p，故有 unit coefficient。p>2N 时也不能满足 carry=2 的条件。因此 (Carry) 给的确实是全 j gcd 的赋值。

small primes 的 o(N) 可统一核验：g|binom(L+N,N)²，而其 p 赋值不超过 2 floor(log_p(L+N))。所以 p≤sqrt(L+N) 的总 log 贡献为 O(sqrt(N)log N)=o(N)，并非只知道逐个 fixed-prime 的界。剩余 p≤εN 用 v_p(g)≤2 和 θ(εN) 控制。固定 ε 后，fractional-part 条件仅有有限条边界；再令 ε→0，得到源稿 PNT 积分，threshold 的 −1/p 不影响极限。

## 6. 外层 prime residual 与全原 q 非零

取整数 r≥4、2M|r，p≡−1 mod r，L=p+1、N=(p+1)/r。progression 与 r 互素，Dirichlet 保证无限 primes。充分大 p 满足全部尺寸条件。

Lucas 对 binom(p+1,j) 只留下 j=0,1,p,p+1；另两个 squared binomial 的系数依次给 +(N+1)²、−(N+1)²、−(N+1)²、+(N+1)²。因此 A(z) mod p 的四项公式准确。a_L 为 p-unit，故 gcd g 也为 p-unit。

ζ^p=ζ⁻¹ 使 Q_a≡[(N+1)²/g]V_a。每个 V_a 在这些 sufficiently large primes 上为 unit，故每个 Q_a 和 Norm c 都是 p-unit；整数 inverse P 不引入任何隐藏 p 分母。

完整 B_a 中只有 k=p 的 denominator 会在乘 p² 后留下 residual，且 j 只能是 p 或 p+1。前者 sine index 为 0，后者为 −1，外部负号使最终 residual 为 +a_L/g。所有其他 k 和 filter coefficients 的贡献均已逐项包含。因此

p² mathcal A/c ≡Σ_a q_aν_a/V_a

在每个 𝔭|p 成立，原 ν 权重没有丢失。

## 7. Cotangent 独立性与 prime ideals

直接读取 Yang–Wang–Kanemitsu, *Determinant expression for the class number of an abelian number field*, Kyushu J. Math.77 (2023),237–254，§1。其 primary PDF 明确说明 cotangent independence 的 composite-modulus 范围及 Dedekind/Dirichlet 框架：

https://www.jstage.jst.go.jp/article/kyushujm/77/2/77_237/_pdf/-char/en

本项目所需结论也可独立核：在 primitive unit group 的 odd 部分，cotangent convolution 的 character eigenvalues 为 (2M/π)L(1,χ)，对每个 odd χ 均非零。imprimitive χ 的 L 值仍为其 primitive L 值乘非零 finite Euler factors。因而矩阵可逆，primitive ± 半组 cotangent values 对 Q 线性独立。

把一个假设的 rational cotangent relation 作代数共轭是合法的；若 M 含 4，i 的共轭至多给每一行一个共同非零符号，不影响 determinant。此处没有共轭任何未知 Clausen 数值关系。

ν_a/V_a=cot(πa/M)/(2sinθ₁)，所以原非零 rational q 的 S₀(q) 必非零。排除固定 Norm(S₀(q)) 及固定 q 分母的有限 prime 后，每个 𝔭|p 的 residual 都非零。p≡−1 mod M 在实圆分域完全分裂且不 ramify，故 normalized remainder 的赋值恰为 −2。

因此在原 Ξ_q=0 假设下，本族自己的 mathcal E/c 在指定无限 prime 子列非零。没有借旧族 fallback 或 generic-q 假设。

## 8. 审定边界

已审定完整原 period、无 π² contamination、所有角 Q 非零、固定阶整数 filter、真实共同 content、resultant/全 embedding height 以及原全 q 的内生非零。

尚未证明同一 normalized error 的实处衰减及算术成本给出获胜 balance，也未证明 resultant 与完整 A 的额外 gcd。这里保留的 normalized denominator ideal 是准确表达式，不是其已求出的渐近。

未修改任何 GitHub 内容；源哈希在复核结束时核对。
