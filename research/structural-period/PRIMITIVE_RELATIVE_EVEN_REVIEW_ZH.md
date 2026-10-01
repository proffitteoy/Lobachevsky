# 原 primitive relative extension 偶块：独立逐式审定

2026-09-30。审读 PRIMITIVE_RELATIVE_EVEN_ZH.md §§0–6 及来源说明，数学通过。源版本 SHA256：7f224400fa060c49f45831ab8dcd144c79388f0dbaff87f9aa0126e9198f80a3。§4 的角应明确为原本原角，因而 f(2cosθ)=0；只假设 cosθ∈K 不够支撑所用边界消失。以下按正文原对象范围审定，最终状态修订已读回，见末尾。

## 1. 反射、行列定向与物理解

M≠4 时对称 f 的根非零且 R=2r。X>0 半轴代换 u=X² 时 dx=du/(2sqrt u)。外侧镜像行相加、相减恰分别给 E_n、O_n；中央行跨越−sqrt b₁至sqrt b₁，两半的1/2合成 E_n(0,·)。每对行变换的绝对 determinant 为2，所以总因子是2^r。

将偶列、奇列分块并按正 determinant 定向，D_n=2^{-r}D_n^+D_n^-。两块都由有序不交区间 moment 形成，Andreief 中 Vandermonde 保持正号，故两 determinant 严格正。原右端镜像差为0，偶块右端是实际 ℓ^+，所以解的奇系数严格为0。

圈 exact 算子交换奇偶性。对偶输入 WX^{2k}，其唯一降度余式为偶，exact 商 Q_k 为奇；因此 A(n) 的偶／奇 block diagonal 是原系数矩阵的精确恒等式，未使用渐近谱代替矩阵分解。

## 2. 两个 Dixon–Anderson 常数

偶块的 r+2 个节点为0,b₁,…,b_r,4，参数为1/2、r个2n+1、n+1/2，总和dn+r+1。Gamma 商给

π ((2n)!)^{r+1}/[4^n n!(dn+r)!]。

节点差部分是4^n B^{2n+1/2}C^{3n+1/2}Δ̂^{2n+1/2}。4^n 恰相消，得到 (2.1)。没有额外阶乘或少算中央半区间。

奇块有 r+1 个节点，参数总和dn+r+1/2。把分母 Gamma(dn+r+1/2) 与分子 Gamma(n+1/2) 都展开，4的净指数为dn+r−n=2rn+r；其余为 (2.2)。参数 n=0 时仍全部为正，公式适用。

disc(f)=4^rBΔ̂²，V=|f(2)f(−2)|=C²。因此 (2.1)(2.2) 乘回2^{-r}后，所有 factorial、B、C、Δ̂ 与旧完整 D_n 相符。若旧完整有理标量记τ_n，则精确有

τ_n=4^{-r}τ_n^+τ_n^-。

其固定常数不影响任一 shift 比率。r_+(n) 的 (2n+1)(2n+2)、n+1 和 d 个分母线性因子均正确。

M=3 的反例有效：K=Q，f=X²−1，B=1、C=3、Δ̂=1，偶常数 sqrt3 不在K。D_- 的对应平方根乘回才恢复旧原域常数。因此只能使用有理τ±的比率做原域 gauge，不能免费把偶常数纳入K。

## 3. 偶 target 的端点及不可约算子

r_+(n) 在无穷远的极限是4^{r+1}B²C³Δ̂²/d^d，与偶峰乘积 P_+ 一致。中央 u=0 是真正非零边界峰：Ŵ(0)=4B²，且

(log Ŵ)'(0)=−1/4−2Σ_j1/b_j<0。

其 u^{-1/2} 振幅给一个半次 Laplace 损失，其余 r 个内部峰各给半次。因此 determinant moments 的损失为(r+1)/2，density 在正端点的指数为(r−1)/2。

阶乘倍乘并约掉共同参数1后，a_+ 有r+1个1/2和r−1个1；b_+ 为(r+1+j)/d，删掉唯一等于1的项。两列表长度均2r；b的其余值处于(1/2,1)或(1,3/2)，所以所有交叉差非整数。根据前置稿已核的 Beukers–Heckman 条件，rank R 的算子绝对不可约；非零目标 density 的最小算子因而恰是它。

当 r 奇，即 R≡2 mod4，端点指数为整数。此时一般微分 annihilator 的分布延拓可能带端点 delta 及其导数；只在开区间杀 density 不保证 Mellin moments 的齐次 recurrence。正文明确禁止机械套用旧非整数端点等价，允许保留全部 distribution 接触项或退回完整模型，边界正确。

## 4. 完整指数群的 Mellin convolution 与 gauge

