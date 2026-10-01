# 两个实际 bulk Pearson 算子的独立审读

2026-10-01。审读冻结源 `BROWN_TWO_BULK_PEARSON_OPERATORS_ZH.md`，SHA-256 `f975f6740cb607bde7ad3db37a885c57a83fbf8e5557879829a1b5fdc7b863e1`。结论：正文 §§1–7 在明确保留 (1−R) 因子、固定内边界和 stated arithmetic window 后通过。其输出为实际 A、B 的固定次数齐次恒等式以及 O_M(D) 边界约束缺损，不是有限域 rank 或 positive Smith 定理。

## 1. 审读中修正的必要边界

作者初步口头方案仅含 Q₀=∏θ(V−Pθ(R))。审读指出原圆顶点在 pushforward 中产生 R=1 的竖直面，Q₀ 并不在其内部消失，R方向积分分部不能假定无边界。

冻结源已经改为 Q=(1−R)Q₀，并明确解释该因子不可删。审读不认可未加此因子的齐次R公式。补因子只增加固定次数，不改变后面的整数B恒等式。

## 2. 原 pushforward 的精确密度、重数和边界

原triangle极坐标为r₀²=R、0≤ϕ≤θ，V=4R^Lsin²(Lϕ)/(1−R)²。直接平方微分得

(∂ϕV)²=4L²V[4R^L−V(1−R)²]/(1−R)²=4L²F/(1−R)²。

dxdy/(1−R)=dR dϕ/[2(1−R)]，所以每个regular单调角分支的正密度为dR dV/(4L√F)，没有漏掉2或1−R。

对单个triangle，设Nθ(R,V)为该点原像的角分支数，除临界/边界像外为局部常数，且0≤Nθ≤2L。归一化后的方向总密度为

[Σθ qθNθ(R,V)]/[4L sin(2π/M)√F]。

此处使用νθ/sinθ=1/sin(2π/M)，不是把q替换成generic权。有限重数只在原域边界或Jacobian临界像发生变化：射线给V=0，fold给F=0，弦给V=Pθ(R)，原点给(R,V)=(0,0)，圆顶点吹起给R=1。新增的人工内部切分有相同权，通量成对抵消。

V在每个原triangle闭包的blow-up上有界：远离圆顶点显然；近顶点，H_L=O(distance)，1−R与distance可比，所以H_L/(1−R)有界。因此整个像包含在固定有界矩形内。这不是把全代数曲线F=0的非紧分支当作实际积分域。

## 3. 积分分部的全部极限

直接求导给∂x(Q√F f)=(D_xf)/√F。Q在全部原chord像消失，√F在fold/ray消失，1−R在竖直blow-up面消失。

为严格处理临界面，先取F≥ε、R≤1−δ。固定次数代数曲线F=ε在固定有界矩形内的长度有统一上界：把弧长界为R、V两个坐标总变差，每条普通水平/竖直直线与该曲线的交点数至多其固定degree，然后积分交点数即可。有限个分支不会破坏这一界。因此该截断面的flux为O(√ε)。R=1−δ面的长度有界，Q包含δ，故flux为O(δ)。原点位于F=0，已包含在前一截断中；不另产生缺失边界。

体积分绝对可积：D_xf是R,V多项式，在有界像上有界；原triangle测度dxdy/(1−R)在两个圆顶点的奇性为O(distance^(−1))，二维可积。故可通过绝对可积控制取极限。由此G_q(D_xf)=0对所有原多项式严格成立，不依赖任何period关系。

## 4. β槽必须直接证明，现已证明

独立核对源(6)、(7)。令C_n=binom(2n,n)。V式来自两次前向差分

Δ²binom(m,2n+2)=binom(m,2n)

和C_(n+1)/C_n=2(2n+1)/(n+1)，完全抵消。

R式可写成

(4h+2L)b(h+L−1,n+1)−hΔ²b(h−1,n+2)−Δb(h,n+2)=0。

设M=L(n+2)+h。把后三项合并后，公共二项式为binom(M−1,2n+2)，系数为−(n+2)(2h+L)/(2n+3)，乘C_(n+2)/C_(n+1)=2(2n+3)/(n+2)即消去首项。h=0时原h−1项系数为零，删除该项后同样成立，没有非法负指数。

