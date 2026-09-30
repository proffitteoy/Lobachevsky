# 未归一化完整辅助数的大素数双层 profile 与 simple-pole Dwork 降阶

对象：[原正幂族专用binomial格](GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_ZH.md)、[大素数profile](GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md)、[真实第二层密度](GEOMETRIC_SECOND_LAYER_DENSITY_ZH.md)。这些属于原 H_L^(2n) 族，不自动套到 primitive W^nS_n。

2026-09-30。独立续稿，已独立审核通过，见 GEOMETRIC_LARGE_PRIME_PROFILE_REVIEW_ZH.md。固定同一个未除 b 的 a_{n,t}(q)=−Σq_aν_a A_{n,t,a}；此前已审报告不改。

## 0. 输入、输出和未决部分

固定 M、L=M/gcd(M,2)、m=Ln、0≤t≤2n。取奇素数

p∤2M，p²>2m+2。

本稿不再要求 p>2n。所有 factorial 参数小于 p²，原完整 A 在每个好素理想至多有 p^{-2}。下文给：

- 全参数 base-p carry 的自动单层条件；
- 完整 p^{-2} 系数的有限 Cartier 公式；
- p^{-2} 消去后，模 p² 的精确剩余判据，区分 p^{-1} 与整性；
- t=0 时真正闭合的 Dwork 降阶，第二层由固定低 degree 代数数决定；
- 自动 carry 的全大素数 PNT 积分上界。

有限域剩余系数可能消去；本稿不以“generic非零”替代它。完整最小理想及净量仍未全部求出。

## 1. 两位数字与 γ 的精确 valuation

写

n=ap+b，m=Hp+u，t=Tp+c，k=Kp+d，
0≤b,u,c,d<p。

m<p²/2，故所有高位小于p。令 ε_n=1_{2b≥p}。Kummer 给

v_p binom(2n,n)=ε_n，
v_p binom(m,t)=1_{c>u}。

Euler 系数有一个无需 binomial-row 上界的确切式

γ_{t,k}=(-1)^{t-k}(m-k)!(k-1)!/[2(m-t)!t!]。

因此

**v_pγ_{t,k}=1_{c>u}−1_{d>u}−1_{d=0}。**             (GammaDigit)

尤其 γ 含一个 p 分母，当且仅当

c≤u 且 (d=0 或 d>u)。                               (BadK)

若 c>u，则全部 γ 均 p 整。这是完整低位判据，不是逐层乘 Lcm。

## 2. raw A 的两条自动 gcd

### 2.1 外部 binomial 有 carry

若 c>u，外部 binom(m,t)含p，A₀至多双层；全部 γ p整、每个边界积分至多单层。因此

**v_𝔭(A_{n,t,a})≥−1，对所有 a、𝔭|p。**                (Auto1)

### 2.2 中央 carry 且 t<p

若 ε_n=1，则 b_n=binom(2n,n)/4^n含p，抵消径向的第二层。非径向频率有p分母时 j≡n modp；Lucas 的低位 binom(2b−p,b)=0，故其系数也含p，取消该频率分母。其它频率本来p整，所以完整 A₀最多单层。

若又 t<p，γ 全部p整，故

**ε_n=1、t<p ⇒ v_𝔭(A_{n,t,a})≥−1。**                  (Auto2)

该证明对 n≥p 也成立，不仅覆盖 n<p≤2n 的旧窗口。它未声称 ε_n=1、t≥p 时边界和自动整齐抵消；该区域由后面的完整 Cartier 残余判断。

另外 m<p≤2m 时 raw A 至多单层；p>2m 时不存在这些好素数分母。

## 3. 完整 simple-pole 的双层首系数

令 Z=ζ_M^aangle，z(v)=1+(Z−1)v，w(v)=1+(Z^{-1}−1)v，X=Z+Z^{-1}。对0≤j<n设

r_j=L(2n−j)，s_j=Lj，λ_j=(-1)^{n+j}binom(2n,j)/4^n。

沿用已审弦多项式 C_{r,s}(Z,v)，定义

P_j(X,v)=[C_{r_j,s_j}(Z,v)−C_{r_j,s_j}(Z^{-1},v)]
          (1−2v)/(Z−Z^{-1})。

