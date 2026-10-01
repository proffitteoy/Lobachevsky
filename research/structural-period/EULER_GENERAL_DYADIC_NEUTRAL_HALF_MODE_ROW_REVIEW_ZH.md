# 一般方向两尺度neutral与half-mode行：独立审读

2026-10-01。审读 EULER_GENERAL_DYADIC_NEUTRAL_HALF_MODE_ROW_ZH.md。
SHA256：a7a9fae4ed7de5bc8b6a692ef227309b780594803c2a62b0fa390184e437823f。

**结论：通过，无需修订。** 认证明确包含额外有理条件Δ(c)=0，不把forcing固定偷换成scalar固定。未修改被审源，任何随后出现的Kubert修正不属于本认证。

## 1. 有理算子与唯一性

R是单位指标乘2^−1的有限置换，保持奇空间，R^h=I。有限几何和给B=(I−2R)^−1且分母1−2^h非零。R、B均可逆，所以A=−2RB也可逆；直接计算A+B=I、A+2RB=0。

因此u=Ac、v=Bc都非零、仍为有理奇方向，且u+v=c是系数层面的精确恒等式。η线性性直接给η_u+η_v=η_c，不需要从η_c=0导出η_(Rc)=0。

由已审完整coset公式，任意两尺度u,v的C^M forcing差为−2π(HG_(u+2Rv))。canonical forcing在奇方向上已证忠实，所以C^M forcing固定 iff u+2Rv=0。联立u+v=c唯一得到上述A、B。

唯一性仅限于这两个明确系数约束下的两尺度模型；不声称所有可能的neutral或period-annihilator修正都被此参数化。

## 2. 原C∞常数与额外half-mode

原S-cocycle中的C_(0,1−a/M)直接为

2π² B̄₁(1−a/M)B₂(0)=(π²/3)(1/2−a/M)。

这就是正文C∞；其对a↦M−a变号，是π²乘有理行。它不是η值。

在∞，HG_u贡献η_u的log-mode和−3C∞(u)的half-mode；HG_v(2τ)的η log coefficient仍为η_v，而constant half-mode多一个scale2。故原η_c=0消去全部leadinglog，剩half coefficient正比于

Δ=C∞(u)+2C∞(v)=2C∞(I−R)(I−2R)^−1c。

forcing已固定使C^Mf_new−f_new属于Legendre二维齐次核。M奇时C^M使Q^1/2变号。因此若Δ≠0，差的half leading coefficient非零，不可能scalar固定；若Δ=0，函数及该差均为o(Q^1/2)，而非零齐次解必有Q^1/2 logQ或Q^1/2项，故差恒零。

这证明正文iff，而不只是Δ=0的充分性；原η_c=0是该iff去掉log-mode的必要前提之一。

## 3. Δ确为非零有理行

B可逆且与R交换，Δ恒零 iff C∞(I−R)=0。取a=1，R1=(M+1)/2，两个C∞值之差恰为π²(M−1)/(6M)≠0；在odd基中只多同一个非零factor2。

所以Δ的kernel维数恰为φ(M)/2−1。Rc=c时u=2c、v=−c、Δ=0，恢复旧构造；Rc=−c时u=2c/3、v=c/3、Δ=4C∞(c)/3，额外条件仍不能删除。M3的奇空间为一维，所以kerΔ=0，正文小level限制正确。

## 4. 最小odd支持为何给真实非零primitive频率

v≠0且odd，M奇使每对a、M−a中恰有一个odd代表。因此存在正文a*，即完整1,…,M−1指标中最小的odd非零支持。它不必在上半区间。

R_v cusp级数中指数分子a*<M的coefficient，来自m·a=a*的项；因此m、a都odd。任何proper divisor a<a*都因minimal odd支持而系数为0，剩下a=a*、m=1的非零项。更小even支持不能产生odd numerator。分母的额外geometric-series项增加至少M，也不可能贡献这一index。

最高尺度R_v(T/4)于是给非零target指数a*/(2M)。原尺度项的指数分母除M，其在2M格点上numerator为even，不能取消该odd numerator。theta后续整数幂也不能移到a*<M这一位置。因此实际函数非零、target阶恰2M。

