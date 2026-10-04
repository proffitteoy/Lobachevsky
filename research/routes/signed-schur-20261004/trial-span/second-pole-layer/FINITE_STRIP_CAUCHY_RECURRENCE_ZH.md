# 全 r 的有限 strip 递推与真实 Cauchy 核：不构造二维大矩阵

2026-10-04。续 `ACTUAL_SECOND_POLE_INTERFACE_ZH.md`，仍使用同一 actual canonical quotient、原 minus correction、真实物理 D/E。此稿把该充分 common-factor 接口的输入完全化成一维有限递推。没有证明新的正长度 prime 带统一亏秩，不把有限位移 Cauchy 表示本身当作预算下降。

## 1. 由真正 PDE 得到单变量最高系数递推

取 K≥1、N=2K、λ=N(N+1)，canonical `P̂_(K,h)` 的最高普通 `(v,t)` 系数仅a_h=1。令

    F_a(Y)=[X^(N−a)]P̂_(K,h)(X,Y)，F_−1=0。

主稿中的physical/angular支撑说明

    F_0(Y)=Y^(N−2h)。                                    (1)

这是系数恰为1，不只是某个未知unit：能给X^N的普通degree N项只能来自指定最高项，低ordinary-degree项不能回到X^N。

冻结primitive-index稿的精确算子身份为

    (X+Y)L=D_X+D_Y，
    D_Y=Y(1−Y²)∂YY+(1−2Y²)∂Y。

对eigen-equation抽取X^(N−a+1)系数，得到

    a(2N−a+1)F_a
      =−(D_Y+λY)F_(a−1)−(N−a+2)²F_(a−2)，a≥1，     (2)

其中负下标F为0。这个递推只操作Y多项式，初值仅一个monomial。当前实际只需要a≤r≤k−1，所有除数的prime因子≤4k，在高prime段均unit。

plus取K=k，并置G_a=F_a。minus取K=k−1的递推，记结果F'_a，并置

    G_a=F'_a−Y²F'_(a−2)。                              (3)

因为原minus trial是 `(X²−Y²)P̂_(k−1,h)`，(3)正好是它的 `[X^(2k−a)]` 系数。这一步不把minus correction误当成plus correction的乘积。

## 2. 精确保留 boundary 的 quotient 递推

令actual quotient为 `f=[B(P)−P]/(1+XY)`；minus中的P已按(3)先乘A₁。记

    q_a(Y)=[X^(2k−1−a)]f，q_−1=0，
    Δ_0F=(F(Y)−F(0))/Y。

所需a≤r<k时，X^(2k−a)的次数严格正，因此B(P)的这一X系数只是一个常数β_a，不含Y。由实际恒等式 `(1+XY)f=B(P)−P` 取系数得

    Yq_a=β_a−G_a−q_(a−1)。

令Y0可知 `β_a=G_a(0)+q_(a−1)(0)`，所以**实际**quotient递推为

    q_a=−Δ_0(G_a+q_(a−1))，a=0,…,r。                  (4)

式(4)自动留下全部稀疏边界修正，包括terminal方向的首条strip消失；不把除R的formal Laurent商直接当成polynomial quotient。

等价闭式为

    q_a=Σ_(j=0)^a (−1)^(a−j+1) Δ_0^(a−j+1)G_j。       (5)

(1)–(5)给任意所需h的最高r+1条真实strip，不需要先展开全部二维P、g或D。

## 3. 系数支撑及 sector 统一记号

令sector ε=0为plus，ε=1为minus，h分别取0…k、0…k−1。置

    b_ε(h)=2k−2ε−2h。

由(1)–(4)的单变量degree/parity递推，有

    q_a^ε(h;Y)
      =Σ_(j=0)^a Q^ε_(a,j)(h) Y^(b_ε(h)−a−1+2j)。       (6)

