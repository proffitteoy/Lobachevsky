# 指定 ordinary critical 路径的 Legendre monodromy 认证

2026-10-03。本文补齐 `ORDINARY_CRITICAL_TRACE_DIAGNOSTIC_ZH.md` 中唯一未闭合的路径识别环节。认证对象只是该文件指定的 unramified v-lift 及其三条 base branches，不涉及其它 lifts 的一概判断。

## 1 精确定义路径

记

D(v)=v⁴−2v³+2v²+2v+1，u(v)=v/D(v)，

f(x,u)=(1−3u)x³+u(5−12u)x²+u(8u−1)x+u(4u−1)，

λ(x)=16x³/[(1−x)³(1+3x)]。

b 是多项式

p(v)=3v⁶−16v⁵+41v⁴−56v³+49v²−40v+27

在证书所列有理中心、半径10⁻⁵⁰圆盘内的唯一根。其近似值为

b=−0.1845940103336521157357−0.927597796315115608986i。

取路径 v=t b，0<t≤1。恒等式

D(v)³ Q(u(v))=(3v³−v²+v+1)² p(v)

表明 u(b) 是 Q(u)=576u³+48u²−148u+27 的上半平面根。b 为 unramified preimage；在 endpoint，branches 1 和0合并于

x_c=−3[32u(b)²+24u(b)−7]/19。

branches 的编号由 t=10⁻⁶ 的 x 根虚部升序确定，所有初始 r,s 取1附近分支。其初始 τ_λ=6τ 的 log branches 相对 principal elliptic ratio 的 matrices 分别为 I,T⁻¹,T，其中

T=[[1,2],[0,1]]，B=[[1,0],[2,1]]。

## 2 数值提议的 cut 表

下面数字仅用于阅读定位。严格证明使用下一节的有理 polygon，而不以这些小数或更多浮点步数作为证书。原路径数值检测得到8次 cut crossing：

| branch | t 近似 | λ 近似 | 方向 | d Im λ/dt 近似 |
|---|---:|---:|---|---:|
| 0 | .213675950867 | 19.325091457 | 下→上，λ>1 | +257.2550 |
| 2 | .283572677075 | 1.314566446 | 下→上，λ>1 | +2.7058 |
| 1 | .325679940903 | 4.100580167 | 下→上，λ>1 | +29.5217 |
| 0 | .396942008731 | −98.748111116 | 上→下，λ<0 | −2023.2950 |
| 0 | .547441004971 | 78.152619917 | 下→上，λ>1 | +1555.3066 |
| 0 | .723203452308 | −10.037687544 | 上→下，λ<0 | −176.9811 |
| 1 | .723203452308 | −1.244408382 | 上→下，λ<0 | −9.6584 |
| 0 | .908282520759 | 1.878402296 | 下→上，λ>1 | +17.7965 |

最小数值横截 margin 为2.7058，cut 端点的最小距离为0.3145。这些不是接近切触的 crossings。

## 3 有理数 Rouché 与 polygon 证书

`certify_lambda_path.py` 有两个明确分离的模式：

- `--generate`：mpmath/numpy 只提议有理圆盘、节点和半径，写入 `LAMBDA_PATH_CERTIFICATE_DATA.json`
- 无参数：只用 Python `Fraction` 做全部证明性比较；不积分任何 ODE，不调用浮点求根器

已通过 exact verifier 的1624个 t 区间覆盖 [10⁻⁶,1−10⁻⁶]。每个节点对每条 branch 有半径10⁻³⁰的 root disk，每个区间有一个更大的 tube disk。以下是证书使用的两个基本引理。

**根管引理。** 清除分母后令

P(x,v)=D(v)² f(x,u(v))=Σ A_i(v)x^i，

(A₀,A₁,A₂,A₃)=(v(4v−D),v(8v−D),v(5D−12v),D(D−3v))。

在有理中心 (c,v₀) 写精确二变量 Taylor 展开

P(c+z,v₀+h)=Σ h_{ij} z^i h^j。

若对参数半径δ与根半径r有

Σ_{i≠k}|h_{i0}|r^i + Σ_{j≥1,i}|h_{ij}|r^iδ^j < |h_{k0}|r^k，

则对整个参数圆盘，根圆盘恒含 k 个根（重数计）。代码的复数上界为 |Re|+|Im|、下界为 max(|Re|,|Im|)，故全部比较为有理数充分条件。

对每个节点和每个区间使用 k=1；节点小圆盘被相邻 tube disks 严格包含，故 labels 连续一致。全部 tube disks 排除 x=0,±1,±1/3。因此 lifted algebraic path 与连接有理节点的 polygon 在该五点的补空间同伦。λ 的0、1、∞的有限原像正是这五点，同伦可推到 λ-plane。

**polygon cut 引理。** 每条直线段写 x=a+s(b−a)，0≤s≤1。设 N=16x³、E=(1−x)³(1+3x)，则