它是整系数多项式；在 Z 的本原值，端点插值项已经完整相消。设 𝒞_p 是已审一次 Cartier 积分泛函。则完整首系数为

**T₀(X):=p²A_{n,0,aangle} modp
 =−b_n C_p(X)S_H(X^p)
  +Σ_{e=1}^{a} [λ_{n-ep}/(2Le)]·𝒞_p(P_{n-ep}(X,v))。** (Top0)

所有显示系数在此式中取modp；e<p，故2Le可逆。非共振频率不能贡献第二层，故没有漏项。

若 ε_n=1，b_n及全部 λ_{n-ep}均为0，重得 Auto2 的 simple-pole部分。若 ε_n=0，Lucas 还给

λ_{n-ep}≡(-1)^e binom(2a,a−e)binom(2b,b)/4^{a+b} modp。

## 4. simple-pole 的真正 Dwork 降阶

定义低 degree 权重

W_{a,l}(x,y)=(x²+y²)^l H_L(x,y)^{2a}，
l=⌊Lb/p⌋，H=La+l。

它旋转不变、共同 period 系数为 b_a=binom(2a,a)/4^a。记其完整代数余项为 A[W_{a,l}] (X)。a=0时这是径向权重，A[W_{0,l}]=−S_l；a=l=0时为0。

使用无p次根 Cartier 算子 𝒦_p。令 T(v)=zw=1−αv(1−v)。恒等式

T^{Lb}(1−2v)dv/[v(1−v)]=−T^{Lb}dT/(1−T)

使一次 Cartier 完全显式：

𝒦_p[-T^{Lb}dT/(1−T)]
 =−T_{X^p}^{l}dT_{X^p}/(1−T_{X^p})。

共振项 j=n−ep 的其余部分是 p 次幂因子；提出后，分母 Z−Z^{-1} 转成 Z^p−Z^{-p} 时恰带 C_p(X)。所以 (Top0) 合并成

**p² A_{n,0,aangle}≡b_b C_p(X_aangle)
             A[W_{a,l}] (X_aangle^p) modp。**           (Dwork0)

ε_n=1时 b_b≡0，等式仍成立；ε_n=0时这是整个非径向共振和的真实求和恒等式。因为2H<p，低 degree 余项的所有分母都是p单位。

定义其方向辅助数

𝒜_{a,l}(q)=−Σ q_aangle ν_aangle A[W_{a,l}] (X_aangle)。

则

**p²a_{n,0}(q)≡b_b ν_p σ_p(𝒜_{a,l}(q)) modp。**       (Direction0)

因此对固定 a,l 的区间，ε_n=0且𝒜_{a,l}(q)≠0时，除固定有限坏素数外每个𝔭的赋值恰为−2；为0时第二层真消去。这里的零测试是固定代数数的精确零测试，不是扫描随p变化的有限域数。

在 x=n/p 的任意固定截断 x≤R 内，a=⌊x⌋、l=⌊L{x}⌋只有有限组。故 t0的第二层有真正有限代数 profile。x>R的全部好素数对有理共同分母的log/n贡献最多2/R+o(1)；对分母理想log Norm/n的界再乘[K:Q]。可在PNT之后令R→∞；不需要对随a增长的Norm坏素数作无依据的一致排除。

## 5. 高极点完整双层 profile

令 F(v)=H_L(chord(v))^{2n}，α=2−X，
E_k(v)=F(v)/[v^k(1−v)^k]。

E_k先按完整端点消失作多项式除法。定义

Ω_p(N)=N!/p^{⌊N/p⌋} modp
       =(-1)^{⌊N/p⌋}⌊N/p⌋!(N modp)!。

对满足 (BadK) 的 k，设

r_{t,k}=(-1)^{t-k} Ω_p(m-k)Ω_p(k-1)/[2Ω_p(m-t)Ω_p(t)]。

它精确等于 pγ modp。于是

**p² A_{n,t,aangle}≡(-1)^t binom(m,t)T₀(X)
 +Σ_{k满足BadK} r_{t,k} α^{-k}𝒞_p(E_k) modp。**        (TopFull)

任意 q 必须在右侧完整求和后再判非零。此公式保留 t≥p 时真正可能出现的边界第二层。

为按数字压缩 F，令 G(v)=H_L(chord(v))²∈K[v]。有

