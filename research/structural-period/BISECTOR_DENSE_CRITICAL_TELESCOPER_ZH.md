# 临界 dense-pole 族：有边界证书的五阶递推与完整实 period gauge

状态：已独立审读通过。这里只建立实际 Fourier / harmonic remainder 的递推证书；没有宣称特殊化后的 Casoratian 非零、full remainder 的 gcd 界或原无限定理完成。前置为已审 BISECTOR_DENSE_POLE_SCALAR_FILTER_ZH.md；原 ν 权重不变。

## 1. 精确族与 primary 文献边界

固定 N≥1，令

K_N=(4N)!/(N!)⁴，
R_N(t)=K_N (t−N)_N²(t+4N+1)_N²/(t)_(4N+1)，
r_N(t)=R_N(t)/K_N。

留数 a_(N,j)=(-1)^j binom(4N,j)binom(N+j,N)²binom(5N−j,N)²，j=0,…,4N；本稿先不除整数 content，避免把 g_(N+i)/g_N 藏入递推。使用 rising factorial 约定 (x)_0=1。

A_N(z)=Σa_(N,j)z^j 精确等于

binom(5N,N)² · _5F4(−4N,−4N,−4N,N+1,N+1;−5N,−5N,1,1;z)。

这是有限和 j≤4N；负整数 denominator 参数的通常无限级数定义不能越过终止点解释。相邻系数比直接证明该式。

Primary 对照：Branquinho–Díaz–Foulquié-Moreno–Mañas–Wolfs, arXiv:2407.15001v1，§1.4.2 式(17)、§3.2.2 Proposition3.10 / Corollary3.12，https://arxiv.org/html/2407.15001v1 。形式上可取四个 index 都为 N，β=0，α=(-5N−1,-5N−1,0,0)，得到相同参数。但其正权/AT 假设 α_i>−1、不同 α_i 的差不是整数均失效：两个 exponent 极负且重复。因此这里只承认有限超几何表示，不能导入其正权 normality、Casoratian 或数论结论。下面递推完全由有理恒等式独立证明。

## 2. 61×62 的整数多项式证书

两个精确商式：

r_N(t+1)/r_N(t)=t³(t+5N+1)²/[(t−N)²(t+4N+1)³]，
r_(N+i)(t)/r_N(t)=(t−N−i)_i²(t+5N+1)_(5i)²/(t+4N+1)_(4i)³。

设 D(t)=(t+4N+1)_20³，W(t)=Σ_(k=0)^55 w_k t^k，并定义

F_i(t)=(t−N−i)_i²(t+5N+1)_(5i)²(t+4N+1+4i)_(20−4i)³，0≤i≤5。

每个 F_i 的次数恰为60。求未知 c_0,…,c_5,w_0,…,w_55 满足恒等式

Σ_i c_i F_i(t)
= z t³(t+5N+1)²W(t+1) − (t−N−1)²(t+4N+20)³W(t)。 (T)

逐项比较 t^0,…,t^60 给出61个齐次方程、62个未知，系数都在 Z[N,z]。右边 W 的每一列次数≤60。把 W 列放在前56列，−F_i 放在最后6列，即为矩阵 M(N,z)。

附带的独立精确整数脚本 check_dense_telescoper_rank.py 在 N=23,z=2、F_1009 上证明 rank M=61；其唯一 kernel 向量最后六坐标（令最后坐标1）为

(258,806,894,237,252,1)。

这不是从有限数据猜递推：单个有限域非零 minor 是 Z[N,z] 中对应 minor 非零的证书。一般 kernel 因而一维。令 v_j=(-1)^j det M_[delete column j]，得到一个明确的整数多项式 kernel。可将全部62项的共同 Z[N,z] primitive gcd 除掉，获得本原证书；每项总 N 次数≤3660、z 次数≤56。此界粗但完全显式。原先未除 gcd 的 endpoints c_0,c_5 都不是零多项式，由上述 specialization 保证。

