# 惯性带 A1 的第二 boundary：e5 至多二秩，e7 全部消失

2026-10-04。下述是全阶证明，不是数值外推。仅处理实际 source offset A=1、Q=1−zt+t²、z²=3；A7 的 high-2p 项不能并入本证明。两个共轭 z 均适用。

## 0. 定理

设 p=12m+e，e∈{5,7}，k=m+r，L=12k，R=L−p，且

(2L+9)/3<p≤L+1，p≠241。

则 r≥1、m≥2r。对原 p²D、p²E 消去全部 h0、h1 单位方向后，真实第二 boundary 的模 p 图像满足：

- e=5：只可能在原 boundary 的 chain −r、+r 两列非零，故 rank≤2
- e=7：第二 boundary 全零，即完整第二 image 成立

这里的列支撑陈述是 cokernel 中的陈述：所有其余原 boundary 列属于第一有效内部层的 image；不依赖具体 h1 消元次序。e5 两个共轭 source 纵向合并仍只支撑同两列，rank 仍≤2，而非4。

e5 的上界容纳而不否认 p29,k3,A1 的原坐标反例。没有得到 A7 的结论，也不把本定理单独当成全 source 四层抵扣。

## 1. 第一 radical、真实 p¹ 层及校正 boundary

记 α0=1，α1=z，αn=zα(n−1)−α(n−2)，则

(α0,…,α11)=(1,z,2,z,1,0,−1,−z,−2,−z,−1,0)，α(n+12)=αn。

全带第一单位/低角定理给中央 radical Gp V_R；它在整个 p¹ 层及 boundary p¹ cross 都为零。其余正臂第一 radical 的原 monomials 恰为

P={x^U y^n : p≤U≤L，0≤n≤Y=p−R−4，U−n≡0 mod12}。             (1.1)

负臂交换 x,y。这个矩形表达等价于原 head 末项 p−12j−1 与 tail 首项 p−R−3 之间的严格 gap。

两个反向臂的 p¹ pairing 为零：每个分母介于 p+1 与2p−1之间。同向正臂的 high 坐标分母大于2p，不可能取 p 或2p；因此唯一 p¹ pole 是 low 坐标之和加1、2或3等于p。所有分母原本小于3p。

原 first-radical monomial 与任何内部 monomial 都没有 double-pole 项（这也是其 leading 整行为零的逐项含义）。所以消第一 p²-unit 的 self 修正至少含p²，不改此 p¹ 臂形式；中央角的有效 p¹ cross 已另证为零。故下面的 kernel 正是实际第二 radical 的臂部分，不能被未计算的 unit 修正改掉。

非中央正 boundary B_ell=x^(12ell)，d=12ell，r≤ell≤m，其第一 unit response 是同 chain 的

y_ell=Σ_(n=0)^(p−d−1) αn t^n。

这是完整 head 逆解，tail 响应为零。于是完整 first-unit 修正后的 boundary 强迫为 ordinary moment 对下式取 p¹ pole：

B_ell(1−Q y_ell)
 = B_ell t^(p−d)[−αe+α(e−1)t]
 = { B_ell t^(p−d+1),                         e5;
     B_ell t^(p−d)(z−t),                      e7. }       (1.2)

式(1.2)的两个 monomial 均在正臂(1.1)中；对负臂 ordinary pole 为零。这里只是 ordinary-moment 强迫，不把它错误地当成 D 乘一个内部向量。

中央 boundary |ell|≤r−1 的 unit response 是 Q 在 F_(p²)[t]/(t^p−1/4) 的逆；余项形如 (t^p−1/4)(c0+c1t)。对(1.1)正负两臂，此余项的未平移及 p 平移分母都避开 p、2p，所以其有效 p¹ boundary 为零。条件 p>2R+9 恰保证所需上界。外部 boundary |ell|>m 没有 head response，且原 ordinary cross 对两臂也没有 p、2p pole。因此只须检查(1.2)。

## 2. 所有 kernel 方程化为 rational Cauchy recurrence

在 residue field F=F_(p²) 上取正臂 p¹ 形式的任意左 kernel 向量 v。对每个整数 n 定义 proper rational function

F_n(T)=Σ_(j∈J_n) v_(12j+n,n)/(T+12j)，
J_n={j : p≤12j+n≤L}，                                  (2.1)

并在 n∉[0,Y] 时置 F_n=0。写 n=12q+s，0≤s≤11，则可能的 pole 集为

s=0:       J_n=[m+1−q, k−q]，       大小 r；
1≤s≤e−1:  J_n=[m+1−q, k−1−q]，     大小 r−1；
e≤s≤11:   J_n=[m−q, k−1−q]，       大小 r。           (2.2)

任何越过合法 n 窗口的 F_n 已置零，只会减少 pole 数。

对 column x^(12ell+n′) y^n′，置 N=p−1−n′。逐个 low-p pole 给精确 kernel 方程

S_N(12ell)=0，  S_N(T)=F_N(T)−zF_(N−1)(T)+F_(N−2)(T)。  (2.3)

可用 N 区间是 [R+3,p−1]。写 N=12q+s，则(2.3)的节点恰为

