# 完整 Raw 与 polynomial increment 的相对链同伦及第三层抵消

2026-10-01。独立新稿，已通过独立审读，见 [PRIMITIVE_RAW_INCREMENT_CHAIN_HOMOTOPY_REVIEW_ZH.md](PRIMITIVE_RAW_INCREMENT_CHAIN_HOMOTOPY_REVIEW_ZH.md)。保持同一原 P_n、Q_n、实际最终固定s和raw A_n；不改变已经审定的profile。这里补出表示之间的显式相对0-cochain，不能只将相等积分当成Frobenius链映射已自动完成。

## 0. 结果

同一角下，旧完整Raw增量多项式1form记ω_raw，新inverse-CRT polynomial increment记ω_inc。精确有

**ω_raw−ω_inc=dE_n，E_n∈K[v]，E_n(0)=E_n(1)=0。** (Homotopy)

E_n显示公式在§2。它证明这两个原对象在interval相对复形中相同，且给实际p-lift所需的primitive，而非把circle exact直接当triangle零。

在好p、p²>2(m+d)+2时，pω_raw与p²E_n均整。因此新表示可能出现的表面第三层满足

**p²ω_inc modp=−d(p²E_n modp)，**

是明确的relative boundary。其后一次真实除p回到pω_raw，公式在§4。第三层不能被机械加入完整原预算。

## 1. 统一变量与两个真实1form

取n≥1，且n与n+1均处于所选最终固定s的适用范围；明确要求degS_n、degS_(n+1)≤s。这是实际degree-compatible状态的结论，不将其无证推广到任意状态。固定原角ζ，X_a=ζ+ζ⁻¹，u=2−X_a。沿弦置

z(v)=1+(ζ−1)v，w(v)=1+(ζ⁻¹−1)v，
q(v)=zw=1−u v(1−v)，x=(z+w)/2，X(v)=2x/√q。

所有下式的半整数幂都以奇多项式P配对，最终是原K多项式。固定最终s，m=dn+s/2，m_(n+1)=m+d。

P_n在目标X_a为0。已审完整弦算子因此精确简化为

B_m(P_n)(v)=−v q(v)^(m−1/2)P_n(X(v))q′(v)/(1−q(v))。

定义

R_n(v)=−½Σ_(j=1)^m q(v)^(j−1)/j+B_m(P_n)(v)，

则∫₀¹R_n=A_(n,a)。因此

ω_raw=(R_(n+1)−R_n)dv。

另一方面，已审 polynomial increment 用

P_n^Δ=P_(n+1)−P_n=fW^n𝒬_n(S_n)

给同一完整1form

ω_inc={−½Σ_(j=1)^d F_(n,a)(v)q(v)^(j−1)/(m+j)
             +B_(m+d)(P_n^Δ)(v)}dv， (Inc)

其中F_(n,a)(v)=q^mQ_n(X(v))=Fn在原弦上的值。这正是inverse-CRT式的第二项，不另换权重。两种输入均为多项式，实际端点分母已完整整除。

## 2. 显式相对primitive

置

U_n(v)=v q(v)^(−1/2)P_n(X(v))。

临时U可为有理函数，但基本微分恒等式是

**𝒟(P_n)(X(v))=2q(v)U_n′(v)。** (Angular)

例如由√(4−X²)=2sinθ·v/√q及dφ/dv=sinθ/q可直接验证；其符号为正。

定义

**E_n(v)=U_n(v) Σ_(j=1)^d q(v)^(m+j)/(m+j)。** (E)

因degP_n≤2m−1，每项 v q^(m+j−1/2)P_n(X(v)) 都是degree≤2m+2j的多项式，故E_n∈K[v]、degE_n≤2m+2d。v=0的前因子给E_n(0)=0；v=1时q=1、P_n(X_a)=0，故E_n(1)=0。即E_n∈v(v−1)K[v]。

现在由B_(m+d)(P)=q^d B_m(P)，直接相减(Inc)与Raw，得到

ω_raw−ω_inc
 ={½Σ_(j=1)^d q^(m+j−1)(Q_n−1)/(m+j)
                  +(q^d−1)B_m(P_n)}dv。

