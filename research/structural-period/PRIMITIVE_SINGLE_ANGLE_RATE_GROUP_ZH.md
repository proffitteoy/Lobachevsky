# 单角完整 signed rate 群：Cramer 解列与同一 trace extension

2026-10-01。独立审定续稿，见 [PRIMITIVE_SINGLE_ANGLE_RATE_GROUP_REVIEW_ZH.md](PRIMITIVE_SINGLE_ANGLE_RATE_GROUP_REVIEW_ZH.md)。依赖本目录已审主稿在 M=2^k≥16 的tensor/Ext定理，以及已审 M8_PROJECTIVE_EXCLUSION 的同接口补充，因此范围为全部 M=2^k≥8。本稿只固定一个角，不覆盖不同角的q组合。

## 0. 结论

对同一原primitive family、同一最终s=R和指定本原角a，每一个完整合并且非零的signed rate群，其normalized moment序列J_λ都具有与主稿相同的cyclic非分裂extension。因此

L J_λ最终为0 ⇒ L(1)=0

对每个C(n) rational finite-shift算子成立。特别任一非零bad群（λ≥1）都不能被保持原period系数的固定阶原域精确filter单独消去。

该结论需要下文完整Cramer列与反射gauge的同一对象证明；不是由单lobe正性、某个局部pole residue或不同真实rates直接推出来。也没有证明任意角都有非零bad群。

## 1. 物理偶Cramer列都是同一圈dual的实际解

用已审 primitive-relative-even 的矩阵E_n，大小N=r+1，行i对应u区间(b_i,b_(i+1))。其determinant D_n^+非零，且

E_(n+1)=E_n A_+(n)。

令e_i是常数coordinate列，定义

c_i(n)=E_n^−1 e_i，P_(i,n)(X)=Σ_(k=0)^r c_(k,i)(n)X^(2k)。

于是各c_i都满足c_i(n+1)=B(n)c_i(n)，并且每个c_i(n)非零。原S_n的完整系数列是

s(n)=Σ_i ℓ_i^+ c_i(n)，

其中ℓ_i^+固定，与n无关。

对原triangle的每个完整 chord lobe B，使用主稿(2.0)同一个泛函V_(B,n)，置

J_(B,i)(n)=V_(B,n)(P_(i,n))，
F_(B,i)(n)=I^B(n)⊗c_i(n)。 (1.1)

所有P_(i,n)都是偶polynomial，degree≤R；B作用后的degree也≤R。因此已审polynomial increment的degree-compatible条件对每个完整列都成立，而不只是对原Σ_iℓ_i c_i成立。沿该lobe的IBP边界如主稿严格为0，故

F_(B,i)(n+1)=Q(n)F_(B,i)(n)，
J_(B,i)(n+1)−J_(B,i)(n)=η(n)F_(B,i)(n)。 (1.2)

这里Q和η与主稿完全相同；不依赖i或B。改变i只选另一个圈dual solution，改变B只选ordinary的另一个周期row。

## 2. rate群确实由这些完整解列组成

Cramer逐行积分给 D_n^+ J_(B,i)一个固定signed多积分：圈变量遍历除第i行以外的全部偶区间，triangle变量遍历B及原径向区间。此处ρ是相对弦边界的径向坐标：ρ=r_phys/R_θ(φ(v))∈[0,1]，并非physical半径本身。由H_a(v)=R_θ(φ(v))^(2d)W(2cosφ(v))，有r_phys^(2d)W=ρ^(2d)H_a(v)。因此其phase为

ρ^(2d) H_a(v) ∏_(j≠i) Ŵ(u_j)。

不展开为孤立Vandermonde单项式，而保留其整个cofactor vector。记偶圈各峰为M_i（中央峰位于u=0，按其真实边界权处理），P_+=∏_iM_i；该块唯一正phase端点为

E_(B,i)^+=P_+ G_(a,B)/M_i。

所以normalized候选rate为λ_(B,i)=G_(a,B)/M_i。对一个固定λ，完整偶模型群正是

J_λ(n)=Σ_(λ_(B,i)=λ) ℓ_i^+ J_(B,i)(n)。 (2.1)

这是固定有限集合，不含n-dependent cutoff或degree改变。定义对应

F_λ(n)=Σ_(λ_(B,i)=λ) ℓ_i^+ F_(B,i)(n)。

(1.2)线性相加即得同一状态方程

F_λ(n+1)=Q(n)F_λ(n)，ΔJ_λ=ηF_λ。 (2.2)

必须检查它与旧完整X模型的signed群相同。已审 primitive-relative-even §3 给

D_n=2^(−r)D_n^-D_n^+，N_n=D_nJ_n=2^(−r)D_n^-N_n^+。

奇determinant的positive Mellin density只有一个正端点P_-；其与偶群作multiplicative convolution，使完整端点E=P_-E^+，rate保持E/P=E^+/P_+。已审紧支撑moment唯一性与不同端点的解析群唯一性证明此等式逐完整同端点群成立。除以D_n后，normalized完整群因此恰为(2.1)，而不是仅总和相同。

这也自动把原X-model中镜像缺省行合并成物理偶列。不能把一个仍含odd cofactor的孤立full行直接代入本稿。

## 3. 非零群的forcing不可能全零

已审signed-saddle定理对完整同rate群给：该群或者所有tail恒零，或者

J_λ(n)∼C λ^n n^(−1−k)，C≠0，k≥0。

共同π及代数尺度已吸入非零C，此处只使用其有限幂和非零性，不改变normalize。

若λ<1，非零群趋0而不恒零；若λ=1，同样因n^(−1−k)趋0；若λ>1，它不能是常数。因此每一个非零完整rate群都不是最终常数。由(2.2)，若F_λ最终为0，则J_λ最终为常数，矛盾。

所以非零群必有F_λ≠0。这里没有把每个term非零自动升级成sum非零；完整signed抵消先由已审群判零定理处理。

## 4. 同一simple tensor和非分裂Ext的传递

主稿证明M=A_a⊗C_+^∨简单。实际F_λ是它到Seq(C)的非零morphism，第3节保证非零，因此kernel为0。

将同一个抽象extension

0→M→E→1→0，S j=j+ηF

送到(F_λ,J_λ)，kernel与M的交为0。如果kernel非零，则它映到1给section，违反主稿同一C(n)非分裂证明。因此增广求值仍忠实。又η≠0且M简单，j生成整个E。

任一L消去J_λ的tail便消去抽象j，投影到quotient1给L(1)=0。因此此群的所有rational finite-shift annihilators都杀掉normalized period通道，不只是某个非最小候选operator失败。

对原未normalized numerator，已审τ_+、τ_-的有理比率作Ore gauge将同一结论转为“annihilator也杀掉相应τ target”。这不需选取不在原K的determinant平方根；常数尺度消去。

## 5. 精确边界与下一步

结论首先在C(n)成立，所以特别限制K(n)原域filters；不存在靠有限常数扩域得到的隐藏分离。它不改善原完整finite-place格，也没有给最终误差一个新的非零证明或衰减率。

这里固定单角a，同一η和ordinary模是核心。不同角q组合对应不同ordinary模与不同η_a；即使各factor各自GL_R，也不能把同尺寸的joint群当作direct product。必须进一步排除其projective等价、rank1 twists和实际方向上的扩张抵消，才可升级到所有q。

本稿也没有声称原J一定有λ≥1的非零群。若它本来全部λ<1，无需消坏群；但既有全部embeddings及有限处净量仍须验算。主猜想继续未证。
