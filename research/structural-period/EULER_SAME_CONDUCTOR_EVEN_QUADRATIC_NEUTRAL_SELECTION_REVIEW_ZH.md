# 同 conductor even quadratic neutral selection：独立复核

2026-10-01。结论：PASS，针对下列冻结修订。

源：`EULER_SAME_CONDUCTOR_EVEN_QUADRATIC_NEUTRAL_SELECTION_ZH.md`

源 SHA256：`903aa924ae91efef4594cdc8f434a6510d0c038a7e304dc29febe02c50fbb652`

审查中请作者纠正 Θ_q²F 与 A 的符号叙述，明确 M₀ 为奇数，并把 arccos(1/√p) 明确为两个 cusp 固定子空间的 principal angles。下列审定不扩大到 even conductor、prime-only conductor 或任意 neutral 修正。

## 1. 原关系、CRT 与全局奇性

适用条件是 M=pM₀，M₀≥3 为奇数，p∤M₀，p≡1 mod 4。M₀ 可以合数或含平方因子；证明只要求 p-local exponent 为一及 CRT 分离，不要求 M₀ squarefree。

Pχ 是 p-local unit 重标的 rational projector。因为 χ even，global oddness 全部来自 M₀ 的 odd direction。M=p 时这个 even χ projector 在原 odd 方向上为零，不能把本构造称为 prime-only 或 all-M 结果。

使用 Pχc 只决定新增 companion，并不推出 η_(Pχc)=0。实际新增 period 的零性由另一独立的 Mellin 计算成立，因此未投影未知原 η_c 关系。

## 2. α、β 与有限 intertwiner

X_p 在 b=0 上逐点固定，在每条 b≠0 水平线上有完整长度 p 的轨道；χ-homogeneity 使 Fix(X_p) 恰为 α、β 的二维空间。支持不交给二者正交，逐点计数给范数平方 p−1 与 p(p−1)。

Weyl 元素把 α 送到 vertical axis；X 平均后为 β/p。反向计算 β 给 α。因此 compressed Weyl operator 在 normalized basis 中为 p⁻¹/² times swap，两个 singular values 均为 p⁻¹/²。相应 principal angles 是 Fix(X_p) 与 J_W Fix(X_p) 之间的角度；并非 α、β 本身的夹角。

一般 g 的 c=0 情形在两条通道上均乘 χ(a)。c≠0 时 diagonal character sums 为零，两个 cross coefficients 都由 (p−1)χ(c) 给出，故 (2.2) 的 normalization 正确。

J₀ kernel 的 1/(p−1) 恰消去 unit-orbit 求和：直接代入得到 J₀α=β、J₀β=pα。α 的 SL₂ 轨道包含每条 projective line 的 χ-homogeneous vector，因此张成全 Vχ。由 commutation 推出 J₀²=pI；χ(−1)=1 使 kernel 对称。对每条 line 的 diagonal kernel 为零，故 trace J=0，两半空间各有 (p+1)/2 维。

Jρ(g)=χ(det g)ρ(g)J 由 det(gv,gw)=det(g)det(v,w) 直接得到。这个 determinant character 对 dilation 必须保留；删去 χ(2) 会给错误 companion。

实际 faithful primitive-torsion 模型使以上为函数 forcing 上的恒等式，不是自由符号假设。rank 减半仅在原 χ-sector cyclic module 确为 Vχ⊗W_other 的所列条件下成立；其他 sectors 不被删除。

## 3. 实际 weight-3 normalization 与 β 的独立零 period

原归一化为 F″=−4π²A，故 Θ_q²F=A。两通道没有额外的相反负号。α 的 Gauss sum直接给 √p a₀(m)χ(m)，从而得到源稿 Fα。

对 β 可不用未标定的 Lipschitz 常数而直接从 additive Fourier 展开重算：先对 p-local horizontal coordinate 求和，迫 m=ph 并给因子 p。对 b≠0，正 Fourier 项令 n=p(j+1)−b，负项令 n=pj+b。χ even 使两项均有 χ(n)，平方频率因子为 n²/p²。合并两项后恰得

Θ_q²Fβ=(1/p)Σ_(h,n≥1)a₀(ph)χ(n)n²q^(hn)。

因此 Fβ 的 1/p、a₀(p·) 与 α 的 √p 均准确。β 的 additive constant 也因 χ even 与 B₃ odd 的配对消失。

其 Mellin integrand 为 p⁻¹Γ(s)(2πy)^−sL(s+2,a₀(p·))L(s,χ)。在 Re s>1 由绝对收敛得到，之后用 periodic Dirichlet continuation。a₀(p·) odd、χ nontrivial even，使可能的 target 常数在 s=0 被 L(0,χ)=0 消去；唯一可能的线性项为所列 Cβτ。故 target zero 与 η_d 是否为零无关。

原 F/G 的 target 常数分别为 −η、+η，η=L(2,a)/2；新增 β 常数在同一规范中恰为零。没有重新定义原 period。

## 4. Dilation companion 与完整 half-mode