令

g_N(t)=(t−N−1)²W(t)/(t+4N+1)_19³，S_N(t)=r_N(t)g_N(t)。

(T) 除以 D(t) 并乘 r_N(t) 恰给出

Σ_i c_i r_(N+i)(t)=zS_N(t+1)−S_N(t)。 (Tel)

没有 creative-telescoping 软件输出未验证的边界项。

对任一固定 z≠0,1（包括全部原 primitive roots），本原证书特殊化后不可能所有 c_i(N,z) 都成为零多项式。如果全零，(Tel) 会给非零有理函数 S(t) 满足 zS(t+1)=S(t)，与 t→∞ 的 leading coefficient 比较矛盾；故 W 也必须全零。若 z 为代数数，这将使其最小多项式整除全部本原坐标，矛盾。因而得到宽度至多5的非平凡特殊化递推；允许 endpoints 特殊化消失，不能宣称每个 M 的最小阶数都恰为5。剩余非零 leading coefficient 作为 N 的多项式只有有限多个异常整数 N。

## 3. 真正同一 homogeneous recurrence 的三个对象

取 |z|=1,z≠1。定义绝对收敛的

E_N(z)=−Σ_(k≥1) z^k R_N′(k)，
Q_N(z)=Σ_(j=0)^(4N) a_(N,j) z^(−j)，
T_N(z)=Σ_j a_(N,j)z^(−j)Σ_(k=1)^j z^k/k²。

逐 pole 求和给 E_N=Q_N Li₂(z)−T_N。注意 Q 是负幂 Laurent 多项式，不能换成 A_N 而漏掉相位。

(Tel) 对 t 微分。S_N(t)=O(t^−1)，S_N′(t)=O(t^−2)：因为 deg W≤55，所以 g_N=O(1)。又 R_N 在 t=1 是 double zero，g_N 在 t=1 无 pole，因此 S_N′(1)=0。故带权求和严格 telescopes：

Σ_(k≥1) z^k[zS_N′(k+1)−S_N′(k)]=−zS_N′(1)=0。

所以 Σ_i c_i E_(N+i)/K_(N+i)=0，无额外 forcing term。

Q 也满足同一递推。可将 (Tel) 乘 z^t=e^(t Log z)，对全部有限 poles 取 residue 总和。S 的 poles 只在整数上；t↦t+1 将 pole 全集双射平移，z 因子恰抵消相位，所以右侧 residue 总和为0。左侧 r_(N+i) 只有 simple poles，其 residue 总和为 Q_(N+i)/K_(N+i)。此论证允许 S 有高阶 poles，不能只截取 S 的 simple-pole coefficients。固定任一 Log z 都给同一整数处 z^t 值。

最后 E=Q Li₂−T 保证 T 也满足同一 homogeneous recurrence，原 Li₂ 的值与 N 无关。

回到整数归一化 R_N，清除 factorial ratios 可取

C_i(N,z)=c_i(N,z)(N+1)_i⁴(4N+1+4i)_(20−4i) ∈Z[N,z]。

因为 K_N/K_(N+i)=(N+1)_i⁴/(4N+1)_(4i)，故同时有

Σ_i C_i E_(N+i)=Σ_i C_i Q_(N+i)=Σ_i C_i T_(N+i)=0。 (Rec)

每个 C_i 的 N 次数≤3680，固定 M、每个 embedding 下 coefficient 是 O_M(N^3680)，但这不是迭代的 Casoratian denominator 界。

## 4. 实 period gauge：每一个 N 都保留原方向

由 a_j=a_(4N−j)，有

A_N(z)=z^(2N)H_N(z+z^−1)，Q_N(z)=z^(−2N)H_N(z+z^−1)。

定义 E_N^g=z^(2N)E_N、T_N^g=z^(2N)T_N。于是

E_N^g=H_N(X)Li₂(z)−T_N^g，X=z+z^−1。

在 z=e^(iθ) 上，H_N(X) 是实且严格正（前置 Euler real-root 定理）。因此

