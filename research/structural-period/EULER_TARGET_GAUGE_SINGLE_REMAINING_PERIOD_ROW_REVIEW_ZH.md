# Target-normalized section 与唯一剩余 period row：独立复核

2026-10-01。结论：通过；基础 transported-interface 的最终独立审读亦已通过。目标正文无需修改。

被审文件：`EULER_TARGET_GAUGE_SINGLE_REMAINING_PERIOD_ROW_ZH.md`。
SHA256：`eda675de9921fcc9155872b56a08fc0cd11cae4f96b29b676528a610826e2005`。

依赖 `EULER_PRIME_AFFINE_TRANSPORTED_LOW_LOG_INTERFACE_ZH.md` 当前修订源 SHA256 `1a8a302e98e2f469bcf2e8ce903dd93ee81b27236335c233fe35f83e6100c1ac`。该源 §2 已明确 full input module 而非仅其 projection 位于所需 sector。其最终独立 review SHA256 为 `a5351c53fca80c6a5ad076c2a64bc10cae9668fc96124bc0cbf282a9d5774d5f`。

## 1. 精确 section change 与实际函数不变

旧表示为 π²H·h_H+π²τH·h_T+H E(w)。定义 Ē_s=E_s−C_s 后，同一函数准确写成 π²H·(h_H+κ(w))+π²τH·h_T+H Ē(w)。因此变换矩阵为 [[I,e_Hκ],[0,I]]，其 inverse 把 homogeneous H coordinate 减去 κ(w)。这只是同一 actual function space 的 section change。

对任意原 block matrix [[L,U],[0,T]] 作 conjugation，得到 Ũ=U+e_HκT−Le_Hκ。因此正文 (1.1)、(1.2) 的符号与左、右次序均正确。

faithful forcing relations 可以沿此 gauge 下降：ordinary E 的同一 rational relation 若二阶导数为零，则 origin normalization 排除余下的线性多项式；其 target constants 也相应满足同一 relation。故 Ē 同样满足该 relation，没有在降到实际 quotient 时隐藏新增 homogeneous constants。

## 2. 两个 monodromy cocycle 确实 rational

原 U_X 两行均为 −8B₃(b)/3，而 L_X e_H=e_H，所以新 H 行增加 κ(a−2b,b)−κ(a,b)，T 行不变。b=0 时 axis labels 完全相同；b≠0 时两项均为明确 rational Bernoulli 值。这里未知 axis period 的消去是同项相消，不是设 η_a=0。

原 S 的 H cocycle 为 κ(a,b)+8B₃(a)/3−κ(a,b+2a)，代入 gauge 后前后 κ 正好消失。L_S e_H=(1,−2)^t，所以新 T 行比旧 T 行增加 2κ(a,b)，剩下 κ(b,−a)−κ(b+2a,−a)−8B₃(a)/3。若 a=0，axis labels 再次相同；否则均为 non-axis rational constants。

故 (2.1) 全部成立。对 mod4 symmetric columns 作 rational average，以及对 exact torsion distribution relations 作 rational reduction，仍得到 rational entries。

## 3. 初始 η、Taylor field 与允许的 gauge 使用

指定对象限于已构造的 two-scale base 加合法 independently neutral HΦ_d。它们都有纯 origin q-series、零常数；用共同 ordinary E columns 表示时显式 homogeneous coordinates 为零，B₃ row 已消去可能的 τ² 部分。

neutral 的 target constant 已独立证明为零，base 的 target constant 严格为原完整 η_c。因此 κ(v)=η_c/π²，新初始 state 正是 ((η_c/π²,0)^t,v)。只有在原单一关系 η_c=0 的条件下，它才变成 (0,v)。这时新函数行作用在初始 state 上与原输入逐字相等，而非换成另一个 auxiliary function。

关键字段界限：单个 Ē_s 的 origin constant 通常含未知 period，所以不能宣称这些新 basis functions 各自具有原 Taylor field。原 actual input 的 Taylor coefficients 没有变化，原因仅是其总 κ(v)=0；相同 monodromy conjugation保持之后的 analytic continuation。传播 state 的系数属于已声明的 Euler-parameter field，并不意味着各 basis functions 的 Taylor coefficients 也属于该域。正文 §3 保留了这一差别，没有把未知 constants 算作免费 algebraic 系数。

## 4. Full-sector 条件与唯一 infinity lift

