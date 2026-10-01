# 同一 primitive 的增量直接成为原域多项式弦积分

2026-10-01。独立续稿，已通过独立审读，见 [PRIMITIVE_POLYNOMIAL_CHORD_INCREMENT_REVIEW_ZH.md](PRIMITIVE_POLYNOMIAL_CHORD_INCREMENT_REVIEW_ZH.md)。本文不把增量的清分母格当作 period系数1原族的免费新格。

## 0. 全 M 主结果

对同一 primitive 家族，固定最终偶齐次次数s，P=S_n、B(n)P=S_(n+1)均degree≤s。原normalized triangle增量严格为

J_(n+1)−J_n=∫₀¹ H_a(v)^n a_(n,a)(v)dv，

其中 H_a∈O_K[v] 是同一原弦相位，a_(n,a)∈K[v]，degree≤2d+s−1。没有q(v)=r²的复poles、log槽或正弦扩域。结论对全部M≠4成立；相同代数证明也可在M4的奇f版本另行改写，本文只使用原R偶的接口。

对任意偶P，只需degP≤s且degB(n)P≤s，结论同样成立。特别s=R时覆盖整个物理偶系数空间，不需要degree-saving假设。实际s<R时不错误地扩大到任意degree≤R的P。

## 1. 精确inverse-CRT增量式

保持原记号：R=2r，d=R+1，A=4−X²，W=Af²，f(X)=f̂(X²)。原角θ=2πa/M∈(0,π)、gcd(a,M)=1，c=cosθ、σ=sinθ、

x(v)=1−(1−c)v，q(v)=1−2(1−c)v(1−v)，X(v)=2x/√q，
H(v)=q(v)^dW(X(v))，m=dn+s/2。

已审inverse商算子满足

P=W B(n)P+T_n(𝒬_n(P))，
𝒬_n(P)=Q₀(P)/(2n+1)+Q₁(P)/(2n+2)，
Q₁(P)=Af Z_P。

旧径向F_m(z)=½∫₀^z t^m/(1−t)dt给精确式

V_(n+1)(B(n)P)−V_n(P)=∫₀¹H(v)^n a_P(n,v)dv， (1.1)

a_P(n,v)=−½Σ_(j=1)^d q^(s/2+j−1)P(X)/(m+j)
−q^(d+(s−1)/2) v f(X)𝒬_n(P)(X)q′/(1−q)。 (1.2)

证明先代WBP=P−T_n𝒬，把差写为

W^n[P(F_(m+d)−F_m)−T_n𝒬·F_(m+d)]。

F_(m+d)−F_m=−½Σq^(m+j)/(m+j)。另一项沿角分部积分；∂φ[√A f𝒬W^n]=−T_n𝒬W^n，端点√A或f的零压掉log发散。dφ/dv=σ/q、√A=2σv/√q给(1.2)。因此归一化、负号、1/2及实际径向次数都被保留。

## 2. 次数lemma直接消掉全部复poles

若degP、degBP≤s，则

deg(P−WBP)≤2d+s。

T_n在degree k多项式的最高项系数为−[k+d(2n+1)]，对全部非负整数n非零。因此

deg𝒬_n(P)≤d+s。 (2.1)

P偶、𝒬_n(P)奇。第一项逐单项式P_jX^(2j)代入，q指数为s/2+j_rad−1−j≥0，故是degree≤s+2d−2的多项式。

第二项先置

B_P(v)=q(v)^(d+(s−1)/2) f(X(v))𝒬_n(P)(X(v))。

f𝒬为奇多项式，degree≤R+d+s=2d+s−1；每个奇X幂的平方根与q幂完全相消，故

B_P∈K[v]，degB_P≤2d+s−1。

又q(1)=1、X(1)=2c为f根，所以B_P(1)=0。最后

v q′/(1−q)=(2v−1)/(1−v)，

第二项就是B_P(v)(2v−1)/(v−1)，由首一v−1整除成为多项式，degree不增。于是(1.2)全部属于K[v]，并给宣称次数界。

证明没有使用π超越性、η_±谱分离或额外数域。普通有理Hermite分解的两个q residues当然各自为0，因为输入已经是多项式。

## 3. 完整原K coefficient lattice

2c为圆分整数，因而

2x=2−(2−2c)v∈O_K[v]，
q=1−(2−2c)v(1−v)∈O_K[v]。

进一步

H=(4−(2c)²)[v q^r f̂((2x)²/q)]²∈O_K[v]。 (3.1)

这里没有把σ本身强行放入K，也没有额外随n增长的dyadic费用。

取一个固定正整数D_M，使已审固定算子Q₀、Q₁的全部有理矩阵系数由D_M清分母。若理想𝔞⊂O_K满足𝔞·P⊂O_K[X]，则(2.1)后的实际最高项消失不增加分母，逐项代入及首一v−1除法给

N_n·𝔞·a_P(n,v)⊂O_K[v]，
N_n=2D_M(2n+1)(2n+2)∏_(j=1)^d(m+j)。 (3.2)

当n为非负整数时这些分母均非零。H整，且deg(H^n a_P)≤2dn+2d+s−1=2m+2d−1，所以积分0到1只再付

L_(2m+2d)，

从而

N_n L_(2m+2d)·𝔞·[V_(n+1)(BP)−V_n(P)]⊂O_K。 (3.3)

这是所有嵌入同时成立的清分母理想包含，不宣称是最小理想。

实际P=S_n可用已审系数格2T L_(2n)S_n∈Z[X]。因此一个完整显式增量清分母整数是

4T D_M(2n+1)(2n+2)∏_(j=1)^d(m+j) L_(2n)L_(2m+2d)。 (3.4)

固定M时，除两个lcm之外的n因素仅多项式高度。不能把(3.4)直接替换原J_n或a_n的格：S−1已杀掉原period系数，累加恢复原族又可能增加移动分母层。

## 4. 对finite-p与relative Ext的准确意义

实际increment现为一个polynomial chord moment；不存在需要另用Fermat quotient处理的q-log槽。finite-p仍有系数运输、积分分母以及从increments重组原a_n的累积问题，不能据此声称双层整体消失。

s=R时整个物理偶状态的forcing已落ordinary chord空间；任意较小实际s只在满足两端degree约束的收缩态上成立。ordinary降度中的2n−j等因子在模p共振时仍不可擅自除掉，需保留Smith/lift账目。

这个结果为同一原族的trace Ext给精确、低degree、原域的cocycle，并非新的目标period。原K下降、完整共轭主项、period系数与最终误差双重非零要求继续有效。
