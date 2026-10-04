# Native Jacobi 列的真正 odd scalar content：全阶公共因子与精确二次主常数

2026-10-04。只针对新 self-adjoint family；不改变冻结预算，不使用旧格的 Smith 结论，不做 prime / rank / determinant 扫描。结论是正面的全阶算术因子，但它不能消掉新族全部 2/3 整化费用。

## 0. 结论先行

令 α=1/6，M=2k（plus）或 M=2k−2（minus），0≤j≤M/2，m=M−2j，b=4j+1，A=m+b=M+2j+1。径向多项式为

R_(m,b)(t)=P_m^(b,−5/6)(2t−1)。

给整列乘既有的精确 2/3 分母清除量 c_(M,j)，记其全部 odd scalar content 为 C_(M,j)。此处 odd 可取 p≥5；精确整化后的 2、3 content 均为零。

对 q=p^a，p≥5，令

h_q = (q−1)/6，若 q≡1 (mod 6)；
h_q = (5q−1)/6，若 q≡5 (mod 6)，

d_q(m,A) = 1_{(m mod q)>h_q≥(A mod q)}。

则以下完全显式、包含所有 prime powers 的因子合法：

G_(M,j) = ∏_(p≥5) p^[Σ_(a≥1) d_(p^a)(m,A)] | C_(M,j)。                  (1)

所有 q>A 的 d_q 都为零，故乘积有限。每列除去 G 后仍是真整数列；真实 boundary 取余和 correction 都是整数线性，所以完整 Z、U 同时除以 ∏G²，绝非从不相关 norm 分子中挑 gcd。

更强地，对两个 sector 的全部列有精确主项

Σ_all log C_(M,j) = Σ_all log G_(M,j) + O(k^(3/2) log(k+1))
                  = C_odd k² + o(k²)，                                   (2)

C_odd = 2 − 4log2 − 3log3 + 8π/(3√3)
      = 2 + 8√3π/9 − log432
      = 0.7683727163804706230628778237787985665… 。

在既有 4Σlog 的数域 norm 预算口径下，真实 scalar-content 收益为

4C_odd = 3.073490865521882492251511295115194266…，

而不是 29.818879797456… 。因此这项提取后，原列整化 upper 附加费的剩余主常数为

24log2+12log3−4C_odd
= 40log2+24log3−8−32√3π/9
= 26.74538893193412123050500246295135182… 。                     (3)

(3) 只表示此项 scalar 提取不足以抵清全部费用；不排除 correction 自身的其他 content、低 prime block 因子或其他全局方法继续改善预算，也不宣称新 family 已输或已赢。

## 1. Bernstein 基确实保持整数 content

Jacobi 恒等式是

R_(m,b)(t)=Σ_(l=0)^m β_l t^l(t−1)^(m−l)，
β_l=binom(A,l) binom(m−5/6,m−l)。                              (4)

多项式 t^l(t−1)^(m−l) 的最低次项为 (−1)^(m−l)t^l。故这组基至 1,t,…,t^m 的整数变换矩阵三角、对角 ±1，是 GL_(m+1)(Z)；不能把一般带 binom(m,l) 的 Bernstein 归一化混进来。于是对 p≥5，

v_p(content R)=min_(0≤l≤m) v_p(β_l)。                            (5)

这些系数对所有 p≥5 都 p-integral，因为 m−5/6∈Z_p，广义 binomial 保持 Z_p。

## 2. 每个 prime-power 层的完整 carry 公式

把 q=p^a 固定，记 l₀=l mod q、m₀=m mod q、A₀=A mod q。第一项的 Legendre 层为

u_q(l)=floor(A/q)−floor(l/q)−floor((A−l)/q)
      =1_{l₀>A₀}。                                             (6)

第二项可直接写为

binom(m−5/6,m−l)= ∏_(s=l)^(m−1)(6s+1) / [6^(m−l)(m−l)!]。

6s+1 的唯一模 q 根是 h_q。故其 q 层为

w_q(l)=floor((m−1−h_q)/q)−floor((l−1−h_q)/q)−floor((m−l)/q)
      =1_{((m−l) mod q)>((m−h_q−1) mod q)}。                    (7)

u_q、w_q 都只取 0 或 1，并且对每个 l，

v_p(β_l)=Σ_(a≥1)[u_(p^a)(l)+w_(p^a)(l)]。                       (8)

这里 p≡5 (mod6) 时，奇数 a 用 h=(5q−1)/6，偶数 a 必须切换为 h=(q−1)/6；不能把 p 层阈值机械复制到全部 powers。

## 3. 单层 min 的 exact 定理及边界