这里 pvec=Sk 需要全实际 cyclic module 满足 Fix(S)=0，不能由一个非零 S^p=−1 projection 自动推出。transported-interface 最终修订 §2 现在给出了所需依据：base 的既有半模消去解满足 (SX)^pv=v、Xv=v；在 p-odd/mod4-even component 内，X^p、S^p、(SX)^p 中心化且 (SX)^p=−X^pS^p，故 base 的 S^p v=−v。affine neutral 的完整 forcing 已由其 (3.3) 满足同一性质，中心性把它延伸到生成的全部 cyclic module。

因此本稿的约束对这组指定输入成立；不能扩张到任意 even/dyadic input。通过完整 forcing F1/F2 后 pvec=Sk、(SX)pvec=pvec，且 finite部分的 F3 消失。

C 的齐次 block 为 L_SL_X=[[1,2],[−2,−3]]，I−L_C 可逆，其 inverse 精确为 [[1,1/2],[−1/2,0]]。新 cocycle 的组合为 L_S Ũ_X+Ũ_S X。故唯一 C-fixed 原 lift 的新 homogeneous part 是 (4.1)，全部由 rational 矩阵运算给出。lift 的真实一次 Euler 零 period 仍使用已审 even criterion 的全函数论证，未从形式固定向量直接推断。

## 5. F3–F5 的逐项变换

令 δ=(S₀−I)κ−(I−X₀)ρ。新 homogeneous coordinate 为

(L_S−I)h̃_κ+Ũ_S k−(I−L_X)h̃ρ+Ũ_X pvec。

finite coordinate 已由 F1/F2 为零，所以 gauge 对 δ 的 H correction κ(πδ) 也为零。因而其两个 rational coordinates 同时为零准确表达完整 F3；不会漏掉一个额外 period 项。

对 Q=(S₀−I)b−ρ，finite coordinate为 qvec=(S−I)b−pvec，新 homogeneous part准确为正文 Q̃_h。gauge不改变 τH coordinate，也不改变 origin log² row f₂，所以 F4 严格为 4f₂(a)−(Q̃_h)_T=0。

原 H-coordinate row 在新 coordinates 下是 Hc(Q)=(Q̃_h)_H−κ(qvec)。同时 Tc(a)=(h̃_a)_T。因此 F5 精确成为

2(h̃_a)_T−4f₂(a)+(Q̃_h)_H−κ(qvec)=0。

这个最后的 −κ(qvec) 不能删除：qvec 一般不为零，origin evaluation 会重新读到 target-normalization 中移出的 periods。低-log 行的 π² normalization 与已审原定义 Hc、Tc、f₂一致；f₂普通列为 (2/3)B₃(b)。充分性仍依赖已审整条 homogeneous log coefficient 的逐层唯一性，不是 finite-jet 猜测。

## 6. 单一 remaining row 与形式证书边界

mod4-even averaged axis periods 的三条 duplication 公式与 transported-interface 一致；所有 subscripts 最终按 mod p 和 oddness 约简。non-axis κ 留作 rational 部分 κ⁰，axis 的未知 θ_r 完整保留。所以 F5 的常数项与各 θ coefficient 正是 (6.1)，符号 r_r=−κ^r(qvec) 正确。

“仅由原 η_c=0 与已证 distribution relations 出具形式证书”的含义是：完成已知 distribution reduction 后，把剩余 θ 列当 formal variables，只施加 c·θ=0。一个 affine-linear row属于这个单关系的 ideal，恰当且仅当其常数项为零、coefficient vector属于 c 在当前系数域上的一维 span。这个形式检验不是 actual numeric row 非零的必要条件，因为未知 θ 可能还有未证明的关系。

定义时 Φ_d 的 target constant 为零，不保证混合 word 后 κ(qvec) 为零；必须真的检查 coefficient vector。不能要求 η_(projected c)=0，不能把每个 η_r 分别置零，也不能因 rational cocycles 就把最后一行误报为 rational。

## 7. 独立精确检查与认证范围

脚本 独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足），SHA256 `f8f0fd5c6db51e342b959c8f42eee241d9b6a5d433ceff24dcc92c6772a76932`。

对 common levels 12、20、28 的全部1328个 ordinary torsion columns，保留 axis η 为独立符号，精确验证 gauge 后 X/S cocycles 全为 rational，并核对 S 的两行显示公式。另精确验证 (I−L_C)^−1。一般结论由上述 block conjugation 和相同 axis labels 的抵消给出，不靠这些有限例子外推。

最终认证限于：正确的 section change、原单关系下不变的 actual input、两个 rational monodromy matrices、rational F3/F4 和携带全部 remaining periods 的单条 F5。没有求出输入像上的共同 kernel，没有新增 mixed fixed loop、root phase 或 capacity 收益。