F(v)≡G^{σ_p}(v^p)^a G(v)^b modp。

k=Kp+d后，高位因子从 Cartier 提取中提出，低位只需 G(v)^b/[v(1−v)]^d 的 Cartier 像。高位a,K在x≤R时有固定上界；当K=2a+1时可暂有一个v(1−v)分母，但完整端点消失保证最终多项式，不能忽略此抵消。

这给有限 digit/profile 编译：自动 carry 条件先判，剩余由明确低位 Cartier 系数判断；本稿未将这些剩余系数默认非零。

## 6. 第二层消去后的严格单层/整性判据

在未分歧环 O_K/p² 及其各𝔭局部分量中保留原 ζ_M 的精确 lift，展开已明确的三块：径向矩、非径向完整弦项、Euler完整边界。各单项最高只有双p分母。所有 factorial参数小于p²，可用

Ω_p(ap+b)≡(-1)^a a!b![1+ap(H_b−W_p)] modp²，
W_p=((p−1)!+1)/p，H_b=Σ_{j=1}^b1/j。

这是 Wilson 分块的直接展开；0≤a,b<p。它给完整

R₂(n,t,q)=p²a_{n,t}(q) modp²。

具体规则是：valuation≥0项丢弃；valuation−1项只取单位部分modp再乘p；valuation−2项取单位部分modp²。完整方向求和后：

- R₂ mod𝔭非零：真实分母指数2；
- R₂ mod𝔭为0，在对应未分歧𝔭局部分量中除以p后非零mod𝔭：指数1；
- R₂ mod𝔭²为0：在该处整。

这是精确判据，不是只给上界。显式整块 Wilson 项在第一层相消时有共同系数，但低阶 factorial单位、harmonic和及代数单位lift仍需保留；不能据此声称所有 Fermat/Wilson 型依赖都已消失，更不能假定下一层有无限非零素数。

## 7. 自动 carry 的全大素数积分预算

取t/n→κ∈[0,2]，x=n/p。定义

Δ_{L,κ}(x)=⌊Lx⌋−⌊κx⌋−⌊(L−κ)x⌋∈{0,1}，
C_κ(x)=1_{ {x}≥1/2 }1_{κx<1}。

自动单层的联合指示为

U_{L,κ}=Δ_{L,κ}+(1−Δ_{L,κ})C_κ。

这只是自动gcd envelope；TopFull为0可进一步降低，不能反向认定U=0就一定双层。

外侧m<p≤2m先降为单层，另外使用U，PNT与统一尾界给未归一化同一a的有效上界

limsup log N d(a_{n,t}(q))/n
≤[K:Q]·𝔅(L,κ)+κlogΦ_M(1)，

**𝔅(L,κ)=log4+3L−∫₀^∞ U_{L,κ}(x)dx/x²。**           (Budget)

固定坏素数2及M用既有4^nα^t保证单列，小素数p≤√(2m+2)的其它Lcm部分为o(n)。在有限x截断，floor边界有限且端点误差无碍；尾部≤2/R，故这里没有将仅有限x的公式偷偷外推。

另有标准floor积分恒等式

∫₀^∞Δ_{L,κ}(x)dx/x²=L H(κ/L)，

可由两位Kummer加Stirling、或直接对floor差分积分证明。因此也可写为3L加显式熵节省与不重叠的central窗口节省。

κ=0时Δ=0，且

∫₀^∞1_{{x}≥1/2}dx/x²
=Σ_{j≥0}[1/(j+1/2)−1/(j+1)]=log4。

所以 **𝔅(L,0)=3L**：原raw辅助数的真实common-carry gcd恰抵消4^n的线性成本，不需要先改成另一个归一化对象。

## 8. 仍未宣称的内容

本稿给全部大素数的精确双层编译式及自动step预算；t0第二层进一步降为固定代数 profile。尚未为一般高pole剩余 Cartier 系数或modp²单位和证明统一非零/零判据。因此没有完整最小理想的闭式，也没有证明与全部实嵌入合并后的净量为负。

Dwork/Cartier原文的整值与全阶同余前提仍不被自动援用；本稿使用的是已写出的 Lucas、Wilson、exact differential 与 Cartier 提取恒等式。
