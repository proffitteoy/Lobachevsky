# target^M正规闭包的rank2 residue / rank6接口（已审接口）

2026-10-01。此稿已通过独立审查，见 EULER_RESIDUE_NORMAL_CLOSURE_REVIEW_ZH.md；不作为已完成stabilizer定理。

## 1. 可直接验证的候选小模块

令k=k_β满足 L_k k=0，
L_k=Θ²−x(Θ+β)(Θ+1−β)，a=β(1−β)。

对u∈V_k，v=Θ²u直接满足

L_v v=0，L_v=(Θ−1)²−x(Θ+β)(Θ+1−β)。

这是精确contiguity：对解析解有Θ²k=a x·{}_2F₁(β+1,2−β;1;x)，而另一log解同样成立。Θ²在V_k上单射，因为非零常数或logx不满足L_k。因此

E₆=ker(L_v L₄)={F:L₄F∈Θ²V_k}

是一个真实6维正则奇点解空间，而不是把原Y自身的rank宣称为6。

origin经有限覆盖全纯的E₆解只有二维：

H_β，P_β，

其中P_β(0)=0、L₄P_β=Θ²k。系数可写为

[xⁿ]P_β=h_n Σ_{j=1}^n ((j−1)!)²/(1/2)_j²，
h_n=(1/2)_n²(β)_n(1−β)_n/(n!)⁴。

n=0时P系数0。由L₄的一阶系数递推直接核准。若F∈E₆在origin全纯，则L₄F是Θ²V_k中的全纯线，指定右端后只剩齐次全纯线H_β，故上述二维空间完备。有限cover不增加这里的全纯解，因为全部origin指数为整数。

## 2. 全实际module的residue包含：补齐任意mixed分支量词

令W为原代数h的全部分支空间，target monodromy S满足S^M=I。h在target任一分支至多simple pole：完整Eichler/S展开的原f分支至多quadratic log加正指数Puiseux，L₂,Θ在target将quadratic log变为simple pole；h的代数性消掉所有log。非整数部分的指数严格大于−1。

第一次full Euler的target矩阵为

B₁=[[I,0],[X−z⁻¹I,z⁻¹S]]，z=e(β)。

其z⁻¹-eigenspace恰由第二块ker(S−I)给出，且半单。对该块的实际scalar Pochhammer，Cauchy residue精确给常数倍

Res_(u=1)(u^(β−1)h_w(u))·(x−1)^−β。

输入若target全纯，则该period恒零；有simple pole时只留上述一条全局函数。故第一次实际module的整个z⁻¹-eigenspace至多为一维，恰在pole residue非零时等于V_pole=C·(1−x)^−β。这里用了真实周期的residue，不把抽象K块自动删掉。

对第一次实际module的target 1-eigenspace，全部germs确为全纯。理由是闭Euler局部colliding part将原指数λ>−1移成λ+1−β>−1，simple pole只给指数−β>−1，固定远端部分analytic。单值germ没有log，且不可能有负整数阶pole。故第二次Euler对应ker(B₁−I)的target K列全部是实际零period。

现在直接对第二次full矩阵做局部Jordan计数，不用不可约middle-convolution定理：

- 第一步target特征值除1外为z⁻¹ρ，ρ是S的M次根；ρ≠z时都半单。
- ρ=z的共振至多给第一步的1-Jordan2；第二步将其映到z-Jordan2，再因实际零K列减少一阶，留下半单z，而这时z本来就是M次根。
- 第一步其它半单1-eigenvectors在第二步的z-eigenline全部由已证零K列消掉。
- 唯一可能产生最终1-Jordan2的是第一步z⁻¹-pole line。其维数至多1，所以最终target的unipotent image至多一维。其它所有最终eigenvalues都是M次根且半单。

若pole line实际存在，其origin指定Euler像正是k_β(x)（乘一个已知非零常数），因(1−x)^−β在origin全纯。故整个Gauss模块V_k实际包含在第二步周期module中；它的target log块非零，已经用尽上述唯一可能的Jordan2。若pole line不存在，则没有这个log块。

因此对整个actual scalar monodromy module，严格有

Im(B^M−I)⊂C·k_β(1−x)⊂V_k。                    (2.1)

这个包含关系对任意已继续过的period branch均成立，不把mixed branch擅自当作重开的Taylor Hadamard乘积。使用的residue公式也可与Dettweiler–Reiter原文Lemma6.11（pp23–24）逐项核对；该局部Cauchy计算本身不依赖其不可约满秩假设。

## 3. 正规闭包与rank6差函数

设N_M为自由monodromy群中B^M的正规闭包。由于V_k在全部继续下稳定，(2.1)及逐个generator的telescoping立即给

K(h)_g−K(h)∈V_k，对所有g∈N_M。

已审恒等式L₄Y=Θ²K(h)对同一word继续仍成立，故

Y_g−Y∈E₆，对所有g∈N_M。                       (3.1)

从而这个正规闭包中任一候选的新origin填点，精确等价于差函数落在§1的两维空间span{H_β,P_β}。这把该类低层检查压到固定6维模块，不再是无限个未命名FP函数；但差函数在这个模块里的实际connection坐标仍须计算，不能仅由membership(3.1)宣布可填。

本稿目前没有证明原Y全module的rank是6，没有算完N_M内的scalar稳定子，也没有产生新的合法word。它给出了下一步可以直接计算的固定模块与完整origin正则子空间。
