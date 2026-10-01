# 同一 primitive 核的 circle Frobenius：精确桥、强制退化与相对边界

2026-09-30。新稿，已通过独立审读，见 [PRIMITIVE_CIRCLE_RELATIVE_FROBENIUS_REVIEW_ZH.md](PRIMITIVE_CIRCLE_RELATIVE_FROBENIUS_REVIEW_ZH.md)；这里证明跨对象的精确恒等式，并给出绝对 circle Cartier 无法独自决定原 raw 分母的无限反例。没有得到一般 nonkernel 第一/第二 copy 的完整密度。

## 0. 已得结果

1. 原 Hermite 余式的系数残量 `p S_n mod p` 正是已审 circle 传递算子的 exact 像，符号为下文 (Bridge)。这把两个已有接口接到同一个原多项式上。
2. 对 R 偶数的一般 M，central-carry 扇区的 circle Cartier 是至多 R/2 行、R/2+1 列的显式系数矩阵；在一个非空的完整比例区间上它甚至是零矩阵。这里的秩缺陷来自次数与奇偶性，完全不需要有限素数扫描或 generic 假设。
3. 原 circle 传递矩阵不能沿一个完整模 p 周期直接相乘成处处可逆矩阵：其 determinant 有明确不可忽略的奇异步。
4. 当 L=M/gcd(M,2) 为素数时，primitive 权重与旧 H_L 权重有严格的归一化等式。M=4 提供所有大奇素数上的实际反例：circle Cartier 恒零，而同一 primitive raw A 有真实双层分母。

## 1. 记号与精确桥

保持已审对象：f=f_M，R=deg f，d=R+1，

A=4−X²，D=X²−4=−A，W=A f²，

𝒟(P)=XP+D P'，Q_n=1+𝒟(P_n)=W^n S_n。

P_n 是同一唯一奇 Hermite 多项式，f|P_n，deg P_n<R(2n+1)+2n；S_n 偶且 deg S_n≤R。n≥1。固定好奇素数 p∤2T 且 p²>2m_n+2，置 h=(p−1)/2。

六对已审稿给 Θ=pP_n mod p，并给某个固定小多项式 V_E 使

Θ=D^h V_E(X^p)−f^(2n+1)D^n C， C∈F_p[X]。 (Rem)

右侧的 C 是实际首一除法商，不能任意选取或丢掉。记已审 circle 算子

𝒯_n(C)=Af C'+(2n+1)(A f'−Xf)C。

直接使用乘积法则：

𝒟(f^(2n+1)D^n C)
 =f^(2n)D^n {Df C'+(2n+1)(Df'+Xf)C}
 =−(−1)^n W^n 𝒯_n(C)。

同时 𝒟(D^hV_E(X^p))=0：2h+1=p=0，且 Frobenius 多项式导数为0。因此，令 s_{n,p}=pS_n mod p，有

**s_{n,p}=(−1)^n𝒯_n(C)。** (Bridge)

这里除以 W^n 是 F_p[X] 中的多项式等式消去，未在根处非法相除。pS_n 确为 p 整：由 pQ_n 整以及首项为 ±1 的 W^n 作多项式长除可知。

在光滑 conic y²=A 上，w_n=W^n/y。原算子的 exact 恒等式为

( A f C w_n )'=𝒯_n(C) w_n。

所以 s_{n,p}w_n dX 是 exact。但这只涉及 circle 的绝对微分；原三角形的弦边界并未包含在这个结论中。

## 2. 一般 central-carry 的有界维 Cartier 矩阵

在 F_p(X,y)，y²=A 中用标准半线性 Cartier 算子 C_p；其满足 C_p(g^pω)=g C_p(ω)，并杀掉 exact 微分。也可使用不对系数开 p 次根的相对 Cartier 到 Frobenius twist，下面的零判据完全一样。

写 n=ap+b，0≤b<p。W^n=(W^a)^p W^b，所以

C_p(W^n S dX/y)=0 ⇔ C_p(W^b S dX/y)=0。

现在 b>h，令 c=b−h−1≥0。因 b=h+1+c，有精确等式

**W^b S dX/y=(y f)^p·A^c f^(2c+1) S dX。** (Carry)

检查 y 的指数：y^p A^c=y^(p+2c)=A^b/y；f 的指数为 p+2c+1=2b。故没有遗漏符号或常数。

置 G_{p,b,S}(X)=A^c f^(2c+1)S(X)。则

C_p(G dX)=Σ_{e≥1} [X^(ep−1)]G ^(1/p) X^(e−1)dX。

R 为偶数 2r 时，f、S、G 均偶；仅 e 为奇数的项可能出现。对 S 的偶系数列 (S_0,S_2,…,S_2r)，定义矩阵

**H_{p,b}(j,l)=[X^((2j+1)p−1−2l)] A^c f^(2c+1)，**

j≥0，0≤l≤r；仅保留 (2j+1)p−1≤N，N=2dc+2R 的行。负指数系数规定为0。

于是 circle Cartier 为零当且仅当 H_{p,b}·(S_0,…,S_2r)^t=0。矩阵最多 r 行：

c≤(p−3)/2 ⇒ N≤dp−R−3<dp−1，d=2r+1，

故 e 不可能达到 d，允许的正奇 e 仅 1,3,…,2r−1。其核维数至少1。这是全部 central-carry 的全参数结构，并不宣称其秩一定等于 r。

更强地，若

**2dc+2R<p−1，** (ZeroWindow)

则根本没有 Cartier 可读取的指数，H_{p,b}=0，对每个偶 S、deg S≤R 都成立。当 p→∞ 时，这是

1/2 < b/p < 1/2+1/(2d)

