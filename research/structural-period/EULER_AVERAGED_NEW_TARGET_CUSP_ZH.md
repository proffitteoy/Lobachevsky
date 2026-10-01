# 同period二倍oldform平均：一条实际新增target闭路与完整成本

2026-10-01。已通过独立审读，见EULER_AVERAGED_NEW_TARGET_CUSP_REVIEW_ZH.md。不依赖另外的rank6接口作为前提。下面给直接full-period证明；不声称CDT净量已获胜。

## 0. 构造与确切结论

canonical非零primitive方向c，原G_c、η_c、H=θ₃(τ)²如前。明确双nome规范：G中q=exp(2πiτ)，theta的r=exp(πiτ)，所以q=r²；与已审EISENSTEIN_INPUT及d_floor(n/2)²规范一致。定义

G_av(τ)=[G_c(τ)+G_c(2τ)]/2，f_av=H G_av，
Y_av=T_βT_(1−β) f_av，0<β<1，N=2M。解析monodromy结论适用于全部此实参数；下述Taylor域及有限处算术结论另外限定β∈Q。

只假设原单一η_c=0。对实际monodromy A=origin、B=target，

A、B^N、C=B A B^N A⁻¹ B⁻¹

均严格固定Y_av，而且三个对应cusps均可填。C不在旧群⟨A,B^N⟩，给一个真正新增target cusp；不是只得到高log必要条件。

原η保持，函数非零，首q频m₀保持，实际Taylor域仍是原K=Q(ζ_M)。这是两个非零oldform的平均，不是把原函数单独改成G_c(2τ)的纯pullback。

## 1. 原G在所有target型cusps无pole

G_c=Σ_{m≥1}α_c(m)q^m/[m²(1+q^m)]。在既约a/d且d为奇数的cusp，q相位的阶是奇数，不能等于−1，所以Mellin的1/ε共振pole不存在。

Γ(2)的全部target(τ=0)返回cusps都具有奇分母。完整Eisenstein/Bol变换给G在这些cusps的精确形式为

常数+ε[常数+收敛finite-cusp级数]，

而不是只有O(ε)估计。乘H的weight1因子后，所有f返回分支在target至多一个log，加非负Puiseux；没有log²，也无负幂。G_c(2τ)仍在奇分母cusp约化到奇分母，所以平均对象具有同一性质。

## 2. 2/3 cusp的critical常数被平均精确消去

在τ=2/3+ε，逐模3分组或直接用有限Li₂ Fourier恒等式给

G_x(2/3+ε)=η_x+π²R(x)+ε(完整cusp级数)，
R(x)=B₂({x−1/3})−B₂({x+1/3})。

在1/3处同一critical项反号。G_c(2τ)采样4/3+2ε，而G本身具有τ周期1，故4/3可约为1/3；此处没有假设H也有τ周期1。因此G_c(2τ)在τ=2/3的常数为η_c−π²R_c，而G_c本身为η_c+π²R_c。平均的完整常数恰为η_c，无新period关系。

对0<x<1/2，
3R(x)=2x (x≤1/3)，3R(x)=2−4x (x≥1/3)。

这也给出此前seed的精确函数F(x)=−3R(x)，并有全参数恒等式

2[F(x/2)−F(1/2−x/2)]=−F(x)。

在η_c=0下，f_av的原target cusp与2/3 cusp都经有限覆盖全纯。下面仍须证明Euler后这一具体返回合法，不能一般地继承旧填点。

## 3. 一次BA返回的直接Euler继承引理

取f_av的完整实际monodromy空间V，基行F，指定列v，A₀v=v。由§1，所有target分支至多log¹，且其log coefficient是Legendre target全纯解的倍数。记其δ⁰logδ行为b，则

bA₁=b，bv=0（后一式仅用η_c=0）。

原点所有分支是非负Puiseux加至多log²，所以以下open Euler积分及origin闭周期收缩均合法。置z=e(β)，

C_β=(zA₀−I)/(z−1)。

第一次完整period-row精确为

P_β=(T_βF C_β, z/(z−1)·Δ₁T_βF)。              (3.1)

第一块直接缩Pochhammer圈；第二块从已审full B₁公式推出，先在zA₀−I可逆时证明，再由β解析性延到全部0<β<1。

互补第二次后，target δlogδ行除去非零g=sin(πβ)/π，恰为

((-bC_β,b)·(B₀−zI)/(1−z),0)。                (3.2)

