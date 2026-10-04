# 把已修复的x=∞移回有限点：保type且显式计pole能量

2026-10-03。解决新level48四cusp构造的一个实际接口；假设所取曲线disk lift仍避开所有x=1点。该假设与本轮保守协议一致：仅填∞、0、1/3、1/4的指定modular cusps，旧x=1的c6不填。

## 1. 整坐标改换

取

y=x/(1−x)，x=y/(1+y)。

两条基点形式坐标都在Z[[x]]或Z[[y]]，线性项为1。因此本包所有按前缀单调的LCM界、相对首阶位移界以及split sieve的p整性均原样保持。没有新数域和C^n型坏素数费用。

点的移动是

x=∞→y=−1，x=1/3→y=1/2，x=−1→y=−1/2；

唯一的新∞是原先仍被删去的x=1。若原x-map φ在disk上meromorphic且omit1，则ψ=φ/(1−φ)在整个disk上holomorphic；每个x-pole可去并取值−1。

被选函数在c4的全阶全纯性已独立证明，故改用y后可继续跨过这个点。若附加代数basis在x=∞有有限极点，可乘(1+y)^m清除；这是常数项1的整数多项式，保持本包的type和独立性。其他点仍须按所用family具体清极点。

## 2. 真实CDT能量变化

本节E只指已审relaxed CDT的double logarithmic energy

E(φ)=∫∫log|φ(z)−φ(w)|dμ(z)dμ(w)，

不是Nevanlinna的log(1+|φ|²)特征。恒等式

ψ(z)−ψ(w)=[φ(z)−φ(w)]/[(1−φ(z))(1−φ(w))]

严格给

E(ψ)=E(φ)−2∫log|1−φ(z)|dμ(z)。                      (1)

φ(0)=0且omit1，所以1−φ是zero-free meromorphic function，基点值1。Jensen公式给

∫log|1−φ|dμ=−Σ_{a为disk内pole}ord_a(φ)log(1/|a|)。

令右侧之负数为N_pole(φ)，则

E(ψ)=E(φ)+2N_pole(φ)。                               (2)

基点导数ψ′(0)=φ′(0)，所以S不变。数域情形对各嵌入取同样平均。若边界遇到pole，先缩圆至无边界pole的位置再取极限。

因此可直接对真正holomorphic的ψ使用已审relaxed-CDT定理，无须擅自扩大原定理到meromorphic φ。不过pole能量不能丢掉。(1)–(2)仅是精确坐标比较，未给E(φ)另一个未经证明的判据。

## 3. 与本轮主结论的关系

这补齐了旧x∞导致的坐标障碍；不改变level48的type1/8单位基线，也不产生正预算。对moving Euler sieve，target的y坐标仍是有限1/2，局部坐标变换导数非零，所以已证明的真实2P ramification依旧存在。
