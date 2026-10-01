# 去掉doubling不变假设：唯一两尺度neutral投影及其真实额外有理行

2026-10-01。已独立审读通过，不改已审偶level构造。

## 0. 原方向与两个显式有理算子

固定奇M≥3，非零有理奇primitive方向c。R把torsion参数a重标为2⁻¹a modM；设h=ord_M(2)。定义

B=(I−2R)⁻¹=(Σ_(k=0)^(h−1)2^kR^k)/(1−2^h)，
A=−2RB。

两个算子有理且可逆，并满足A+B=I、A+2RB=0。置u=Ac、v=Bc，以及

f_c^new=H[G_u(τ)+G_v(2τ)]。

这使用同一K=Q(ζ_M)中的单位重标，不增加roots。原target的period严格为η_u+η_v=η_c，因此**只用原η_c=0**。不对该未知数值关系作任何Galois/character投影。

## 1. 实际forcing的C^M固定，以及唯一性

已审偶构造的精确coset恒等式对每个方向成立：

C^M π(HG_v(2τ))=π(HG_v(2τ))−4π(HG_(Rv)(τ))，
C^M π(HG_u)=−π(HG_u)。

所以(A+2RB)c=0给C^M π(f_c^new)=π(f_c^new)。

反过来，对于任意同字段两尺度方向u,v，若u+v=c且forcing C^M固定，则canonical forcing方向的已审忠实性迫u+2Rv=0。故上述u,v是唯一解。不能再用同一两尺度自由度免费消去其它行。

## 2. 唯一剩余homogeneous half-mode

采用已审原S展开的常数C∞：对0<a/M<1，

C∞(e_a)=(π²/3)(1/2−a/M)，

并按奇方向线性延拓。它是π²乘有理行，不是η值。该公式直接来自 C_(0,1−a/M)=2π² B̄₁(1−a/M)B₂(0)。

在原η_c=0下，f_new的∞展开没有Q^(1/2)logQ，其Q^(1/2)常数项恰为非零共同因子乘

Δ(c)=C∞(u)+2C∞(v)
    =2C∞(I−R)(I−2R)⁻¹c。                       (2.1)

因为forcing已C^M固定，C^M f_new−f_new是Legendre齐次解。与已审偶构造相同，比较∞两条half-mode精确给

C^M f_new=f_new ⇔ Δ(c)=0，                      (2.2)

在本稿原η_c=0假设下成立。右边是一个额外**已知有理系数条件**，不能被省略，也不被假装由η_c=0推出。

### 该行不是自动为零

B可逆且与R交换，故Δ恒零等价于C∞R=C∞。但对a=1，R对应(M+1)/2，

C∞(e_1)−C∞(e_(M+1)/2)=π²(M−1)/(6M)≠0。

对应odd基向量差只再乘2。因此Δ在全部rational odd空间上是非零行，kerΔ的维数恰为φ(M)/2−1。

若Rc=c，则Δ(c)=0，u=2c、v=−c，恢复已审2G−G2。
若Rc=−c，则u=2c/3、v=c/3，Δ=4C∞(c)/3；还必须保留C∞(c)=0，不能从oddness或η关系删除它。

## 3. 非零性和精确目标/∞阶

v=Bc非零。选v中最小的**奇数**supported单位a*∈{1,…,M−1}；存在性由oddness及M奇保证。最高尺度target项含非零指数a*/(2M)。没有更小odd supported index能以整数倍产生该项，原尺度的指数分母除M也不能抵消它。因此f_new非零，实际target周期恰为2M。

在Δ(c)=0时，C^M固定已证；其∞展开的最高尺度项给非零指数

λ=(M+a*)/(2M)，

其分母恰为M。原尺度项的同一half-shift指数落在另一dyadic residue，不能抵消；更小odd支持已排除。因此实际∞周期恰为M。

这些结论不要求a*小于M/2；使用完整odd方向的两个符号代表，避免任意v的最小半区间代表可能为偶数的问题。

## 4. 全Euler非1相位环与范围

若Δ(c)=0、β=a/b∈(0,1)既约、b奇且b∤M，则已审完整cyclic inverse证明逐字应用，N=lcm(M,b)为M的奇数倍，且

(BA)^N Y_new=Y_new，Y_new=T_βT_(1−β) f_new。

该origin返回对2M-root的相位为−1。这里所有原period/even低log行由实际固定恒等式一起核准，不是只检查forcing。

合法subgroup仍为⟨A,B^(2M),(BA)^N⟩下界，M-root仍下降且所有origin相位为1；因此同一root-M容量界继续成立。M=3时kerΔ=0，非零构造不存在；其它可用奇M≥5可用R<e。

## 5. 原字段、首频和good-prime profile须重新登记

u,v是固定有理算子作用，故Taylor仍在原K，只增加固定有理分母。不能声称原c的首频保持；记下面实际新首频为m*。

写A_w(n)=Σ_a w_a(ζ_M^(an)−ζ_M^(−an))。由于G=F−2F(2τ)，新nome输入为

G_u(q)+G_v(q²)=F_u(q)+F_(v−2u)(q²)−2F_v(q⁴)。

等价Lambert numerator为

A_eff(n)=A_u(n)+4·1_(2|n) A_(v−2u)(n/2)
                    −32·1_(4|n) A_v(n/4)。

A_eff周期4M；在每个充分好奇p上，A_eff(pn)=σ_p A_eff(n)。定义

m*=min{n≥1:A_eff(n)≠0}。

u非零且odd n覆盖所有模M剩余类，故A_eff不恒零。已审原Frobenius/首层LCM论证遂以m*替代m₀：充分好素数首p² witness在t序号2m*p，共同good-prime率为1/m*。这不把未知period拆成任何字符方向。

互补Euler multiplier在该序号仍为p-unit，故该率不降低。

## 6. 参数bad-prime及预算

对任意奇p∤M，新nome输入在odd索引上就是原方向u的F系数；u非零，故已审periodic Lambert无界性证明给新B的p-adic radius恰为1。特别β=1/3、3∤M时，双kernel的3处实际半径仍精确1/27。其它参数必须按其真实bad primes登记，不能假定p|M也免费有同样证明。

在已证phase-1 M-root模板和原单位finite discs协议中，logR<1，而β=1/3的固定3处成本已为log27，所以直接预算仍负；good-prime率1/m*再另扣。没有从codimension-one条件宣称整个period猜想已解决。

## 7. 得到的精确推进

doubling-invariant限制已被替换为显式非零有理行Δ(c)=0；保留的是同一原η_c而非它的投影。两尺度forcing中和解唯一，剩余half-mode也被证明必要且充分。

Δ不为零时，本稿不提供M阶∞固定环。要对任意c继续推进，必须解决该真实有理行，或寻找非cyclic mixed-word/E1–E4机制；不能仅把forcing固定当scalar固定。

## 阅读导航

[独立审读与准确范围](EULER_GENERAL_DYADIC_NEUTRAL_HALF_MODE_ROW_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。
