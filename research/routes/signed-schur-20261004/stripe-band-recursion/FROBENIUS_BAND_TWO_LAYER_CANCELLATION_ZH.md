# 正密度素数带的 Frobenius corner 与真实两层 Schur 分母抵扣

2026-10-04。接已冻结的 stripe 实际辅助数；新文件不改旧快照。本文覆盖一整个 p 区段，不仅每 k 的单个 p=12k+1。它给出实际局部分母上界，但尚未估出剩余正 Smith 质量，也没有解决原猜想。

## 0. 可用的充分上界

固定 M=12、L=12k、s=2k+1。取

p=12m+1 为素数，k=m+r，r≥0，m≥2r+1，p≠241。          (P)

等价的区段为 (2L+9)/3<p≤L+1 且 p≡1 mod12。两个 source 的正核为 t^a/Q_z(t)，a=0或6，A=a+1，z=±sqrt(3)。所有 p 上方素理想分别计算；p在K=Q(sqrt3)分裂且不分歧。

令 d_(i,j) 是原始实际内部矩阵 D_i 的有符号局部 Smith 指数（允许负数）。把全部source的正部分 max(d_(i,j),0)汇成一个列表，令 P_s 为其中最大的至多s项之和。则同一个实际 stripe Schur 辅助数满足

boxed: v_𝔭 d_K(b_q^stripe) ≤ 2s+P_s。                 (1)

特别可用更松的 2s+Σ_(i,j)max(d_(i,j),0)。没有删除 D_i 的新 numerator primes；它们仍在正 Smith 项中。

若 h_(i,j) 是 p²D_i 的非负 Smith 指数，则(1)等价于只保留最大的至多s项 max(h_(i,j)−2,0)。这两层抵扣来自下述实际交叉块的整除，不是只改记号或只计rank。

## 1. 原始 leading form

链 j（−k≤j≤k）写作 e_j t^v，0≤v≤n_j−1，

d=12|j|，n_j=L−d+1=p+12r−d。

p>2k且p不除12，所以 p²D、p²H、p²E 模p只能配对 j与−j。a=0或6时，该对链内部块是

A_(j,a)[u,v]
 =Σ_(b=0)^2 Q_b [1_(u+v+b=p−d−a−1)
                  +(1/4)1_(u+v+b=2p−d−a−1)]，       (2)

Q_b=(1,−z,1)。由(P)，原分母均小于3p，故没有第三个spike，也无p²因子。

leading boundary列为

Y_(j,a)[u]=1_(u=p−d−a−1)。                            (3)

第二个spike不在该列窗口，因为 2p−d−a−1>n_j−1。

## 2. 中央块是一个完全可逆的 p 维 Frobenius 代数

令 c=1/4∈F_p，g(t)=t^p−c=(t−c)^p。在代数

A_p=F_p[t]/(g)

上令 ℓ(f) 为把t换成u+c后 u^(p−1) 的系数。对本文全部指数范围，有

ℓ(t^N)=1_(N=p−1)+c·1_(N=2p−1)。

这既可由Lucas/binomial系数直接核验，也可先模 t^p=c 再取最高系数。于是(2)恰是

ℓ(t^(d+a)Q_z(t) f(t)h(t))。                          (4)

t在A_p中是单位；Q_z(t)也是单位，因为

Q_z(c)=(17−4z)/16，N_(K/Q)(17−4z)=241。

ℓ是局部代数的perfect pairing：在u基下未加权矩阵是反单位矩阵。乘以unit t^(d+a)Q保持非退化。

如果 |j|≤r，则n_j≥p。原链有p-整的、det1的basis（g含1/4；全Z版本见§9）

1,t,...,t^(p−1)，g,tg,...,t^(n_j−p−1)g。

其leading Gram精确分为一个p阶单位块和零块。因此该链radical为

g·F_p[t]_(degree≤n_j−p−1)，维数 n_j−p=12(r−|j|)。 (5)

