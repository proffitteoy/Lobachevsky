# Kawashima v1：形式判据的原式核对与可直接使用的更正版

2026-10-01。只核形式 Rodrigues 判据，不认证全文其它估计，也不讨论原 Lobachevsky 猜想的真假。下述是具体公式之间的下标不一致及直接 Weyl 计算的修复，不是对整篇论文的否定。

## 1. 固定版本与位置

Makoto Kawashima, *Linear independence of periods related to polylogarithms*, arXiv:2605.17756v1，18 May 2026。

- [PDF 固定版本](https://arxiv.org/pdf/2605.17756v1)：印刷页10的 Definition 5.8、Lemma 5.9、Lemma 5.10；印刷页12的 Proposition 6.1、Lemma 6.2；印刷页13的 Lemma 6.2 证明末尾及 Proposition 6.1 证明
- [Definition 5.8 HTML](https://arxiv.org/html/2605.17756v1#S5.Thmtheorem8)
- [Lemma 5.9 HTML](https://arxiv.org/html/2605.17756v1#S5.Thmtheorem9)
- [Lemma 5.10 HTML](https://arxiv.org/html/2605.17756v1#S5.Thmtheorem10)
- [Proposition 6.1 HTML](https://arxiv.org/html/2605.17756v1#S6.Thmtheorem1)
- [Lemma 6.2 HTML](https://arxiv.org/html/2605.17756v1#S6.Thmtheorem2)

本地已保留原 PDF、原 HTML、pdftotext 文本，以及 PDF 第10、13页渲染图。已实际查看渲染图；以下不一致同时存在于 PDF 与 HTML，并非单独的 HTML 抽取问题。PDF SHA-256：

`4b32b848140daecf0127e25bd1d224f01e54b8df510abf80755d2a540c253105`

HTML SHA-256：

`f85e0dc91cb71acdadfbb0f1be26c27bd4859060c46849638db01fe4f7a6c594`

## 2. (P) 的下标由 Weyl 作用唯一确定

采用原文记号

    L=Σ_(j=0)^r (−1)^j a_j(z)∂_z^j，a_r≠0，
    a_j(z)=Σ_i a_(i,j)z^i，m_j=deg a_j，
    d=max_j(m_j−j)≥1。

形式伴随严格为

    L*=Σ_j ∂_t^j a_j(t)。

于是对 k≥0，直接得到

    L*(t^k)=Σ_(j,i) a_(i,j)(k+i−j+1)_j t^(k+i−j)。       (1)

因此 t^(k+d) 的系数是

    A_L(k)=Σ_(m_j−j=d) a_(m_j,j)(k+d+1)_j。             (2)

这里 `(x)_j` 是长度为 j 的上升阶乘。原文 Definition 5.8 把这个长度印为 `m_j`；Lemma 5.9 中精确的双重和仍使用正确的 j，但下一行最高次项又印成 m_j。Lemma 5.10 的递推分母延续了这个不一致。

本项目使用的条件明确限定为

    (P_deg)：对所有 k≥0，A_L(k)≠0，                    (3)

等价地，对所有非零 P∈K[t]，

    deg(L*P)=deg P+d。                                 (4)

不把印出的 m_j 版本逐字作为假设。

### 一个同时排除隐含“本原规范”疑问的检验

取 K=Q，

    L=−(z²+1)∂_z−2z=−∂_z∘(z²+1)。                 (5)

这是阶1非零多项式系数算子，a_1=z²+1 单首、a_0=−2z，系数 gcd 为1，d=1，完全满足 Definition 5.1/5.8 明写的基本条件。没有使用零首系数或多余公因子。

印出的 m_j 表达式给

    −2(k+2)_1+(k+2)_2=(k+2)(k+1)≠0，k≥0。

但实际 L*=(t²+1)∂_t，所以 L*(1)=0；并且

    V₁(L)=span_Q{z/(z²+1), 1/(z²+1)}，dim_Q V₁(L)=2。  (6)

验证(6)：写 f∈z⁻¹Q[[z⁻¹]]。`Lf=−((z²+1)f)'` 为多项式，当且仅当 `(z²+1)f` 无负次项；它在无穷远最多一次，故为 Az+B。反向也直接成立。

正确的(2)则给 A_L(k)=−2+(k+2)=k，在 k=0 正确地拒绝这个算子。因此该例定位的是一个确切下标错误，不能据原印刷条件直接引用 Lemma 5.10。原文没有另行要求 V₁(L) 的基与1在 K(z) 上独立；那个要求到 Proposition 6.1 才出现，不能补进 Lemma 5.10 以排除本例。

## 3. 更正后的 Lemma 5.10 可独立证明

若 f=Σ_(k≥0)c_k z^(−k−1)，`Lf` 的 z^(−k−1) 系数，是

    A_L(k)c_(k+d) + 只涉及 c_0,…,c_(k+d−1) 的线性式。

在(3)下，这给从任意前 d 项唯一延伸的递推。因此

    J_d:V₁(L)→K^d，f↦(c_0,…,c_(d−1))

是同构，特别 dim V₁(L)=d。

此外，令 φ_f(t^k)=c_k。形式伴随恒等式给 `L*K[t]⊆∩_(f∈V₁(L))ker φ_f`。由(4)可逐次消去任何多项式的最高项，余下次数<d；而 J_d 的满射性说明，次数<d的非零多项式不可能被全部 φ_f 杀掉。故

    L*K[t]=∩_(f∈V₁(L))ker φ_f。                       (7)

这些论证不需要任何特殊值非零性。

## 4. Lemma 6.2 的最高系数公式

原文已给 `deg P_(n,ℓ)=dn+ℓ`。所以用于常数行列式的最后一列 P_(n,d) 的次数是 d(n+1)，不是 dn。

印刷页13证明末尾把提取最高系数写成 `(dn)!⁻¹∂^(dn)P_(n,d)`；该式一般还是次数 d 的多项式。正确的最高系数提取必须是

    lc(P_(n,d))=[z^(d(n+1))]P_(n,d)
       =1/[d(n+1)]! · ∂_z^[d(n+1)]P_(n,d)。           (8)

只需用(8)替换，`Δ_n=c_n Θ_n` 中的 c_n 就确为非零常数。若严格采用原文显示矩阵中行、列的顺序，先将 Q 行减去 f_jP，再把 d 条余项行取负，最后沿末列展开，两个 (−1)^d 因子抵消，得到 `Δ_n=lc(P_(n,d))Θ_n`。非零性论证不依赖这个符号。

## 5. 本项目实际使用的充分命题及证明

假设：

1. L∈K[z,∂] 满足(P_deg)，权阶 d≥1
2. f_1,…,f_d 是完整 V₁(L) 的 K 基，且 1,f_1,…,f_d 在 K(z) 上独立
3. 对每个 n≥1，都给出 R_n∈I_n(L)，权阶精确为 dn，且满足(P_deg)

定义 `P_(n,ℓ)=R_n*(t^ℓ)|_(t=z)`、`Q_(n,j,ℓ)=φ_(f_j)((P_(n,ℓ)(z)−P_(n,ℓ)(t))/(z−t))`，0≤ℓ≤d。

则全部余项阶≥n+1；各 P 的次数精确为 dn+ℓ。用余项行替换 Q 行后，行列式在无穷远无极点，故它是常数。

再证非零：函数域独立性给 dim V_n(L)=dn。因为 `V_n(L)⊆V₁(R_n)`，且后者由(P_deg)也有维数 dn，两者相等。应用(7)，共同 moment kernel 恰为 R_n*K[t]。若 Θ_n=0，则存在非零 A(t)、deg A≤d−1，使 R_n*A 同时满足权 n 和第 n 层的全部 moment 消去，即属于 R_(n+1)*K[t]。但

    deg(R_n*A)≤dn+d−1，
    deg(R_(n+1)*B)≥d(n+1)（B≠0），

矛盾。因此 Θ_n≠0，再用(8)得到 Δ_n∈K×。

这就是后续有理增广构造使用的精确版本。单独知道三个目标函数加1的 rank 4，或只知道 I_n(L) 非零，都不满足上述三个条件。
