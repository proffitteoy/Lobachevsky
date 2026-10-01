# 奇 level 全互补参数三段词分类独立审读

2026-10-01。审读 EULER_ODD_LEVEL_ALL_PARAMETER_THREE_BLOCK_CLASSIFICATION_ZH.md，SHA256 89f3be0f595bc26fc8f7021bbd2e52816f196915ea56874e77869d201c2566b9。**完整分类在所述范围内通过。** 原源保持不变，

范围：奇 M≥3、非零 canonical primitive圆分方向、仅原η_c=0、任意实0<β<1、任意整数m,n,r。不得替换成任意neutral/改造输入、偶level或任意长交错词。

## 1. 任意可填返回的通用有限forcing必要行

先在实际 faithful有限forcing W 上核准。X^M=S^M=I保证D₀^M为unipotent；对任意四块向量w，独立迭代给

Δw=(MP(S−I)b+T(S−I)k,Mk,0,0)，
Δ²w=(M²P(S−I)k,0,0,0)。

若Y_w在origin有限覆盖全纯，由 L₄Y_w=Θ²K(h)_w 的log² coefficient得到forcing log²函数只能为常数；再比较x⁰项，L₄作用于无负幂可填germ的常数项为0，而Θ²(cL²)=2c，所以该常数也为0。完整最高行的两次Taylor multipliers均非零、Φ忠实，故真正得到R=P(S−I)k=0，而不是只杀某个jet。

这使log(I+Δ)w=Δw，给正文(p,k,0,0)。由(X−I)T=M(P−I)确得(X−I)p=−(S−I)k。已审局部Euler注入和constant-image论证只用了0<β<1及z≠1，未用z+z⁻¹=1。因此它们对这里全部β适用：可填迫Pβ(p,k)为常数，继而p−Sk为S固定，遂SXp=p。

奇level完整2M符号operator恒等式(SX)^M=−Id通过e_p↦L₂(H E_p)的equivariant实际像下降，已在前一独审逐项核准，亦与β无关。故p=0，(S−I)k=0；再用PT=M(M−1)P/2和R=0，得到P(S−I)b=0。

本推导没有将卷积后模块酉化，没有假设full period row满秩。唯一正定内积只用在原有限monodromy W。

## 2. 全整数三段词的第二块和符号

在D₁^n e上始终a=v、b=0。直接代入完整D₁块式，利用Xv=v，得到K的递推

K_(n+1)=S K_n+(1−z)(1−z⁻¹)v=S K_n+s v，K₀=0。

因此对所有整数n，K_n=sH_n(S)v。对于n<0，H_n(S)=−Σ_(j=n)^(-1)S^j；例如n=−1给−S⁻¹，符号与直接D₁⁻¹计算一致。s=(1−z)(1−z⁻¹)=4sin²(πβ)>0，不在区间内部退化。

D₀保持c,d，故保持K，每次给b加K；负次数由逆作用每次减K，得到任意整数r时b=rK_n。最后D₁^m对所有整数m都保持b。因此正文b=rsH_n(S)v精确成立，与左target次数m无关，未将r限制成M倍数。

r≠0时，必要行给P(S^n−I)v=0，即PS^nv=v。因为Pv=v、S酉，投影范数等号严格迫S^nv=v。对负n同样成立。

## 3. actual最小target阶：不是nominal torsion level

复核了 EULER_HADAMARD_CONVOLUTION_ZH.md §3及其独审中的原canonical target展开。当前gauge是f=H G_c，不是旧含额外代数因子的gauge。若a₀是最小非零上半primitive指标，λ₀=a₀/M∈(0,1/2)，则在δ=1−x处，原函数的第一非整数项为

b₀δ^λ₀，b₀=4i c_(a₀)16^(−λ₀)≠0

（采用该原稿的上半系数规范）。这是S展开中4R_a(u/2)的首项；−R_a(u)的首指数加倍，H(u)只有整数指数，较大的非零primitive指标也不能取消最小项。全奇向量的等价规范可能整体改系数，但不改变其非零性和分母。

