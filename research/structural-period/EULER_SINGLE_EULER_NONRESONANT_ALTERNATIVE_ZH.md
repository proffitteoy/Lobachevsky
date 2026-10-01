# 单次 Euler 的非共振替代：实际固定环与严格限定的核算术降价

2026-10-01。已独立审读通过；不修改任何已冻结双 Euler 结论。

## 0. 改变的对象与适用条件

保留奇 M≥3、非零有理奇 primitive c、原 canonical f=HG_c 和唯一原关系 η_c=0。改用

Z_β=T_β f=Σ f_n (β)_n/n! x^n，β=a/b∈(0,1)，(a,b)=1。

令 z=e(β)。要求 z^M≠1 且 z^M≠−1，即 b∤2M。这不是放松双 Euler 的必要条件，而是明确更换为单次 Euler 对象。

β=1/4 对每个奇 M 都满足。β=1/3 在 3∤M 时满足。

以下在实际原函数空间 V 上工作，记 X=A₀、S=A₁、Xv=v。原单一 η_c=0 给

S^M v=v，(XS)^M v=−v。                         (0.1)

第一式是已审原 canonical target 无 log 展开；第二式是 NONRESONANT_INFINITY_FIXED_LOOP §1 对 τ=±1 的实际同一 η 消 log 恒等式，不是传送新的未知 η 关系。由 Xv=v 得 (SX)^M v=−v。

## 1. 完整实际 period 向量，无省略 target finite parts

使用已审 REPORT §1 的完整一次 Euler period 行 P_β 和矩阵

B₀=[[X,S−I],[0,I]]，
B₁=[[I,0],[X−z⁻¹,z⁻¹S]]。

指定向量 e=(v,0)。以下恒等式在 V⊕V 上成立，因此自动下降实际 period kernel；没有声称 P_β 忠实。

### target 固定环

令 L=lcm(M,b)。B₁^j e=(v,b_j)，其中

b_j=(1−z⁻¹) Σ_(l=0)^(j−1) (z⁻¹S)^l v。

在 S 的 v-cyclic 空间上，S^M=I。因 z^M≠1，I−z⁻¹S 可逆。又 (z⁻¹S)^L v=v，故 b_L=0，得到

B^L Z_β=Z_β。                                  (1.1)

这是完整实际向量等式，并非局部指数猜测。

### infinity 固定环

令 N=lcm(2M,b)，C=SX，q=z⁻¹。对 B₁B₀ 的状态 (a,b)，改用 r=b−Xa。直接乘矩阵得

a'=Ca+(S−I)r，r'=qr。

初值 (a,r)=(v,−v)，且 (S−I)v=(C−I)v。因而所有 a_j 落在 C 的 v-cyclic 空间，且

a_j=C^jv−Σ_(l=0)^(j−1) C^(j−1−l)(C−I)q^l v。

在该空间 C^M=−I；z^M≠−1 保证 C−q 可逆。有限几何恒等式给

a_j=(C−q)⁻¹[(1−q)C^j+(C−I)q^j]v。

C^Nv=v、q^N=1，故 a_N=v，r_N=−v，b_N=r_N+Xa_N=0。因此

(BA)^N Z_β=Z_β。                                (1.2)

原点 A 固定 e。三个实际固定环都经过完整原 period 模块验证；不存在遗漏的一次 target Pochhammer 常数。

## 2. 可填性与几何范围

原点指定 Z_β 是 ordinary Taylor germ。target 上原 f 的指数均非负，原 η_c=0 已去掉 log。一次 Euler 的新 collision 指数为 λ+1−β>0，远端部分为 ordinary analytic。因此无负幂；(1.1) 已严格排除所有 log，target 经 L 覆盖可填。

infinity 只用于固定环，不填为内部点。无需把其非负性混入有限 cusp 判据。

由此 G_single=⟨A,B^L,(BA)^N⟩ 是合法指定 scalar 稳定子下界。N=L 或 2L（按 L 奇偶）。这组生成元仍有 B-winding≡0 mod L；且与已审 infinity 稿相同的折叠 core（将其中 M,N 改为 L,N）只有 base origin A-cycle 和一个宽 L 的 target B-cycle，所有有限宽 origin cusp 相位仍为1。故这项改变没有自动突破 root 省点界，也不给出新的 CDT 正量。这里不声称 G_single 是完整 scalar 稳定子。

## 3. 核本身的精确算术成本

令 u_n=(a/b)_n/n!=[∏_(j=0)^(n−1)(a+bj)]/[b^n n!]。

若 p|b，每个分子因子均为 p-unit，所以精确有

v_p(u_n)=−n v_p(b)−v_p(n!)
        =−n[v_p(b)+1/(p−1)]+s_p(n)/(p−1)。       (3.1)

若 p∤b，则 a/b∈Z_p，u_n=(−1)^n binom(−a/b,n)∈Z_p。

于是核的最小指数分母增长常数是

C_single(b)=b∏_(p|b) p^(1/(p−1))。

互补双核 (a/b)_n(1−a/b)_n/(n!)² 的相同常数恰为 C_single(b)²。

β=1/4: C_single=8，且 u_n 8^n∈Z，精确 v₂(u_n)=−3n+s₂(n)。相应双核成本常数为64。

β=1/3: C_single=3^(3/2)，精确 v₃(u_n)=−(3n−s₃(n))/2；整数变量缩放9足够，指数成本小于9。相应双核成本常数为27。

β=1/2 的核成本仅4，但 z^M=−1 在奇 M 上共振，本稿的 infinity 可逆论证不适用。不能据此宣称 half 单核也有上述 infinity 固定环。

对于物理变量 t，Z_β(t)=Σ B_(c,n)u_n t^n。核 u_n 为有理，故 Taylor 数域与原 B_c 相同。核在所有 p∤b 处整，不能新增这些素数处的分母。若原 B_(c,n) 在 p|b 的赋值存在抵消，实际乘积可能优于核上界；本稿没有证明原系数的统一下界或无抵消，故**不把核成本减半冒充完整 adelic 成本已精确减半**。

## 4. 尚需解决的关键问题

这是一项真实更换 kernel 的合法构造及核局部成本公式；完整的有用性仍取决于：

1. 原 B_c 与单核乘积在 bad primes 的精确成本，而非仅上界。
2. 新对象是否有不受上述 subgroup 下界限制的非1 root 相位 origin 返回。
3. 把任何真实 archimedean 改善与全部 finite-place 成本合并；现有 root 上界没有因核减半而消失。

不声称已解原双 Euler 的全 word 相位障碍，也不声称该更换已产生 CDT 改进。

## 阅读导航

[独立审读与准确范围](EULER_SINGLE_EULER_NONRESONANT_ALTERNATIVE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
