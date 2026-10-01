# 完整 primitive endpoint homotopy 中的真实 Fermat quotient

2026-10-01。独立新稿，已通过独立审读，见 [PRIMITIVE_ENDPOINT_HOMOTOPY_FERMAT_REVIEW_ZH.md](PRIMITIVE_ENDPOINT_HOMOTOPY_FERMAT_REVIEW_ZH.md)。这里研究同一原 polynomial weight 的完整 triangle germ，在两种端点 Frobenius lift 之间的实际差。不是只看一个半步 log 槽。结论包含一般参数微分式及 M=3、4 的全素数区间精确例子；不把该 homotopy 的赋值冒充原 A_n 的完整赋值，也不据此否定全部方法。

## 0. 结果

在原本原端点 u_a=2−X_a，令 A_a=4−X_a²，ν_a为原角归一化因子。同一完整 germ 的一阶导数是

**d_u(ν J_n)|_(u_a)=d_u(ν Atilde_n)|_(u_a)
 =−ν_a/A_a·∫₀¹ F_n(chord_a(v))/(1−v)dv。** (Derivative)

这里 Atilde_n 是原 paired公式在任意角参数上的完整代数部分；在本原节点它就是 raw A_n。

真正的 period−endpoint-log 合成有至少二阶端点平坦性，log部分在下面的p范围更高阶。但代数导数可以有真实 p⁻²层。M4在3p/4<n<p、M3在5p/6<n<p分别给完整 endpoint shift u→u^p 的精确判据

**v_p(Δ_(p,n))=−1 ⇔ q_p(2)≠0 modp，**
或
**v_p(Δ_(p,n))=−1 ⇔ q_p(3)≠0 modp。**

若相应 Fermat quotient 为0，Δ_(p,n)整。系数在下文明确给出并证明为单位。这说明完整endpoint homotopy可以真正含Wieferich型数据，不能凭显式log槽消去就把它设成固定代数非零值。

## 1. 同一 germ 与精确微分式

固定原 Fn、Pn、Qn，不随角参数改变其多项式系数。置

X=z+z⁻¹，Y=z−z⁻¹，u=2−X，A=4−X²=−Y²，
ν=Y/Y_base，J₀=(Li₂(z)−Li₂(z⁻¹))/Y。

沿单位圆的原分支，J₀=Cl₂(θ)/sinθ，正是同一 normalized simplex 的基本period。其局部p-adic germ也可只用下列微分式及任意初值定义；本文最终的差不依赖加性period常数。

完整已审paired分解在变量角处为

J_n=J₀+Atilde_n(u)−P_n(2−u)log u。

Atilde包括 (2−H_m)P_n 与全部径向、弦多项式代数项。只在原节点才用 P_n(X_a)=0。因此不能把一般角的Atilde与已消endpoint项的简式混同。

由 z∂_z(Li₂z−Li₂z⁻¹)=−log u、z∂_zY=X、z∂_zu=−Y，直接得到

J₀′=−(log u+XJ₀)/A，ν′/ν=X/A。

因 Q_n=1+XP_n−A P_n′，精确有

**d_u[ν(J₀−P_n(X)log u)]
 =−ν[Q_n(X)log u/A+P_n(X)/u]。** (FullLog)

未知period常数已因ν归一化从导数中消失。这个式子是完整 period+log 合成，不是单独半步项的推测。

## 2. 好p下的端点精度

取 p≥5，p∤2T，p²>2m_n+2；沿目标未分歧p-adic局部分量。u_a、A_a、ν_a为单位，ν(u_a+h)取与原ν_a一致的平方根分支。已审系数格给 P_n、Q_n 的系数赋值≥−e，e=floor(log_p(2n))≤1。

在u_a处，原Hermite条件给

P_n(X_a)=0，P_n′(X_a)=1/A_a，P_n″(X_a)=3X_a/A_a²，

以及Q_n(2−u)在u_a的零阶至少2n。前两导数由Q=0、Q′=0直接解出，所以即使部分高次系数有单p分母，这两个局部系数仍为p单位。

对 h∈pO，积分 (FullLog) 得

**ν(J₀−P_nlogu)(u_a+h)−其在u_a的值
 ≡ν_a h²/(2A_a u_a) modp³。** (Flat)

精度证明：ν/u和ν/A的局部Taylor系数均p整。P的线性、二次系数p整；三次以后系数≥−e。积分后第N次项的赋值至少N−e−v_p(N)，N≥4，因此p≥5时至少3；线性P项给显示h²项，二次项至少p³。Q项从次数2n开始；常logu_a有额外p，log(1+h/u_a)第l项只付l的p分母。结合n≥1、e≤1及e=1只在2n≥p时出现，所有log积分项至少p³。没有把形式高零阶直接当成未计分母的p-adic高阶。

因此真正log槽不产生一阶h项。若把(Flat)除以p²，它仍有明确的二次单位商项；本文不提前把这个归入某个Frobenius权重，归一化须在完整链映射中结算。

## 3. 代数部分的统一Taylor界

一般角paired公式给 Atilde_n∈Q[u]（允许固定数域单位因子也不影响论证），其每个系数在上述p范围赋值至少−2：

- 径向 μ_j 的完整阶乘式至多两层p
- P_n系数至多一层，harmonic H_m或一次弦积分各至多再一层
- 首一Chebyshev基和精确Laurent对合除法不加p分母

这里不先用 P_n(X_a)=0，故适用于节点邻域，而非仅一个值。ν的局部展开p整，所以 G_n(u)=ν(u)Atilde_n(u) 的全部局部Taylor系数也≥−2。

对 h=pt，Taylor中的k≥2项均整，故