局部证明：双Euler将logδ的leading nonfinite项精确变成−gδlogδ；第一次target的fractional跳跃在互补第二次产生相反补项，给(3.2)。global analytic remainder不产生target log。

令s=2−z−z⁻¹，w₀=A₀⁻¹A₁⁻¹v。实际full四块向量D₀⁻¹D₁⁻¹(v,0,0,0)的前两块是

a=(1−s)v+s w₀，b_block=s A₁⁻¹v。

直接代入(3.2)，用A₀v=v、bA₁=b、bv=0，得到新返回的target log行

−g·b A₀⁻¹A₁⁻¹v。                             (3.3)

所以该特定Euler返回的log消失，恰由原返回的log消失保证。这是BA这一个具体接口的精确恒等式，不推广成任意mixed word保填点。

按已审period矩阵的反变SL₂约定，A₀⁻¹A₁⁻¹v所对应的target cusp是2/3；§2已经把该行严格消去。

## 4. 没有遗漏其它target log或pole

原target monodromy的非finite部分只有一条Legendre log链。第一次Euler中，target不变且全纯的输入K列是真实零period；其余fractional局部指数移1−β。第二次同样消掉target 1-eigen的全纯K列。

具体局部Jordan表如下（写实际period商中的上界，故允许整块为零）：

- 原J₂(1) → J₁(z⁻¹) → 至多J₂(1)。
- 原J₁(ρ)，ρ≠1,z → J₁(z⁻¹ρ) → J₁(ρ)。
- 共振ρ=z：原J₁(z) → 至多J₂(1) → J₂(z)除去零K-eigenline，即至多J₁(z)。
- 原J₁(1)的全纯K列在第一次即为真实零period。

这里每次target不变的scalar germ由非负局部指数及单值性推出全纯，故所除K列确是真实零period，而非仅形式quotient。Euler局部端点展开把非整数指数分别移1−β、β；在共振时取连续极限，仍没有负幂。固定远端周期analytic。因此最后非整数部分仍为N次根且半单；唯一可能的unipotent Jordan2是homogeneous rank4模块的target log块。中间β共振的全纯K列在下一步减少一阶，不产生隐藏最终log。

因此(3.3)为0确使整个B^N作用固定该实际返回分支，而不只是最高项变小。再共轭即得C=B A B^N A⁻¹B⁻¹固定Y_av，并且相应cusp可填。

## 5. 非零、level、Taylor域与分母

η(G_c(2τ))=η_c，所以平均精确保period。若原首q频为m₀，G_av首项仍在m₀且系数为原来1/2，故非零。

无条件distribution恒等式

G_w(2τ)=2Σ_{z²=w}G_z(τ)

把平均展开在2M级roots上；primitive-2M部分非零，因此有效target阶为N=2M（至少安全宽度N总成立）。这不改变实际Taylor域：原表达G_c(q²)只用原K的系数，故Y_av仍在K[[t]]，并非必须扩大到Q(ζ_(2M))。

整体乘2即可保持原整数/固定S系数规范。旧d_floor(n/2)²证书仍有效；首频m₀不变，所有充分大odd good prime的首个p²项仍为unit multiplier，所以good-prime率1/m₀未改善。Euler参数分母素数的额外成本与旧已审公式完全相同。

## 6. 真正新增群、曲面和容量范围

旧群H₀=⟨A,B^N⟩的core是一个N长B圈与base A-loop。加入C后，core为两个N长B圈、base A-loop及连接两圈的A桥；N≥6时无A或AB其它闭cycle。因此新群自由rank3，三个cusps（一个origin、两个target）、一个funnel、genus0；指数仍无限。C确不在H₀。

填三个已核cusps后为disk。旧填后disk自然映到新disk，并遗漏新增target cusp点，故不是automorphism；局部x坐标在base origin同为simple，Schwarz lemma给新conformal radius严格大于同N旧模板。

但这具体面只有一个t=0点，两个t=1/16点的阶都为N。因此1−16t仍有全局N次根w，取base w=1时它仍省去其它N次单位根相位。已审受限two-puncture上界仍适用，半径≤25π/32<e。严格增容不等于跨过CDT预算。

β=1/2整数binomial²规范还要同步t↦16t，当前已认证有限处单位disk配合的archimedean半径至多25π/512<1；不能把这次新闭路宣传为完整adelic净量获胜。更大的可填群或其它有限处证明仍是后续问题。