N_n=2^{-r}D_n^-N_n^+ 是所有 n 的精确恒等式，固定 s 延伸亦然。D_- 是固定 r 个正半轴区间上正 Vandermonde measure 的 moments；各相位有唯一正内部峰，所有区间边界相位为0。因此其 push-forward density 在(0,P_-)解析，只有一个正临界端点P_-。

偶 numerator 必须保留原 triangle lobe 的完整 v 区间。中央 lobe 不能在相位构造时人为切成两个不完整峰；u两分支仅用于 residue 计数。每个完整偶群与上述奇 measure 的乘法卷积仍有唯一正端点P_-E_+，在开区间解析。可在负对数变量中看成有单一有限起点的加法卷积；端点可积 Puiseux 振幅保证该解析性。

紧支撑 moments 唯一性使总 measures 相等。对有限个不同正端点的解析群，先在最大两个端点之间比较，只剩最大群；解析延拓使其全区间一致，再逐端点递降，故对应确实逐完整群成立。非零奇 determinant 的每个 moment 都严格正，所以卷积群恒零等价于原偶群恒零。这里没有从 pointwise 谱或一个 residue 断言全 module 对应。

G_-(L) 的系数比率τ^-_{n+j}/τ^-_n属于Q(n)，是可逆 Ore gauge。精确式 L(τ_-u)=τ_-G_-(L)u 验证移位方向。结合τ=4^{-r}τ_+τ_-，完整模型的 target 系数存活与偶模型的 target 存活等价；群是否精确消失和过滤误差是否最终非零亦逐项等价。固定平方根只为非零常数，从未进入 gauge 系数域。

## 5. relative triangle forcing 的直接计算

θ 须为原本原角，f(2cosθ)=0。对弦参数，q(v)>0，dφ/dv=σ/q，sqrt(4−X²)=2σv/sqrt q。径向面积积分给 F_m(q)=1/2∫₀^q t^m/(1−t)dt，故 (4.2) 的 σ^{-1} 和1/2均正确。

由圈降度 WX^{2k}=Σ_lA^+_{lk}X^{2l}+T_n(Q_k)，先用 F_m 再加入

F_{m+d}−F_m=−1/2Σ_{j=1}^d q^{m+j}/(m+j)。

这给 forcing 第二项的负号及q指数。第一项由

∂φ[sqrt A fQ_k W^n]=−T_n(Q_k)W^n

分部积分而来，符号为正。乘 (1/σ)·sqrt A·q^m q'/(2(1−q))，再提出 H(v)^n=q^{dn}W^n，恰得 q^{(s−1)/2}v fQ_k q'/(1−q)。因此 (4.5) 两项完全相合。

f为偶、Q_k为奇、s为偶，代入 X=2x/sqrt q 后每个半整数幂成对消去，所以振幅在K(n,v)。没有额外σ或平方根扩域。

边界φ=0的sqrt A零与φ=θ的f零均足以压掉至多log发散，n=0亦成立。在v端，1−q只于0、1消失，相关v或f因子抵消；q在整个闭区间正。故未忽略非零边界项，(4.4)是同一 triangle 行的真实恒等式。

## 6. extension、residue 与不能推出的结论

用 s^+_{n+1}=A_+^{-1}s^+_n 代回，得到 (5.1)，period 常项被 S−1 杀掉。因此只控制右侧 forcing 并不自动保留积分回去的 period 系数。

在u单分支上 dφ 的绝对值为du/[2sqrt(u(4−u))]，结合原 circle pole 的−1/(2σ)因子，缺省行i的 residue 为−δ_{ik}D_+/(4σ)。中央完整 lobe 两分支给两倍；这与完整角的−θ/(2σ)相容。完整方向的该 residue 仍可能相消，不能由单角非零推断方向非零。

坏率λ≥1的块确为off-diagonal，因弦相位在相应圈区间满足严格G<M_k，故若G/M_i≥1必i≠k。但 residue0只说明落在residue kernel，不能排除其中同构target子商。本文没有据此宣称实际坏模块均包含或均避开rank R target。

有限处仍须用原完整代数余项与认证归一化shift继承格；不能拿分拆forcing的各项分母代替。其它嵌入的period主项、target系数存活与误差最终非零、显示证书与真实Norm的区别均保留。本稿给同对象结构和计算入口，未闭合主猜想净量。

最终读回：§4 已明确 θ=2πa/M、gcd(a,M)=1、f(2cosθ)=0，并更新首段通过状态/链接；其余数学未改。最终正文 SHA256：fa9e41ff155a9b0458939d3c8d94e5d3b46185df04125ca50e4839bfefd2fb15。全文通过并冻结。