在∞，对应指数为(M+a*)/(2M)。M、a*均odd，约去2后仍与M互素；该项不被原尺度的另一dyadic residue或其它同尺度项取消。若Δ=0，已知C^M固定，而此非零项又迫周期为M的倍数，所以实际∞阶恰M。

这里无需假设a*<M/2，也没有错误地采用可能为even的最小上半代表。

## 5. 完整Euler环与root边界

Δ=0后，原实际C-cyclic空间满足C^M=I。b奇、b∤M给z^M≠1和z≠z^−1，故已审full四块的cyclic inverse与Chebyshev公式适用。N=lcm(M,b)使三块严格返回；原dyadic target无pole，最后一次target不变period全纯，第二闭target period恒零，遂得到完整scalar固定(BA)^N Y_new=Y_new。

N/M为奇数，所以2M-root相位是−1。A、B^(2M)固定与finite cusp可填也保留。选取的下界子群仍只有base A-cycle、宽2M B-cycle和交替桥，所有origin cusps的M-root phase为1，M-root ceiling未被打破。

M3非零方向已被Δ排除，其余可用奇M≥5符合已审two-puncture R<e的数值条件。本结论没有计算完整scalar stabilizer。

## 6. 首频与good-prime profile重新计算

从G=F−2F(q²)逐项代入得

G_u(q)+G_v(q²)=F_u(q)+F_(v−2u)(q²)−2F_v(q⁴)。

把分母统一写成n²(1−q^n)，尺度2贡献factor4，尺度4连同−2贡献−32，故A_eff公式准确。该numerator周期4M。

对p odd、p∤M，divisibility by2或4不变，且有理u、v使

A_eff(pn)=σ_p A_eff(n)。

u非零，odd整数覆盖全部modM类；在odd n时A_eff=A_u，不可能恒零。因此m*存在。它必须从新方向重新登记，不能沿用原c的m₀。

对充分大的good p（还避开固定有理分母及Norm A_eff(m*)），n=m*p处的唯一首个p²分母项来自divisor m*p。其numerator为σ_pA_eff(m*)，在所有所需places为unit；proper divisors对应小于m*的index，均为0。所有更小nome indices没有p分母。由q=r²及原integer t(r)、H坐标规范，实际t-Taylor的首witness恰在2m*p。

同一covariance反复用于p^k：若A_eff(d)≠0且p^k|d，则去掉p^k后的index仍非零，至少为m*。所以good-prime共同格按d_floor(N/(2m*))²控制；首witness的PNT下界给同一leading rate1/m*。这解释了为何不只是找到一个非零样本，而是保留了完整首层LCM论证。

互补rational Euler因子在dp、d=2m*固定的序号为p-unit（p充分大），故不会取消该首层率。固定算子分母只影响有限primes，不引入新的linear good-prime费用。

## 7. 字段、odd bad primes及负预算范围

R只重标原M单位，A、B有理，故所有新Taylor coefficients仍在K，无新增roots。本文不把固定有理分母误算为指数成本。

对odd p∤M，新nome series在odd索引恰为F_u的系数。u非零，原periodic Lambert子列的boundedness反证可直接应用；结合原d_n²界及integer nome/H变换，新的物理t-radius在每个这些places恰1。这里没有声称p=2或p|M也由同一odd-index证明覆盖。

因此β=1/3、3∤M时实际3-adic双kernel radius为1/27。其它参数的kernel valuation公式照旧，但与M相交的bad primes还须单独证明原半径，不能自动登记同样收益或成本。

在已证M-root、原unit finite discs协议内，logR<1而固定3处成本log27>1，故该直接预算仍负，1/m*还须另扣。这不排除其它finite discs、neutral修正或mixed-word机制。

## 8. 认证终点

本稿确将doubling-invariant假设放宽为明确codimension-one有理行Δ=0，同时严格保留原η。Δ≠0时只有forcing固定，当前两尺度方案不提供M阶scalar infinity环。

尚未冻结的任何Kubert correction、额外尺度修复或all-direction构造均不属于本次认证；不得据本文已审结论提前宣称它们成立。
