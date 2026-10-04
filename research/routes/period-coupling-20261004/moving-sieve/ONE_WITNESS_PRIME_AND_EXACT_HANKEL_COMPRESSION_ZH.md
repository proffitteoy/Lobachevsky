# 保留一个见证素数：完整分母再降阶，以及不丢信息的精确 Hankel 压缩

2026-10-03。新的 moving family，不覆盖前稿。构造保留原 period 测试和严格非零辅助数，完整分母降至 O(NlogN)。其 q-Hankel 在显式归一化后还能压成 O(√N) 阶同一 determinant。尚未得到原关系带来的额外 archimedean 小量。

## 1. 全筛但保留一个 p

取 p∤6B、N=6p²、Z=2p²、a=3p²、s=a+1。筛集改为

S={所有素数 ℓ≤Z，ℓ≠p}。

对每个字符 χ，定义有限 Euler operator 与其 target 系数

Eχ=∏_{ℓ∈S}(1−χ(ℓ)ℓ⁻²Tℓ)，
Aχ=∏_{ℓ∈S}(1−χ(ℓ)ℓ⁻²)。

χ(ℓ)=0 时对应 factor 为1，故导子素数2、3不造成例外。取 D>Z 的最小2幂，c_N=A₃−A₄，并令

h_N^one=E₄g₄(q³)−κE₃g₃(q⁴)+c_Ng₄(q^{3D})，
H_N^one=Fh_N^one。                                         (1)

两个 source 的 target period 总系数均为 A₃。因此 h_N^one(1)=A₃(G−κL)/2。原关系下，每个有限 N 仍由共同有限 level 的 Bol 桥给指定 target 全阶全纯。

(1) 不要求真的展开指数多个 divisors。精确 integrator 形式只是保留 (m,∏S)=1 的 m；对前 N coefficients，m≤Z，所以仅可能 m=1,p,p²。延迟项不进入该窗口。因此

h_N^one(q)≡ q³/(1+q³)−κq⁴/(1+q⁴)
 +p⁻²[χ₄(p)q^{3p}/(1+q^{3p})−κχ₃(p)q^{4p}/(1+q^{4p})]
 +p⁻⁴[q^{3p²}/(1+q^{3p²})−κq^{4p²}/(1+q^{4p²})]
                                      mod q^{N+1}。        (2)

这里 p³>Z；两个字符在 p² 处均为1。

## 2. 实际 x-Hankel 的完整 O(NlogN) 算术费用

由(2)，前N coefficients仅需 Bp⁴ 清除；F和q(x)整数可逆，故

Bp⁴[xⁿ]H_N^one∈O_K，0≤n≤N。

p⁴首个modp非零位置仍为a，系数1，所以

Δ_N^x=det([x^{i+j}]H_N^one)_{0≤i,j≤a}≠0，
v_𝔭(Δ_N^x)=−4s，所有𝔭|p。

完整代数整数是 (Bp⁴)^sΔ_N^x，清分母范数费用严格为

2s(logB+4logp)=2NlogN+O_B(N)。                             (3)

这是对具体最终辅助数的上界；不含未计的 source 系数、分裂素理想或 unknown numerator。c_N 的全局高度在本窗口以外，若需要更多 jets 必须重算。

全部嵌入固定 q-disk 范数仍统一：两个 integrator 受限和均由 Σm⁻² 绝对控制，Aχ及c_N由 ∏ℓ(1+ℓ⁻²) 控制。

## 3. q-Hankel 的最高层是显式可逆三角矩阵

另取同一前缀在 q 坐标的实际辅助数

Δ_N^q=det([q^{i+j}]h_N^one)_{0≤i,j≤a}。

它具有相同非零性和分母界。令 J 为行反转矩阵，S 为 s×s 上移矩阵（S_{i,i+1}=1）。把每行乘p⁴后，(2)的 m=p² 层只有：

index a 处 E 系数1，index2a处 E 系数−1，index4p²处 C 系数−κ。

