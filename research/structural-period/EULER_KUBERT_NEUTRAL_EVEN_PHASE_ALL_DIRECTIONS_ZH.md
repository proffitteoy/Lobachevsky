# Kubert已知零period修正：任意原方向的真实偶level非1相位环

2026-10-01。已独立审读通过。保留唯一原η关系与原Taylor字段；实际level增加。仍有root屏障，未取得CDT正量。

## 0. 结论与规范

原M≥3奇，c为任意非零有理奇primitive方向。选择奇素数p∤M，置N=pM。以下显式构造不要求c doubling-invariant，也不要求额外的有理half-mode条件。

在原η_c=0下，所得输入f†的原target阶恰为2N，原infinity阶恰为N。若β=a/b∈(0,1)既约，b奇且b∤N，完整互补Euler函数Y†满足

(BA)^L Y†=Y†，L=lcm(N,b)。

L是N的奇数倍，故该origin返回对2N-root的相位为−1。Taylor字段不因N增加而扩大，good-prime profile须按下面m*登记；root N仍给同一容量上界。

本构造使用完整Kubert distribution零关系，不把原未知η_c=0投影成其它关系。

## 1. 已知零period映射及其对C∞的精确作用

将M阶方向自然嵌入N阶torsion方向空间，记I。令T_p e_w=Σ_(z^p=w)e_z，D_p=T_p−p⁻¹I。

绝对收敛级数的distribution给

η(D_p c)=0，G_(D_p c)(τ)=[G_c(pτ)−G_c(τ)]/p。   (1.1)

C∞(e_(e(x)))=(π²/3)(1/2−x)，0<x<1，是已审infinity线性系数。Bernoulli distribution Σ_(r=0)^(p−1)B₁((x+r)/p)=B₁(x)给

C∞(T_p c)=C∞(c)，
C∞(D_p c)=(1−1/p)C∞(c)。                       (1.2)

R_L表示模奇数L的2⁻¹重标。由于2与p、M都互素，I、T_p、D_p均与R相容：R_N D_p=D_p R_M，另两个同理。这是torsion集合双射，不是对未知period的Galois推断。

## 2. 杀掉所有R轨道上的half-mode，原η不动

定义N阶有理方向

ĉ=Ic−p/(p−1)D_p c=p/(p−1)(I−T_p)c。

由(1.1)得

η_ĉ=η_c，G_ĉ(τ)=[pG_c(τ)−G_c(pτ)]/(p−1)。      (2.1)

由(1.2)及R相容性，对每个整数k都有

C∞(R_N^k ĉ)=0。                                 (2.2)

因此任意有理R_N函数作用后的C∞行也为0。

## 3. 两尺度forcing中和及实际原scalar固定

在N阶方向空间定义

B_N=(I−2R_N)⁻¹，A_N=−2R_N B_N。

逆存在：R_N有限阶，2不是任何特征值的倒数；显式有限几何和给有理系数。置û=A_Nĉ、v̂=B_Nĉ，并取

f†=H[G_û(τ)+G_v̂(2τ)]。

A_N+B_N=I，所以唯一target period仍是η_c。已审coset恒等式对全部N阶torsion方向（允许imprimitive）成立，故

C^N π(f†)=π(f†)。

原η_c=0去掉∞ log-half-mode；剩余constant half-mode为

C∞(û)+2C∞(v̂)=2C∞(I−R_N)B_Nĉ=0

由(2.2)严格消去。原scalar差C^N f†−f†属于Legendre齐次空间且为o(Q^(1/2))，故恒为0：

C^N f†=f†。                                     (3.1)

这里核准了全部原homogeneous余项，绝不从forcing固定直接跳到scalar固定。

## 4. 展开的roots不扩大实际Taylor字段

令 B_M=(I−2R_M)⁻¹、A_M=−2R_M B_M，u=A_Mc、v=B_Mc。由相容性，A_N、B_N与I、T_p也相容。故f†有不含新root的精确写法

f†=H/(p−1) ·[pG_u(τ)−G_u(pτ)
                     +pG_v(2τ)−G_v(2pτ)]。       (4.1)

所有u,v仍是原M阶有理方向，所以Taylor系数在原K=Q(ζ_M)；N阶roots只是中间trace表示。固定p−1及逆算子分母只造成固定有理分母。

