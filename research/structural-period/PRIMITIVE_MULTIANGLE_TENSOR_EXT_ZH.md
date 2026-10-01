# 全多角与完整 rate 群：条件性 joint tensor / trace Ext 接口

2026-10-01。独立审定续稿，见 [PRIMITIVE_MULTIANGLE_TENSOR_EXT_REVIEW_ZH.md](PRIMITIVE_MULTIANGLE_TENSOR_EXT_REVIEW_ZH.md)。本稿依赖同目录已通过独立审定的 PRIMITIVE_PROJECTIVE_SEPARATION_ZH.md 全多角projective排除；其它输入按§0逐项列明，与已审单角对象保持一致。

## 0. 对象、范围与结果

固定M=2^k≥8，R=M/4，N=R/2+1，所有本原上半角a组成集合A。原ordinary模记A_a，rank R；同一圈偶模记C，rank N。所有矩阵保留原K(n)对象，一致左模规范为ordinary C_a^T、circle A_+^T、dual B=A_+^−1。

前置输入为：

- 已审圈和ordinary C(n) PV群分别为GL_N、GL_R
- PROJECTIVE_SEPARATION排不同a,b的A_b≅A_a⊗L或A_a^∨⊗L
- M8 ordinary/circle的projective排除已另审；M≥16则两rank不同
- 已审实际s_n最终为R、polynomial increment η_a和整数轨道Ext非分裂
- 已审完整signed-saddle asymptotic、物理偶反射逐rate群对应

**目标定理。** 任一非零固定权向量w=(w_a)，均有：

1. 活跃角的ordinary×circle-dual实际状态列同时忠实
2. 原J_w=Σw_aJ_a的trace extension在实际tail上仍非分裂，cyclic维数为1+|supp w|RN
3. 每个候选rate λ=G_(a,B)/M_i（a∈supp w）的完整群都非零；真实最大指数正是这些候选数的最大值，只可能发生有限n幂的首阶抵消
4. 任何固定阶C(n)精确算子若消去其中任一个完整rate群，就同时杀掉constant通道：L(1)=0。因此原K(n)的保持period精确过滤也不可能消去一个非零bad群

这里只涉及这一同一primitive辅助族。它不证明原n=0的Λ值线性无关，也没有把真实实率与完整finite-place净量混为一谈。

## 1. 多因子Goursat必须排真正global rank1 twists

取全部A_a及C的共同PV群G，嵌入相应GL乘积且投影满。其derived Lie algebra是各sl factor的subdirect product。

先看两个相同rank R的ordinary factors。如果其Lie投影不是全sl_R⊕sl_R，Goursat给一个automorphism的graph。sl_R的automorphism是inner或transpose-inverse型（R=2时后一型已inner）。常数换基后，connected derived subgroup就是对应的SL_R graph。

整个G正规化这一connected derived image，而不是只考虑identity component。因此其两个GL矩阵对每个g∈G满足

B=χ(g)A，或 B=χ(g)A^(−T)。

理由是将两者的共轭作用限制到全部sl_R，差只在标准表示的scalar centralizer。χ由矩阵entries给出代数character，乘法相容，定义在整个G上。Tannakian对应使它成为真正C(n)上的rank1对象L，遂迫A_b≅A_a⊗L或A_a^∨⊗L。前置projective定理排除了这两种可能。

M≥16时，sl_R与sl_N尺寸不同，不可能有graph；M8两个尺寸都是2，但已审M8 projective invariant排除了ordinary/circle间的rank1 twist。故任何两不同factors的Lie投影都满乘积。

对有限多个简单Lie factors，pairwise没有graph就迫完整direct product。可归纳证明：投影到前h−1个factors已满；加入第h个，Goursat的唯一非全可能是前h−1个simple factors中某一个与第h个有共同simple quotient，产生已被排除的pair graph。

所以G包含

(∏_(a∈A) SL_R,a) × SL_N,circle。 (1.1)

非连通central relations不影响此结论，也没有假设同rank GL自动独立。

## 2. 各tensor是互不相同的simple模

记M_a=A_a⊗C^∨。在(1.1)下，它是SL_R,a与SL_N的标准external tensor，故不可约；所有其它ordinary factors在它上面平凡。

若a≠b，SL_R,a在M_a上非平凡、在M_b上平凡，故M_a与M_b不同构。于是任一活跃集合S⊂A的

