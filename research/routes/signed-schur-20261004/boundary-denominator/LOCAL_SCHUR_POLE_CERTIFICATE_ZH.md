# 一个同族固定局部证书：上半区 Schur 不能自动全消

2026-10-04。本文件只排除一个过强的结构命题，不据单个样本声称渐近下界。顶部 5M 上界由另稿全阶证明，不依赖本计算。

## 1. 完全指定实际族

M=4，h=2，k=2，n=9，s=5，正源 A=1，Q(t)=1+t²，w=1。

边界按顺序为

B=(1,x⁴,x⁸,y⁴,y⁸)，

内部为 Q(xy)x^r y^t，0≤r,t<9，按 (r,t) 字典序。这里确实是原 n=Mk+1 的 81 维内部，不是更小的玩具内部。

设 α_j=(0,1,0,−1)_(j mod 4)，H_m(z)=∑_(j=1)^z α_j/j^m。去 period 的边界矩 C_0 对乘积指数 (u,v) 为

C_0(u,v)=−H_2(u)                         当 u=v；
C_0(u,v)=[H_1(v)−H_1(u)]/(v−u)           当 u≠v。

交叉与内部均为显式有理矩阵：

E_[(r,t),(u,v)]=1/[(1+r+u)(1+t+v)]，
D_[(r,t),(r',t')]
 =1/[(1+r+r')(1+t+t')]+1/[(3+r+r')(3+t+t')]。

完整矩阵 F=[C_0,E^T;E,D]，实际 Schur T=C_0−E^T D^(−1)E，b=det T=det F/det D。

取 p=13。它满足 n+h=11<p≤2n+h−1=19。所有 p²D、p²F entries 在 Z_(13) 上整。

## 2. 精确局部结果

对 p²D 的 81 个 Smith 指数，完整 pivot 证书为

0 重数49，1 重数28，2 重数4。

对 p²F 的 86 个指数为

0 重数49，1 重数30，2 重数7。

因此

v_13 det(p²D)=28+2·4=36，
v_13 det(p²F)=30+2·7=44，
v_13(b)=44−36−2s=−2。                              (1)

更直接的 Schur residue 为

13 T mod 13 = diag(0,0,11,0,11)。                    (2)

也就是说 x⁸ 和 y⁸ 两个最高边界方向都有实际 simple pole。原双变量内部 D 的真实 Schur 消元并没有把它们抹掉。

(2) 的 rank 为2；(1) 进一步核实其余三维 regular 部分没有使 determinant valuation 意外增加。不能单凭 residue rank 为2 就推断 (1)，所以证书保留完整 determinant 检查。

## 3. 为什么有限模数计算是严格证书

程序使用有理数 Fraction 构造每个 entry，再把分母不被13整除的 p² 缩放 entries 精确映入 Z/13^100Z。没有浮点数。

每一步在尚未消去的方块中选 valuation 最小的 entry，交换行列至左上角，记 pivot=13^e u，u 为 unit。因其它 entries 的 valuation 至少 e，消元系数 a_ji/(13^e u) 属于 Z_13；对 unit u 的逆只需模 13^100。

所有这些都是局部 unimodular 消元。每个观测到的 pivot 指数仅为0、1、2，严格小于100；模数误差不会改变任何一个 pivot valuation。若愿意在每步随后消去该行右侧 entries，同样可以用整系数列操作，不改变余下方块，因而这些指数也是 Smith 指数。

Schur residue 的计算另解

(p²D) Z=p³E，亦即 Z=pD^(−1)E。

p²D 的最坏 Smith 指数为2，而 p³E 每个 entry 至少被 p² 整除，故 Z 整。程序逐次扣除除以 p 的精度损失，最终仍有至少 100−36=64 位 p-adic 精度。然后计算

p²T=p²C_0−(pE)^T Z mod p²，

其每个 entry 被 p 整除；再除以 p 给 (2)。这不是直接在有 double-pole 风险时非法把 T 降模 p。

## 4. 复核

在本目录运行：

 taskset -c 3 python probe_local_valuation.py

固定 JSON 为 local_schur_pole_certificate.json，包含完整 pivot 列表、全部 Schur residue 和 (1)。程序只运行上述单个固定证书，不做参数、prime 或 q 扫描。

本证书不排除其它 primes/其它权和的真正抵扣；也没有把 M4 的结果替代 N12 或原关系方向的渐近估计。它仅证明“所有 p>n+h 均由 Gram 分层自动消成整数”不是可用的无条件定理。
