# 完整 top residue 的单一形式 Cauchy 配对

2026-10-04。本稿给出保留完整顶部的全 r 精确配对、投影和裸 Jacobi strips 递推，不宣称新的 rank 亏损或二次共同因子收益。

## 1. 范围与符号

沿用 `ACTUAL_TOP_RESIDUE_AND_JOINT_DENOMINATOR_ZH.md` 的实际完整矩阵和符号约定。下列推导不要求 H0 非奇异；只有明确写出的顶部可逆特例使用 R 的逆。

## 2. 一个统一的形式 Gram

沿用 `p=6n+epsilon`、`n+r=4k`、`t=floor(r/2)`。在Fp上令

`q_f(z,Y)=Σ_(a=0)^r q_a(f;Y) z^a`，
`P(z,Y)=(z+Y)(w_+ z+w_-Y)`。

T_n作用在Laurent monomial上：`T_n(Y^b)=1/(b−n)`。只在下述合法截断系数中使用；全部出现的分母均为p-unit。对至少一个真实low函数的配对，原支撑已保证没有b=n项。

定义

`mathcal B(q_f,q_g)=(1/3)T_n [z^r] P(z,Y)q_f(z,Y)q_g(z,Y)`。              (A)

由主稿(7)(9)，同sector的(A)恰是实际raw single-pole C或K。异sector必须另保原交换对称性，它们的真实D配对为0。

现在加入t+1个**形式**边界向量

`v_d(z,Y)=z^(2d)/[2(z+Y)]`，0≤d≤t，                                  (B)

其中1/(z+Y)在z/Y中展开，仅取到z^r，故这是有限Laurent计算，没有收敛或隐藏尾项。

则精确有

`mathcal B(q_f,v_d)=u_d(f)`，
`mathcal B(v_d,v_e)=R_(d,e)/2`。                                      (C)

第一式是(A)中消去(z+Y)，剩 `(1/6)T_n[z^(r−2d)](w_+z+w_-Y)q_f`，正好主稿(10)。

第二式令L=r−2d−2e。若L<0，两边均0；L=0时

`mathcal B(v_d,v_e)=−w_-/(12n)=R_(d,e)/2`。

L≥1时，利用

`(w_+z+w_-Y)/(z+Y)=w_-+(w_+−w_-)Σ_(l≥1)(−1)^(l−1)z^lY^(−l)`，

得到

`mathcal B(v_d,v_e)=(−1)^L(w_+−w_-)/[12(n+L)]`
`                    =chi(w_+−w_-)/[24(2k−d−e)]`
`                    =R_(d,e)/2`。

因此当R为unit时，主稿实际更新

`C_tilde=C−2uR^−1u^T`                                               (D)

正是(A)对形式空间span{v_d}的普通Schur配对。factor2来自(C)中的R/2，与两个真实x/y顶部完全一致。式(C)还对H0奇异保持成立，但不能因此删除完整Q中的H0和K−eR^−1F^T。

## 3. 变成真正的 Cauchy 分母形式

置 `A_f(z,Y)=(z+Y)q_f(z,Y)`。此时(B)变为多项式 `A_(v_d)=z^(2d)/2`，而配对成为

`(1/3)T_n[z^r] [(w_+z+w_-Y)/(z+Y)] A_f A_g`。                         (E)

写有限展开

`A_f(tau Y,Y)=Σ_D Y^D a_(f,D)(tau)`。

利用n+r=4k，(E)可按全部D,E改写为

`(1/3)Σ_(D,E) [tau^r]{[(w_+tau+w_-)/(tau+1)]
                       a_(f,D)(tau)a_(g,E)(tau)} /(D+E−4k)`。        (F)

D+E=4k时，合法low配对的对应[tau^r]系数为0，须先用已证精确physical支撑去掉该项，不能把0/0当成可任意约分。其余分母与原T_n完全相同，所以为p-unit。形式边界a仅为单个 `tau^(2d)/2`，D=2d。

(F)给出一个全r、保真实E和顶部反馈的有限Cauchy投影问题。它没有声称这些a多项式自动满秩，也没有把H0的下一lift替换成此raw层。后续若能利用canonical strips证明投影后的明确rank，才可通过主稿完整Q把结果转成真正共同整除。

## 4. 投影后可以精确删除原 boundary correction

这个化简不需要猜测最高strips。令N=2k，原实际修正满足

`(1+XY)f=B(P)−P`。

定义 `G_a(Y)=[X^(N−a)]P`，`b_a=[X^(N−a)]B(P)`。对0≤a≤r，N−a>0，所以原边界B(P)的这一X系数只是常数；a奇时为0。逐项取系数给

`Y q_a+q_(a−1)=b_a−G_a`，q_(−1)=0。

因此模z^(r+1)有完全精确的身份

`(Y+z)q_f(z,Y)=b_f(z)−G_f(z,Y)`，
`b_f(z)=Σ_(0≤a≤r, a偶)b_a z^a`。                                    (G)

b_f位于2(Y+z)span{v_d}。故在R可逆、(D)的实际顶部投影中，可将原q_f严格换成

`q_f^bare=−G_f/(Y+z)`。

其差恰为被投影掉的形式boundary向量，不是小误差或只在最低次成立。这把原完整多项式的 `B(P)−P` 换成裸P，在本层真实顶部Schur配对中合法实现。对K−eR^−1F^T的low-high配对也应同时使用同一投影；H0继续保留，不由此假定它可逆。

### 4.1 裸P strips的单一二阶operator递推

Plus取N=2k、lambda=N(N+1)，定义 `L_Y=D_Y+lambda Y`。canonical h坐标的初值为

`G_0(Y)=Y^(N−2h)`。

由 `D_X X^j=j² X^(j−1)−j(j+1)X^(j+1)` 和原PDE，逐X次数比较得到

`a(2N−a+1)G_a=−L_Y G_(a−1)−(N−a+2)²G_(a−2)`，a≥1。                 (H)

负下标G为0。当前a≤r<k及p>18k使所有分母为p-unit。因此各G_a是同一Y微分operator的明确多项式作用在单项式G_0上。

Minus的实际裸trial是 `(X²−Y²)P_(k−1,h)`。先用N0=2k−2及lambda0=N0(N0+1)按(H)生成其小P的strips G_a^(0)，则最高X次数N=2k的实际strips为

`G_a^minus=G_a^(0)−Y² G_(a−2)^(0)`。                                 (I)

这一步保留原minus的所有实际项，没有将其correction误作A1乘plus correction。

(G)–(I)把待分析的真正顶部更新后配对化成：同一二阶operator生成的有限jet、形式Cauchy核(F)、以及明确的even-monomial投影。它仍没有给全r的rank或新的二次common factor；其价值是消除逐项boundary修正这一不必要复杂度，同时完整保留真实top的反馈。
