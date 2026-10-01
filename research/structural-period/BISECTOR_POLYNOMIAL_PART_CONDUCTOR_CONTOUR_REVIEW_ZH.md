# Polynomial Abel族：conductor交叉格与精确contour独立审定

2026-10-01。结论：修正一处局部单位说明后通过。

初审源：`BISECTOR_POLYNOMIAL_PART_CONDUCTOR_CONTOUR_ZH.md`。
初审SHA256：`ba7cc89c1a9b0712697ff8a06caeea4a62d1b737b85a57a0652f3b9433346205`。

最终被审源SHA256：`6bf7531296bd456625ad5f27e0aa4d7570f4fe122759d7d0efc883167d99acfd`。

## 1. 已修正的单位句

初稿§3称intrinsic素数处“两个polynomial clearing都在p处为unit”。对显示的D_safe这不成立：H=Mn≥p，故其中L_H²有p²因子。D_mono在p>2N、p∤M时确为单位，所以gcd(D_safe,D_mono)也为单位；这已经足够保持原intrinsic residue。亦可使用前稿更小的tail专属L_(2N)L_D清分母，但不能将它与显示D_safe混称。

作者已仅修改该解释句，不改变Sharp、Rate、Abel-contour或内生非零结论。逐字节逆替换这一句后，SHA256精确恢复初审值；其余源正文不变。以下全部审定使用正确的gcd单位论证。

## 2. 原实kernel的moments及conductor

生成函数z/(1−2cosθ z+z²)代z=e^t后恰为1/[V+2(cosh t−1)]，故解析延拓在t=0存在且为偶函数。逐阶比较导数给正文Mom的binomial系数与负号。归纳得到S_(2r)∈V^−1 Z[2/V]，其在2/V中的次数至多r。

非prime-power M时Norm(V)=1，所以V是单位。2-power时唯一素理想处v(V)=1、v(2)=h，故2/V整，而2清掉初始V^−1。odd prime-power时2为单位，(p)为(V)^h乘单位，因此p^ceil((floor(d/2)+1)/h)同时清掉次数≤d的全部moments。乘原固定ν权重不增添随n增长的分母。这个证明覆盖所有角、共轭及素理想。

H_M(d)是明确上界，未声称每阶moment均取满。

## 3. 两个完整tail格的交叉

R的numerator是n!/(N!)²乘整多项式，denominator首一整。monic division不会新增系数分母，故F=(N!)²/n!同时清B̃及B̃′。F为整数，因为N≥n。结合上节，D_mono=F H_M(d)清掉整个polynomial Abel tail。

旧D_safe也独立清同一个完整tail。由整数Bezout，gcd(D_safe,D_mono)仍清该tail。与完整harmonic部分的D_harm取lcm，确得Sharp；这是两个已证清分母整数的格运算，未猜测未知numerator gcd。

D_sharp含M^n，故D_sharp Q为非零整数；归一化period1仍须保留其完整素因子。

## 4. 全M显示清分母率

在指定子列N/n→1+1/M、d/n→α=1+2/M，且2N≤Mn。p∤M时，D_safe除LCM外的因子只支持M-primes，因此Sharp的估值恰为2v_p(L_(Mn))；这些素数及其幂总贡献2Mn+o(n)。

固定p|M时，Legendre给v_p(F)=αn/(p−1)+O(logn)。H_M只在odd prime-power情形增加αn/(2h)+O(1)。旧safe的线性率严格更大，故gcd选择mono率，Sharp再与harmonic的e_p n比较，得到正文max公式。

逐项分类：M=3在p=3处率5/3，超过e₃=1；v₂(M)=1的非prime-power M在2处率α，超过1的部分2/M；所有其它情况不超过e_p。因此正文ε_M及2M+logM+ε_M精确描述这个明确整数的渐近。它确严格小于旧proper double-pole显示成本2M+2logM，但不是最小分母理想或全局净收益。

在intrinsic p>2N处，D_mono为单位，故交叉tail格也是单位；最后harmonic双层残数未变。

## 5. canonical Abel与cotangent integral完全相等

先取0<c<1。对Re s<0、|Im s|小于kernel衰减频率，e^(sz)K_q的右侧闭合可合法进行：实方向衰减控制右边界，虚方向指数控制水平边界。左竖线向上对应负号。

mean0 periodic generating function在s=0可去；竖线积分也在s=0附近解析，因为K_q指数衰减可同时控制任意固定阶z多项式。故在s=0逐阶求导严格得到每个polynomial的Poly-C。这证明的是canonical radial Abel limit本身，未选择另一个regularization。

将−R′分成proper double-pole和polynomial部分，前者由通常收敛轮廓公式，后者由Poly-C处理，得到E=(2πi)^−1∫R′K。积分分部的端项因K指数衰减而为零，故Exact-C为−(2πi)^−1∫RK′，符号正确。此过程完整保留代数polynomial tail。

移线穿过整数1,…,N时，K′的double pole与R的double zero相消；特别residue−u(k)R′(k)=0。负pole及0不被跨过。固定n,N下水平边界由多项式增长乘指数衰减消失，因此任意0<c<N+1的移线合法，包括对可去点取解析延拓的情况。这里没有再向右无限移动并丢弃polynomial边界。

## 6. Fourier support、Stirling与saddle公式

上半平面的cotangent展开配合完整离散Fourier求和，精确得到正文Fourier；分母1−e^(2πiz)来自按M周期收集模式。原ν权重使前因子正好为1/(ζ−ζ^−1)。正负频率互异，最低正代表为min支持a，其系数非零；求导至K′也不消去该首模式。其它嵌入须先作频率的双射运输并重新取最低正代表，不能无条件沿用原θ_q。

Stirling及两个product的Riemann sums中，logn项完全相消，得到Phase的−1+2τ−2τlogτ常数。其收敛在避开两实线段的紧集上成立。上半平面固定有效mode还需加入iθz，对应模的−θ Im z；这不是对整个实轴附近的统一dominance结论。

对兼容log branches，复phase导数为

2log[z/(z−τ)]−M^−1log[(z+M)/z]+iθ。

乘M再指数化，e^(iθM)=1，得正文z多项式。令w=z/(z−τ)后方程亦正确，w=1为没有有限z对应的额外根。指数化丢失branch条件，不能用根计数代替原saddle方程。

完整复phase可写成

(2+1/M)zlogz−2(z−τ)log(z−τ)−(z+M)log(z+M)/M−2τlogτ+iθz。

减去z乘原未指数化stationary equation后，恰剩2τlog(z−τ)−log(z+M)−2τlogτ。因此真正saddle处的指数模是正文给出的比值。此式本身没有证明可达性、非退化性、主导根或signed非零。

## 7. 独立核算及范围

独立精确核算（辅助脚本及输出指纹见本轮来源记录；不作为正文证明的额外前提）记录：

- moment递推与odd moments消失至12阶的精确符号检查
- M=3,…,300的298个conductor率分类精确检查
- 复phase导数及saddle值化简的符号恒等式
- (M,n,N)=(3,2,3)、(4,1,3)的完整Abel值（含polynomial tail）与cotangent integral，在c=1/2及c=N+1/2两条竖线上一致至35位以上

数值轮廓检查只用于规范检错，解析证明见上。本文没有证明n→∞小量、实际dominant root、signed渐近或净范数获胜；有限处改进必须与后续完整分析及Q高度一同计费。