所有这些中央radical合起来，精确是

boxed: (t^p−1/4) · V_r^−，
V_r^−=span{x^u y^v:0≤u,v≤12r−1，u−v≡0 mod12}，
dim V_r^−=12r²。                                    (6)

这是实际(k,p)到lower corner r的代数重写；不把它当作最终effective Schur已等于较小Gram。

## 3. 非中央块：明确 head、tail、零窗口

若 |j|>r，则n_j<p。定义

head末项 c_1=p−d−a−1，
tail首项 t_0=p−12r−a−2。

取合法指标交集中的 head={0,...,c_1}、tail={t_0,...,n_j−1}。二者若非空均为单位块：head为第一spike反三角，反对角1；tail为第二spike反三角，反对角1/4。因为

t_0−c_1=d−12r−1≥11，

两个块之间无leading cross，中间剩余指标全是零行列。这是(2)的直接支撑计算，不需要猜测generic rank。

负offset a=6的精确nullity为（以下j取绝对值）

- j≤r：12(r−j)
- r<j≤2r：12(j−r)−2
- 2r<j<m：12r+6
- m≤j≤k：n_j

正offset a=0则为

- j≤r：12(r−j)
- r<j≤2r：12(j−r)−2
- 2r<j≤m：12r
- m<j≤k：n_j。

这些式子在r=0回到此前basecase：A1无radical，A7除中心外每内链六维、两外链各一维。对于r>0，不再错误地把全部剩余称为两维。

## 4. 真实 boundary 不进入任何 leading radical

中央块中的(3)是未乘Q的同一个Frobenius functional，故消灭g·V_r^−。非中央块中，(3)若非零只在head末项；否则它为零。于是对整个实际source都有

Y_i modp ∈ image(p²D_i modp)。                         (7)

D_i对称；在任一局部整basis中消去上述leading单位块，(7)保证剩下的上下cross都含p，而不仅仅是下面一侧。

顶部p²B_i^0也整。若记录第一轮Schur residue，令ε=1（a0）或−1（a6），则每条j↔−j的值为

−ε/Q_z(1/4)， |j|≤r；
−ε，           |j|>r。                              (8)

中央块的证明可直接解 Qv=1 modg。其唯一degree<p解为

v_n=[α_(n+1)−cα_n]/Q(c)，0≤n<p，
α_(n+12)=α_n。

所需系数 n=p−1−d−a 正好为 ε/Q(c)。其余head由anti-Q逆给ε；没有head的外链由 B⁰ 的首个harmonic pole给−ε。tail没有boundary输入。

两source合并后，内区|j|≤r的值是

−16[q1/(17−4z)+q5/(17+4z)]，

外区为−(q1+q5)。这只用于需要R为unit时的更精细转移；上界(1)不要求这两个值非零。

## 5. 从交叉块整除到完整 scalar denominator

设 A=diag(p²D_i)，Y=p²E的纵叠，X是加入真实w_i权重的转置cross，C=p²Σw_iB_i^0。它们都整。

用局部unimodular变换消 leading单位块；由(7)，剩余精确形状为

内部 pG，上下cross pX_1、pY_1，顶部R整。

因此同一个scaled Schur是

p²Σ_i w_iT_i = R−p X_1 G^−1Y_1。                    (9)

写G的Smith指数为g_j≥0。将其左右整单位矩阵吸收入X_1、Y_1，右端是R减去若干rank-one项 p^(1−g_j) x_j y_j^T。展开一个s阶determinant时，每个方向最多出现一次，至多使用s个方向；所有其余minor因子均整。因此

v_𝔭 d(det(R−pX_1G^−1Y_1))
 ≤最大的至多s项 max(g_j−1,0)之和。

而p²D的非unit指数恰为h_j=1+g_j；再付原scalar的p^(−2s)，即得(1)。这一步直接作用于完整实际b，包含顶部与所有source，不是把某个visible rank误写成determinant赋值。

## 6. 与旧全prime上界拼接

