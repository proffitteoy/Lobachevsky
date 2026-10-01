# 非共振 Euler 的真实 infinity 固定环：同一η关系下的新合法生成元

2026-10-01 04:25 UTC。已独立审读通过。构造真实新固定环，并给实际子群的root省点预算；不宣称CDT正净量或主猜想完成。

## 0. 结论

M≥3奇数，原canonical非零奇primitive方向c，仅假设原一条η_c=0。β=a/b∈(0,1)既约，z=e(β)，并要求

z^M≠−1。                                             (0.1)

取N=lcm(2M,b)。则同一个指定Y=T_(1−β)Tβ f满足

(BA)^N Y=Y。                                         (0.2)

故g=(BA)^(N−1)B=(BA)^N A⁻¹也固定Y，是一个origin全纯返回；它不属于旧群⟨A,B^M⟩。没有添加η关系、改变f、作Galois投影或引入新Taylor系数域。

特别β=1/3（或2/3）对每个奇M自动满足(0.1)，可取N=2lcm(M,3)。本稿用完整实际Euler period-row证明(0.2)，而不是只读取∞ exponents。

新合法子群G=⟨A,B^M,(BA)^N⟩严格大于旧群。但其全部有限宽origin cusp仍只有root相位1，target宽度仍为M。若不填∞，同一root省点上界保持。增容是严格的；未求出新的精确数值conformal radius，不能把严格增容当作CDT改进。

## 1. 原单一η在τ=±1处消掉全部logs：直接函数恒等式

使用原q=e^(2πiτ)，G_c=Σc_a[F_a(τ)−2F_a(2τ)]。由于G_c具有周期1，

G_c(±1+ε)=G_c(ε)。

已审完整Eichler变换给同一实际常数η_c的精确式

G_c(ε)=η_c+ε[−3C_c−R_c(−1/ε)+4R_c(−1/(2ε))]，       (1.1)

C_c是原线性Bernoulli行，R_c是已明确、收敛的positive-cusp Fourier级数。此处η_c就是原η_c，未沿另一未知relation作共轭。令T=−1/ε、Q=e^(πiT)。theta恒等式给

H(±1+ε)=(-iε)⁻¹ θ₂(T)²。

因η_c=0，得到**完整**实际函数等式

f(±1+ε)=i θ₂(T)²[−3C_c−R_c(T)+4R_c(T/2)]。           (1.2)

θ₂(T)²=4Q^(1/2)乘Q的收敛整幂级数，括号为Q^(1/M)的收敛幂级数。又x=λ(±1+ε)=1−1/λ(T)，λ(T)=16Q+O(Q²)。因此

f∞=x^(−1/2)乘x^(−1/M)的收敛幂级数，                 (1.3)

支由负实x corridor固定；显示式可吸收一个非零常数支因子。不存在任何log系数函数。

在实际原row convention中C=A₀A₁对应固定τ=−1的parabolic；其τ矩阵为U₂T²。令τ=−1+ε，直接算得ε↦ε/(1+2ε)，所以T↦T−2。由(1.2)，M次作用给

C^M f=−f，                                           (1.4)

因为M奇，Q^(1/2)乘−1，而所有Q^(1/M)项回到原值。另一∞ word BA与AB由A共轭且Af=f，同样成立。这里特别保留了row monodromy与τ矩阵复合顺序，不混淆±1。

令V∞为实际原函数f的C-cyclic空间；(1.4)证明C在V∞上被X^M+1消掉，故半单，其全部特征值为M次方等于−1的单位根。

## 2. 真实双Euler的三块压缩与Chebyshev恒等式

X=A₀、S=A₁作用于完整原实际函数空间，Xv=v。置s=2−z−z⁻¹。四块坐标压成(a,b,κ)，其中

κ=(X−z⁻¹)c+(z⁻¹S−I)d。

由已审full矩阵直接算：

A:(a,b,κ)↦(Xa+(S−I)b,b+κ,κ)，
B:(a,b,κ)↦(a,b,Sκ+F_s a+G_s b)，
F_s=(X−I)²+sX，G_s=(X−I)(S−I)−sI。               (2.1)

令U_j是Chebyshev第二类多项式在t=(z+z⁻¹)/2的值，U_(−1)=0、U₀=1、U_(j+1)=(2−s)U_j−U_(j−1)；q_j=U_j−U_(j−1)。

对g_j=(BA)^jB，j≥0，从e=(v,0,0,0)出发，完整实际三块满足

b_j=s Σ_(l=0)^(j−1) U_(j−1−l) C^l v，
a_j=X⁻¹(b_j+q_j v)，
κ_j=(C−I)b_j+sU_j v， C=XS。                       (2.2)

j=0时和为空，得到(a,b,κ)=(v,0,sv)，符合B。用(2.1)及Chebyshev递推可直接归纳；这里没有限制C有限阶或先丢掉原η-cocycle。

另有精确多项式恒等式

D(C)b_j=s[C^(j+1)−U_j C+U_(j−1)I]v，
D(C)=C²−(z+z⁻¹)C+I=(C−zI)(C−z⁻¹I)。             (2.3)

(2.3)可逐项望远镜验证，因此并不把有零特征值的算子随意相除。

## 3. 取共同阶，实际原函数上的三块恰回到(v,0,0)

(0.1)与(1.4)保证D(C)在V∞上可逆。注意不需要D(C)在整个原冗余输入空间可逆。

