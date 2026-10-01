# 经独立核验的原 Pearson、carry 与 actual A₁ 前置命题

2026-10-01。此文是独立证明补充，只抽取并证明中心 Cartier、异常 Pearson–Cauchy 和 M8/p41 反例实际使用的前置命题。它不把整个未审前稿 Pearson／carry 前稿（未整体审定，原文件仅作来源指纹） 改称已审，也不需要推广该前稿其它结论。

## 0. 原对象、已审输入与明确范围

固定 M≥3、L=M/gcd(M,2)≥4、a=L−2、D≥1、J≥(a+1)D/2。原 full-grid 为 f_(i,j)=R^iV^(J+j)，0≤i,j≤D；R=x²+y²，V=4H_L²/(1−R)²，H_L=Im(x+iy)^L。角 θ 遍本原上半圆角，q 为原整数方向，νθ=sinθ/sin(2π/M)。

取 p∤2M 满足 2a(J+D)<p≤2aJ+2(a+1)D。所有模约化均在 K 的一个 𝔭|p 处；因为 p∤M，p 是此处 DVR 的 uniformizer。

以下只进口两个已审事实，而非未审前稿的断言：

1. 原 Iθ(h,n)=β(h,n)Λθ+αθ(h,n)，其中 β=binom(2n,n)binom(Ln+h,2n)，A=Σqθνθαθ。见 `BROWN_SIGNED_TARGET_MATRIX_ZH.md` §§0–2，SHA-256 `32dcb253e3eb0742b6fe22140a2ef89a54205aaf04423e54477667aa74f9b2ca`。
2. 对同一完整 high-pole moment，在 t=2n<p、p²>2m+2、p≥5 时，p²A 整且

p²A(h,n) ≡ −ν_p binom(2n,n)binom(m,2n) σ_p(c_floor(m/p)(q)) mod𝔭。

见已审 `BROWN_ACTUAL_TOP_RANK_HANKEL_ZH.md` §2，SHA-256 `cc1e9a56f926570e7c4fc8a839150dba1c30b4bc854541f2f23a5d3007a19420`。其中 c₁=½Σqθνθ；无未知实 period 的 p-adic 共轭。该已审输入是任意满足所列 h,n 范围的标量完整 moment 恒等式，不限于原 grid 是否实际包含该索引。

原 stack 的已审同余 p²A≡γ_pB 和整数 Schur 框架另见 `BROWN_PERIOD_STACK_CONTENT_ZH.md`，SHA-256 `703faa62533cce15c0aa6ec82fab292e2e4c6d80d9a87bf30a79c9cac657a14d`；下文重写本轮实际需要的 Schur 证明。

## 1. Pearson 的完整 boundary 与顶点合法性

令 F=4^nR^hH_L^(2n)，m=Ln+h，t=2n，b=m−t。F 齐次次数2m；径向 Euler 场 E=x∂x+y∂y 给

d(F i_E(dx∧dy)/(1−R)^t)
= [2(m+1)F−2(m+1−t)RF] dxdy/(1−R)^(t+1)。

原 triangle 的两射线边上 xdy−ydx=0。弦以 z(v)=1+(e^(iθ)−1)v、0≤v≤1 参数化，方向为1到e^(iθ)，故 (xdy−ydx)/sinθ=dv。弦上的 F/(1−R)^t=R^hV^n。

顶点必须检验：在 triangle 的每个圆顶点附近，1−R 与到该顶点的距离可比，因为两条入射边都不与圆相切；H_L 在顶点为零，故 H_L=O(distance)。因此 F/(1−R)^t 有界，截断顶点的小弧 boundary integral 为 O(ε)→0。体积分至多 O(distance^(−1))，二维面积使其可积。这同时验证 Stokes 极限，不留下隐藏顶点残项。

所以精确得到

(b+1)Iθ(h+1,n)−(m+1)Iθ(h,n)=−½∫₀¹Rθ(v)^hVθ(v)^n dv。

β 的二项式比例直接给 (b+1)β(h+1,n)=(m+1)β(h,n)。减去同一 period 部分并作原 qν 组合，得到实际代数余项恒等式

(b+1)A(h+1,n)−(m+1)A(h,n)=−H_q(h,n)/2，
H_q=Σθqθνθ∫₀¹Rθ(v)^hVθ(v)^n dv。

这是完整 boundary，不是任意 low-rank 替代 forcing。

## 2. 原弦多项式和 good-prime 整性

设 ζ=e^(iθ)、α=2−ζ−ζ⁻¹，则 Rθ(v)=1−αv(1−v)，且

Vθ(v)=−(z(v)^L−w(v)^L)²/[α²v²(1−v)²]，w(v)=1+(ζ⁻¹−1)v。

因 ζ^L=ζ^(−L)=±1，分子在v=0,1至少二阶消失。除尽 v²(1−v)² 后为次数≤2L−4的多项式；v↔1−v 交换 z,w 乘同一±1，所以该多项式对称。任意这种对称多项式属于 K[v(1−v)]，于是 Vθ(v)=Pθ(Rθ(v))、deg Pθ≤a。

除法仅需α及原圆分整数；α=(1−ζ)(1−ζ⁻¹)在p∤M处为单位，故所有 Pθ 系数 p 整。

若 b=an+h≤p−1，则 Rθ(v)^hPθ(Rθ(v))^n 的 v-degree≤2b≤2p−2。逐项积分的分母介于1与2p−1，唯一含p者为p。因此

pH_q(h,n) mod𝔭 = Σθqθνθ[v^(p−1)]Rθ(v)^hPθ(Rθ(v))^n。

