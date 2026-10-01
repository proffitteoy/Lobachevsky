# 原四行系统的单 p 分母：精确 Bernoulli 与有限周期表达

2026-10-01。只处理 `ACTUAL_CONVOLUTION_PRIME_PROFILE_ZH.md` §3 留下的层；不改已冻结正文，不扫描有限 gcd，不由实周期零值推任何同余。

**结果。** 对原最小支持 a>1、1≤b<a，完整余项可以精确写成：

1. 固定有理点处、移动指标 p−2 的 Bernoulli 多项式组合
2. 固定 level 的深度1、权2有限多重 zeta 值，带明确的 prime-color map
3. 奇 Dirichlet 字符的 generalized Bernoulli 数组合

这些恒等式保留全部截断和方向系数。它们未把余项变成一个固定代数数的 Frobenius 像。最简单的“反演配对加总和为零”机制对任意实际非零 q 都不能消去完整余项；其它有限多对数关系及无限素数非零性仍未判定。即使证明无限多个素数非零，也不足以确定分母的线性增长率。

## 1. 去重与固定对象

已对照 `PRIMITIVE_OUTER_FIRST_LAYER_ZH.md`、`PRIMITIVE_ENDPOINT_HOMOTOPY_FERMAT_ZH.md`、`EULER_RATIONAL_DIFFERENTIAL_GOOD_PRIME_OBSTRUCTION_ZH.md` 及 Bernoulli/Frobenius 条目的检索结果。

旧 primitive 外层是随辅助阶改变的 chord 多项式之有限域和；endpoint homotopy 曾精确出现 q_p(2)、q_p(3)；Eisenstein 则有固定首项的 p² Frobenius block。下面对象是新 Q-germ 的 Ramanujan 卷积，不能直接继承其中任一非零性或密度结论。新内容是这个具体余项的完整变换，不是“有限域和可能难”的再次命名。

固定 M≥3，整数 q≠0，I={0<a<M/2:(a,M)=1}。为避免最小支持与求和指标混淆，记 a₀=min supp(q)>1。设

    d_k=q_k（k∈I），d_(M−k)=−q_k，
    C_j=Σ_(k|j)k²d_k，
    h_n=−(1/n)Σ_(1≤j<n)c_M(n−j)C_j/j²。

所有活跃 k 均满足 a₀≤k≤M−a₀、(k,M)=1。对 p>M、1≤b<a₀，旧稿已证明 h_b=0，且

    p h_(bp) ≡−R_b(p)/b mod p，
    R_b(p)=Σ_k d_k Σ_(0<m<bp/k)c_M(bp−km)/m²。       (1)

内层全部 m<p，故没有省略任何 p 倍数。特别，R_b(p)≠0 当且仅当 h_(bp) 有真实单 p 分母。

## 2. 不完整调和和的闭式 Bernoulli 公式

Bernoulli 多项式采用 `t e^(xt)/(e^t−1)=ΣB_n(x)t^n/n!`，故 B₁(x)=x−1/2。令 n=p−2；在本题 p≥7，所以 n≥5 为奇数。

展开 Ramanujan 和：

    c_M(v)=Σ_(d|M,d|v)d μ(M/d)。

对每个活跃 k、d|M，定义

    r=r_(d,k,b,p)∈{1,…,d}，r≡bp k⁻¹ mod d，
    e=e_(d,k,b,p)∈{1,…,k−1}，e≡−bp d⁻¹ mod k。    (2)

逆元存在；因为 b<k、p∤k，e 不会等于0。内层相应部分恰是所有 m=r+dj、0<m<bp/k 的和。若项数为 J，第一项未计入的数为

    E=r+dJ=(bp+de)/k。

这在 J=0 时也成立。Faulhaber 恒等式及 Fermat 定理给

    Σ_(0<m<bp/k, m≡r mod d) m⁻²
    ≡ d⁻²/(p−2) [B_(p−2)(e/k)−B_(p−2)(r/d)] mod p。 (3)

证明：把 m⁻² 换成 m^(p−3)，等差求和得到
`d^(p−3)[B_(p−2)(J+r/d)−B_(p−2)(r/d)]/(p−2)`；第一端点模 p 等于 e/k，d^(p−3)≡d⁻²。所有 B_j、j≤p−2 的系数均 p 整，可直接由 Bernoulli 递推及 j+1<p 归纳证明，故端点约化合法。

因此完整余项为

    R_b(p) ≡ 1/(p−2) Σ_k d_k Σ_(d|M) μ(M/d)/d
       ·[B_(p−2)(e_(d,k,b,p)/k)
          −B_(p−2)(r_(d,k,b,p)/d)] mod p。          (4)

取 L=lcm{kd : k活跃，d|M}=M·lcm{k : k活跃}；后一个等号用到了 (k,M)=1。在每个可逆类 p≡v mod L，(4) 的全部有理参数 e/k、r/d 和系数都固定，唯有 Bernoulli 指标 p−2 仍随 p 改变。这里的“固定参数”不是固定有理数的模 p 约化。

