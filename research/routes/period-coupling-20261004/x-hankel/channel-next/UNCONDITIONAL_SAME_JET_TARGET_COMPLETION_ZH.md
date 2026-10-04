# 同一实际 x-Hankel 的无条件 target 全纯 completion

2026-10-03。新研究推导。旧包冻结文件不改。

## 1. 实质结论

当前 one-witness x-Hankel 的全部输入 jets，可以由一个**不需要 G=κL 就在指定 target 全阶全纯**的 moving germ 实现。这个 completion 仍在原共同模覆盖上，具有相同的指数 level 主项、相同的 P² 全局系数清分母和一致 fixed-q-disk 范数；原实际 Hankel、p⁴ 首坏项、完整前缀清分母以及 fixed-D effective channel 全部严格不变。

因此，现有“target 可填 + 共同 level + q-disk 范数 + 前缀算术”四类事实，没有单独向这个实际有限辅助数传入 period relation 的额外信息。要证明所需强抵消，必须找到不被下面 completion 保留的真正全局输入。本文不由此宣称所有 x-Hankel 方法不可能，也没有证明当前具体 determinant 的正增长。

## 2. 对象及全 Euler 恒等式

取 p∤6B，N=6p²，Z=2p²，S={ℓ prime:ℓ≤Z,ℓ≠p}，P=∏_(ℓ∈S)ℓ；D>Z 是最小2幂。记

`E_χ=∏_(ℓ∈S)(1−χ(ℓ)ℓ^−2 T_ℓ)`，`A_χ=∏_(ℓ∈S)(1−χ(ℓ)ℓ^−2)`，

其中 T_d f(q)=f(q^d)，a₄=3、a₃=4，gχ(q)=Σ_(m≥1)χ(m)q^m/[m²(1+q^m)]。

原 conditional germ 是

`H_p=F[E₄g₄(q³)−κE₃g₃(q⁴)+(A₃−A₄)g₄(q^(3D))]`。       (1)

定义新的 completion

`H_p^0=F{[E₄g₄(q³)−A₄g₄(q^(3D))]`

`                 −κ[E₃g₃(q⁴)−A₃g₃(q^(4D))]}`。       (2)

令原未筛 period germ h₀(q)=g₄(q³)−κg₃(q⁴)。逐项相减得到精确全函数恒等式

`H_p^0−H_p=−A₃ F(q)h₀(q^D)`。                         (3)

右边 q-order 为3D>N；x(q)=q+q²Z[[q]]、F∈1+qZ[[q]]，所以

`[x^j]H_p^0=[x^j]H_p`，0≤j≤N。                        (4)

(4) 在每个 K-embedding 上同时成立，不要求 G=κL。

## 3. 为什么新 target 全纯是无条件的

径向 q→1 时，每个 d 的 gχ(q^(aχd)) 都趋 L(2,χ)/2。于是 (2) 中每个方括号分别趋0：

`E_χgχ(q^(aχ))−A_χgχ(q^(aχD)) → 0`。                 (5)

这里用的是两个各自为零的恒等式，没有用 G 和 L 之间的关系。

全阶性沿已独审的 Bol 二次链式桥，而不只来自径向有界。对有限共同 congruence cover 和目标 cusp matrix γ=(a b;c d)，令 z 为 cusp 参数，u(z)=(cz+d)h(γz)。二次 Bol 恒等式使

`u''(z)=(cz+d)^−3 h''(γz)`

成为 weight-three holomorphic modular form 的 cusp Fourier series。因此 u 是二次多项式加收敛 Fourier series；h 有有限边界值迫使二次系数为零，且 (5) 迫使线性系数为零。F(γz)/(cz+d) 在同一 cusp 全纯，所以 Fh 全阶全纯。在必要的有限 ramification 后这是普通 Taylor 展开。

(5) 对 χ=4、3 单独成立，故任意固定 κ∈K、以及每个 embedding，都得到上述全纯性。仍然不能把有限曲线上的全纯误写成 x-plane 单值；后者没有被本构造证明。

## 4. 共同 level、全局系数高度与 q-disk 范数

Eχ 展开中的 d 都是 P 的平方自由因子。两源的 base modular level 都可取24d（E 的3d dilation、C 的4d dilation）。(2) 新增的 C term level24D，与原已有 E term 同在

`24·lcm(P,D)`

上。故无需扩大原 common congruence cover；若既有字符场定义另外取了一个固定覆盖，沿用同一固定覆盖即可。

各 source coefficient 的 rational denominator 都除 P²，Aχ 亦然。新增 κ A₃ 只需原固定 B 清除 κ。这里“P²”只指有限 source decomposition 的系数；gχ 的全部 Taylor 分母本来就存在，不能将它当作整函数系数界。

有 `|Aχ|≤∏_ℓ(1+ℓ^−2)≤exp(Σ_ℓℓ^−2)`，而 Euler decomposition 的 absolute coefficient sum 也满足同一常数界。故每个固定 |q|≤r<1，两个 embeddings 上 H_p^0 的 sup norm 对 p 一致有界。并且

`||H_p^0−H_p||_(|q|≤r) ≤ C_(r,κ) r^(3D)`。              (6)

这不是与 target 邻域一致的估计；目标 boundary layer 仍须单独计入。

## 5. 实际辅助数与通道精确保持

设 n=3p²+1，则 2n−2=N。由 (4)，原 n×n moment matrix、其 determinant Δ_p、每个 embedding 的值以及全部由该有限矩阵形成的 Schur/固定-D channel 都逐项相同。

特别原已证的

- p⁴[x^(3p²)]H_p 为 p-unit，此前系数的 p⁴倍为0 modp
- 每个 p 上方素理想有 v_𝔭(Δ_p)=−4n
- `(Bp⁴)^n Δ_p∈O_K`