若登记最小Taylor子域，也不扩大：原K为abelian extension，其每个中间域在所有单位重标下稳定。更强地，整个线性构造在原Taylor系数的Galois作用下等变且单射（下一节给非零性），故保留原方向的Galois稳定子和最小Taylor字段。此处共轭的只是已知代数Taylor系数，未共轭η_c=0。

## 5. 非零primitive N部分及精确两个周期

v=B_Mc非零。由于p∤M，每个primitive M-root的p个preimages中，恰有p−1个为primitive N-roots。v̂在这些primitive N点上的系数恰为−p/(p−1)乘对应v系数；I项只落在imprimitive旧roots。因此v̂的primitive N部分非零。

选其中最小奇数supported primitive指标a*∈{1,…,N−1}，存在性由oddness保证。target最高尺度给非零指数a*/(2N)。imprimitive参数不能经正整数倍产生与N互素的该分子；更小odd primitive支持不存在；原尺度分母除N。因此实际target阶恰为2N，且f†非零。

∞最高尺度相应项的指数是 (N+a*)/(2N)，分母恰为N；原尺度在另一dyadic residue，不能抵消。结合(3.1)，实际∞阶恰为N。这些是实际函数的阶，不只共同level上界。

## 6. 完整Euler固定及root边界

令β=a/b，b奇且b∤N，L=lcm(N,b)。因z^N≠1，已审完整四块Chebyshev递推在C的指定cyclic span上可逆，于j=L−1给(a,b_block,κ)=(v_input,0,0)。最后一次target Pochhammer因target不变且无pole而为零，故完整实际(BA)^L固定Y†。

A、B^(2N)与(BA)^L形成已证合法subgroup。L/N奇，所以2N-root相位为−1；但N-root仍下降，折叠core全部origin cusp的N-root相位仍为1，target宽2N。不填∞时仍有

R≤2K(1/2)²/π≤25π/32<e，

这里N=pM≥9，无小N问题。因此该构造没有消掉最终root容量屏障。

## 7. 算术首频与实际成本

定义旧两尺度nome输入F(τ)=G_u(τ)+G_v(2τ)。其有效Lambert numerator是

A_eff(n)=A_u(n)+4·1_(2|n)A_(v−2u)(n/2)
                    −32·1_(4|n)A_v(n/4)，

A_w(n)=Σw_a(ζ_M^(an)−ζ_M^(−an))。令m*=min{n≥1:A_eff(n)≠0}。u非零、odd索引覆盖模M全部剩余类，保证该集合非空。

新输入是[pF(τ)−F(pτ)]/(p−1)，故新有效numerator为

A†(n)=p/(p−1)A_eff(n)−p²/(p−1)·1_(p|n)A_eff(n/p)。

它的第一非零频仍为m*，不是凭空增加到pm*。对充分好prime ℓ∤2pM，A†(ℓn)=σ_ℓA†(n)，完整原Frobenius/LCM证明给首ℓ² witness在t序号2m*ℓ，good-prime率仍1/m*。互补Euler在该位置是ℓ-unit，不能降低它。

对任意奇prime ℓ∤pM，在odd且不被p整除的nome索引上，(4.1)的输入只是 p/(p−1) 倍u方向F系数。已审周期Lambert无界性证明可选(d,2pℓ)=1，得到实际ℓ-adic radius1。因此若参数分母为一个奇prime ℓ∤pM，双核在ℓ处的精确成本为2[1+1/(ℓ−1)]logℓ。

例如3∤pM、β=1/3时成本为log27。该成本已超过logR<1；再计good-prime及能量只更差。任意其它参数须用真实bad-prime账本，不能把p|M的情况免费套用。

## 8. 已完成与仍未完成

已完成：任意原非零c均有显式known-zero-period修正，去掉Δ行而保持同一η_c与原Taylor字段；真实target/infinity阶和完整非1相位Euler返回都得到核准。

代价：辅助torsion/forcing level增至4pM，第一频须改为实际m*，新root N仍存在，参数坏素数成本仍在。因此对§7已证明精确成本的参数选择（分母为奇prime ℓ∤pM），并沿用其它地方的原单位finite-disc协议，当前cyclic protocol不能给CDT正预算。分母素数落在pM内的参数尚须另核实际局部成本，本稿不把负预算结论扩到那里。若继续上述已核准参数，下一步仍需真正非cyclic的返回或不同算术机制。

## 阅读导航

[独立审读与准确范围](EULER_KUBERT_NEUTRAL_EVEN_PHASE_ALL_DIRECTIONS_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。