对照一手公式：Mattarei–Tauraso, *Congruences for central binomial sums and finite polylogarithms*, [arXiv:1012.1308v6](https://arxiv.org/pdf/1012.1308v6)，§4 印刷页10 的未编号 residue-class 公式，将完整 0<m<p 的 m⁻ˢ 和写成 B_(p−s) 的两个分数端点。上面 (3) 另行证明了本题保留短截断的版本，未冒用其完整区间。

## 3. 消掉截断，但保留固定 level 与 color map

定义完整剩余类和

    Z_(p,N)^c(2)=Σ_(0<n<p, n≡c mod N) n⁻² ∈F_p。

将 0<m<bp/k 分成 b 段 `jp/k<m<(j+1)p/k`，j=0,…,b−1。在第 j 段令 n=km−jp，则0<n<p、m⁻²≡k²n⁻²，条件 d|bp−km 化为

    n≡−jp mod k， n≡(b−j)p mod d。

令 α_(k,d,b) mod kd 是 CRT 解

    α≡0 mod k， α≡b mod d。

得到不含部分区间的精确式

    R_b(p) ≡ Σ_k d_k k² Σ_(d|M)d μ(M/d)
       Σ_(j=0)^(b−1) Z_(p,kd)^[p(α_(k,d,b)−j)](2)。 (5)

所有端点均未落在整数 m 上，因为 1≤j+1≤b<k 且 p∤k；没有丢失边界项。

这正是 Seki 定义的带 color map 的 level-N、权2、深度1有限多重 zeta 值的有限有理线性组合；各 level 可细分到 L。色映射为 `v↦v(α−j) mod kd`。准确一手位置：[Seki, arXiv:2310.06809v3](https://arxiv.org/html/2310.06809v3)，Definition 2.1、Lemma 2.3、Proposition 2.4(i)、Lemma 2.5。Lemma 2.3 使用同类区间代换；这里还保留了 Ramanujan 的第二个同余条件。

若偏好 finite polylogarithm，令 £_(2,p)(z)=Σ_(n=1)^(p−1)z^n/n²。根单位过滤直接给

    Z_(p,N)^c(2)=N⁻¹Σ_(ω^N=1)ω^(−c)£_(2,p)(ω)，    (6)

在包含 N 次根的未分歧剩余域中解释，最终 (5) 仍落在 F_p。出现的 level 含活跃 k 的素因子，通常超出原 M；不能未经证明将其识别为原圆分周期的一个 p-adic 数值。

## 4. 精确的结构性零关系，以及一个全参数限制

两个直接恒等式为

    Z_(p,N)^c(2)=Z_(p,N)^(p−c)(2)，
    Σ_(c mod N)Z_(p,N)^c(2)=0。                    (7)

第一式是 n↦p−n，第二式是 F_p^× 上幂和。因而完整 level1、level2 的权2深度1值确实结构性为零；这部分可合法删除。

将 (5) 提升到统一 level L，定义固定的整数权重函数

    W_b(x)=Σ_k d_k k² Σ_(d|M)d μ(M/d)
              Σ_(j=0)^(b−1)1_(x≡α_(k,d,b)−j mod kd)。

那么

    R_b(p)=Σ_(0<n<p)W_b(p⁻¹n mod L)/n² mod p。     (8)

因此若 W_b(x)+W_b(1−x) 为常数，(7) 就证明 R_b(p)=0 对所有 p>M 成立。这是一个真正的全素数结构证书，而非有限素数观察。

**但对本题任何非零 q、1≤b<a₀，这个证书从不成立。** 取 K=M−a₀ 为最大活跃指数，N=KM，d_K=−q_(a₀)≠0。考察 Z/L 上精确阶 N 的 Fourier 字符 x↦exp(−2πix/N)。一个周期 k d 的项只有在 N|kd 时才有贡献；由于 kd≤KM，且 k<K 时严格小于 KM，唯一贡献来自 k=K、d=M。该项是起点 α、长度 b 的连续 residue block，α≡0 mod K、α≡b mod M。

它在 W_b(x)+W_b(1−x) 的这个 Fourier 系数，除非零常数外为

    sin(πb/N)/sin(π/N) · cos[π(2α−b)/N]。          (9)

第一因子非零。第二因子为零要求 N 偶且 `2α−b≡N/2 mod N`。约化模 M：左边为 b。若 K 偶，右边模 M 为0；若 K 奇，则 M 偶且右边为 M/2。两者都与0<b<a₀<M/2矛盾。故该非平凡 Fourier 系数不为零。

这个结论仅说明“反演关系加完整和为零”的有理 span 不能杀掉实际权重；没有将这些关系宣称为全部 finite-polylog 关系。Bernoulli 奇偶性及乘法公式还给更多全 p 证书：

    B_(p−2)(1−x)=−B_(p−2)(x)，
    Σ_(j=0)^(h−1)B_(p−2)((x+j)/h)
        ≡h²B_(p−2)(x) mod p，p∤h。                (10)

固定 prime class 后，如 (4) 的符号组合可由这些确切恒等式化零，就能证明该整类全部好素数为零。本稿没有证明这组关系完备，也没有找到把所有实际非零 q 统一化零的恒等式。故不能把 (9) 升级为无限素数非零。

## 5. Generalized Bernoulli 表达与一个完全明确的例子

将 (4) 的参数约成 u/f、(u,f)=1。分母 f 分别整除某个活跃 k 或 M。对每个固定 v=p mod L，合并后记其系数为 A_(f,u,v)∈Q。定义

    Â_(f,χ,v)=φ(f)⁻¹Σ_(u∈(Z/f)^×)A_(f,u,v)·conjχ(u)，
    B_(n,χ)=f^(n−1)Σ_(u=1)^f χ(u)B_n(u/f)。

字符正交及 f^(3−p)≡f² 给

    R_b(p) ≡1/(p−2)Σ_(f≥3)f²
             Σ_(χ mod f, χ(−1)=−1)Â_(f,χ,v)B_(p−2,χ)
             mod 𝔭。                             (11)

在包含字符值的数域中先清固定分母并约化；式子整体属于 F_p。偶字符的 generalized Bernoulli 数由奇偶性精确为0。这里没有把 B_(p−2,χ) 未经 Euler 因子、Teichmüller twist 和规范核对就叫作某个固定 L_p(2,χ)。

最小可见例子取 M=5、q₂=1，其余为0，故 a₀=2，b=1。对任意 p≡1 mod30，(4) 只需 d=1,5 和 k=2,3；利用 B_(p−2)(1/2)=0 及反射公式，得到

    R₁(p) ≡ [3B_(p−2)(1/3)−B_(p−2)(2/5)]/5 mod p，
    p h_p ≡[B_(p−2)(2/5)−3B_(p−2)(1/3)]/5 mod p。 (12)

这没有使用任何素数数值。该类中真实单 p 分母的条件正是

    B_(p−2)(2/5)≠3B_(p−2)(1/3) mod p。             (13)

所以已将一个具体剩余问题收缩成两个明确 Bernoulli 值的非零同余。所查一手文献未提供 (13) 的无限性或密度定理；本稿不声称它等价于某个现成著名猜想，也不因对应实 Clausen 值已知非零就断言 (13)。

## 6. 分母率真正需要的命题

在 Seki 的环 `A=(∏_p F_p)/(⊕_p F_p)` 中，令 β_(M,q,b)=(R_b(p) mod p)_p。固定 prime class 也可只在该类取此商。

- β=0 等价于除有限个素数外全为零
- β≠0 等价于无限多个素数非零
- β≠0 本身不给正密度，更不给加权 prime sum 的线性主项

Seki §2.3、Proposition 2.6 及 §5 展示这种非零性需要额外算术输入；没有给任意 level、任意方向的非零性。其对普通 finite MZV 和非 Wieferich 问题的讨论不能直接当作 (13) 的等价性或完整证明。Mattarei–Tauraso §2 的功能方程和 §4 的取值公式也仅提供恒等式，不保证本方向的无限非零。

为了判断原分母率里额外的 ℓ_N 是否实际保留，所需量比 β 更强。对足够大 N，在此前尚未由两层、三层 witness 覆盖的窗口 `N/a₀<p≤N`，有 p>√N。若

    N/(b+1)<p≤N/b，1≤b<a₀，

该素数是否贡献最后一层，恰由

    ε_b(p)=1_{存在1≤j≤b，R_j(p)≠0 mod p}            (14)

决定。有限例外和边界 O(1) 区间只给 o(N)。所以待补的线性成本为

    Σ_(b=1)^(a₀−1)Σ_(N/(b+1)<p≤N/b)ε_b(p)log p。  (15)

若另外证明各类的加权密度

    Σ_(p≤X,p≡v mod L)ε_b(p)log p
        =δ_(b,v)X/φ(L)+o(X)，

才可把 (15)/N 的极限写为

    Σ_(b=1)^(a₀−1)[1/b−1/(b+1)]
       ·φ(L)⁻¹Σ_v δ_(b,v)。                       (16)

取所有 δ=1 会恢复上界中额外的 `1−1/a₀`；这一步目前没有证明。仅有有限检查、普通 PNT、或 β≠0 都不足以令 δ=1。

反过来，若想利用原实关系 `T_q=0` 来删除这一层，就必须新增一个准确的关系传递命题，例如 `T_q=0 ⇒ β_(M,q,b)=0`（并为全系数证书处理例外与高次幂）。上述初等变换和所查文献均未给出这种 Archimedean-to-finite-period 桥梁。它既不能从同一 q 出现于两边推出，也不能由全调节子非退化替代。

本次止于这个明确接口：完整余项已有 named arithmetic 表达；简单结构零机制已精确测试；一般非零或零的无限分布仍是新增算术输入，不能称最后的 ℓ_N 已被证明“不可约”或“自动可删”。