无需假设α属于F_p，也无需高阶p-adic单位数据。

## 3. 每个 low/edge 辅助 moment 的范围与 carry

原窗口给 t_max=4(J+D)<p；大 shift 给 m≥2LJ≥p。固定原 n=2J+j+l，定义 h*=p−an。因为 an≤2a(J+D)<p，所以 h*>0；Ln≥p 又给 h*≤2n=t。

对于0≤h<h*，m=p+t−r，其中 r=h*−h 满足1≤r≤h*≤t；故 p≤m<p+t<2p。边界 h=h* 时 m=p+t<2p。所有辅助 h 虽可超过原 grid 最大横次数，仍是同一标量 moment，且满足已审完整首层条件：窗口有 p>2a(J+D)≥a(a+3)D≥10D，故p≥11；m<2p使p²>2m+2。

在low处，m=p+(t−r)，0≤t−r<t<p，Lucas 给 binom(m,t)≡0。因此 p²A≡0；连同已审 p²A 整性及不分歧性，得pA整。

在edge处 m=p+t，Lucas 给binom(m,t)≡1且floor(m/p)=1，所以

p²A(h*,n)≡γ_p binom(t,n)，γ_p=−ν_pσ_p(c₁)。

这正是必须保留的edge residue。这里不要求γ_p为单位。

## 4. 无遗漏的 scalar recurrence 与闭式

写u_r=pA(h*−r,n) mod𝔭，F_r=pH_q(h*−r,n) mod𝔭。在精确Pearson中先乘p，r=1时(b+1)=p，故得到

u₁=[γ_p binom(t,n)+F₁/2]/t。

r≥2时给

u_r=[(1−r)u_(r−1)+F_r/2]/(t−r+1)。

所有分母都是1,…,t中的单位。展开递推得到

u_r=γ_p binom(t,n)(−1)^(r−1)(r−1)!(t−r)!/t!
+½Σ_(s=1)^r (−1)^(r−s)(r−1)!(t−r)!/[(s−1)!(t−s+1)!]·F_s。

代入r=1核对初值，乘(t−r+1)并用(r−1)!=(r−1)(r−2)!即可逐项验证其递推，故这是完整唯一解。首项是原K′₀，其中K_ε=binom(t,n)binom(m−p+ε,t)：low时乘积里唯一零因子的导数给同一factorial表达。

置k=s−1，F_s中R指数为h*−1−k；抽出共同因子后，余下系数恰为(−1)^k binom(t,k)。这证明中心Cartier稿使用的truncated-binomial forcing公式，指数始终≥h≥0。

## 5. 饱和radical与实际A₁

原权w=i+aj，c=p−2aJ，low指2w<c，high指2w≥c。c奇，low×low处b<p，原B和C=p²A reduction为零。原全grid已审同余C≡γ_pB成立：若B entry非零，t<p、m≥p、b<2p强制floor(m/p)=1；若B entry为零，完整首层同余同样为零。

设边界匹配饱和，使B的low×high块有H阶单位minor，H为high数量。则rankB=2H，kernel全部支持在low，等于该交叉块转置的kernel。一个单位minor允许局部整数求解出饱和基Z，并补成整数幺模基。也可用原K₀的精确kernel给此lift：K₀≡B，low×low精确零，所选minor为单位，故完全同样成立。

常用充分条件D+1=as可独立核查：写w=aq+r、0≤r<a，μ_D(w)=#{u∈[0,s−1]:q−u∈[0,D]}，在w≥D后非增。任意high权w的互补权c−w满足(a−1)D<c−w<w，故μ_D(c−w)≥μ_D(w)。按权匹配全部high，并在每组取连续j，所选交叉minor为块三角，边界对角块是中央二项式Hankel。

已审Hankel恒等式为det[binom(2(n₀+u+v),n₀+u+v)] = Π_(v=0)^(s₀−1)(2n₀+2v)!(2v)!/[(n₀+v)!(n₀+s₀+v−1)!]。全部factorial参数≤t_max<p，故每个对角块为单位。此匹配证明适用于a=2，不需要继承某个只写L≥5的前稿范围。

现在必须另外假设γ_p单位。此时Z恰为C reduction的完整kernel。将Z补成局部整数幺模基，C的单位补块记D₀；其交叉块含p。kernel主块等于pZᵗUZ，U为原low×low的pA reduction lift。于是完整Schur为

pZᵗUZ−(含p交叉块)D₀⁻¹(含p交叉块)，

除p再模𝔭即ZᵗUZ。原B在剩余列上的输出含p，因此joint stack第一剩余−1层的rank恰为该矩阵rank。若用辅助E的整数坐标T_low，矩阵就是(T_lowZ)ᵗU_E(T_lowZ)。

若γ_p=0，Z不能被当作C的完整kernel；上述actual A₁识别不作此推广。以上也不决定该层零空间上的后续Schur。

## 6. 审定范围与依赖闭合

本补充逐项核验了本轮实际使用的Pearson边界、顶点极限、Pθ次数与整性、low与edge carry、完整有限和、B-derivative分离、饱和matching以及γ_p单位时actual A₁识别。这些命题现在可以直接作为中心Cartier、异常Cauchy和p41反例的前置来源；不再需要把未审前稿作为权威依据。

未借此审定整个 Pearson／carry 前稿（未整体审定，原文件仅作来源指纹），尤其不以此推广其中另述的一般forcing-rank估计、文献讨论或任何全参数非退化目标。原全参数rank/正Smith问题仍未解决。
