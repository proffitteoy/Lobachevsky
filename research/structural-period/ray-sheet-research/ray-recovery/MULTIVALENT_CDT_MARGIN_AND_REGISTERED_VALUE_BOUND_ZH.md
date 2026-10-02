# 当前 trace 函数包的二叶 CDT 余量与登记值避让界

2026-10-01。新的本地推导。上一份 ray 稿仍在独立审查，本稿按其冻结 SHA256 绑定输入，不修改该稿，也不把其状态写成已通过本轮审稿。本稿只评估一个具体多值 pullback 和一个明确的充分避值协议；没有原目标突破。

## 0 结论和严格范围

对当前已付费的 Q-trace 函数包，可以给出一个真正二叶、完整考虑全部登记点的 explicit rational pullback。它的 Bost–Charles energy 化为显示的一维积分，实际 contradiction margin 严格为负。

更强但有范围限制的结论是：如果要求 pullback 的像直接避开全部剩余登记奇值，那么无论映射单叶还是多叶，其导数都小于1，因此不能满足当前 CDT theorem 的 conformal-size 条件。

**这里的“登记值”是 differential system 的可能奇值，并非每一张 continuation sheet 上的实际非亚纯点。** 直接避开它们是安全构造采用的较强值域限制，此外仍须核对0和已删点原像所处的叶。第二个结论不排除经过其它 meromorphic 叶的 pullback，不排除已核准 ramification，也不排除不同函数包或更强 arithmetic content。

这一轮没有发现当前构造的正余量。若继续，必须取得真正的叶信息，而不是仅提高映射次数或重复缩放。

## 1 冻结输入和 CDT 版本

输入为

`../lobachevsky-ray-connection-germ/ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH.md`

SHA256 `2a8ef38f8c27de414a63667c62b03efe09d87550671da1864d59605904b73812`。

记 g=[K:Q]、m=g+1，α_σ=10+σ(ζ_M+ζ_M⁻¹)∈(8,12)，α_id 最大。四个增长常数满足

    16<Λ₂<Λ₁<Λ_B，且相邻比值均>3/2。

固定-prime 指数费用已经移到整数变量缩放

    Q_M=M⁸∏_{p|M}p^{⌈8/(p−1)⌉}。

原 q 选择的充分大 fixed d≥1 仍依赖 q 及全部 embeddings。定义 B_*=max(2M,13+2d)。函数包为 f₀=1 和

    f_{j+1}(z)=C_M Tr(α^j a(αQ_Mz))，0≤j<g。

它有 m 个独立 rational holonomic germs；共同 denominator array 的首行为0，其余行为两个 B_* 和2d个2。因此

    τ=(1−m⁻²)(2B_*+4d)。                            (1.1)

d、Q_M、α 的成本均未省略。

本轮重新读取作者当前220页 PDF 的 [CDT Theorem 2.5.1、公式2.5.4及Lemma 2.11.7](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf)。采用的 energy 精确是

    E(φ)=∫∫_{T²}log|φ(z)−φ(w)| dμ(z)dμ(w)，          (1.2)

Haar measure 归一化为1，前面没有额外的2。已知 holonomic 时，theorem 仍要求 |φ′(0)|>e^τ。要与 m 个独立函数矛盾，需要

    Margin(φ):=m(log|φ′(0)|−τ)−E(φ)>0。             (1.3)

共同 meromorphic pullback 条件要求每一个函数在整个开单位圆盘上成立，不能只查其中一个或只查原点附近。

## 2 全部已归一化登记点

令

    S_full={1/(Q_Mα_σΛ): σ:K→R，Λ∈{Λ_B,Λ₁,Λ₂,16}}。

这些4g个正实点彼此不同。仅从原指定关系 Ξ_id=0 可无条件于其它 periods 删除的点为

    s_*=1/(Q_Mα_idΛ_B)。

定义 S=S_full∖{s_*}，R=min S。具体地，g≥2 时

    R=1/(Q_Mα_secondΛ_B)，

其中 α_second 为第二大共轭；g=1 时 R=1/(Q_Mα_idΛ₁)。这里没有擅自删去其它 embeddings 的 B 点。

S 只登记足以保证 continuation 的全部可能坏值。某个点可能在所选解或某张叶上全纯／亚纯；后文的避值定理不把这个可能性否定。

一个马上可用的尺度界是

    R≤1/(16Q_Mα_id)<1/(128Q_M)。                    (2.1)

因为右边对应的16点总留在 S 中。

## 3 一个完整的真正二叶候选

使用 CDT 的基本二叶 rational map

    F(u)=1−((1−u)/(1+u))⁴=8u(1+u²)/(1+u)⁴。

对 v>1，F(u)=v 在单位圆盘内的两个 preimages 对应

    w=(v−1)^{1/4}e^{±iπ/4}，u=(1−w)/(1+w)。

它们的共同模是

    β(v)=sqrt[(1+t²−√2 t)/(1+t²+√2 t)]，t=(v−1)^{1/4}。 (3.1)