D_S=⊕_(a∈S)M_a

是multiplicity-free semisimple差分模，每个submodule都为某些完整M_a之和。

## 3. 原完整周期列的同时求值忠实

原完整triangle ordinary列I_a(n)取B=[0,1]，圈系数列s(n)=E_n^−1ℓ^+相同。实际F_a=I_a⊗s满足同一Q_a=C_a^T⊗B。I_a,0(n)>0且s(n)≠0，使每个M_a→Seq(C)非零，因simple而忠实。

把这些morphisms合成D_S→Seq(C)，即formal直和的各basis映到相应实际数列。其kernel是D_S的submodule，只可能由完整M_a组成；它不包含任一M_a，因为每个restricted morphism非零。因此总kernel为0。

这里的同时忠实性来自(1.1)和multiplicity-free结构，不是由每个factor各自忠实直接推出不同角之间独立。

## 4. 任意固定权向量的真实trace extension

令S=supp w，w_a为非零常数（原应用可取K中的代数数）。原J_w=Σ_(a∈S)w_aJ_a满足

ΔJ_w=Σ_(a∈S)w_aη_a F_a。

建立exact sequence

0→D_S→E_w→1→0，S j=j+Σ_a w_aη_a F_a。 (4.1)

它在C(n)上不分裂。若有rational section，按direct-sum components分解会给每个a

u_a(n+1)Q_a(n)−u_a(n)=w_aη_a(n)。

除以非零constant w_a，便违反已审单角integer-pole非分裂。所有matrix与cocycle的实际同一性保留，没有把一角的pole residue与另一角相加后擅自消掉。

由§3，实际求值E_w→Seq(C)的kernel与D_S交为0。非零kernel将映到1并提供section，所以kernel必须0。又j的差分(S−1)j在每个M_a都有非零component；multiplicity-free simplicity迫其cyclic闭包含全部D_S，故j生成整个E_w。

因此原实际J_w的最小cyclic模维数为1+|S|RN；任何L J_w最终为0都满足L(1)=0。

对原Clausen方向Σq_a Cl₂(θ_a)，取w_a=q_a sinθ_a。M是4的倍数，所以sinθ_a∈K，此为同一原域加权。未知period关系若在指定embedding成立，也不能共轭成其它embedding关系；本稿没有执行该非法步骤。

## 5. 每个同角候选rate群的forcing确实非零

这一节补上此前单角rate稿先要求“完整群非零”的条件。

固定a。g_a有R+1个simple实根，全部R个相邻有界区间记B₁,…,B_R，按实线顺序排列。不仅原triangle内的lobes，暂把其它bounded lobes也用于证明一个矩阵可逆。

对n≥0，定义R×R ordinary moment矩阵

O_a(n)(b,j)=∫_(B_b) H_a(v)^n v^j dv，0≤j≤R−1。

逐行积分determinant等于

∫_(B₁×⋯×B_R) [∏_b H_a(v_b)^n] ∏_(b<c)(v_c−v_b) dv₁⋯dv_R>0。

这是有序disjoint区间上正Vandermonde积分，所以O_a(n)对每个n都可逆，不需要猜测其数值rank。

圈的N列c_i(n)=E_n^−1e_i也是basis。因此RN个tensor列

I_(a,B_b)(n)⊗c_i(n)，1≤b≤R，0≤i<N

对每个n组成basis；可视为两个可逆矩阵的Kronecker product。

原physical triangle lobes只是其中一个子集。对固定λ，选出满足G_(a,B)/M_i=λ的所有distinct pairs，定义

F_(a,λ)=Σ_pairs ℓ_i^+ I_(a,B)⊗c_i。

只要这个候选集合非空，它就是basis子集的固定非零系数线性组合（ℓ_i^+>0），所以每个n上F_(a,λ)(n)≠0。

对应J_(a,λ)正是已审single-angle rate稿的完整cofactor群，满足ΔJ_(a,λ)=η_aF_(a,λ)。simple M_a使此非零solution的求值忠实；η_a非零，故ΔJ_(a,λ)不是最终零，J_(a,λ)也不可能恒零或常数。

这排除的是完整同rate群的全阶消失，不排除其头几个Laplace系数相消。没有把任意signed积分仅凭一个非零polynomial就判非零。