s=0,…,e−2: ell=q+1,…,q+r−1；
s=e−1,…,11: ell=q+1,…,q+r。                            (2.4)

节点彼此不同，且与全部可能 pole 不相撞：原 j、ell 都正且 j+ell≤2k<p。12 是单位。

当 s=3,…,e−1 时，S_N 的 pole 集至多 r−1 个；当 s=e,…,11 时至多r个。因此(2.4)的零点至少与 pole 数一样多。proper rational function 的 numerator degree 至多 pole 数减1，故

S_N(T)≡0，   N mod12∈{3,…,11}，N 在合法区间内。        (2.5)

这一步使用真实有限 Cauchy 矩阵的满秩，而非无穷链 inverse。

## 3. 一个完整12-block的传递

对每个 q=r,…,m−r，整块 12q,…,12q+11 均在(2.3)可用区间内。由(2.5)，F_(12q+3),…,F_(12q+11) 都由 F_(12q+1)、F_(12q+2) 按 Q recurrence 生成。因此它们的 pole 实际都缩到

I_q=[m+1−q,k−1−q]，大小r−1。                            (3.1)

定义恰好对应(1.2)的 boundary function

H_q(T)= F_(12q+10)(T)，                         e5；
H_q(T)= z F_(12q+11)(T)−F_(12q+10)(T)，         e7。      (3.2)

每个完整块 H_q 属于 pole 集(3.1)的至多(r−1)维 proper rational 空间。

在共同节点 ell=q+1,…,q+r−1 上，(2.3)同时给 s0、1、2 的 recurrence，加上(2.5)就得到连续12步 recurrence。其 companion matrix 满足 C^12=I（α 的12周期），所以

H_q(12ell)=H_(q−1)(12ell)，ell=q+1,…,q+r−1。             (3.3)

r1时这个节点集为空，但(3.1)的空间本身为零；下述结论仍成立。

## 4. 终端条件向后消掉全部完整 block

记 q*=m−r。

- e5：Y=12q*+6，因此 F_(12q*+10)=0，H_q*=0
- e7：Y=12q*+10，故 F_(12q*+11)=F_(12q*+12)=0。在合法方程 N=12q*+12 中，S_N=F_(12q*+10)，其 r−1 个节点是 ell=q*+2,…,q*+r。此 F 已由(3.1)限在r−1个 pole 上，所以 F≡0，H_q*=0

利用(3.3)，若 H_(q+1)=0，则 H_q 在 r−1 个不同节点为零；(3.1)再次给 H_q≡0。因此

H_q≡0，q=r,…,m−r。                                    (4.1)

对 noncentral boundary ell，(1.2)在 v 上的值正是 H_(ell−1)(12ell)。当 ell>m−r+1 时，涉及的 F_n 已超出 n≤Y；(4.1)故消掉全部 ell≥r+1 的 boundary。

## 5. 初始半块及 e5 的明确一维公式

尚余 ell=r，对应 q0=r−1。由(3.3)在 q=r 得

H_q0(12ell)=0，ell=r+1,…,2r−1。                         (5.1)

e5时，H_q0=F_(12r−2) 的 pole 集大小至多r，恰在

j=m−r+1,…,m。

因此必存在 λ(v)∈F，使

H_q0(T)=λ(v) · [∏_(ell=r+1)^(2r−1)(T−12ell)]
                    /[∏_(j=m−r+1)^m(T+12j)]。          (5.2)

空乘积按1理解。故正臂 residual boundary 至多一维且只支撑 B_r；交换x,y后负臂只支撑 B_−r。全部A1实际 boundary rank≤2。

e7时初始合法区间已从 N=12r−4（该块 residue8）开始。(2.5)对 residue8、9、10、11 均适用，逐步代入得

zF_(12r−1)−F_(12r−2)=−F_(12r−6)。                      (5.3)

右侧的 residue 是6=e−1，由(2.2)只有r−1个 pole。再用(5.1)的r−1个零点即得 H_q0≡0。因此e7整个第二 boundary为零。

## 6. 与分母接口、数值回归的边界

对只有 A1 的 source 集合：e7可直接使用四层抵扣；e5可在 SECOND_IMAGE_FOUR_LAYER_INTERFACE 的式(2)中用t≤2，包括共轭source同时存在的情形。若原辅助数还含A7，需要另证其残余图像包含于同两列、或估计其实际共同rank；不能把本定理单独当成完整辅助数的t2上界。

两个独立 residue 的单例回归只检查上述公式：

- p53,e5,r2,k6：A1 arm100维，rank30，真实 boundary rank2，仅列±2；A7在此例rank0
- p67,e7,r2,k7：A1 arm140维，rank84，真实 boundary rank0；A7在此例rank0

脚本直接构造实际 pole forms 和完整 first-unit response，不构造大有理逆；固定core3。A7两条回归仅是数据，没有被提升为定理。全阶结论来自 §§1–5。

同两例还对每一个真实 arm 左kernel基向量逐项核验了证明中的 rational identities 与(5.2)，不是只比较最终rank：p53有3780条断言，p67有4256条断言，全过。见 verify_inert_a1_cauchy_identity.py、A1_CAUCHY_IDENTITY_CHECKS.json；没有新增参数扫描。