令 r_c=√2−1。直接相减可得

    β(v)²−r_c²
      =2(√2−1)(t−1)²/(1+t²+√2t)≥0，                (3.2)

仅 v=2 时等号成立。

对所有 s∈S∖{R}，v=s/R 都不等于2：g≥2 时，其余 B 簇比值小于3/2，而其它簇比值大于2；g=1 时，Λ₁/Λ₂>2、Λ₁/16>2。定义

    η=min_{s∈S∖{R}}β(s/R)>r_c，
    ρ=(r_c+η)/2，
    φ(z)=R F(ρz)。                                  (3.3)

这些量全部明确由登记的 algebraic points 决定，0<r_c<ρ<η<1。

### 3.1 域和叶的核准

φ 在闭单位圆盘邻域全纯，因为 pole −1/ρ 在外。它不取 R；其它 s∈S 的所有单位盘 preimages 对应 |u|≥η>ρ，也不被取到。

被指定关系删除的 s_* 满足 s_*/R∈(0,1)。F(u)=s_*/R 在单位圆盘内至多有一个 preimage，位于实区间(0,1)，由正实 fourth root 得到。若该 preimage 落在 |u|<ρ，则它沿实路径到达源稿已证明的好叶，所有 f_i∘φ 在那里全纯；若它不落在像中，候选就没有利用该点的删除。两种情况都满足共同 pullback 条件，但后一种没有额外的 relation-dependent 域收益。

F(u)=0 在单位圆盘内也只有 u=0，因此 φ 不会在其它盘内点返回系统的0点而遇到未核准的叶。所有 f_i 的初始 Taylor branch 在0全纯。盘内其余点不碰系统奇值，所以由 continuation 和 monodromy theorem，所有 f_i∘φ 都在盘内全纯。这里没有假定同一个奇值的所有叶都被原关系消掉。

### 3.2 它确实不是单叶映射

F(±i r_c)=2。由于 ρ>r_c，φ 在盘内两个不同点 ±ir_c/ρ 取同一值2R。又 F 在盘内至多二叶，所以 φ 真正二叶。2R 不属于 S，故这次重合不损坏上面的域核准。

## 4 完整 energy 和严格负 margin

下列 factorization 是 polynomial identity：

    F(u)−F(v)=8(u−v)(1−uv)
      ·(1+iu−iv−uv)(1−iu+iv−uv)
      /[(1+u)⁴(1+v)⁴]。                             (4.1)

把 u=ρz、v=ρw 代入。Jensen formula 使 torus 上的 log|z−w|、log|1−ρ²zw| 和全部 log|1+ρz| 的平均均为0。因此

    E(φ)=log(8Rρ)+2M(ρ)，                           (4.2)

其中 M(ρ) 是 polynomial 1+iρz−iρw−ρ²zw 的 logarithmic Mahler measure。先对 w 积分，严格得到

    M(ρ)=1/(2π)∫₀^{2π}
       log max{|1+iρe^{it}|,ρ|1−iρe^{it}|} dt。

若 θ₀=arccos((1−ρ²)/(2ρ))，则当前 ρ>r_c 下进一步为

    M(ρ)=1/(2π)∫₀^{θ₀}
      log[ρ²(1+ρ²+2ρcosθ)/(1+ρ²−2ρcosθ)]dθ。         (4.3)

这是一维 elementary-log integral 的精确 energy，不是以 log conformal size 代替它。由 Jensen 和点态上界，

    0<M(ρ)≤log(1+ρ)<log2。                          (4.4)

ρ↑1 时 (4.2) 回到 CDT 的 log(8R)+4G/π，核对了其 energy 规范。

于是候选的实际 margin 精确等于

    Margin(φ)=(m−1)log(8Rρ)−mτ−2M(ρ)。              (4.5)

由 (2.1)，8Rρ<1/(16Q_M)，所以得到一般的严格负界

    Margin(φ)<−(m−1)log(16Q_M)−mτ<0。              (4.6)

同时 |φ′(0)|=8Rρ<1<e^τ，连 theorem 的正余量准入条件也不满足。这里没有在该条件失败后仍套用 theorem 的结论；只是完整评估了 candidate。

该结论覆盖每个固定 q 所需的实际 d。d 越大，(1.1) 的成本越高；本稿没有把 q-dependent d 免费压到1。

## 5 任意多叶直接避值协议的两点界

下面只考虑明确的充分协议

    φ:D→C∖S holomorphic，φ(0)=0。                  (5.1)

不限制 valence。这是对非零登记值的直接避让条件；若构造还会返回0或已删点，仍须另查相应叶。后面的导数界对所有满足 (5.1) 的 maps 都成立，故也覆盖其中真正满足共同 meromorphic pullback 的子类。它不能被当作原 theorem 的等价条件。