Im λ = Im[N conjugate(E)]/|E|²。

分子是次数≤7的实有理系数多项式。全同号 Bernstein coefficients 证明无零点；导数的 Bernstein coefficients 全同号且端点异号，证明恰有一个横截零点。再对 Re[N conjugate(E)] 与 Re[N conjugate(E)]−|E|² 做相同 sign bounds，即严格决定 λ<0、λ>1 或0<λ<1。不明确的区间用有理二分细分。证书记录所有8个真正 cut crossings；0<λ<1的穿越不贡献 monodromy。

**两端处理。** 在0<t≤10⁻⁶，先用半径1/50的 x-circle 与 cubic Rouché 包住全部三根，再从 f 得到 x³/u 的统一误差界。它推出 λ/(16tb) 的相对误差严格小于 −Im(b)/|b|，所以所有初始 λ paths 都在下半平面。根的三个 elementary sectors 确定初始 I,T⁻¹,T。

最后 [1−10⁻⁶,1] 用以有理近似 x_c 为中心、半径1/100的 k=2 root disk。这一 disk 排除全部五个 punctures，并同时含 branches 1、0。两条剩余尾部可在其中变形为直线到共同 endpoint。另用 b 的小圆盘误差界，证明真正 x_c 在有理近似的10⁻³⁰圆盘内，且该微小圆盘的 λ-image 严格位于上半平面，因此共同 endpoint 的最后短接不增加 cut word。

这证明同伦矩阵；不声称原 analytic path 的每个瞬间 crossing location 已做 interval isolation。矩阵认证不需要更强的瞬时结论。

验证结果为 PASS：所有根管的 Rouché 左右比值≤161257/200000<1，全部 tube disks 距五个 punctures 的下界≥8051/10⁶。单核完整检查约218秒。

## 4 矩阵与 period multiplier

用参数 m 的完全椭圆积分记

F₀(λ)=2 K(λ)/π，τ₀(λ)=i K(1−λ)/K(λ)。

边界连接公式给出：

- λ<0，上侧到下侧的 principal ratio transition 是 T；F₀ 不变
- λ>1，上侧到下侧的 transition 是 B；F₀ 上侧值=(2τ₀下侧+1)F₀下侧

反方向取逆。相关 standard connection formulas 可见 [NIST DLMF 19.7.3](https://dlmf.nist.gov/19.7.E3)；注意 DLMF 用 modulus k，本文 λ=k²。这里保留 F multiplier，因此不会丢失 SL₂ 的中心符号。

依证书 cut word，末端的三条 branch matrices 为

M₀=B⁻¹ T B⁻¹ T B⁻¹=[[5,−4],[−6,5]]，

M₁=T⁻¹ B⁻¹ T=[[5,8],[−2,−3]]，

M₂=T B⁻¹=[[-3,2],[-2,1]]。

于是

M₁ M₀⁻¹=[[73,60],[-28,−23]]=−[[-73,−60],[28,23]]。

由 τ_λ=6τ 得

τ₁=γτ₀，γ=[[-73,−10],[168,23]]，

F₁=−(168τ₀+23)F₀。

这正是此前 ODE 数值识别的 γ 及其 character multiplier，现在由 cut homotopy 决定。

## 5 对 trace 的严格结论

结合已精确核验的 cyclotomic cocycles，在 G=ρ√3L 的假设下，指定 pair 的 H4 continuation difference 是

ΔH4=iπ²F[1+28ρ/3+(6+64ρ)τ]。

ρ>0 与 Im τ>0 保证它为非零 homogeneous solution。此前 exact jet obstruction 证明没有任何非零 Legendre homogeneous solution 可以在这个普通 double-root pair 上下降。因此指定 unramified b 上的真实三枝 trace 不全纯。genus0 algebraic resolvent 只解除了 algebraic sign permutation，未消掉这项 period monodromy。

D0=U4−U2 单参数补偿同时清零两个 affine coefficients 的唯一形式解是 ρ=3/4；实际 ρ<3/4 的 elementary bounds 已在原稿给出。因此这一 repair 也不能去掉本处障碍。

结论只排除此指定 trace/repair 构造的自动 ordinary-critical 消除，不排除其它新 functions、其它 symmetrization 或 Milnor 目标。

## 6 文件与重跑

- `LAMBDA_CUT_WORD_NUMERICAL.json`：原路径的数值 cut 位置与 margins
- `LAMBDA_PATH_CERTIFICATE_DATA.json`：全部有理候选 disks 与节点
- `certify_lambda_path.py`：独立 exact verifier，运行 `python certify_lambda_path.py`
- `LAMBDA_PATH_CERTIFIED.json`、`LAMBDA_PATH_CERTIFIED_OUTPUT.txt`：验证结果及严格 word
- `certify_critical_cocycle.py`：该 γ 的 exact cyclotomic boundary constants
- `prove_critical_jet_obstruction.py`：普通双根 descent 的 exact jet obstruction
