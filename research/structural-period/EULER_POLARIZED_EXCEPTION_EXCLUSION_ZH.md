# inverse-residue mixed返回的全部例外排除：使用原有限forcing，不给卷积假加正定性

2026-10-01。已通过独立审读，见 [EULER_POLARIZED_EXCEPTION_EXCLUSION_REVIEW_ZH.md](EULER_POLARIZED_EXCEPTION_EXCLUSION_REVIEW_ZH.md)；范围限于本文三段返回定理。

## 0. 实际闭合结论

令f为canonical非零primitive圆分方向，M为其η_c=0下的精确target阶，Y=f⊙k_β，0<β<1。记实际origin/target继续为A,B。仅假设原单一η_c=0。

**定理。** 对整数m,n,r，若m+n≡0 modM，则

B^m A^(Mr) B^nY 在origin经有限覆盖全纯
 ⇔ r=0 或 M|n。                                      (T)

因为m+n≡0时M|n也等价M|m，右侧恰是已知合法退化。特别n非M倍数时，所有非零整数r均不可能，不再留下“至多四个候选”。定理包含m=−n的conjugated-origin flow，也包含m=M−n等target余数逆的真正mixed词。

这不计算任意更长交错word的稳定子，也不把卷积后的Hermitian form假定为正定。唯一正定内积仍取在原代数forcing的有限monodromy空间。

## 1. 从Y实际可填，得到代数forcing卷积的完整最高log为零

写Θ=x d/dx，
L₂,Θ=Θ²−x(Θ+1/2)²，h=L₂,Θf。

已审Picard–Fuchs给h为非零代数函数。它的全部origin分支都有非负Puiseux展开：原有限torsion原函数的所有分支只有H乘quadratic log加正指数Puiseux；施L₂,Θ消掉logs，Θ不降低幂阶。原h的指定germ在origin ordinary analytic。

为明确排除负幂，而不只读monodromy eigenvalues：每次闭Euler周期在origin将路径分成u~x的缩圈与远端部分。对输入u^λ(logu)^k，λ≥0，缩圈置u=xv，核u^(β−1)(x−u)^−βdu的齐次次数为0，所得是x^λ乘有限log多项式，不降低λ。远端按x/u展开只产生非负整数幂；靠近0的重叠区逐项积分在共振时至多增加一层log。端点v=1的幂−β可积，因为0<β<1。两次操作因此仍只有非负Puiseux，log次数至多2；固定远端period只改变analytic系数。下面的完整log²式也逐系数确认了整数共振，未用局部特征值代替growth证明。

令K(g)=g⊙k_β。已审精确算子关系为

L₄Y=Θ²K(h)。                                         (1.1)

两边沿同一word继续仍相等。h的有限monodromy输入经两个Euler后，所有origin分支只有非负Puiseux及至多log²。

若某返回Y_w在有限覆盖全纯，则L₄Y_w也如此。设K(h)_w的log²系数函数为a₂(x)∈C[[x]]。由Θ²K(h)_w的log²项，Θ²a₂=0，故a₂只可能为常数。另一方面L₄Y_w的x⁰项必为0：Θ⁴消掉常数，所有正Puiseux幂趋0，第二项带x因子。而Θ²K(h)_w的x⁰项为2a₂(0)。所以a₂(0)=0，得到

K(h)_w的整个log² coefficient function恒零。           (1.2)

这里明确补上了Θ²本身看不到的constant-log²项；没有把(1.2)只核到有限jet。

## 2. 完整log²的向量公式与实际kernel

令W是h全部分支的C线性包，选忠实标量函数基行Φ，h=Φv。有限monodromy矩阵记X=ρ₀、S=ρ₁。原torsion/oldform输入给X^M=S^M=I，且Xv=v。取

P=M⁻¹Σ_{j=0}^{M−1}X^j。

W可酉化，以下固定使X,S均酉的正定Hermitian内积；P是正交投影。

对W作已审两次full convolution，不强行middle-quotient，写实际period row为Q_h。四块矩阵在本稿直接定义如下，因而无需依赖未审文件：

D₀(a,b,c,d)=(Xa+(S−I)b,
 b+(X−z⁻¹I)c+(z⁻¹S−I)d,c,d)，

D₁(a,b,c,d)=(a,b,
 (X−zI)a+(S−I)b+zc,
 (1−z)b+(zX−I)c+Sd)。

它们来自已审两次full卷积的块式。对四块系数(a,b,c,d)，设

V(a,b,c,d)=P(S−I)[(X−z⁻¹I)c+(z⁻¹S−I)d]，z=e(β)。

则Q_h(a,b,c,d)的整个log²系数为

(2t₀²)⁻¹ K(Φ·V(a,b,c,d))，t₀=2πi。                (2.1)

证明：写Φ的origin整数幂部分Σf_jx^j，每行f_jX=f_j。第一次target-Pochhammer的x^j logx行是