每个 L-scale 的二阶导数都有同一个 L² 因子，而其 p-local isogeny determinant 的 character 是 χ(L)。结合上一节精确 α/β normalization，χ(L)Fβ(Lτ)/√p 的实际 forcing 正是 J 作用于 Fα(Lτ) 的 forcing。

q₀-pairs 的两个系数是 q₀ 与 −1；χ(q₀)=1 使 companion 的额外 character 相同，线性项因 q₀L−q₀L=0 逐对取消。target 常数则逐项已为零。这里清除的是实际原 half-mode，不是只保留 finite forcing 投影。

J 与 X、S 及 mod-4 sector 交换，故 finite infinity 条件保持；新增 companion 的 target 常数和线性 cusp row 都已消掉，原 scalar 的相同 cyclic infinity return 才随之成立。对 mixed words 仍需分别计算原 F3–F5，不能把 J 延伸为未经证明的整个 Eichler extension intertwiner。

纠正后的 dyadic β combination 自带 χ(2)，也与 odd-denominator cusp pole cancellation 相容：把 cusp numerator 加倍时 β 的可能 pole residue 乘 χ(2)，dilation 又带 1/2，组合的系数正好取消它。没有额外 pole 被隐藏在 companion 中。

## 5. 实际 selected Taylor field

H 与 nome/Taylor 换元为有理；G=F−2F(2τ) 的系数递推可恢复 F，Lambert Möbius inversion 再恢复全部 a(n)。所以原 selected field K_c 包含这些周期数据。它是 abelian cyclotomic field 的子域，因而对 cyclotomic automorphisms 稳定。

Pχ 为这些 automorphisms 的 rational combination，故 aχ(m)=√p a₀(m)χ(m) 仍在 K_c。对每个 m，CRT 可选 m′≡pm mod M₀、m′≡1 mod p，于是

a₀(pm)/(p√p)=aχ(m′)/p²∈K_c。

这一等式直接处理 Fβ/√p 的全部系数，而不要求 √p 自身属于 K_c。其后的 rational unit relabelings、A/B operators、完整 q₀ dilation pairs 均保持此字段。所证为 selected field 不扩大，不宣称最终最小字段必与原字段相等。

p²、p−1、q₀−1 等固定 rational denominators 仍真实存在。新增函数的 local radii、首频和 moving-prime 费用没有由这个 field descent 自动取得。

## 6. Rational σ 的准确限制

forcing 的完整 group-ring rows 与 J 交换。对 rational σ 和 rational vχ，r=Rσ(vχ) 是 actual rational vector。若 (I±J)r=0，则 J₀r=∓√p r；逐个 rational coordinate 看，√p 的无理性迫 r=0。

所以这个特定 ± selection 不能杀掉一个原本非零的 rational-σ forcing row。结论既不适用于任意 neutral 家族，也不适用于含 √p 的参数或任意代数输入。mixed c 的其他 character sectors 仍须单独满足全部残差，原 F3–F5 亦未被此论证处理。

## 7. p=5 shared-field 行

可在 line basis α、u_x=Σ_bχ(b)e_(xb,b) 中直接求 trace。X_p 固定 α 并将 u_x 送到 u_(x−2)，所以 tr X_p=1；J₀X_p 的 p 个 affine diagonal entries 都为 χ(2)，其 axis diagonal 为零，因此 tr(JX_p)=χ(2)√p。

这给各 half-space 的 trace (1+εχ(2)√5)/2。每个 half-space 的 X-fixed line 维数一，加上 real character 配对，得到源稿两组 {1,z,z⁻¹} spectra 及同号 σ=(5+ε√5)/2。于是局部 Fσ(X_p)=σP_p 正确。

将局部二次关系代入 X=X_p⊗X_other，直接展开得到 (8.2)；源稿保留的第二项不可省去，因此没有把 local relation 当作整个 composite module 的 relation。

对 σ²−5σ+5 取余后 Rσ(vχ)=A+σB，A、B rational。展开 (I+εJ)(A+σB)，其 rational 部分为 A+5B/2+J₀B/2；√5 部分因 J₀²=5I 与前者等价。因此消失恰当且仅当 2A+5B+J₀B=0，两个同号 choices 的符号核对无误。这是每条 forcing row 的必要且充分投影判定，不替代原 low-log 行。

## 8. Primary 与范围

直接查看 Berndt–Straub §§4–6 及 Garrett 作者讲义相关 principal-series/Jacquet 部分：

https://arxiv.org/pdf/1406.2273

https://www-users.cse.umn.edu/~garrett/m/repns/notes_2014-15/05_finite_heisenberg_ssw.pdf

本审定依赖上面的直接 normalization、Mellin 与 finite-kernel 证明，不从参考文献的抽象表示分类擅自推出未知原 period 条件。

审定的是 odd composite conductor 的所列 even quadratic p-sector neutral 操作、条件性的 geometric rank 选择、实际 selected-field descent 和 p=5 rational 剩余行。没有求出新 mixed-word kernel，没有新 scalar fixed loop、capacity 或 CDT 正预算。参数 prime 已在 conductor 中，kernel 自身的 5-adic cost 不能自动当成最终函数的 exact local radius。

本次未改 GitHub 内容。最终源哈希在复核结束时核对。