对任意正整数 q 与上述 h_q（事实上任意 0≤h_q<q），

min_(0≤l≤m)[u_q(l)+w_q(l)] = d_q(m,A)。                         (9)

证明只需三种情形：

- 若 m₀≤h_q，取 l=0，u=w=0
- 若 m₀>h_q 且 A₀>h_q，取 l=h_q+1。这是合法指标，因为 h_q+1≤m₀≤m；并且 l₀≤A₀，(m−l) modq=m₀−h_q−1，故 u=w=0
- 若 m₀>h_q≥A₀，w=0 的全部 residue 恰为 h_q+1≤l₀≤m₀；这些 residue 均使 u=1。因此每个 l 至少有一项为1；l=0 又使 u=0,w=1，故 min 恰为1

于是对每列从 (8) 得

v_p(C) = min_l Σ_a(u+w) ≥ Σ_a min_l(u+w) = Σ_a d_(p^a)。         (10)

这就是全阶公共因子 (1)。本稿没有擅自交换 min 和 Σ；小 prime 的不同层最优 l 未必相容，(10) 不宣称处处等号。精确二次主项不需要这一未证断言。

原待核特殊区域为 p=6n+1、m<p、p≤A<2p。在这个区域 (9) 化为

p | content R  ⇔  m≥n+1 且 A−p≤n。

这里 p≥7、m<p、A<2p 自动保证 6m−5<p² 且 A<p²，故确实没有更高 q 层，充要性不留额外假设。整数边界应写作 A≤p+n=(7p−1)/6；这与 A<(7p+1)/6 等价。原提议中额外的 b<p 不影响该结论，但 (9) 完全不需要它；所有 residue bands 已一并覆盖。

## 4. 为何能得到全部 scalar content 的主常数

整个 family 有 m≤2k、A≤4k+1。若 p>√(12k+1)，则 (4) 中全部整数 numerator 和 denominator 的绝对值都小于 p²：普通 factorial 的最大参数≤A，径向 progression 的最大项为6m−5。故 (8) 只有 p 层，并由 (9) 严格得到

v_p(C_(M,j))=d_p(m,A)。                                        (11)

小 prime 的总贡献不可能藏着另一个 k² 主项。取 l=m，β_m=binom(A,m)，所以

v_p(C_(M,j))≤v_p binom(A,m)≤floor(log_p A)。                    (12)

最后一个不等式逐 prime-power 层至多一 carry，且 q>A 时无 carry。故对任意列及任何 p≥5，v_p(C)logp≤log(4k+1)。只有 O(√k) 个整数可能是 p≤√(12k+1) 的 prime；全部 2k+1 列的小 prime 费用满足

Σ_all Σ_(5≤p≤√(12k+1)) v_p(C)logp
=O(k^(3/2)log(k+1))=o(k²)。                                  (13)

不需任何 prime 计数精估便够。所有高 powers 与可能的层间不相容都被 (13) 严格包住。又因 G|C 且在其余 primes 上 (11) 给相等，得到 (2) 第一行。

## 5. 从径向 content 到完整物理列

angular 部分为

H_j(v,t)=(1−t)^(2j) Legendre_(2j)(v/(1−t))。

乘精确 2-power 清分母后，它在任何 odd prime 上 primitive：把齐次变量 (v,1−t) 取为 (1,1)，Legendre_(2j)(1)=1，所得值为纯2次幂，故 odd content 不可能出现。由 Gauss content 乘法，完整 P=H_j R 的 p≥5 content 恰为径向 R 的 content。

从 Z[v²,t] 代入 v=X−Y,t=XY 也不制造或取消 content：在固定总次数2d，基 t^a v^(2(d−a)) 的最低 Y 次幂项为 X^(2d−a)Y^a，系数1，相关取系数矩阵三角且对角1。这给整数单位 minor。minus 再乘 primitive 多项式 X²−Y²，同样由 Gauss 保持 content。

因此 (2) 是真正整化后原列 cP 的全部 p≥5 scalar content 主常数，不只是径向某个坐标的假性公因子。两 sector 中 m=0 的有限列 content 为1；k=1 的零 minus correction 删除不影响渐近。

## 6. 全 residue 区域的解析积分，没有 prime 扫描

对 prime p≥5，写 θ_p=1/6（p≡1 mod6）或5/6（p≡5 mod6）。因 h_p=floor(θ_pp)，且 θ_pp 的小数部分恒为1/6，

d_p(m,A)=1_{ {m/p}>θ_p≥{A/p} }。                              (14)

plus 中 m 在0,2,…,2k上，A=4k+1−m；minus 中 m在0,2,…,2k−2上，A=4k−3−m。两sector合计的 scaled m=xk 点密度为k dx，0≤x≤2。PNT in the two reduced residue classes modulo6 给每类 log-weighted prime density (k/2)dy，y=p/k。因此

