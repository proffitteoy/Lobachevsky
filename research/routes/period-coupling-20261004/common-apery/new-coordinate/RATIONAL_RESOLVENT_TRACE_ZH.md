# 三次算术 trace 与有理四次 resolvent

2026-10-03。新正向构造；原已审结论冻结。本稿建立新的 integral coordinate、合法 arithmetic germ 与 genus-zero algebraic resolvent。尚不把有限代数 monodromy 的消除等同于 H 的全部解析 monodromy 消除。

## 1. 真正三次坐标

沿主稿 r²=(1−x)(1+3x)，s²=(1+x)(1−3x)，w=rs，y=(1−(1+x)s/((1−x)r))/8。

令 u=(1−x)y。它等于 (1−P)/4，其中

P=η₃⁴η₈²η₁₂⁶/(η₄⁴η₆⁶η₂₄²)。

特别 u∈x³Z[[x]]，首项 x³。在 C=Q(x,w) 上 u 是次数恰为3的映射；x 满足

(1−3u)x³+u(5−12u)x²+u(8u−1)x+u(4u−1)=0。 (1)

其三个原点 Puiseux branches 全来自所选 base cusp，并非加入其它返0 cusp 的 branches。判别式为

u²(4u−1)³Q(u)，Q(u)=576u³+48u²−148u+27。

原目标 cusp 映到 u=1/12；坏 cusps 的像包含∞、1/4、1/3。Q 的三个零是普通而非cuspidal的临界值。全 character field E=Q(x,r,s) 在Q(u)上的次数为6，不能忽略这个额外二盖。

## 2. 全阶 formal trace 算术引理

设 f(x)=Σ a_kx^k，并对每个 k 有 C d_floor(k/h)^e a_k∈O_K，其中C固定。令 x_j(u) 是(1)在原点的三根，取对应原 Taylor germs，定义

Tr₀f(u)=Σ_(j=1)³ f(x_j(u))。

则 Tr₀f∈K[[u]]，且逐阶有

C d_floor(3n/h)^e [uⁿ]Tr₀f∈O_K。 (2)

证明：(1)除以unit 1−3u后为 Z[[u]] 上首一三次多项式。Newton sums S_k=Σx_j^k 全在Z[[u]]。同时每根的u-adic valuation是1/3，所以 ord_u S_k≥ceil(k/3)。因此第n系数只用k≤3n的有限和，且分母均整除(2)。这不是对任意 analytic continuation 的 trace，而是明确定义的 arithmetic germ。

应用于已有 U4,V：

Tr₀U4 的 type ≤d_floor(3n/4)²；Tr₀V 的 type ≤d_n²。

所以 H=V−ρ√3U4 的 trace 有完整两列(1,1)的上界。其首项严格为3u，故对任何ρ均非零。这里给的是可靠上界，未把它当成已经最优的下界。

## 3. 四次 resolvent 的显式有理参数

对三根 x_j 取 r_j(0)=s_j(0)=1，并定义

g=(r/(1−x)+r/(1+3x)+r+s)/4=(3+4x−3x²+w)/(4r)，
G=Σ_j g_j。

g=1+O(x³)。在三维 quotient algebra Q(u)[x]/(1) 中，可精确计算 g_j² 的 elementary symmetric sums 与 g_j 的乘积：

S1=3−12u−4u²，
S2=−(2u−1)(72u³+4u²−18u+3)，
P=∏g_j=24u³+4u²−6u+1。

因而 G 满足

G⁴−2S1G²−8PG+S1²−4S2=0。 (3)

代入 t=(G+1)/u，(3)严格化成

u³{u(t⁴+8t²−192t+592)−4(t−2)³}=0。

再令 v=4/(t−2)，得到真正的有理参数化

u=v/D(v)，D(v)=v⁴−2v³+2v²+2v+1。 (4)

所选 arithmetic branch 对应 v=0。u(v)∈v+v²Z[[v]]，其反函数也在v+v²Z[[v]]。故将第2节的 trace germs 复合(4)，分母type不增加，且 Tr₀H(u(v))=3v+O(v²)。

另一份独立证明确认：(3)的规范化为genus0。三对opposite edges的S3 monodromy提升至W(D3)=S4；连通性排除退化S3 subgroup。vertex四次cover在u0为3-cycle，在1/4及Q三个零为transpositions，总ramification6，Riemann–Hurwitz给genus0。(4)还显式给出其Q有理性，无须只依赖属计算。

## 4. 明确的目标及坏点 pullback

- u=1/4：D−4v=(v−1)²(v²+1)
- u=1/3：D−3v=v⁴−2v³+2v²−v+1
- u=∞：D=0
- target u=1/12：D−12v=v⁴−2v³+2v²−10v+1

target的最近正实根是约0.1018750127。从v0沿正实路径到该根，原三枝中一条到达原target，另两条到达x=(-7±i√23)/18这两个非cusp点。因此在原关系G_Catalan=ρ√3L₃下，这个指定分支的trace在该点全纯。

此证明不传播到其余三个target roots。也不证明普通临界值的所有v-lifts对H都可去。

## 5. 一个新的明确低type log

原P6单位在这三个初始branches上的乘积严格为

N₀P6=(1−3u)⁸/(1−4u)⁶。

该身份由 quotient-algebra multiplication matrix determinant 精确验证。令

ℓ(u)=Σ_j logP6(x_j(u))=8log(1−3u)−6log(1−4u)。

则 ℓ=12u²+56u³+222u⁴+⋯，其unit指数式在1+u²Z[[u]]，所以

d_floor(n/2)[uⁿ]ℓ∈Z。

复合(4)保持这个type。它是合法的新 auxiliary germ，但未证明加入它后的CDT预算正。

## 6. 仍然必须解开的解析条件

有限resolvent修复的是r、s的代数sign monodromy。H仍是Legendre/Eichler型多值函数。经过普通branchpoint的两条source germs可能因不同路径相差一个非恒定齐次period；其和仍可有半整数幂。要宣布某个ordinary lift全纯，必须证明实际当地holonomic monodromy固定所取trace，而不能只检查有限S4 permutation。

此外，若map仍避开所有D(v)=0，则u∘φ_v依然是holomorphic map且u′(0)=1，原u平面的几何限制仍适用。改善有限cover不自动改善解析半径。当前工作正在逐点核这些真正的period continuation。

## 可重放证书

- derive_resolvent_param2.py：对称量、quartic、rationalparam
- check_trace_series.py / TRACE_SERIES_EXACT.json：Newton sums与前20项，all-order论证为第2节
- check_norm_log.py：P6 norm 的独立乘法矩阵determinant
- ../independent/check_cubic_resolvent.py：独立实现
- 公开核验状态索引：独立degree/S4/genus0审定

注意：当前SymPy构建在 first-degree < second-degree 的部分resultant调用中未正确恢复交换符号；规范化的norm需要使用乘法矩阵determinant或额外核base值。本文用于NormP6的最终证书采用前者；零集判别式不受该符号影响。
