# exchange lift的结构性非零最高参数项：squarefree level排除高次数参数

2026-10-01。已独立审读通过。依赖exchange完整残差与已审even E1–E4；不排除低次数参数，也不推广到非squarefree level。

## 0. 结论

设共同奇level N squarefree，采用reviewed Kubert类实际forcing sector

X^N=I，S^N=−I，(XS)^N=I，

并取任何非零有理forcing向量v满足Xv=v。r,s为偶整数且2r≡2s≡1 modN。对exchange word

A^r B^s A² B⁻s A⁻r B⁻²

的完整forcing残差F1、F2，记Euler参数σ=4sin²πβ。两残差是σ次数≤3的Q向量多项式，且它们的σ³系数**不能同时为零**。

因此若β∈Q且[Q(σ):Q]>3（等价于约分参数分母b满足φ(b)>6），该word不可能origin可填。此排除适用于同一squarefree实际sector内任意非零有理neutral修正，不依赖原η关系或未知Euler period独立性。

低次数β（包括β=1/3）、非squarefree N和扩域修正不在结论内；未找到新可填word。

## 1. squarefree有限几何：P在Fix(XS)上单射

本sector的CRT mod4角色是X↦+1、S↦−1，所以可在odd N的忠实primitive torsion置换空间中写

X=X_N，S=−S_N，XS=−X_NS_N。

因odd N部分的−I作用为−1，最后一个算子就是unipotent矩阵U∞=−X_NS_N的实际作用。

先取N=ℓ为奇素数，primitive集合为F_ℓ²\{0}。X_N沿horizontal line平均，U∞的轨道沿a+b=d的斜线：d≠0时为整条ℓ点线，d=0时每个非零点固定。一个U∞-固定系数函数由

c_d（d≠0的每条线常数），δ_b=f(−b,b)（b≠0）

唯一确定。X平均P的值为

(Pf)(a,0)=c_a（a≠0），
(Pf)(a,b)=[Σ_(d≠0)c_d+δ_b]/ℓ（b≠0）。

若Pf=0，第一组迫所有c_d=0，第二组迫所有δ_b=0。因此P|Fix(U∞)单射（实际上同维可逆）。该证明在全置换空间成立，故也在odd子空间成立。

对squarefree N，primitive集合按CRT是各ℓ处primitive集合的直积。各unipotent的局部阶为不同素数，故全局循环生成全部局部unipotent直积：Fix(U∞)=⊗Fix(U∞,ℓ)，P=⊗P_ℓ。因此同一单射成立。

限制到任何真实不变子模块仍单射，特别适用于指定Kubert输入及固定共同level内的允许neutral像。这里没有把ambient任意方向当成neutral可达方向。

非squarefree时不能套此证明：非unit斜率引入额外短轨道，CRT素数张量论证失效。

## 2. 最高σ项的精确因式

使用EXCHANGE_LIFT_COMPLETE_EULER_RESIDUAL §3。将其中右端B⁻²后的k₀写成σK，令

K=H_(−2)(S)v，V=(S−I)K=(S⁻²−I)v，
Z=H_(−s)(S)[X T_(−r)(X)V+rK]。

最后k₂的σ³系数精确为

L=H_s(S)[X(S−I)−2I]Z。                          (2.1)

因为b₂次数≤2，F1、F2的σ³系数分别为

(XS−I)L，−PL。                                  (2.2)

以下证明L≠0。

## 3. 两条unitary正性，无half参数假设

令Q为S的−1-eigenspace的正交补。由S^N=−I、N奇，S没有+1特征值。又s偶且(s,N)=1，故

ker H_s(S)=ker H_(−s)(S)=ker(S+I)。

K=−S⁻²(S+I)v落在Q，V也落在Q，Z落在Q。

### 第一条正性迫Z≠0

假设Z=0，则 X T_(−r)(X)V+rK 属于ker(S+I)，因V∈Q可与V配对得

Re⟨V, X T_(−r)(X)V⟩+r Re⟨V,K⟩=0。

V=(S−I)K和S酉给Re⟨V,K⟩=−||V||²/2。

在X的ξ=e^(iθ)≠1特征空间上，精确恒等式为

Re[ξ T_(−r)(ξ)]−r/2
 = [1−cos(rθ)]/[4sin²(θ/2)] ≥0。

ξ=1时该差为r²/2>0。因(r,N)=1，非1的N次单位根不能满足ξ^r=1。因此上述quadratic form严格正定，迫V=0。

V=0意味着S²v=v；S无+1特征值遂给Sv=−v。结合Xv=v，得到(XS)^Nv=−v，而(XS)^N=I，迫v=0，矛盾。故Z≠0。

### 第二条正性迫L≠0

令D=2I−X(S−I)。对任意非零w，

Re⟨w,Dw⟩>0。

Cauchy–Schwarz给左边≥0；若等号，必须Sw=−w且Xw=−w。后者与X^N=I、N奇矛盾。因此严格正。

若L=−H_s(S)DZ=0，则DZ∈ker(S+I)，而Z∈Q，故⟨Z,DZ⟩=0，与Z≠0及严格正性矛盾。故L≠0。

这些正性只用于最高σ系数，完全没有声称完整参数pencil在非halfβ时正定。

## 4. 最高残差不能同时消失

若(2.2)都为0，则L∈Fix(XS)且PL=0。§1单射迫L=0，与§3矛盾。因此至少一个最高向量系数非零。

由于actual faithful basis、输入和所有neutral系数均在Q，F1、F2的每个坐标是次数≤3的有理多项式。若σ代数次数>3且F1(σ)=F2(σ)=0，每个坐标多项式必须恒零，特别最高系数均零，矛盾。

所以此时连完整forcing条件都不能通过，无需再检查原low-log行F3–F5。

## 5. 明确保留的缺口

- 本证明不能排除σ次数≤3的真实根；β=1/3并未被处理。
- N含平方因子时，§1单射未获证明且一般ambient短轨道可产生kernel；不外推。
- 若允许修正系数扩到F，应改用[F(σ):F]>3；不能把Q条件自动升级。
- r,s可取任意符合条件的非零偶整数，包括负数；谱恒等式仍成立。
- 不排除不同word或不同实际sector。即便原finite congruence作用为I，以上真正的Euler残差仍可非零，这正是本结果展示的差别。

此稿提供一个all-level、all-neutral的结构性排除范围，而不是有限参数/word扫描；低次数参数下的五行neutral image仍待求解。

## 阅读导航

[独立审读与准确范围](EULER_EXCHANGE_LIFT_SQUAREFREE_PARAMETER_DEGREE_OBSTRUCTION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