代Q_n−1=𝒟(P_n)=2qU_n′，再用

(q^d−1)B_m(P_n)=U_nq′Σ_(j=1)^d q^(m+j−1)，

右边恰为dE_n。这证明(Homotopy)，包括两端primitive值，而不只证明相差某个未指定exact form。

## 3. 完整整格与唯一径向共振源

取好奇素数p∤2T，p²>2(m+d)+2。原系数格给pP_n、pP_(n+1)整；所有j≤m+d的小积分分母最多一层p，弦算子的首一/精确除法不添分母。因此

pR_n、pR_(n+1)∈O[v]，pω_raw∈O[v]dv。

(E)的每项至多再除一个m+j，故p²E_n∈O[v]，并仍有两端值0。完整系数格可以直接取

2T L_(2n)·lcm(m+1,…,m+d)·E_n∈O_K[v]。

由于 L_(2n) 与 lcm(m+1,…,m+d) 各自整除 L_(2(m+d))，上述清分母整数整除原已用的 2T L_(2(m+d))²。因此这项homotopy在全部素数（含固定坏素数的原2T因子）都不超过该两层共同格，不仅是好大素数的局部估计。

若另有p>d，则区间m+1,…,m+d至多含一个p倍数。令Θ_n=pP_n modp。

- 没有m+j被p整除时，p²E_n≡0
- 若唯一j满足m+j=ep，则e为p单位，且

**p²E_n(v)≡ v q(v)^(ep−1/2) Θ_n(X(v))/e modp。** (ResonantE)

该显示式仍是多项式：ep=m+j，j≥1保证全部q幂非负。不能把其半整数写法误作额外根扩域。所有角可以在各自未分歧局部分量使用，并在原方向求和前保留ν_a。

## 4. 表面第三层如何被真实Bockstein移除

由(Homotopy)，

p²ω_inc= p²ω_raw−d(p²E_n)。

模p时第一项为0，故Cartier必杀p²ω_inc的class；更准确，它的primitive就是−p²E_n modp，并且属于interval相对0-cochains。

这也给下一层的指定lift，而非任意选择：取Z_n=−p²E_n，则

**[p²ω_inc−dZ_n]/p=pω_raw。** (LiftReduction)

右边整。因为Z_n(0)=Z_n(1)=0，加入该homotopy不产生额外endpoint logarithm、cyclotomic unit常数或未知period。这里先清p²再作除p；不能在E_n尚有p分母时直接宣称modp exact。

对完整积分，p²ω_raw的系数至少有一p，而其次数小于p²，因此积分最多再付一p。所以原increment最多双层；新振幅的两层系数乘一次积分所暗示的三层被上述显示相对boundary完全消掉。

若还需判定双层消去后的第一copy，必须继续对pω_raw或其相同cohomology lift作完整模p²计算。本文不把Cartier class为0等同于原积分整；它只把确实多算的一层及其primitive精确移除。

## 5. 与圈两态Bockstein、log槽的接口

圈侧已审T_(n,δ)真实p-Bockstein落到T_(a,δ′)。本稿补出原Raw→ordinary polynomial increment的相对链同伦及其实际整lift；两者可以使用同一Θ_n和(ResonantE)接续，而无需把q-pole的log项独立清分母。

interval两项复形为

v(v−1)O[v] → O[v]dv，映射d。

其modp Cartier和真实除p必须保留primitive端点。这里E_n两端已经逐点证明为0，故这个必要条件实际满足。对保持0、1的任何合法Frobenius lift，其pullback及同伦仍具有零端点；由这次表示转换引入的log/Fermat常数在完整相对边界中精确抵消。

但未证明整个圈→triangle Frobenius链图已经闭合：circle低参半步的period/log数据、ordinary polynomial权与系数的p-adic lift、累加increment恢复原A_n仍须继续结算。尤其同一个代数结果可能用包含Fermat quotient的另一种gauge表示；本稿只证明转换这两个已经指定的原表示不会改变raw类，不宣布其真实prime层不受其它算术约束。

所有原方向 q_aν_a 的组合须在同一局部分量完整进行。本稿未给一般nonkernel密度或first-copy非零分布，未改变主猜想状态。