设 I_0 是已证的全prime上界，例如(C_top)Fitt_0(V_vis)。在(P)的每个素理想处，以

min{v_𝔭(I_0), 2s+P_s}

替换其指数，其余素理想全部保持不变，便得到新的完整分母上界理想。特别reference numerator primes、内部新prime以及不在本带的primes一律保留。

按固定模12的素数定理（可用 [Thorner–Zaman 的主定理](https://arxiv.org/abs/2108.10878)），这个区段中有正密度的p；其中显式基线2s的两嵌入总log费用为8k²+o(k²)。这不是全局费用：剩余正Smith项和所有未覆盖primes尚未获足够估计。不能把8与CJ≈11.82836直接比较便宣称赢。

## 7. 低corner的原始self/cross递归，及不能跳过的修正

令g=t^p−1/4，f,h∈V_r^−。原始D(gf,gh)的每个基本分母在modp前是单位：其未平移基底分母小于p。因此

D_i(gf,gh)≡(1−1/4)² D_i(f,h)=(9/16)D_i(f,h) modp。 (10)

同理，对任意原内部U或边界，未平移分母小于2p。若两个都等p，则g差中的双pole精确为

1/(2p)²−(1/4)/p²=0。

若只有一个等p，p倍后的residue乘因子1/2−1/4=1/4。因此

pD_i(gf,U) modp=(1/4)×未平移D_i(f,U)的单pole层，
pE_i(gf,B)同式。                                   (11)

(10)–(11)是原矩阵的真实递归输入。它们没有省略消leading单位及其后arm单位块产生的Schur修正；未经这些修正的证明，不能把最后effective低corner直接替换成(9/16)D_lower。

## 8. 可检查量与当前缺口

单一非basecase k4,m3,r1,p37（两个真实offset和两个embedding）用于检查(2)–(8)及(10)。最大链矩阵49阶，未构造全201阶Gram，没有prime或q扫描。其作用只是索引回归；全阶证明来自Frobenius代数和head/tail整消元。

尚未闭合的正向目标：在(9)的后续radical上，把(6)、(10)、(11)与真实顶部配对同时转移到较小r对象，并控制其正Smith质量。本文已给一整个prime带上的实际两层上界，尚未给完成Milnor猜想的总norm估计。

## 9. 完全整数、unimodular的corner滤波

上文g可整化为G_p=4t^p−1。低corner的每个monomial f与high=t^pf都是原V中的不同monomials，所有这些pair也彼此不交。保留high，将low f替成G_pf=4high−low，每个pair的整basis变换为

[−1,0;4,1]，det=−1，平方为I。

因此这不是仅在p处合法的有理nullspace lift，而是作用全部source内部的全Z-unimodular变换。同一个完整Γ/Δ或monic小border表示的b严格不变，没有隐藏的2-adic指数。

整数版原始递归为

D_i(G_pf,G_ph)≡9D_i(f,h) modp，
pD_i(G_pf,U) modp=未平移D_i(f,U)的单pole层，
pE_i(G_pf,B)同式。

双pole在4/(2p)²−1/p²中精确抵消。

还可直接与已冻结monic Q商相接。由于p=12m+1和Q_i|(t^12−1)，特征0中精确有

G_p≡4t−1 modQ_i。

在每chain的{1,t}余式basis中，其矩阵是

[−1,−4;4,4z−1]，det=17−4z。

除241外，这个内部两通道变换在所考察p处为unit。它不是同一个scalar period multiplier；一次t分量不得当作免费保留原period的外部source操作。

对应商式为

(G_p−(4t−1))/Q_i
 =4t [(t^12−1)/Q_i] Σ_(j=0)^(m−1)t^(12j)。

每个平移块支持在12j+1,...,12j+11，彼此不重叠，所以所有嵌入下最大系数有独立p的固定界。这一整滤波既不增加指数系数height，也不改变原K；后续effective Schur仍必须保留全部unit/arm修正。