的任意闭内子区间；边界用 (ZeroWindow) 的实际整数不等式。这是非空正长度区间，不能当作少数例外素数删去。

对 M=4，R=1，f=X，S 偶且 deg≤1，故 S 为常数。G=A^c X^(2c+1)S 为奇，只有偶 e 可能；而 deg G=4c+1≤2p−5<2p−1。因此此例整个 b>h 扇区的 circle Cartier 都为0。

## 3. 为什么还不能得到 raw 分母

(Bridge) 和 (Carry) 给必要的绝对 Frobenius 相容性，却没有保留三角形相对端点。六对已审稿中的完整首层仍为

p² A_{n,a} ≡ −D(X_a)^h S_floor(m/p)(X_a^p)
 +∫₀¹ C_p^rel( ℬ_m(Θ)(X_a,v)dv )。

此处第一项的小和 S_H 与 circle 多项式 S_n 不同；C_p^rel 是系数保持在 Frobenius twist 的无根式抽取算子。积分后仍须按 q_aν_a 完整配对。

在 kernel 扇区可以把 Θ 整体写成 D^h V(X^p)，已审 exact 差使弦 Cartier 降到固定小权重。nonkernel 中 (Rem) 的商项 f^(2n+1)D^n C 对应真实相对边界；绝对 circle 上 exact 不使这项在完整三角形上自动消失。下一步需要包含弦边界 forcing 的 relative 系统，而不是单独计算 H_{p,b} 的 determinant。

## 4. 原有理传递的一整个模 p 周期确实遇到奇异步

已审 M_{n+1}=M_n 𝔄(n)，det𝔄(n)=τ_{n+1}/τ_n。忽略非零有理常数，其约分后 determinant 为

r(n)=C_M (n+1/2)^(R+1)(n+1)^(R−1)
 / ∏_{1≤j≤2d, j≠1,d+1} (n+(R+j)/(2d))。

这是由 ((2n)!)^(R+2)/(n!²(2dn+R)!) 的 shift 比直接约分。R=1 时 (n+1) 因子指数0。

排除固定分母素数和 p≤2d 后，上式各零极点在 F_p 中互异；n→n+1 的完整 p 步轨道必经过它们。因而不能把原 𝔄(n) 简单模 p 约化后，假设它在每一步都可逆再取周期乘积。即使某零点处矩阵无 pole，其 determinant 为0；极点处则连普通约化都未定义。

这不排除用额外局部 lattice/gauge 修复，但修复必须追踪各奇异步的格、核和边界 forcing。仅引用 Cartier 同构或一般 p-curvature 结论不能补上这些资料。

## 5. 严格同对象的特殊化与无限反例

设 L=M/gcd(M,2) 为素数。除等价 M=4 的 L=2 情形外，L 为奇素数且 M=L 或2L。此时本原实角及其负值恰构成全部节点 2cos(jπ/L)，1≤j<L，因此

f(X)=U_(L−1)(X/2)，d=L，
W(2cosθ)=4sin²(Lθ)。

令 b_n=binom(2n,n)/4^n。每个相邻节点的 θ 区间长度为 π/L，sin²n(Lθ) 在每段的平均都是 b_n。因此常数

S_n=1/binom(2n,n)

使 Q_n=W^nS_n 的每段 circle 积分等于该段角长。与原唯一 Hermite 条件等价：其零平均 primitive 在全部节点为0，端点可去，且次数满足原界。故由唯一性，正是原 primitive 权重。

令 H_L(x,y)=Im(x+iy)^L。按同一实际次数齐次化，精确得到

**F_n^primitive=H_L^(2n)/b_n，
 A_n^primitive=A_n^(old H_L)/b_n。** (Same)

这不是把一般旧族的率或分母移植到新族，而是仅在上述参数中证明同一个多项式及线性积分逐项相等。

特别 M=4，已独审的 GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md 给：对充分大奇素数 p，

(p+1)/2≤n≤ceil((3p−3)/4)

时 v_p(A_n^(old))=−1，并且 v_p(b_n)=1。因此

**v_p(A_n^primitive)=−2。** (Counter)

此时 n<p，恰在 b=n>h 的 central-carry，§2 已证明 circle Cartier 对整个物理系数空间恒零。于是“circle Cartier 为零 ⇒ raw 没有双层”的推论被所有这些 p,n 严格否定。

对固定 n，窗口 4n/3+O(1)≤p≤2n+O(1) 的这份真实第二 copy 合计 (2/3)n+o(n)，由 PNT。这里只是 M=4 的接口验算；M=4 不提供主猜想的非平凡关系方向，也没有由此得到一般 M 的 density。

## 6. 一手文献的实际用途与剩余命题

Nicholas Katz, *Nilpotent connections and the monodromy theorem*, Publ. Math. IHÉS 39 (1970)，Theorem 7.2 给相对 Cartier 同构及 exact 类的商空间解释：
https://web.math.princeton.edu/~nmk/old/nilpconn.pdf

这里 Katz 的“相对 Cartier”是相对于基底 Frobenius twist，不是三角形及其边界所组成 pair 的相对上同调；后者仍须另加边界资料。

本稿只使用其 Cartier 的 Frobenius 提取及杀 exact 的规则；在上面的 conic 仿射坐标中，所需规则也已由系数抽取逐项核验。没有把一般 Gauss–Manin nilpotence 当作标量配对非零，或当作移动素数的密度定理。

当前可执行下一接口是：将已审报告推导的同一 triangle n-shift forcing 加入有理系统，给其整格在§4各奇异步的完整相对 Cartier 运输。即便得到有界维表示，仍须证明所选 q 方向的具体边界配对在比例素数窗口中的非零分布；absolute circle 的零矩阵窗口已经表明这个问题不能被其秩替代。