## 6. 多角同rate群无全阶抵消，真实指数成为显式最大值

对w≠0和固定候选λ，活跃角集合为

S_λ={a∈supp w: 存在physical B,i使G_(a,B)/M_i=λ}。

每个a∈S_λ的F_(a,λ)由§5非零，满足Q_a方程。用§2的multiplicity-free direct sum，完全同§3可得这些实际列同时忠实。

原完整群

J_λ(w)=Σ_(a∈S_λ)w_aJ_(a,λ)

满足ΔJ_λ=Σ_aw_aη_aF_(a,λ)。形式forcing在每个simple component非零，同时忠实性保证实际forcing非零。因此J_λ既不恒零也不常数；跨角同rate群不可能发生全阶消失。

对代数w可直接使用已审signed-saddle有限退化定理及其有效jet算法。若本稿允许任意C常数w，只需存在性而非有效判零：固定有限个解析Puiseux density的C线性组合仍是同一端点幂乘解析函数，非零便有有限首个非零Taylor阶，因此相同Laplace渐近仍成立；不把针对代数coefficients的有效算法无说明推广给任意C常数。于是得到

J_λ(w)∼C_λ λ^n n^(−1−k_λ)，C_λ≠0，k_λ≥0。

因此原J_w的真实实指数恰为

λ_max(w)=max_{a∈supp w，physical B，0≤i<N} G_(a,B)/M_i。 (6.1)

不同λ的指数严格分离，不可能相互取消。式(6.1)是同一原signed对象的真实率，而不是绝对值upper bound；全部同rate首阶退化只影响有限的n幂。

## 7. 任意候选bad群都含目标，固定精确filter受阻

对§6活跃direct sum与same η_a，再作(4.1)的extension。逐component的非分裂与同时忠实性完全相同，故J_λ(w)的cyclic模具有平凡quotient且实际求值无kernel。

所以

L J_λ(w)最终为0 ⇒ L(1)=0。 (7.1)

该断言对所有candidate λ成立，特别对λ≥1的bad群。通过已审τ_+、τ_-有理ratio的Ore gauge，也等价于未normalized完整numerator的annihilator同时杀掉原τ target。

还可精确说：任意固定非零 rational finite-shift L只要L(1)≠0，就不能改善J_w的真实指数率。不能仅从“不精确消去”就无证明地推此句；需使用已审非整数端点Mellin接口。具体地，把normalized群乘回旧完整D_n=πατ_n。以有理D_(n+j)/D_n ratios作Ore gauge，并清n分母，将L变成原完整群moment上的polynomial-coefficient有限shift。反Mellin后，它是作用于同一紧支撑density的polynomial differential算子。旧完整端点指数β=(R+1)/2非整数；所有整数阶导数仍是同一非整数Puiseux类，没有隐藏δ_E接触项。

若L后的全部E端点渐近jets为0，解析性与已审非整数端点引理便使该distribution只支撑于0，故L J_λ的tail精确为0，违反(7.1)。所以必有一个有限首阶仍非零，L J_λ保留原真实指数λ。除去D_n及清除的polynomial分母只改变确定的指数归一与n幂，不改变此结论。

因此L(1)≠0时，每个候选rate均保留，最高λ_max(w)也保留；特别Σcoefficients=1的合法原period规范不能改善这一family的指数率。这个结论不只是某一次annihilator失败，亦不只是无抵消upper bound。

所以本primitive family中，若一个方向确有bad候选，不能靠固定阶原K(n)过滤把它变成小误差。这里没有声称n-dependent增长阶滤波、另一种weight或Brown等新构造也失败。

## 8. 主猜想与finite-place边界

对原n=0 period的未知线性关系，这些全n auxiliary序列的同时忠实性并不等于原period map的injectivity；不得由“数列空间独立”推一个单独初值独立。

原family的共同分母理想、dyadic budget、所有embeddings里的未消period主项及最终整数norm净量没有被改变。真实λ的精确识别只解决real-place输入；它没有计算complete finite-place minimal norm。

本稿已通过独立审定，所关闭的是这个具体primitive family、固定阶保留period的精确坏谱消去机制。主猜想仍未证；要获得新可用小量，须改构造或改变此前未覆盖的实质参数，而不是重命名同一个失败filter。