原封不动地用于 (2)。本构造既没有换辅助数，也没有给它另一个更便宜但未经证明的分母。

## 6. 一个更短的 source decomposition

也可用

`Tχ=Σ_(d≤Z,(d,p)=1) μ(d)χ(d)d^−2 gχ(q^(aχd))`，

`Cχ=Σ_(d≤Z,(d,p)=1) μ(d)χ(d)d^−2`

并将 (2) 的 `(Eχgχ,Aχ)` 换成 `(Tχ,Cχ)`。

证明 first-N jets 保持：把 gχ 展开成 elementary kernels R_m(q)=q^m/(1+q^m)。索引 j 的 integrator 系数是

`χ(j)/j² · Σ_(d|j,(d,p)=1) μ(d)`。

当 aχj≤N 时 j≤Z，所有 divisors d 已包含，内和在 j 为 p 的幂时为1，否则为0。N=6p² 且 p≥5 时窗口内只有 j=1,p,p²，正是原 witness representative。χ(j)=0 的情况也由同一完全乘法恒等式覆盖。

所有非零 μ(d) 都给 d|P；level 与 P² 系数界保持，absolute coefficient sum直接被ζ(2)控制。此截断版本只是另一个合法同-jet completion，不需要替换上面更简单的全 Euler 恒等式证明。

## 7. 对当前研究下一步的明确影响

若某拟议的 fixed-D 强抵消证明只使用：

1. 原有限 coefficient matrix 与 prefix arithmetic
2. target 在上述共同模覆盖全纯
3. common level 的上界、source coefficients 的 P² 上界及 fixed-q-disk sup 上界

则所有这些输入也无条件适用于 (2)。故“原关系使 target 可填”不能在这组输入中独占地触发 determinant 抵消。

仍可能有用的输入包括：其它指定 lifts 的完整 continuation、覆盖的具体 monodromy representation、精确 target germs 或沿可控全局 contour 的范数，而非仅给出的 level 与局部全纯性。本文不证明这些更强输入在两种 completion 之间相同。特别，(3) 中高-order copy 在 target boundary layer 可以有非小贡献，不能据 (6) 丢掉。

以上是一个精确机制诊断与可复用 moving completion 构造，不是原猜想的否定或证明。

## 8. 更强：同 origin jets，并匹配指定 target 的指数长 jets

只用另一对延迟 dilations，可以连指定 target 的大量局部数据一起保持。定义

`H_p^{00}=H_p−A₃ F[2h₀(q^D)−h₀(q^(2D))]`。              (7)

由于系数和2−1=1，(7) 的 target period 常数仍无条件消掉；具体地，原 h_p 的常数是 `A₃(G−κL)/2`，被减项的常数完全相同。因此 (7) 对每个 κ-embedding 都无条件符合 Bol 桥并全阶全纯。

origin 的差仍从 q^(3D) 开始，故 (4)–(5) 的原实际有限矩阵、分母与通道结论保持。新 common level至多原来乘2；source coefficient denominator仍除 BP²，absolute coefficient sum只多一个固定因子3，fixed q-disk范数保持一致。

现在仅为了比较 **原 conditional target jet**，假设 G=κL。在已经独审的 target normalization 中，令

`Q=exp(−2πi/(24τ))`，`A(Q)=1+4Q²+…`，

`H₀(q)/A(Q)=R(Q)=C₀+r₁Q+r₂Q²+…`，`r₁=1−8ρ/3≠0`，κ=ρ√3。

由精确 weight-one Fricke 比率

`F(q)/F(q^d)=d A(Q)/A(Q^(1/d))`

得到

`F(q)h₀(q^d)=d A(Q)R(Q^(1/d))`。                       (8)

把 (8) 代入 (7)：

`H_p^{00}−H_p=−2DA₃ A(Q)[R(Q^(1/D))−R(Q^(1/(2D)))]`。   (9)

**R 的常数项严格消掉。** 取共同目标局部参数

`Q_*=Q^(1/L₀)`，`L₀=lcm(P,2D)`。

它只是一个明确允许的共同 ramification，本文不声称最小。因 P 平方自由且含2、D为2幂，`L₀=PD`。于是 (9) 的首项恰为

`2DA₃ r₁ Q_*^(P/2)`，                                  (10)

系数非零：A₃各Euler因子非零，r₁已证非零。

因此在指定 conditional target lift 上，原 H_p 和 **无条件全纯**的 H_p^{00} 满足

`[Q_*^j]H_p^{00}=[Q_*^j]H_p`，0≤j<P/2，

而第P/2项不同。这里 `log(P/2)=Z+o(Z)=N/3+o(N)`。同时 origin 的全部0..N jets完全相同。

这比单点全纯性相同强得多：仅检查指定 target 的任意 polynomial(N) 阶 Taylor jets，仍无法分辨这两个 completion。它不声称完整 target germ 或全局 continuation 相同；(10) 是明确可观测的首次差异。对负 embedding，原 H_p 未必 target 全纯，故不把这段 conditional jet 比较套给它；H_p^{00} 自身的无条件全纯性仍适用于两个 embeddings。

**坐标尺度不可省略。** 上述指数长窗口是 N-dependent 参数 Q_*=Q^(1/(PD)) 中的 jet order。固定一个 physical Q≠0 时，Q_*趋近1；首差 s=Q^(1/(2D)) 也可能趋近1。因此它既不推出固定 x/Q 邻域上的指数小 sup norm，也不是一个免除分歧费用的新正 archimedean 预算。它严格说明的只是这两个明确 completion 在所述两个有限 jet 窗口内相同。完整 monodromy、返回 lifts、超出窗口的 Taylor 数据或更精细的全局范数仍可区分二者。
