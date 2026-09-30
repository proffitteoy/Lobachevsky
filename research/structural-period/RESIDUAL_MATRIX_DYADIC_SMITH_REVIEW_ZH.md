# 完整 dyadic 矩阵与 determinant 赋值的独立严审

相关：[求和后2部](RESIDUAL_SUM_DYADIC_ZH.md)、[G₂同对象识别](RESIDUAL_G2_IDENTIFICATION_ZH.md)、[完整dyadic矩阵](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)、[大素数真实tail](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)、[真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)。各稿有对应独立审定。

2026-09-30。审定 [RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)，初始 SHA256：6570b7ce837f4734a8816ea8420e99f366e92ea802c0855e4c5e5a550066cdb6。全文通过。N≥2B且N偶、1≤S≤B的条件均保留；真实G的精确determinant赋值另需正文阈值(0.2)。结果封顶同一对象的完整2部，不控制odd primes的最终求和消去。

## 1. 同一个 A 与全部 factorial 常数

原tail列递推消去的多项式degree<2B，故连续行N+a≥2B给(1.1)。去列符号后的矩阵就是正Pascal–Cauchy矩阵，未改minor。

其Cauchy numerator为2^(2K)V(I)F_S，K=S(S−1)/2；Pascal numerator给另一V(I)及连续行阶乘。令ω=Π/∏_(j≤S)(2(i+j)+1)，把每列i!(U−i)!改写为U!/binom(U,i)，Cauchy–Binet遂给(1.3)的每一个常数。

Krawtchouk生成函数直接给正交范数h_k=2^Ubinom(U,k)，最高系数(−2)^k/k!。基变换det平方为2^(2K)/F_S²，所以H^ω转换恰为正文式。再用∏binom(U,k)=(U!)^S/[F_S∏(N+a)!]，最后余因子确为2^(SU)F_S²detC，没有遗漏任何行阶乘或2幂。

## 2. 乘法矩阵与 principal block

生成函数求导给2iK_k=UK_k−(k+1)K_(k+1)−(U−k+1)K_(k−1)。在U+1个离散节点上K_(U+1)为零函数，故该有限矩阵J表示真实乘法，不是无依据截断无限Jacobi矩阵。

Ω(J)的第l列给Ω·K_l的展开。与K_k取原二项式内积，只留下h_kΩ(J)_(k,l)，所以前S行列的加权Gram确为diag(h_k)C；高阶基项被正交性消除，没有遗漏边界耦合。

模2逐列检查：U偶时偶列映入奇行、奇列为零，故所有principal压缩也平方为零；U奇时按(0,1),(2,3),…成完整2×2全1块，完整J平方为零，但任意压缩未必如此。正文没有犯后一错误。

Ω有2B−S个odd常数线性因子，故Ω(J)≡I+(S mod2)J。S偶时C=I；S奇且N偶时U偶，可用前一种压缩平方零情形。因此detC为2单位。若N奇且S奇，最后截到半个块，结论确会失败，不能删掉该奇偶前提。

这证明v₂detA=SU+2v₂F_S=SN+C_S。

## 3. 有真正基结构的 inverse 界

Q_k的普通i^l系数含2^l，falling系数也含2^l。因此binomial和除以2^n后为整数系数多项式M_k(n)，不只是某些整数点的整数值。

去列符号/前向差分、提出行2^(N+a)及列(−2)^kk!后得到M。显式行列因子总赋值SN+2K+v₂F_S，结合detA准确式，得v₂detM=v₂F_S。

整数行差分L使第r行变成Δ^rM_k(N)，每项被r!整除：对(N+u)^l展开后用Δ^ru^j(0)=r!S(j,r)即可。故LM=D_fact H，H整数且detH为奇数，从而H∈GL_S(Z₂)。这同时展示M在Z₂上的真实Smith等价，inverse损失至多max_rv₂(r!)=v₂((S−1)!)；没有用v₂detM的二次规模粗界代替条件数。

## 4. 把 R(G₂) 送入同一基

已审SUM在G₂处的factorial加强适用于每个相同列差分后的多项式Q_k，故R(G₂)对应项含2^(n−1+v₂(n!))·2^kk!。除同一行列因子后E₀每项至少v₂(N!)−1。

再经L整数行差分、除r!和H⁻¹，得到V=M⁻¹E₀所有条目至少λ=v₂(N!)−1−v₂((S−1)!)。这是完整算子界。

为明确坐标，若列变换为T、列对角为D_c，则AT=D_rMD_c，R(G₂)T=D_rE₀D_c。于是A⁻¹R(G₂)与V相似（相似矩阵为TD_c⁻¹），而非声称它们在原坐标逐entry相等。因此det(δI+A⁻¹R(G₂))=det(δI+V)准确成立；该相似足以完成determinant论证。

## 5. 精确总和赋值

δ=G−G₂≠0由已审识别及已知G₂无理性保证。λ>v₂δ时，δ⁻¹V∈2Mat_S(Z₂)，故det(I+δ⁻¹V)为单位；于是v₂detR=v₂detA+Sv₂δ。乘q^S后κ=v₂(a−qG₂)，得到正文(0.3)。这里A为完整矩阵，不是因只有一个period参数就宣称秩1。

N=2B、S≤B/20时λ≥2B−S−O(logB)→∞，所以固定a/q只影响阈值与Sκ的线性量，不影响二次量。该结论真正控制最终求和后的2部，已超出termwise gcd或单tail极限。

## 6. 去重与尚缺内容

旧primitive scalar已剥v₂(F_D)+C_S；新的精确det内容是C_S+2BS+Sκ，故新增二次收益只有2BSlog2。SUM的普适E内容是该完整式的下界，不能再叠加一次。

odd真实termwise下界仍为已审L；固定q的Slogq和Sκlog2均O(B)。因而同一整数使用2处真实总和内容、odd处真实termwise gcd后，liminf log|Z|/B²≥L−log2/10>0.1325。用已审L>0.20184182725和log2<0.693148已给严格下界>0.132527。

结果不界定odd primes中v_p(总和)−min_Iv_p(项)，没有否定全部可能的odd消去或另一构造，也不证明实Catalan无理性。全文范围准确，通过并可冻结。

最终读回：正文仅更新审定状态及审稿引用，最终 SHA256：3fbb39a66659e51d58dfa0f4e29b9f2797e212f2dbce2cf0e936c3161af68689。数学未变，全文通过并冻结。
