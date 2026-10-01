# 奇 level 六分之一最高核的完整排除：剩余 single-log 不能消失

2026-10-01 03:33 UTC。定理已独立审读通过，与两份前置剩余行稿分别保留；主猜想仍未证明，没有新增几何模板。

## 结论

M≥3奇数，c为非零canonical primitive奇方向且c_(4a)=−c_a，β=1/6或5/6。取原f=HG_c、Y=T_(1−β)Tβ f，origin/target实际继续为A,B。

则 BAB⁻¹Y 在origin不能经任何有限覆盖全纯。

这排除该完整最高forcing核中的所有非零候选，包括两条有理ρ₃、ρ₂同时为0的方向；不需证明未知Euler periods彼此独立。以下论证事实上不额外使用η_c=0；因此当然适用于只假设原单一η关系的研究范围。

## 1. 实际有限forcing上的三个已核接口

记h=L₂f≠0，W为其实际分支空间，Φ为忠实基行。X,S为origin/target有限酉矩阵，h=Φv，Xv=v。设t=2πi，u=S⁻¹v，k=Xu，P=M⁻¹ΣX^j，T=Σ_(j=0)^(M−1)(M−1−j)X^j。

最高符号核已在自由level2M torsion空间证明并下降实际W，给

P(S−I)k=0。                                             (1.1)

完整forcing双卷积返回坐标为d=D_g e=(v,−u,u−v,(z−1)u)，其中z=e(β)、z+z⁻¹=1。其K-block为k。按完整D₀计算，

N_h d=(p,k,0,0)， N_h=log(D₀^M)/M，
p=−P(S−I)u+(T/M)(S−I)k。                              (1.2)

此处Δ=D₀^M−I满足Δ²d=(M²P(S−I)k,0,0,0)=0，所以(1.2)没有丢掉任何logarithm高阶项。

由(X−I)T=M(P−I)及(1.1)，

(X−I)p=−(S−I)k，                                      (1.3)

即一次卷积origin矩阵B₀固定(p,k)。

## 2. 可填必使一次Euler period为常数

Z=K(h)_g具有非负Puiseux及至多log²。由(1.1)，其整个log²函数为0。因此Z=a(x)logx+b(x)+非整数Puiseux，a为ordinary analytic。

若Y_g可填，L₄Y_g=Θ²Z的log系数必须为0，故Θ²a=0，即a为常数。这个常数不必为0，不能漏掉该例外。

在实际period像上N_h作用为t乘log微分，故(1.2)给

t a(x)=Q_h(p,k,0,0)=T_(1−β)(Pβ(p,k))。                (2.1)

原forcing全部origin分支无负幂，两次Euler不降低幂；(1.3)保证Pβ(p,k)在origin ordinary analytic。T_(1−β)所有Taylor multiplier非零，故a为常数强制

Pβ(p,k)本身恒为常数。                                 (2.2)

这不是full-convolution坐标固定的假设，而是实际scalar函数结论。

## 3. 只需一次target局部注入，不需整个period row满秩

一次target矩阵B₁给，使用(1.3)，

(B₁−I)(p,k)=(0,(1−z⁻¹)(p−Sk))。

所以(2.2)及z≠1蕴含P_(β,1)(p−Sk)=0。

**局部引理。** 对本实际forcing空间任意r，P_(β,1)r≡0蕴含(S−I)r=0。

证明：完整原torsion输入在target只有非负Puiseux与至多log²；这是REPORT完整S-functional equation和theta变换给出的收敛cusp展开。L₂在t=1−x坐标的leading部分为t∂²_t+∂_t，所以其代数forcing全部指数≥−1。非整数λ因此严格大于−1，且无log。

将target Pochhammer缩到x、1之间：对t^λ的leading项，其贡献是某个共同非零支常数乘

(e^(2πiλ)−1) B(λ+1,1−β) (1−x)^(λ+1−β)。

因λ>−1、0<β<1，Beta因子非零有限。u^(β−1)在1处是可逆Taylor因子。按每个分数指数类的最小指数逐项比较，得到非整数部分必须全部为0。不同类在输出仍有不同分数指数；即使λ+1−β恰为整数，同类三角变换的对角仍非零，不能额外生核。整数λ≥0的target Pochhammer为0；λ=−1的simple pole另给可能的非零残数项，但不会使非整数部分消失。因此Φr单值，忠实性给Sr=r。

这里只使用“vanishing⇒无非整数部分”，没有错误地宣称所有S-fixed meromorphic forcing的target period都为0。

故q:=p−Sk满足Sq=q。结合(1.3)，

Xp=q+k，因而SXp=q+Sk=p。                             (3.1)

## 4. 关键奇数中心符号：必须在level2M证明

不能只用modM丢掉parity。原canonical forcing由level2M奇torsion符号表示，两个生成矩阵为

X=[[1,−2],[0,1]]， S=[[1,0],[2,1]]。

于是

SX=[[1,−2],[2,−3]]=−I+N，
N=[[2,−2],[2,−2]]，N²=0。

因为M奇数且N全部为偶数，

(SX)^M=−I+MN≡−I mod2M。                              (4.1)

因此在**整个**level2M奇符号空间（包含两个parity sector）上，(SX)^M acts as−I，使用e_(−a,−b)=−e_(a,b)。该恒等式下降到实际forcing quotient W：

(SX)^M=−I_W。                                         (4.2)

没有假设自由符号独立；这是向下传递的operator identity。theta在所选自由lifts上的character规范与已审torsion作用相同，没有另引入−I lift。

由(3.1)、(4.2)，p=0。

## 5. 正交投影完成实际非零矛盾

将(1.2)左乘P。因为PT=M(M−1)P/2，而(1.1)为0，得到

Pp=−v+Pu。

p=0遂给Pu=v。X,S酉且u=S⁻¹v，故||u||=||v||，而P为正交投影。等范数投影迫u=v。于是Xv=Sv=v，故SXv=v；再由(4.2)，v=−v，得到v=0。

但原f非零且f在origin全纯、f(0)=0；若h=L₂f=0则f必须为Legendre全纯齐次解H的倍数，原点值又迫f=0。所以实际v≠0，矛盾。

因此Y_g不可填，证毕。

## 6. 对剩余E_n的准确回答与未越界范围

配套剩余行稿的全部single-log等式，若与可填同时成立，就会使(2.2)成立，继而导致上述实际forcing矛盾。因此在任何非零候选方向上，剩余log¹函数（或已算出的log³/log²）必有一处非零。

这是一条结构性不可能定理，不是声称某个具体E_n transcendental、不是未知period的线性独立性定理，也没有将单一η关系Galois化。它不必算出第一个失败的n。

严格范围：仅当前奇M canonical c_(4a)=−c_a、β=1/6或5/6、word BAB⁻¹。没有排除任意β的其它pencil核、更长mixed words、偶level输入或新的允许输入类别。半参数已审no-go和target normal-closure协议的原范围均保持。主猜想仍未证明。

## 阅读导航

[独立审读与准确范围](EULER_SIXTH_PARAMETER_FULL_ORIGIN_EXCLUSION_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