(0.1)也排除β=1/2，因为M奇。于是z≠z⁻¹，可以写

U_j=(z^(j+1)−z^(−j−1))/(z−z⁻¹)。

取j=N−1，z^N=1、2M|N。则U_j=0、U_(j−1)=−1、q_j=1，且C^N v=v。代(2.3)得D(C)b_j=0；b_j∈V∞，故b_j=0。再由(2.2)，

a_j=v，b_j=0，κ_j=0                               (3.1)

在实际原函数空间严格成立。若采用冗余原torsion坐标，这些等式允许落入kerF；完整Euler period-map尊重这个monodromy稳定kernel，因而没有区别。

## 4. 三块相等如何真正推出scalar固定：补上最后period kernel

设完整D_(g_j)e=(a,b,c,d)，已知(3.1)。第二次卷积的origin块给

Q_origin(a,b)=T_(1−β)Tβ f=Y。

它的target块输入是第一次实际period函数Pβ(c,d)。第一次target差为

Pβ(B₁−I)(c,d)=Pβ(0,κ_j)=0。

故该实际函数target单值。原完整F在target只有非负Puiseux及至多log²；一次闭Euler的局部碰撞部分将指数λ≥0移成λ+1−β>0，固定远端部分analytic。因此第一次actual module的target单值分支必holomorphic，无负整数pole。

第二次target Pochhammer对这个holomorphic输入收缩为0。因此

Q D_(g_j)e=Y。

由g_j=(BA)^N A⁻¹且A⁻¹Y=Y，严格得到(BA)^N Y=Y。这个最后零period步骤不可由三块坐标相等略去，也不能仅凭原f∞有限monodromy宣称Euler后固定。

## 5. 同一对象的明确算术账本

例如β=1/3时，

k_n=(1/3)_n(2/3)_n/(n!)²=(3n)!/[27^n(n!)³]。

所以整数kernel规范是Y(27t)，系数multinomial(3n)!/(n!)³；archimedean半径同步除27。3处kernel valuation为−3n+O(log n)，其它prime kernel p-integral。原 sufficiently-good-prime 首个p² witness仍为unit multiplier，原good-prime率不因新固定loop改善。

β有理不改变指定Taylor域K=Q(ζ_M)，原f、首频与c均未改。N只改变所选实际固定子群，不改变函数或Taylor规范。矩阵计算中加入z并不自动扩大指定Taylor系数域。

## 6. 新loop确实超出旧群

旧H₀=⟨A,B^M⟩的Stallings core是长度M的B-cycle，只有base处有A-loop。M≥3时，(BA)^N从base先沿B到非base顶点，随后的A不可读；因此(BA)^N不属于H₀。新G=⟨A,B^M,(BA)^N⟩是真正严格更大的实际scalar固定群。

但是N是M的倍数，故新增word的root winding κ为0。离开旧群并不等于已经得到非平凡root相位或CDT改善。

## 7. 实际新子群的全部有限 cusp：精确folded core

N≥2M≥6。G的folded core恰由以下三部分组成：

- B-cycle：v₀→v₁→⋯→v_(M−1)→v₀
- base v₀上的A-loop
- 从v₁到v_(M−1)的新增simple path，标签A(BA)^(N−2)，内部顶点全新

证明：添加(BA)^N loop后，首B与base B-cycle重合；最后A与base A-loop折叠，倒数第二个B与B-cycle的末B折叠。剩余就是显示的path，端点只有新增A出/入边，内部每步字母交替，故没有进一步fold。M≥3使两端点不同。

图rank为3。它只有一个纯A-cycle（base loop），一个纯B-cycle（原长M圈），另有一个BA-cycle长N。附加的树不能产生其它有限cycle。

因此G的全部有限宽origin cusp恰是base轨道、宽1；全部有限宽target cusp恰是原B轨道、宽M。这个结论涵盖所有cusp轨道，不仅新增word的总winding。

## 8. root省点预算与增容的准确限度

κ:G→Z/M为0，所以w=(1−16t)^(1/M)下降。填入上述origin和target cusps、**不填∞**，则w holomorphic，所有内部t=0点的w值均为1。置ψ=(1−w)/16，得到

t=[1−(1−16ψ)^M]/16，
ψ省去(1−ζ_M^j)/16，j≠0。

因此与旧模板相同的two-puncture Schwarz–Pick预算仍有效。对奇M≥5，可直接用已审界

|t′(0)|≤2K(1/2)²/π≤25π/32<e。

M=3仍有同一准确省点结论，但不能机械套用需要M≥4的最后统一数值界；应保留该M的原two-puncture估计。

新增loop确实严格增容：旧filled surface将其rank2的A、B^M均填掉，单连通且只有一个t零点；新filled surface的π₁为Z（留下未填的∞ generator），其universal cover含该origin点的无限多lifts。旧到新的basepoint-lift holomorphic map不可能是disk automorphism，否则t零点数相同。Schwarz引理故给旧base conformal radius严格小于新的。

这里给出的是严格增容及不变的rigorous省点上界；**没有计算新的精确数值radius，也没有证明任何adelic正净量。** 新生成元虽不属只添target正规闭包的协议，但仍未打破其关键root相位省点障碍。

## 阅读导航

[独立审读与准确范围](EULER_NONRESONANT_INFINITY_FIXED_LOOP_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