(0,k_{β,j}f_j(S−I)/t₀)。

第二次最高log²行再乘k_{1−β,j}/(2t₀)和(B₁−I)，得到(2.1)的第j系数。原非整数Puiseux幂不会产生integer共振log²。固定远端周期只进入更低log/analytic项。两次归一化系数之积为已知k_j≠0。

Φ在W上忠实，且P确取完整整数Puiseux部分，因此(2.1)恒零当且仅当V=0。这一步处理的是实际函数的完整系数核，没有要求four-block向量字面固定。

由(1.2)，若Y_w可填，则

V(D_w(v,0,0,0))=0。                                (2.2)

## 3. 三段word的精确有限向量二次式

置s=2−z−z⁻¹=4sin²(πβ)>0，
T=Σ_{j=0}^{M−1}(M−1−j)X^j，H_n(S)=(S^n−I)/(S−I)

其中H_n按group-ring Laurent polynomial解释，n>0时为Σ_{j=0}^{n−1}S^j，n=0为0，n<0为−Σ_{j=n}^{−1}S^j。令e=(v,0,0,0)。直接full矩阵递推给

V(D₁^m D₀^(Mr) D₁^n e)
 =s P(S^(m+n)−I)v
  +s²r C+s²M²r(r−1)D/2，                            (3.1)

C=P(S^m−I)[X T(S^n−I)−M H_n(S)]v，
D=P(S^m−I)P(S^n−I)v。

为直接核验，置Y₁=S−I、K(a,b,c,d)=(X−z⁻¹I)c+(z⁻¹S−I)d。D₁作用下a,b不变，且

K(D₁w)=S K(w)+[(X−I)²+sX]a+[(X−I)(S−I)−sI]b。

特别Xv=v给 K(D₁^n e)=s H_n(S)v。另一方面Δ=D₀^M−I直接为

Δ(a,b,c,d)=(M P(S−I)b+T(S−I)K(w),M K(w),0,0)，
Δ²(a,b,c,d)=(M²P(S−I)K(w),0,0,0)，Δ³=0。

使用(X−I)T=M(P−I)，将D₀^(Mr)=I+rΔ+r(r−1)Δ²/2代入，再对D₁的上述K递推求和，恰得到(3.1)。这些是finite-forcing全矩阵恒等式，对全部整数r精确成立，不是大r渐近。

## 4. 正定内积排除全部非零r

现在m+n≡0 modM，所以S^m=S^(−n)，(3.1)的常数项为0。置u=(S^n−I)v。则

D=P(S^(−n)−I)Pu，
⟨v,D⟩=⟨u,Pu⟩=||Pu||²。                            (4.1)

又因X酉、X^M=I，

X T+(X T)^*=M(MP−I)。                               (4.2)

而(S^(−n)−I)H_n(S)及其adjoint之和为

S^n+S^(−n)−2I。                                     (4.3)

由Pv=v，(4.2)–(4.3)严格给

Re⟨v,C⟩
 =½[M²||Pu||²−M||u||²]+½M||u||²
 =M²||Pu||²/2。                                     (4.4)

所以(3.1)与v内积取实部恰等于

s²M²r²||Pu||²/2。                                   (4.5)

若Y_w可填，(2.2)使(3.1)整向量为0。对实r≠0，由s>0即得Pu=0，也就是PS^nv=v。酉范数等式再给S^nv=v。

这整个正性论证都发生在原有限群W内。没有对卷积空间假设正定，也没有只看Bernoulli标量行C_n；即使C_n=0，完整向量式仍提供(4.5)。

## 5. 从forcing固定回到canonical target阶

S^nv=v意味着L₂,Θ(B^nf−f)=0。因此δ=B^nf−f属于Legendre齐次二维空间V_L。

取k=M/gcd(M,n)。原唯一假设η_c=0与已审primitive Puiseux式给B^(nk)f=f，故

[I+B^n+…+B^((k−1)n)]δ=0。

B^n在V_L上是unipotent，括号是特征值均为k的可逆算子，迫δ=0。因此B^nf=f。canonical f的target精确阶为M，所以M|n。

反向：若r=0，word合为B^(m+n)，确固定Y；若M|n，由m+n≡0也M|m，B^n、A^(Mr)、B^m逐项固定指定Y。两种情形都给origin全纯，完成(T)。

## 6. 本次严格边界

定理真正识别并排除了inverse-residue三段词的全部非退化例外，未调用未知η关系的Galois轨道。它不要求q方向的Q₂、Q₁或C_n非零，故覆盖此前所有退化超平面。

它仍不排除m+n非0 modM的三段词或更长mixed词；这些情形(3.1)有非零常数forcing向量，(4.5)不再是相同的平方式。没有据此宣称完整stabilizer等于旧群，也没有新增一个可胜CDT模板。
