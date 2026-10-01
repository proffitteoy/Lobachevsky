# 一阶 Euler 常数像障碍独立审读

2026-10-01。审读 EULER_SIXTH_FIRST_EULER_CONSTANT_OBSTRUCTION_ZH.md，SHA256 a03ffaa6d9cee48debed1ca54ec2d6d68a5e6e4c49c7617bcda77405adce37e6。**通过，无数学修订。** 源稿保持不变；

本审的 X,S 始终作用于实际 faithful finite-forcing 空间 W，不将冗余 torsion 符号的非零直接当成实际函数非零。

## 1. origin logarithm 与同一个一次 Euler 向量

full origin 作用是 D₀(a,b,c,d)=(Xa+(S−I)b,b+K,c,d)，其中 K=(X−z⁻¹)c+(z⁻¹S−I)d。迭代 M 次，用 X^M=I，精确得到

Δ(a,b,c,d)=(MP(S−I)b+T(S−I)K,MK,0,0)，Δ=D₀^M−I。

再作用一次得 Δ²=(M²P(S−I)K,0,0,0)。在候选返回 d=D_ge 上 K=k、P(S−I)k=0，因此 log(I+Δ)d=Δd，除M给正文 (p,k,0,0)。这里不是忽略一般向量的二阶项，而是其在该指定返回向量上恰为0。

独立移项求和得 (X−I)T=M(P−I)，所以 (X−I)p=−(S−I)k，确为 B₀固定(p,k)的条件。

forcing 全部 origin 分支无负幂；一次 Euler 的 origin 局部缩放不改变指数，target远段只产生非负整数幂。因此 Pβ(p,k)的 origin固定性加无负幂，给 ordinary analytic germ。在实际 period 像上，log(D₀^M)/M 等于2πi乘 log微分；无log²候选上只剩完整单log coefficient。第二次 origin Pochhammer作用于这个 B₀不变 analytic germ，正是已规范的 T_(1−β)。所有 Taylor multipliers非零，常数项乘子为1，故完整 forcing 单log函数为常数，当且仅当这一明确的一次 Euler period 本身为常数。

## 2. target 差的精确向量

由 Xp=p−Sk+k，直接计算

(X−z⁻¹)p+(z⁻¹S−I)k=(1−z⁻¹)(p−Sk)。

因此正文 (2.1)正确。若实际 scalar period 为常数，其 target继续差为零，且1−z⁻¹非零，所以确有 P_(β,1)(p−Sk)=0。这里只用 scalar常数的必要条件，未假设 full period row 是 faithful。

## 3. target 局部注入引理：为什么没有未证 period 秩假设

令 r∈W，分解为有限阶 S 的 eigenspaces。因为 S可对角化，每个非平凡 eigenspace的实际函数在 t=1−x 处写为 t^λ g(t)，g为收敛 analytic germ；不同 eigenvalues对应不同 λ modZ。

原完整输入由收敛的非负 Puiseux、至多log²组成。L₂在target的二阶项带一个 t因子，具体 leading部分为 t∂²_t+∂_t；故代数 forcing 的指数≥−1。它无log，因此每个非整数最低指数严格满足 λ>−1。

对单个 S-eigencomponent，moving-point monodromy是scalar，target monodromy也是scalar，Pochhammer commutator的连接stem贡献相消，闭轮廓可缩到 x和1的局部碰撞cycle。乘子 u^(β−1)在1附近可逆 analytic，不会改变最低指数。对 t^λ的局部项，积分给某非零支常数乘

(e^(2πiλ)−1)B(λ+1,1−β)t^(λ+1−β)。

λ>−1、0<β<1确保Beta有限非零。更高同类系数形成三角变换，其每个对角也非零；最低非零项不能消失。不同 S-eigenclasses经同一指数平移仍不同，所以也不能相互抵消。即便某输出指数成为整数，也不产生额外零对角或任意可选的 analytic background：这是实际闭target cycle，而非仅一个未定 particular solution。

S固定的 analytic整数幂输入因target integrand全纯而给零target period；λ=−1的整数simple pole可产生非零残数项，其输出指数类与非整数输入的类不同，也不能取消后者。故 P_(β,1)r恒零必迫全部非整数部分消失。于是 Φr单值，由实际 Φ忠实性得 Sr=r。

这证明所需的单向局部注入，既不证明整个 Pβ有零kernel，也不宣称 S-fixed meromorphic输入的target period必为零。

## 4. 结论及边界

常数period⇒上述局部引理⇒(S−I)(p−Sk)=0，所以正文显式 J(v)=0 的必要条件通过。它只处理实际 forcing，独立于未归约 Euler period 的数值独立性；正文也没有将 J=0反过来当成常数period充分条件。

作为独立接口稿，它未认证 J在候选子空间中的kernel，也未从两圈单值推断常数或略掉infinity增长。后续若证明该kernel不含实际非零候选，需要另行审定的实际operator恒等式，不能依赖自由符号扫描的非零。