任何负指数项的Q都定义为0；这是(4)真实polynomial除法产生的零，不能删去Δ_0后假设它仍为0。约定a<0、j<0或j>a时Q=0。所有Q的分母prime因子≤4k。

这给有限单变量系数算法。特别a0恢复

    q_0^+(h)=−Y^(2k−2h−1)，h<k；q_0^+(k)=0，
    q_0^−(h)=−Y^(2k−2h−3)，h<k−1；q_0^−(k−1)=0。

## 4. 整个 band 的 shifted-Cauchy 真实 D

仍取 `r=4k−n`，`w_0=w_+，w_1=w_++w_-，w_2=w_-`。定义有限系数

    T_m^ε(h,h′)
      =Σ_(d=0)^2 w_d
         Σ_(a+a′=r+d−2) Σ_(j+j′=m)
             Q^ε_(a,j)(h)Q^ε_(a′,j′)(h′)，0≤m≤r。      (7)

将(6)代入主稿的真实strip residue公式。其Y指数为

    b_ε(h)+b_ε(h′)−r+2m，

与n之差恰为 `−2(h+h′+2ε−m)`。因此，当至少一条方向在精确known-low空间中时，

    pD(f_h^ε,f_h′^ε) modp
       =−(1/6)Σ_(m=0)^r T_m^ε(h,h′)/(h+h′+2ε−m)。     (8)

不同sector的D严格为0。(8)既给low-low C，也给low-high K。

所有显示的Cauchy分母都是1…2k的正整数：plus low有h≥r+1；minus low有h≥max(0,r−1)。所以最大m≤r时仍有 `h+h′+2ε−m≥1`，上界≤2k。没有新的hidden p denominators，也没有把double-pole lift略去；精确low条件由主稿保证。

## 5. 全部真实边界 E 的 shifted-Cauchy 行

以boundary deficit d=k−j表示 X^(2j)。只有0≤d≤floor(r/2)可能有pole。代入主稿E公式得到

    pE(f_h^ε,X^(2(k−d))) modp
      =−(1/12)Σ_(m=0)^(r−2d)
          [w_+Q^ε_(r−2d−1,m)(h)+w_-Q^ε_(r−2d,m)(h)]
           /(k+h+ε−d−m)。                            (9)

Y-boundary乘sector符号(−1)^ε，constant与其余boundary residues为0。式(9)对**全部内部h**成立，因E无需low条件来排除double pole。

这些Cauchy分母同样在1…2k：最坏h0、d0、m=r时也有k−r≥1。故(8)(9)给只依赖(k,r,w_+,w_-)的有理有限核，prime类e1/e5只决定最终在哪个F_p中约化；它不额外进入核的公式。

## 6. 如何使用而不偷换目标

1. 用(1)–(5)生成所需canonical方向的真实Q，不省略边界差商
2. 用(8)(9)生成主稿的C、K、e，以及权威top-residue稿需要的e_H
3. 结合真实H_0与原top，按已审完整rank接口得到一个充分整除证书；允许H_0奇异
4. 若没有确证亏秩，就不扣任何额外预算。有限Cauchy位移数并不意味着整个矩阵有小rank

r0时(8)(9)严格恢复已证端点Hilbert核和两个terminal radical方向。r>0的Q中，差商截断与真实E反馈仍必须保留。本文未声称它们在正长度prime带上统一产生新radical。

## 7. 固定 proof-identity 核查

`check_finite_strip_recurrence.py`仅对固定k3、r2作符号identity检查：

- 全部七个canonical内部方向的三条strip，比较一维递推与原二维Jacobi/Chebyshev真实quotient
- known-low对整个同sector内部的10个D Cauchy identities
- 全部七个内部方向对全部三组X-boundary的21个E identities（Y由真实sector对称性给出）

w_+,w_-保留为符号，因而是这两个权重的恒等式。core3运行；无prime选择、无prime/rank扫描、无determinant计算。结果在 `FINITE_STRIP_CAUCHY_RECURRENCE_CHECKS.json`。