Im E_N^g(e^(iθ))/sinθ=H_N(2cosθ) Ξ(θ)+D_N(2cosθ)，

其中完整余项的显式 polynomial 为

D_N(X)=−Σ_(j=0)^(4N) a_(N,j) Σ_(k=1)^j U_[2N−j+k](X)/k²，

这里 U_[m](2cosθ)=sin(mθ)/sinθ，U_[0]=0，U_[−m]=−U_[m]，m>0 时 U_[m](X)=ChebyshevU_(m−1)(X/2)∈Z[X]。

所有出现的 m 在 −2N+1,…,2N 内，故 deg D_N≤2N−1，并且 L_(4N)²D_N∈Z[X]。这是完整 harmonic tail；没有删掉半个 Fourier branch。

对原任意有理 q，先清固定 rational denominator 后，用原 ν_a 得

Σ_a q_aν_a [Im E_N^g(ζ^a)/sinθ_a]/H_N(X_a)
=Ξ_q+Σ_a q_aν_a D_N(X_a)/H_N(X_a)。

整个式子对所有 N 成立，不再要求4N≡0 mod2M。它不把原 q 偷换成新的代数方向，也无 cosine/π² term。若选旧实相位 subsequence，则 gauge 因子为1，正好回到前置对象。

(Rec) 的 gauged 形式是 Σ_i C_i(N,z)z^(−2i)Y_(N+i)^g=0，Y=E,Q,T。不能未经证明将这些 coefficients 视为实数。合法的处理是在 Q(ζ)/K 的二次扩张上建立至多5维 companion state，再 restriction of scalars 成为至多10维 K-state。使用同一个归一化 K-linear projection ℓ(x)=(x−conj(x))/(ζ^a−ζ^(−a))，而非未归一化 Im(x)。令 δ=ζ^a−ζ^(−a)，则 H_N(X_a)=ℓ(δ Q_N^g/2)，D_N(X_a)=ℓ(−T_N^g)；δ/2 与−1都是与 N 无关的常数，故这两个输入仍满足同一个 complex recurrence。于是对同一 state system 和同一 output functional 作有限维消元，得到 H_N(X_a) 与完整 D_N(X_a) 的共同 K(N)-系数 scalar recurrence，宽度至多10，排除有限个 leading singular N。也可以保留显式10维 state，完全不需宣称最小阶数或同一实五阶递推。

## 5. 临界 primitive content 的精确 rate 与尚缺项

前置 all-prime content 定理在 L=4N 给出

lim log g_N/N = 2 Σ_(k≥0)[1/(k+2/3)−1/(k+3/4)+1/(k+5/6)−1/(k+1)]
= π−4π/√3−2log2+6log3 =1.09177456754…。

推导：条件 {4y}+2{y}≥2 在 y mod1 上恰为 [2/3,3/4)∪[5/6,1)，临界 endpoints 不影响 rate；PNT 与前置小素数 o(N) 界给级数。标准 digamma 差值或等价的 cotangent/根单位有限 Fourier 求和化成显示常数。

因此 bar H_N(2)=(4N)!/[(N!)⁴g_N] 的 log rate 为 log256−上述常数=4.45340287694…；每个 cyclotomic X_a<2 上 bar H_N(X_a)≥bar H_N(2)。这是真实 scalar resultant 的下界，不是 full remainder 的 denominator 下界，因为实际分母还须除与完整 D_N 的 gcd。

递推证书现已把 H 与完整余项放入同一系统，且每个 boundary 均已交代；但还没有证明这两个具体解生成非零且算术可控的 Casoratian，也没有为 resultants 的新素数给出足够 cancellation 或 surviving-denominator 定理。因此它是可用于下一步 exact arithmetic 的基础，不能代替原全参数 norm 负量证明。

## 阅读导航

[独立审读与准确范围](BISECTOR_DENSE_CRITICAL_TELESCOPER_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。
