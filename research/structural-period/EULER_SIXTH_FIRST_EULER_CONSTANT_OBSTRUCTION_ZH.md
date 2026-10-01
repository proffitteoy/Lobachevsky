# 六分之一剩余 period 的有限 forcing 归约：一阶 Euler 常数像问题

2026-10-01 03:29 UTC。已独立审读通过的前置接口。与 `EULER_SIXTH_PARAMETER_REMAINING_PERIOD_ROWS_ZH.md` 配套；不宣称已消灭剩余方向。

## 1. 将所有 forcing 单 log period 压到一次 Euler

本稿 X,S 只表示实际 finite-forcing W 上的酉矩阵，Φ为忠实函数行，h=Φv，Xv=v。设β=1/6或5/6，u=S⁻¹v，k=Xu，P=M⁻¹ΣX^j，T=Σ_(j=0)^(M−1)(M−1−j)X^j。

候选最高核给 R=P(S−I)k=0。定义

p=−P(S−I)u+(T/M)(S−I)k。                       (1.1)

用(X−I)T=M(P−I)，立即得

(X−I)p=−(S−I)k。

故一次 full-convolution origin 矩阵 B₀ 固定 a=(p,k)。

令 D₀ 是两次 forcing 卷积的 origin full matrix，N=log(D₀^M)/M。直接有限差分给

N D_g e=(p,k,0,0)。                               (1.2)

理由：Δ=D₀^M−I 的两条非零块分别为 MP(S−I)b+T(S−I)K 与 MK；Δ²D_ge=(M²R,0,0,0)=0，所以 logarithm 在该向量上仅剩Δ/M。这里K(D_ge)=k。

由于 K(h)_g 没有log²，N作用在实际标量函数上恰为2πi乘完整log¹系数。第二次origin周期对B₀固定且无负幂的Pβa是普通Euler，因此

[logx]K(h)_g = (1/(2πi)) T_(1−β)(Pβ(p,k))。       (1.3)

右边Pβ(p,k)是ordinary analytic函数。Euler的所有Taylor multipliers非零，故

forcing剩余log函数为常数 ⇔ Pβ(p,k)为常数。        (1.4)

Y_g可填时左边为常数（而不必为0），见配套稿§6。因而所有待处理forcing有限部分可归结为**一个明确的一次Euler向量是否落入标量常数像**，而不是任意多次卷积period问题。

## 2. 常数像的额外有限代数必要条件

一次target矩阵为B₁=[[I,0],[X−z⁻¹,z⁻¹S]]。以origin固定关系化简：

(B₁−I)(p,k)=(0,(1−z⁻¹)(p−Sk))。                 (2.1)

若Pβ(p,k)恒为常数，则其target monodromy差为0，所以

P_(β,1)(p−Sk)=0。                                 (2.2)

在当前实际forcing输入上，(2.2)蕴含

(S−I)(p−Sk)=0。                                   (2.3)

这里不是假设整个period row满秩。局部理由如下：每个原完整torsion分支在target只有非负Puiseux及至多log²；L₂将非整数幂降低至多1，且代数forcing不含log，故Φr的target指数≥−1。对其非整数指数λ，必λ>−1。目标Pochhammer近target的开Euler局部项是非零常数乘

(e^(2πiλ)−1) B(λ+1,1−β) (1−x)^(λ+1−β)。

λ>−1及0<β<1保证Beta因子有限非零；u^(β−1)为target处可逆Taylor因子，按最低指数逐项归纳，不能藏掉任何非整数Puiseux部分。故目标period恒零迫原函数target单值，即(S−I)r=0。λ=−1的整数simple-pole残数也须另为0，但(2.3)这里只保留所需较弱的有限矩阵条件。

由于每个torsion basis都由REPORT完整functional equations给出，其target展开确为log²、log、constant加非负Puiseux；这里不使用未知η方向分别为0。

代入(1.1)，(2.3)是显式有限forcing向量障碍

J(v):=(S−I)[−P(S−I)S⁻¹v+(T/M)(S−I)XS⁻¹v−SXS⁻¹v]=0。 (2.4)

它是所有参数的群环表达，未作word或conductor扫描。Y_g可填必使J(v)=0。J(v)≠0时，剩余全部E_n条件绝不可能成立，不需period独立性。

## 3. 精确未完成处

尚未证明(2.4)在本实际c_(4a)=−c_a子空间上的kernel为0，也未证明其自动为0。因此该式是把未知period问题进一步压回有限forcing表示的必要条件，不是全族排除定理。

即使J(v)=0，还必须核target整数simple-pole项以及第一次Euler的完整实际kernel；仅凭(S−I)r=0不能直接断言P_(β,1)r=0。更不能从两圈单值就跳过infinity增长，认定Pβ(p,k)恒为常数。

配套稿的ρ₃、ρ₂仍需同时为0；原η_c=0只能按其原来的一条实际关系使用。尚无额外η关系、E_n独立性或新的可填origin结论。

## 阅读导航

[独立审读与准确范围](EULER_SIXTH_FIRST_EULER_CONSTANT_OBSTRUCTION_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
