# 从 trial 到实际 correction：全部 odd scalar content 的主项相同

2026-10-04。补 `NATIVE_JACOBI_ODD_CONTENT_ZH.md`。该稿已给整数trial cP的全部p≥5 scalar content精确主项C_odd；本文证明实际内部correction c(B(P)−P)不能再藏一个新的odd scalar二次主项。它不限制whole-wedge饱和指数或矩阵moment共同因子，也不处理2、3的额外content。

## 1. 定义与结论

在每个native sector中，先用只含2、3的安全或最小clearer把原P_j整化，记其odd scalar content为c_j^P。真实内部列g_j=B(P_j)−P_j（minus先乘A1再取B）使用同一整化，odd scalar content记c_j^g。

对k≥2全部两sector，

`0≤Σ_j log(c_j^g/c_j^P)=O(k log²(k+1))=o(k²)`。                  (1)

故已审精确常数直接升级为

`Σ_all log c_j^g=C_odd k²+o(k²)`，
`C_odd=2+8sqrt3·pi/9−log432`。

该factor来自真实整数内部列，平方同时除完整Z、U。它提供3.0734908655…k²的Norm收益；没有额外一个未计odd scalar主项。

## 2. p不除lambda时的逐列完整恢复

全程p≥5，alpha=1/6∈Z_p。固定sector的N为2k或2k−2，lambda=N(N+7/6)。除去c_j^P后，trial P'_j在p处primitive，correction仍整。

Plus的任意边界写为B=b0+Σ_l b_l(X^(2l)+Y^(2l))。对

`A_alpha=D_(alpha,X)+D_(alpha,Y)+lambda(X+Y)`，

有A_alpha g=A_alpha B。系数X Y^(2l)恰为lambda b_l；系数X为lambda b0+2(1+alpha)b1。故由整数系数函数恢复边界的矩阵为三角，det=lambda^(K+1)。这里不需要除l或factorial。

Minus先除primitive A1=X²−Y²，写h=H−P，H=(F(X)−F(Y))/(X²−Y²)，h0=F(X)/X²。取S为A_alpha h的Y一次系数，则

`S=lambda h0+2(1+alpha)(h0−h0(0))/X²`。

在h0的even coefficient坐标中，这也是对角全为lambda的三角恢复矩阵，det=lambda^(K+1)。没有引入旧的额外spectral gap分母。

因此p不除lambda时，g的所有系数若被p^v除，B和P也被p^v除。结合Phi的整性得逐列精确等式

`v_p c_j^g=v_p c_j^P`，p不除6lambda。                           (2)

## 3. lambda坏prime上的整个格指数，一次控制全部列

记E_sat为该sector有理eigenspace在Z_p[X,Y]中的完整整格；minus先去A1，用同一对称eigenspace。E_raw由逐列已除odd scalar的P'_j生成。上述恢复矩阵给

`[G_sat:Phi(E_sat)] 的赋值≤(K+1)v_p(lambda)`。                   (3)

证明：g的恢复边界坐标b落在C^−1O^(K+1)，映射g→b modO的kernel恰Phi(E_sat)，故其商嵌入C^−1O/O。此处控制的是whole lattice一次指数，不可随后再乘一遍列数。

另一方面，Y=0的raw trace为

`P_j(X,0)=phi_m P_(2j)(X)`，phi_m=(1/6)_m/m!。

其even coefficient矩阵三角，对角为phi_m d_j^L，d_j^L=binom(4j,2j)/4^j。原2、3整化在p处是unit，除去c_j^P只会降低该整数minor的赋值。因此

`v_p[E_sat:E_raw]≤Σ_j(v_p phi_m+v_p d_j^L)`。

逐prime-power的carry计数给

`v_p phi_m≤floor(log_p(6m))`，
`v_p d_j^L≤floor(log_p(4j))`，

零指标按0处理。故该minor费用为O(k log_p(k+1))。

从Phi(E_raw)到G_sat的总指数由(3)和这个minor相加控制。把每条Phi(P'_j)再除其scalar content所得整数格包含于G_sat，故全部列的额外scalar指数之和不超过这个总指数。

## 4. 坏prime聚合只有次二次量

根据(2)，额外content只支持于

`B_k=(2k)(12k+7)(2k−2)(12k−5)`

的p≥5 prime因子。这个固定四次整数的不同prime个数为O(log(k+1))。因此所有axis-minor费用合计

`Σ_(p|B_k) O(k log_p(k+1)) logp=O(k log²(k+1))`；

恢复矩阵费用合计至多O(k log|B_k|)=O(klog(k+1))。这就证明(1)。没有把仅支持少量prime错误地当成其高赋值免费；实际高赋值由整个格指数支付。

结论是实际correction的全部odd逐列content与trial的精确C_odd主项一致。新whole-wedge反射必须在先除这些scalar后的整数格中核对，才能认证独立的新二次收益。
