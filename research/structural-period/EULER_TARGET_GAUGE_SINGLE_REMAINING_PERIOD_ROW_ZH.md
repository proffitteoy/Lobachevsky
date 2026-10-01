# Target-normalized section：全部 rational 障碍之后只剩一条 transported η row

2026-10-01。已独立审读通过。范围为已审 even complete criterion 的实际 original module，特别是 prime affine neutral 的 base+correction。REPORT §6 已指出可把 periods 从矩阵移到指定向量；本文将此 gauge 明算，并落实到完整 F3–F5。没有从 η 的数值独立性推断任何结论。

## 1. 精确 gauge，不删除 period

采用 ordinary torsion columns E_s，C_s 是其 target Mellin constant，κ_s=C_s/π²。定义

Ē_s=E_s−C_s。

若旧 coefficient state 为 (h,w)，h 对应 (π²H,π²τH)，则新 state 为

h̃=h+e_H κ(w)， e_H=(1,0)^t， w̃=w。               (1.1)

因此 unknown η 没有消失，而是进入初始 homogeneous coordinate 及 origin evaluation row。

旧 blocks为

X₀=[[L_X,U_X],[0,X]]， S₀=[[L_S,U_S],[0,S]]，
L_X=[[1,2],[0,1]]， L_S=[[1,0],[−2,1]]。

新 cocycles 为

Ũ_X=U_X+e_HκX−L_Xe_Hκ，
Ũ_S=U_S+e_HκS−L_Se_Hκ。                            (1.2)

## 2. 两个新 cocycle 逐列都是 rational

对 column s=(a,b)，原 κ(a,0)=−η_a/π²，b≠0 时 κ(a,b)=2B̄₁(b)B₂(a)。所有参数先 mod1 取代表。

按已审 REPORT §6 的 ordinary X=T²、S=U₂ 公式，(1.2) 化为

(Ũ_X)_H=−8B₃(b)/3+κ(a−2b,b)−κ(a,b)，
(Ũ_X)_T=−8B₃(b)/3；

(Ũ_S)_H=8B₃(a)/3，
(Ũ_S)_T=κ(b,−a)−κ(b+2a,−a)−8B₃(a)/3。              (2.1)

每个差项都不含 unknown η：第一差若 b=0 则两个 axis parameters 相同而相消，否则两者均 rational；第二差若 a=0 也相消，否则两者均 non-axis rational。故新 full original matrices X̃₀,S̃₀ 的所有 entries 都是 rational Bernoulli values。

这些等式也对 mod4-even symmetric columns及 exact faithful quotient成立。不能把其中任一个 η_a 单独设为零；其消去来自显示的相同项。

## 3. 唯一原关系如何进入初始向量

取原点 q-series 全纯、零常数的输入 f_base+HΦ_d。旧 homogeneous coordinates为零；其 target constant严格为原 η_c，因为 η(Φ_d)=0 已独立证明。

因此新初始 state 恰为

((η_c/π²,0)^t,v)。

仅在使用原单关系 η_c=0 后，它成为 (0,v)。之后对任何 word 用 X̃₀,S̃₀ 及已审 full Euler compressed recurrence 传播，全部 states都在明确的 σ-field 上，而不含任何其它 η。

这不等于原函数被 rational gauge变成 algebraic函数：函数行 Ē 本身含 periods，其 origin常数行将在下一节重新进入。

## 4. 完整 forcing 行与唯一 infinity lift

检查同一个 word 的完整 F1/F2。在当前 mod4 (+1,−1) sector，Fix S=0，故通过后令

pvec=Sk， (SX)pvec=pvec。

新 gauge 下

L_C=L_SL_X=[[1,2],[−2,−3]]，
Ũ_C=L_SŨ_X+Ũ_S X。

唯一 C-fixed原 lift 的 homogeneous part是 rational向量

h̃ρ=(I−L_C)⁻¹Ũ_C pvec，
(I−L_C)⁻¹=[[1,1/2],[−1/2,0]]。                    (4.1)

原 lift 的存在/唯一性及真实一次Euler零period使用已审 even criterion，不另假设 period row 忠实。

## 5. 所有 low-log 行的最终分离

令返回的原 compressed states为 (h̃_a,a)、(h̃_b,b)、(h̃_κ,k)，并定义

qvec=(S−I)b−pvec，
Q̃_h=(L_S−I)h̃_b+Ũ_S b−h̃ρ。

完整 F3 为两个 rational scalar rows

(L_S−I)h̃_κ+Ũ_S k−(I−L_X)h̃ρ+Ũ_X pvec=0。           (5.1)

它的 finite部分由 F1/F2已经为零，故 homogeneous gauge subtraction 不产生额外 κ 项。

完整 F4 是另一条 rational scalar row

4f₂(a)−(Q̃_h)_T=0。                                 (5.2)

最后，完整 F5 精确为

2(h̃_a)_T−4f₂(a)+(Q̃_h)_H−κ(qvec)=0。                (5.3)

原因是 gauge只改变 H coordinate，Tc不变，而旧 Hc(q)=新 Hc(q)−κ(qvec)。这一步不能漏掉 κ。

因此：完整 forcing 条件之后，log³ 的两条 homogeneous条件及 log²条件都是 rational；只有最终 log¹条件还携带一条 actual transported period row。该分离针对整条 log coefficient function，充分性仍使用已审 sequential homogeneous uniqueness，不是有限 jet 的充分性猜测。

## 6. 最后一条 period row 的显式 coefficient 与许可消去

把 κ=κ⁰+Σ_r θ_r κ^r，θ_r=η_(r/p)/π²。mod4-even sector 的 axis η 可由 exact duplication 降到原 p-root列：若 a 是 common level4p numerator，averaged axis η 的 reduction为

4|a：η⁺(a)/π²=θ_(a/4)；
a=2c,c odd：η⁺(a)/π²=θ_c/2−θ_((c+p)/2)；
a odd：η⁺(a)/π²=θ_a/8−θ_((a+p)/2)/4。

非axis κ为rational。故 (5.3) 的唯一 remaining row是

r₀+Σ_r r_r θ_r=0，
r₀=2(h̃_a)_T−4f₂(a)+(Q̃_h)_H−κ⁰(qvec)，
r_r=−κ^r(qvec)。                                   (6.1)

若欲仅从原 η_c=0 出具形式证书，恰需 r₀=0 且 (r_r) 属于原完整 c 的一维 span。若这项不成立，则只能说出现了额外未消除的 actual period条件；不能假设其它 η relation，也不能据此宣称其实际值一定非零。

尤其定义 Φ_d 时 η_d 的取消不推出这里的 r_r=0；混合 word 改变了 qvec。至此已将此区别落实为可计算的 coefficient vector，而非口头保留一个未知 period。

## 7. 未完成项

对 exchange 或 diagonal word，还须在合法输入像上真正求解 F1/F2、(5.1)、(5.2)，然后验证 (6.1) 只使用原 η_c。本文没有完成这个共同 kernel，也没有新增 fixed loop、root填点或 arithmetic/capacity收益。

## 阅读导航

[独立审读与准确范围](EULER_TARGET_GAUGE_SINGLE_REMAINING_PERIOD_ROW_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