η_c=0使完整原target展开在M次覆盖全纯，所以B^Mf=f；上述非零primitive指数及gcd(a₀,M)=1又迫任何实际固定幂满足M|n。故实际最小阶确为M，而非仅知道一个上界。

还可直接复核forcing的最小S阶：L₂在δ处的leading部分是δ∂²_δ+∂_δ，因此该非整数项映为非零λ₀²b₀δ^(λ₀−1)。其最简指数分母仍为M，所以actual h的target monodromy在指定v上的最小阶亦为M。这个论证发生在真实scalar函数，完全不依赖formal-symbol非零。

正文采用的另一条证明也正确：S^nv=v使δ_n=B^nf−f落入Legendre齐次空间。取q>0使M|nq，有限轨道给Σ_(j=0)^(q−1)B^(jn)δ_n=0。B^n在该二维齐次空间是unipotent，几何和算子的两个特征值均为q≠0，因此可逆，δ_n=0。然后actual精确阶给M|n。该步骤包括n<0，不对未知η关系作任何额外投影。

## 4. pure-target引用的实参数及负次数桥接

原 full REPORT §7标题把参数写作有理β、次数写作非负，但当前分类需要全部实0<β<1及全部整数。这里已独立检查这一解析扩展，而非仅引用标题：其Pochhammer缩圈、zero-balanced kernel、非零k_n、原forcing有限酉投影与Legendre齐次归约都只用0<β<1，未用β有理。β有理只影响另行讨论的Taylor算术，不影响该pure-target可填判据。

另可完全不依赖旧定理的参数标题，直接用本审§1–2：R(D₁^j e)=sP(S^j−I)v，对全部整数j成立。pure-target可填迫此行为0，有限酉投影便给S^jv=v，actual精确阶遂给M|j。这个直接必要性证明同样没有β有理性假设。

特别在η_c=0时，原B^Mf=f及完整Hadamard monodromy telescope给B^MY=Y，对全部实0<β<1成立。任意负target次数因此可按M取非负余数，再使用同一pure-target解析证明。所以对所有整数j，有B^jY在origin可填当且仅当M|j。

origin指定Y本来ordinary analytic，故A^rY=Y对全部整数r成立。这两条实际固定关系正是分类反向所需，未以forcing固定代替Y固定。

## 5. 全部零块、正负幂及 iff

- r≠0：上节迫M|n，故B^nY=Y，整个word化为B^mY，可填恰当且仅当M|m
- r=0：word直接为B^(m+n)，可填恰当且仅当M|(m+n)
- n=0且r≠0：条件只剩M|m
- m=0且r≠0：条件只剩M|n
- m=n=0：任何整数r都给原指定origin固定返回
- m,n,r为负或异号：Laurent H_n、逆D₀迭代、actual B^M周期和unipotent几何和均已覆盖，不需补充符号限制

例如BAB⁻¹有r=1、n=−1，奇M≥3下M∤n，故全部实互补参数都排除。这是原六分之一结论的真正推广，不再需要anti-4方向。

## 6. 偶level及长word边界

奇数中心符号是推出p=0的关键。若共同level允许SX有1-eigenspace，现有推导只给p∈Fix(SX)，不能删除这部分或从formal符号空间存在该eigenspace推出actual候选。正文所列R=0、p∈Fix(SX)、(S−I)(p−Sk)=0仍只是必要条件，之后的残数和真正period条件不能省略。

更长word有至少两个分开的origin块时，第二块b是多个不同K增量的和。通用必要行仍成立，但不能再把它化为一个rsP(S^n−I)v，也不能分别对每个增量施范数等号。正文明确保留这些可能抵消及未计算kernel，因此没有把三段分类扩大成完整scalar stabilizer。

结论：本源完整iff分类通过，actual阶、所有β、全部整数及零块均已核准；主猜想、偶level、更长交错词和完整adelic预算仍未解决。