**p[G_n(u_a+h)−G_n(u_a)]≡t·p²G_n′(u_a) modp。** (Taylor)

合入(Flat)，同一式对完整νJ_n的差也成立。该式已经把完整period/log部分和代数部分一起计入；它不允许用log槽消失去删除G_n′。

## 4. 原triangle的端点导数

令原triangle顶点为0、1、e^(iθ)，原 Fn为固定homogeneous polynomial。νJ_n等于该面积积分除以固定sinθ_base。对θ作domain variation，沿变动射线的Fn值为r^(2m)Q_n(2cosθ)，在本原θ处恒为0；因此只剩弦的通量。

弦参数 x=1−(1−cosθ)v、y=sinθ·v。边界速度与切向的行列式为−(1−cosθ)v，且

1−r²=2(1−cosθ)v(1−v)。

故

d_θ(面积积分)=−½∫₀¹ Fn(chord(v))/(1−v)dv。

再用 dθ/du=1/(2sinθ)，得到 (Derivative)。Fn在弦两端有足够高零阶；该导数可由截去小端点邻域后取极限严格得到。原 P=Q=0还使(FullLog)的导数为0，所以此值也等于G_n′。

这是原同一Fn的完整导数，不是把参数导数从未知period关系中推出来。

## 5. M=4：完整homotopy精确出现 q_p(2)

此时f=X，原primitive权重精确为 Fn=(2xy)^(2n)/b_n，b_n=binom(2n,n)/4^n。取原θ=π/2，则u₀=2、A₀=4、ν₀=1，弦x=1−v、y=v。

Beta积分给

**G_n′(2)=−4^(2n−1)(n!)²(2n−1)!/(4n)!。** (M4D)

取好p≥5和整数 ceil(3p/4)≤n≤p−1。此时n!无p，(2n−1)!恰一p，(4n)!恰三p，所以v_p(G_n′)=-2。所需p²>4n+2也成立。

定义完整germ homotopy

Δ_(p,n)=νJ_n(2^p)−νJ_n(2)，

在2的p-adic小圆盘内，使用同一原Fn及(FullLog)确定的germ。任意加性period初值相消。两端参数分别来自普通power Frobenius和固定基点Frobenius；后者的倍率是2^(1−p)∈1+pZ_p。

h=2^p−2=2p q_p(2)，所以(Taylor)给

**pΔ_(p,n)≡C_(p,n) q_p(2) modp，
C_(p,n)=−2p²4^(2n−1)(n!)²(2n−1)!/(4n)!∈Z_p^×。** (M4F)

并且Δ≥−1，因此 q_p(2)非零当且仅当Δ有真实单层分母；q_p(2)=0则Δ整。这是所有该范围p,n的符号证明，不是素数扫描。

## 6. M=3：完整homotopy精确出现 q_p(3)

此时f=X²−1，d=3，原Fn=H₃^(2n)/b_n。取θ=2π/3，u₀=3、A₀=3、ν₀=1。原弦上

H₃=(3√3/2)v(1−v)(1−2v)。

利用v↔1−v对称，再令t=1−2v，

∫₀¹v^(2n)(1−v)^(2n−1)(1−2v)^(2n)dv
=4^(−2n)B(n+1/2,2n)
=(2n)!(2n−1)!(3n)!/[n!(6n)!]。

因此

**G_n′(3)=−3^(3n−1)n!(2n−1)!(3n)!/(6n)!。** (M3D)

对p≥11及 ceil(5p/6)≤n≤p−1，相关阶乘p次数依次为0、1、2、5，故仍v_p(G_n′)=-2，且p²>6n+2。

定义Δ_(p,n)=νJ_n(3^p)−νJ_n(3)，h=3p q_p(3)。于是

**pΔ_(p,n)≡−p²3^(3n)n!(2n−1)!(3n)!/(6n)!·q_p(3) modp。** (M3F)

显示系数为p单位。同样Δ的真实单层当且仅当q_p(3)非零。

## 7. 对无限分布和原raw预算的准确含义

若要把这些endpoint homotopy的prime成本用“几乎所有素数”或正密度填满，至少须控制对应base2/base3非Wieferich素数。PNT不提供该信息。Silverman的经典结果在abc假设下给无限多个；近期一手研究的引言仍明确指出相应无条件无限性问题未解决。

参考：J. Silverman, *Wieferich’s criterion and the abc-conjecture*, JNT30(1988),226–237，
https://www.sciencedirect.com/science/article/pii/0022314X88900194

H. Graves, B. Weiss, *The abc conjecture implies infinitely many non-Wieferich places for fixed bases in number fields*，2025，Introduction，
https://arxiv.org/pdf/2503.19144

还须区分：某个端点取值写成剩余域中的Frobenius像，不等于其指定u-germ的导数为0。这里用的是完整paired公式定义的canonical germ；(M4D)/(M3D)给出p²νAtilde的导数非零，严格否定对该germ自动降一层的捷径，不比较任意修改离开节点的多项式代表。

本稿证明的是完整endpoint correction中这些项实际留下，不能由period−Plog槽抵消；不是单独半步项的形式系数。但它仍**不是**最终原 A_n 的第一copy密度：完整Frobenius/Bockstein链还含weight/coefficient及其它homotopy校正，可能与此项相消。也可改用已找到的同对象polynomial increment路线，避免把这种parameter homotopy当成独立分母。

M3、M4的原关系维度本身简单；这两族是全参数lift机制的严格测试，不是主猜想的反例或全部构造的no-go。一般M的可执行输入是(Derivative)+(Taylor)，对完整原方向先求和后再研究其系数与其它校正。不能共轭未知period关系，也不能用generic非零隐藏上述剩余分布要求。