本轮从 primary paper [Kim–Ma–Ma，第1节公式1.2–1.3](https://www.acadsci.fi/mathematica/Vol40/vol40pp875-887.pdf) 核对 Hempel–Jenkins bound，采用 curvature −1、λ_D(0)=2 的规范：

    λ_{C∖{0,1}}(z)≥1/[|z|(|log|z||+K_0)]，
    K_0=Γ(1/4)^4/(4π²)。

不依赖小数，可用 Γ(1/4)<4、π>3 得 K_0<8。前一个界例如由 e^{−t}≤1−t+t²/2（0≤t≤1）和 tail≤e⁻¹<1/2 得 Γ(1/4)<353/90<4。

若 0<a<b 且 φ 避开 a,b，令 F=(φ−a)/(b−a)。Schwarz–Pick 与上述 density bound 给

    |φ′(0)|≤2a(8+|log(a/(b−a))|)。                  (5.2)

这是对任意多叶 holomorphic maps 的界，来源与规范都已显示。

## 6 对当前全部 M 的显示代入

只从 S 选择两个登记点，不声称它们在所有实际叶上都坏。

### 6.1 g≥3

取 a=1/(Q_Mα_secondΛ_B)、b=1/(Q_Mα_thirdΛ_B)。两个不同 real cyclotomic conjugates 满足

    |α_σ−α_τ|
      =4|sin(π(u+v)/M)sin(π(u−v)/M)|≥16/M²。

这里 u,v 是不同 primitive 上半圆整数指标，使用 sin(π/M)≥2/M。于是

    2<a/(b−a)=α_third/(α_second−α_third)<3M²/4。

结合 Q_M≥M⁸ 和 (5.2)，

    |φ′(0)|<(8+2log M)/(4Q_MΛ_B)
             ≤1/(2M⁶Λ_B)<1。                       (6.1)

最后只用了 log M≤M 和 M≥3。

### 6.2 g=2

取 a 为唯一剩余的 B 点，b=1/(Q_Mα_idΛ₁)。则 b/a>2，且

    |log(a/(b−a))|<logΛ_B<27。

这里可完全有理地核准 Λ_B<10⁹：critical root 满足 201/50<u_B<81/20，代入 R(u) 的粗界即可；log10<3 给最后一步。因此

    |φ′(0)|<35/(4Q_MΛ_B)<1。                       (6.2)

### 6.3 g=1

取 a=1/(Q_Mα_idΛ₁)、b=1/(Q_Mα_idΛ₂)。由 24<Λ₂<32、Λ₁<2500、Λ₁>16384/25，得 b/a>2 且对数项<12。因此

    |φ′(0)|<20/(4Q_MΛ₁)<1。                        (6.3)

综上，整个直接避开 S 的协议，包括无限叶 universal covering，都不能满足 |φ′(0)|>e^τ。这是一个多值范围内的已付费 obstruction，但仅适用于 (5.1)。

## 7 真正的下一项增益必须是什么

本稿不再继续放宽常数。若要在同一函数包／certificate 上赢得 CDT inequality，映射必须跳出 (5.1)：至少要允许取到第6节相应选择的两个屏障值之一；若仍同时避开二者，(5.2) 已把导数压到小于1。实际需要的 derivative gain 至少超过 e^τ/U，其中 U 是对应 (6.1)、(6.2) 或 (6.3) 的上界。

允许经过一个登记值，不等于它已经可用。必须证明所有 f_i 在每一个实际 preimage 所到达的 continuation sheet 上都 meromorphic。整个 trace 包的 Vandermonde matrix 可逆，因此共同条件等价于各 conjugate component 的共同 meromorphic 条件，不能靠不同 trace 行之间的 cancellation 隐藏一个坏分量。

若某一所遇叶有非零 logarithmic class，有限 ramification z−z₀=u^r 把 log(z−z₀) 变为 rlogu，仍非 meromorphic，不能靠提高 ramification 次数消去。若只有有限阶 fractional monodromy，ramification 原则上可能有用，但必须先求完整局部 monodromy；单个 leading half-integer asymptotic 不足以认证全部分支都被消掉。

目前原 Ξ_id=0 只认证了 s_* 的指定好叶。其它 B 点的实际 classes 含各自 Ξ_σ，不能为了扩大域把它们设为0。其它登记点是否存在足够多可用的 meromorphic 叶，是需要新的 connection／monodromy 计算的真实缺口。

因此本次结论不是“CDT 无法处理原题”，而是：一个完整 explicit bivalent candidate 已失败；同一安全直接避值协议内，所有多叶映射也被排除。要继续，必须改变实际叶的使用或 arithmetic/function package，而非仅提高此协议中的 valence。

## 8 有限核验与封存范围

同目录原创 Fraction 脚本共3,143项断言通过，核对二变量 factorization、preimage 最小模的 algebraic identity、energy 的 Jensen threshold、多值界使用的 rational root intervals、Landau 常数的 elementary certificate，以及当前 array 的精确 τ。一般结论来自正文证明，有限样本不代替 all-M 或 contour theorem。

未修改上一份正在独审的 ray 稿，未远端写入。本稿的目标级结论仍为未取得正余量；未证明原猜想。
