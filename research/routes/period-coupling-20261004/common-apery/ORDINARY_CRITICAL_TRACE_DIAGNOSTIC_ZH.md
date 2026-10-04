# Ordinary critical value 的真实 period-trace 检查

更新（2026-10-03）：下文第3节所保留的历史路径认证缺口现已由 `LAMBDA_PATH_CERTIFICATION_ZH.md` 与 exact Fraction Rouché/Bernstein 证书闭合；指定路径的 γ、SL₂ multiplier 与对应 trace obstruction 均已认证。下文数值试验仍仅作历史诊断。

2026-10-03。结果分成两层：指定 continuation path 的矩阵识别是高精度数值证据；所识别矩阵的 cocycle、D0 补偿障碍，以及非零 period 不可能下降的 jet lemma 都是 exact 证明。没有把数值路径识别标成已认证 homotopy theorem。

## 1. 检查的具体点与路径

取

κ=0.2682613540617988766+0.0604834149311320292i，

即 Q(u)=576u³+48u²−148u+27 的上半平面根。在 u=v/D(v) 的 genus0 sphere，选该值的最近 unramified preimage

b=−0.1845940103336521157−0.9275977963151156090i。

沿 v=t b，从 t=10⁻⁶ 到1−10⁻⁸，追踪最初三条 x~ζ₃^j u^{1/3} branches，所有 r,s 初始选≈+1。积分 U4、V 的共同二阶 inhomogeneous ODE；再把 coalescing pair 投影到完全相同的 ordinary point

x_c=−0.2564307847462104717−0.3931618700148036678i。

同时积分 F 与 τF 以重建 Schwarz parameter，而不是从最终 x 值猜 path。

## 2. 数值诊断

第一轮：45位运算、22阶 Taylor stepping、相对步长0.10、290步。

refinement：55位运算、26阶 Taylor stepping、相对步长0.08、322步。投到相同 x_c 后，r/s branch mismatch <5×10⁻³¹。

得到

ΔU4≈−18.2774831838267−24.7050398691044i，
ΔV≈5.80975983453266+12.7134821919824i，
ΔU4′≈0.527612353466114+32.4029650650022i，
ΔV′≈7.84986032896986−15.6165517910174i。

实际 G/L≈1.17235730884473，而

ΔV/ΔU4≈−0.445015327239−0.0940698876803i，
ΔV′/ΔU4′≈−0.477876894049−0.250038663605i。

因此用实际 G/L 作 H4 的系数时，数值差显著非零：

ΔH4≈27.2375008323785+41.6766162478274i，
ΔH4′≈7.23131013014709−53.6044047132132i。

这些数字只用作 continuation 诊断，不能替代 Q-linear independence 的证明。

## 3. 数值识别的具体 Γ 矩阵

两支 Schwarz parameters 为

τ₁≈−0.435851241259119+0.0107625174335807i，
τ₂≈−0.136504808867315+0.00324272911640865i。

识别到

γ=[[-73,−10],[168,23]]，τ₁=γτ₂，

误差约3.2×10⁻²⁸，F₁/[ (168τ₂+23)F₂ ]≈−1，吻合 χ₋₄(23)=χ₋₃(23)=−1。

γ∈Γ₀(24) 且 χ₁₂(23)=+1，符合两个 algebraic branches 在同一 r,s point 相遇。把它确认为这条指定路径的真实 homotopy class 尚需 certified continuation 或独立 topological word；当前没有完成这个最后认证。

## 4. 该 γ 的 cocycles：全部 exact

记 gχ(a/c)=Lχ(2)/2+iπ²βχ(a/c)。有限 cyclotomic field sums 严格给出

β₃(6/23)=28√3/207，β₄(16/23)=−1/23，
β₃(11/42)=8√3/63，β₄(39/56)=−1/28，
β₃(3/23)=−4√3/207，β₃(11/84)=−√3/63。

`certify_critical_cocycle.py` 对这六项做 exact polynomial reduction，没有使用 PSLQ 作为证明。

设 j=168τ+23，则

j g₃(4γτ)+g₃(4τ)
 =12L+84Lτ+i√3π²(28/9+64τ/3)，

j g₄(3γτ)+g₄(3τ)
 =12G+84Gτ−iπ²(1+6τ)，

j g₃(2γτ)+g₃(2τ)
 =12L+84Lτ−i√3π²(4/9+8τ/3)。

证明与前面的 character cocycle 相同：weight−1 Eichler transform 是次数≤1的多项式，用绝对收敛边界值确定两系数。

在 G=ρ√3L 假设下，F(γτ)=−jF，故

H4(γτ)−H4(τ)
 =iπ²F(τ)[1+28ρ/3+(6+64ρ)τ]。

ρ>0、τ∈H 时方括号不可能为0。这个完整 homogeneous period 差是 exact nonzero function。

## 5. D0 单参数修复的 exact 障碍

D0=U4−U2 的变换为

D0(γτ)−D0(τ)=−i√3π²F(32/9+24τ)。

所以 H4+μD0 要使上述 γ monodromy 的两个 affine coefficients 同时为0，唯一形式解是

ρ=3/4，μ=3√3/4。

实际 ρ<3/4 有极短的初等证明：

G<1−1/9+1/25=209/225，
L>(1−1/4)+(1/16−1/25)=309/400，
√3>5/3。

因此 ρ<50160/69525<3/4。

若先令 τ coefficient 为0，剩余就是

iπ²F(3−4ρ)/27，

严格非零。因此对于此 γ，D0 无法完成 period-free repair。结论仍只涉及这个确定矩阵；其与指定 geometric loop 的对应须按第3节认证。

## 6. 一个 exact jet lemma：非零 Legendre period 不能在 ordinary pair 上下降

设 f(x,u)=0 是 cubic coordinate equation，在 Q(u)=0 的 ordinary critical point 有 f_x=0，f_u f_xx≠0。对应

x_c=−3(32u²+24u−7)/19。

若非零齐次解 Δ 满足 LxΔ=0，并在两条 coalescing branches x₁(u)、x₂(u) 上相等，则 Δ 局部是 u(x) 的函数。因此

Δ′(x_c)=0，Δ'''(x_c)/Δ''(x_c)=u'''(x_c)/u''(x_c)。

由 LxΔ=0，左侧必须等于 q′/q−p。由 f=0 且 f_x=0，右侧等于

f_xxx/f_xx−3f_xu/f_u。

然而模 Q(u) 精确计算给

u'''/u''−q′/q+p
 =−(81792u²+20532u−8335)/4332。

其分子与 Q 的 gcd 为1，所有分母及 q 在三个 critical points 都非零。所以没有任何非零 Legendre homogeneous solution 能在该 ordinary pair 上下降。

这消除了“恰好 Δ′=0 也许 trace 仍好”的逃逸：一旦实际 continuation 的非零 homogeneous difference 得到认证，trace 的 ordinary-critical singularity 就是严格结论，而不只靠某个数值导数。

## 文件

- `continue_trace_periods.py`、`TRACE_PERIOD_NUMERICAL.json`：第一轮路径 continuation
- `continue_trace_periods_refined.py`、`TRACE_PERIOD_REFINED.json`：同点投影、homogeneous periods、Γ matrix 识别
- `certify_critical_cocycle.py`、`CRITICAL_COCYCLE_EXACT.json`：六项边界值和 D0 修复 exact certificate
- `prove_critical_jet_obstruction.py`、`CRITICAL_JET_PROOF_OUTPUT.txt`：最后的纯代数 lemma