C_odd = (1/2)Σ_(θ∈{1/6,5/6}) ∫_(x=0)^2 ∫_(y=0)^4
         1_{ {x/y}>θ≥{(4−x)/y} } dy dx。                     (15)

此极限不需把边界震荡藏起来：先限 y≥ε，此时只有有限条 residue 边界，指标 Riemann 可积；由 AP PNT 得弱收敛。y<ε 部分用 Chebyshev 的 Σ_(p≤εk)logp=O(εk) 给一致 O(εk²)，再 ε↓0。±1、−3 的固定平移及m步长端点不改主项。由 d=0 对 p>A，积分 y>4 的部分为零。

给 (15) 的每个 θ 贡献记为 C_θ。按

x/y=a+s，(4−x)/y=b+t，
a,b∈Z_≥0，θ<s<1，0<t<θ，

分格。由于 x≤4−x 且 s>t，只允许 b≥a+1。令 n=a+b，则该 n 的格数恰为 ceil(n/2)。反变换是

y=4/(n+s+t)，x=4(a+s)/(n+s+t)，
|∂(x,y)/∂(s,t)|=16/(n+s+t)³。

因此

C_θ=4Σ_(n≥1)ceil(n/2)
 [1/(n+θ)−1/(n+2θ)−1/(n+1)+1/(n+1+θ)]。                     (16)

这是绝对收敛的有理项级数，每项为O(n^−2)。它包括全部 (a,b) residue cells；不只包含 p 大于m或b的第一格。

## 7. 闭式求和

令 ψ 为 digamma，F(d)=2dψ(d+1)−ψ((d+1)/2)。把 (16) 的 n=2r−1 与2r 两项配对，利用 Σe_d=Σe_dd=0 消去常数和调和发散，得到

C_θ=F(θ)−F(2θ)−F(1)+F(1+θ)。                                (17)

等价的方便形式为

C_θ=2θψ(θ)−(2θ−1)ψ(θ+1/2)+γ+(2−4θ)log2+2。                 (18)

用 digamma 的反射与倍增公式，

C_(1/6)=2−(3/2)log3+(2/3)log2−π/(6√3)
       =0.5118797933320960274196071826479698664…，

C_(5/6)=17π/(6√3)−(3/2)log3−(14/3)log2
       =0.2564929230483745956432706411308287001…。

相加即 (2) 的 C_odd。这里每个 C_θ 已含 AP density 1/2 与两个 sector 的合并因子；不得再额外乘或除2。

## 8. 同时从真实 Z / U 提取，以及预算口径

记完整整数块在 boundary/internal 次序下为

Z=det [B0 Eᵀ; E D]（并包含既定行清分母），U=det(ell_k D)。

若第 i 个物理列 g_i=G_i g_i^prim，且 boundary B、g=B−P 的构造为整数线性，则 E_i=G_i E_i^prim、D_ij=G_iG_j D_ij^prim。所有既定 c_boundary、ell_k 行缩放与 diag(G_i) 对易。故精确整数恒等式为

Z=(∏_iG_i²)Z_prim，U=(∏_iG_i²)U_prim。                      (19)

对实际完整 scalar C_i 也一样。于是 ∏G_i² 真正整除 Z 和 C_kU；这与在数域 norm 上事后挑无关 gcd 完全不同。数域度为2且使用既定4Σlog upper账本时，(19) 的收益正是4ΣlogG，给 (3)。

这些 raw scalar factors 只含 p≤A≤4k+1，而此前 self-adjoint resonance 证书的目标带是 p>18k+6，所以二者的 prime 支撑不相交，可以同时提取。与其他低 prime 证书是否重复，必须另按 primitive 化后的实际 block核算，不能盲加。

## 9. 固定 proof checks

同目录 check_native_content.py 在 core3 单核运行约1秒，产出 NATIVE_CONTENT_CHECKS.json。只核三个固定 polynomial identities，完全没有 prime/rank/determinant扫描：

1. m=2,b=5：72R=7−602t+2107t²，monomial/Bernstein content同为7，p=7层d=1
2. m=6,b=1：精确径向整化量为6718464，content=7，p=7层d=1
3. m=12,b=37（合法family M=30,j=9）：content=2107，定点p=7的valuation为2；q=7与q=49的d各为1，明确验证更高prime-power层不是可略去的全阶细节

另以 exact symbolic digamma恒等式独核 (17) 在θ=1/6、5/6的闭式总和。数值仅报告闭式的高精度值，没有经验拟合主常数。