这些是在特征零中的整数恒等式证明，适用于全部L≥2、h,n≥0；另以精确整数对L=2,…,11及h,n=0,…,11作sanity检查，全部通过。有限检查不是证明替代。

在基础β恒等式中取g=Qf，严格得到β(D_xf)=0。因此G_q=βΞ_q+A_q与已经证明的G_q(D_xf)=0直接推出A_q(D_xf)=0，完全不要求Ξ_q无理，也不把未知period等式的两个槽擅自分离。

## 5. shift、skew及全部次数界

把V^(2J)放进functional，R算子不增额外项，V算子增加2JQF/V；F/V为多项式。取T_x=φ∂x+ψ_x/2，则乘积法则给

L((T_xf)g)+L(f(T_xg))=L(φ∂x(fg)+ψ_xfg)=0。

两个半阶项之和正好为ψ_x，没有少一半或额外J。

deg_weightQ≤ar+1，deg_weightF≤2a+2，因此K=ar+2a+3足够。deg_Vφ≤r+2=b₀，deg_Rφ≤ar+L+1=C₀；ψ_R、ψ_V的相应次数均不更大。导数只降低次数，故源所列增量界成立。系数关于J线性、次数只依赖M，good p下除2及chord固定分母皆为单位。

## 6. 内边界确保没有新的p-adic anomaly遗漏

原low坐标满足w=i+aj≤s。删除j>D−b₀与w>s−K，删除数≤(b₀+K)(D+1)，包括D小于常数时亦成立。对剩余f，T_xf满足j≤D、w≤s，且i≤D+C₀；所以f,T_xf都属于同一辅助E。

两个E因子相乘有b≤p−1，且总n≤2J+2D、t≤4(J+D)<p；大shift又保证m≥p。全部相关pA moments可约化，先乘p再使用确切skew等式是合法的。这里确实通过删除固定宽度内边界处理了移位越窗问题，不是在整个E上把modp算子不变性当成足够条件。

若不做这一步，固定次数移位也可能越过t=p或b=p，原异常Pearson的教训依旧适用。正文没有作这种无条件推广。

## 7. B-radical作用的O(D)含义

当原matching饱和，Z_D是原B的kernel且支撑low。令f∈Z_D∩L_int。对于原grid测试h，若i≤D−C₀、j≤D−b₀，则T_xh仍在原grid；原β的精确skew恒等式模p给B_J(T_xf,h)=−B_J(f,T_xh)=0。B整数，因此这一步不受A的极点影响。

未覆盖测试行不超过(C₀+b₀)(D+1)。给两个算子各加这些线性约束，总codimension至多

(K+b₀)(D+1)+2(C₀+b₀)(D+1)=O_M(D)。

所得Z_int的像位于E中固定径向增宽部分，并对原全部测试行正交；特别对原high测试行正交，故确实落在文中定义的扩大low的B-radical Z_D^+。这不声称Z_D整体不变，也不声称这个扩大radical与原Z_D相同，更不推出A的矩形配对满列秩。

## 8. 文献及结论范围

核读一手全文 https://arxiv.org/pdf/math/0610153 ，Definition 3.1先假设moment functional quasi-definite再定义semiclassical Pearson结构。不能把其后续结构等价关系逆用为当前有限域非退化证明。冻结源的文献限制正确。

特征p导数消去pth powers；本轮是经过明确整性检查的恒等式与O(D)边界线性约束。尚未证明bulk中矩形kernel为零、其dimension为O(D)、满秩、正Smith尾和界，或主猜想。以上均不包含在此次通过结论内。

还有一个直接逻辑检查：把某个抽象shifted functional取为δ_(0,0)评价，则φ、ψ_R、ψ_V在(0,0)均为零（F/V=4R^L−V(1−R)²也为零），所以该functional满足这两个shifted bulk恒等式，而其full-grid Gram恒为rank1。这只是“算子恒等式本身不足”的反模型，绝不是actual A的反例，也没有声称它满足actual primitive边界/γ数据或来自同一个未shift functional。