其矩阵 A_high 于是严格满足

U:=J A_high=I−κS^{p²}−S^{3p²}，detU=1，
U⁻¹=I+κS^{p²}+κ²S^{2p²}+(κ³+1)S^{3p²}。                (4)

后一个恒等式使用 S^{3p²+1}=0。任一实嵌入下 ||U⁻¹||₂≤1+|σκ|+|σκ|²+|σκ|³+1，与p无关。

余下 m=1,p 层的矩阵记 L。其系数属于 Z[κ]，每项含p²因子；operator norm至多 O_κ(p⁶)。

## 4. 低秩因子的整构造与精确 determinant lemma

L 来自一个 rational generating function，其共同分母可取

D_low(q)=(1+q³)(1+q⁴)(1+q^{3p})(1+q^{4p})，degree d=7p+7。

分母常数项1、系数整且不含κ。设 r=d+1=7p+8。取 L 的前r行组成 W，并令 V 的前r行为 I_r；从第r行起，用 D_low 的整递推生成 V。由于 rational numerator 次数≤d，递推从 coefficient index d+1 开始成立，故全部 Hankel 行严格满足

L=VW，V∈Mat_{s×r}(Z)，W∈Mat_{r×s}(Z[κ])，degκW≤1。       (5)

若小p使r≥s，可直接保留原s阶；下述渐近取p充分大，r<s。

由(4)–(5)和 Sylvester determinant identity，

α_N:=p^{4s}Δ_N^q
 =detJ · det(I_r+W U⁻¹ J V)。                              (6)

这没有丢弃任何行、period-sensitive entry 或 determinant 因子。两边是完全同一个代数数。右边矩阵大小O(p)=O(√N)，条目是κ的至多四次整系数多项式，所以

α_N∈Z[κ]，degκ α_N≤4r，
α_N≡detJ mod p²Z[κ]。                                     (7)

特别是如果 Bκ∈O_K，那么

J_N=B^{4r}α_N∈O_K\{0}                                    (8)

已是一个明确的完整代数整数；B 的指数只需O(p)，不用误付原s=O(p²)次。

## 5. 归一化后全部嵌入的真实大小

rank L≤r，||U⁻¹JL||≤C_κp⁶。非零奇异值最多r个，或直接用 determinant lemma，得到

log|σ(α_N)|≤r log(1+C_{σκ}p⁶)=O_κ(p logp)。                (9)

乘(8)的B^{4r}只增加O_κ(p)。等价地，未经归一化的 q-Hankel满足

log|σΔ_N^q|≤−4slogp+O_κ(p logp)
 =−NlogN+O_κ(N)。                                         (10)

这比前稿的 −(1/4+o(1))NlogN 更强，而且其主项与(3)的两嵌入清分母费用完全匹配。匹配并不意味着矛盾：实际整数 J_N 目前只有 exp(O(p logp)) 的上界，没有证明它趋0。

## 6. period 信息没有被假称为“已经可见”

(2) 的前缀可以独立于任何 period 关系写出；当p→∞时，固定 q-disk 上其低频极限是 m=1 的两个 rational Lambert terms。原关系仍通过(1)的高阶 sources 控制 target continuation，而不是被编码成已知的低阶 coefficient identity。

因此(6)是严格算术压缩，尚不是原 period 关系的判据。必须再证明同一实际整数 J_N 或 x-Hankel Δ_N^x 在关系假设下获得足够负的全嵌入估计，才能推进到矛盾。没有把归一化 p^{4s} 免费丢掉：它的 archimedean费用在(10)中逐项抵消。

本构造保留的正向机会是：一个原本 N/2 阶的真实非零辅助数，已被精确改写为 O(√N) 阶整数多项式 determinant；其全嵌入剩余高度和 κ 次数都只有 O(√N logN)、O(√N)。任何进一步的特殊源抵消，现在可针对这个明确小矩阵证明，而不必猜未知 whole-germ denominator。
