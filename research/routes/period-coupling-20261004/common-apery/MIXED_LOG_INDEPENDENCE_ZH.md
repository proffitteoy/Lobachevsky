# η-log auxiliary monomials 与 Apéry differential basis 的混乘独立性

## 命题

B=C(x,r,s) 为共同代数曲线函数域，P4,P6 为 `ETA_UNIT_AUXILIARIES_ZH.md` 的单位。设 H 是以下任一 family 的 germ：旧 H2、新 H4、Hav 或 Hdeck，并取对应已证明 C(x)-independent differential basis f₁,…,f_d（d=4或5）。对任意有限集合 S⊂Z≥0²，函数

f_k (logP4)^i (logP6)^j，1≤k≤d，(i,j)∈S

在 C(x) 上线性独立。因此辅助 monomial 数 M=|S| 真正使 dimension 变成 dM。

## 证明

1. 在 B 上，H 满足 Lx H=a，其中 a∈B，且 Lx 的 homogeneous differential Galois group 为 SL₂(C)。这因为 Lx 是 Legendre hypergeometric equation 的 finite algebraic pullback/gauge，Legendre monodromy Zariski dense in SL₂；其 Wronskian 是 algebraic（在本坐标甚至 rational），不引入 Gm factor。

2. 加入一个非齐次解 H 的 Picard–Vessiot group G 嵌入 SL₂⋉V，V为标准二维向量加法群，并满射到 SL₂。其 kernel U 是 SL₂-invariant algebraic subgroup of V；特征0下 U=0或V。kernel 与 quotient 都连通，所以 G 连通。Levi decomposition 给 G≅SL₂⋉U；无论 U=0还是V，G都是perfect，因为 [SL₂,SL₂]=SL₂ 且 [SL₂,V]=V。因此 G 没有非平凡的 Ga^r quotient。

（这里可用 rank3 系统 (u,u′,1)，其第三维保持常数；a=e−ρ√3c 等为 B 内元素。没有错误地把原 C(x) rank4/5 搬到 B 后仍当成4/5。）

3. logP4、logP6 是 B 上 Ga² Picard–Vessiot extension 的 generators。二者 cusp divisor vectors 在 c=3、c=4 的 minor 为 −1，monodromy 包含 rank2 lattice，所以这个群确为整个 Ga²。

4. 把这两个 PV extensions 合成，Galois group 是 G×Ga² 的 closed subgroup，向两个因子都满射。Algebraic Goursat lemma 表明一个 proper subdirect product 会给 G 与 Ga² 一个共同非平凡 quotient；Ga² 的非平凡 quotients 都是向量加法群，与 G perfect 矛盾。因此合成群就是 direct product，两个 PV extensions 线性不交。于是 logP4、logP6 在包含 H、H′ 的 PV field 上代数无关。

5. 任取 C(x) 系数的混乘线性关系。把同一 (i,j) 的项收在一起，得到以 logP4、logP6 为变量、系数位于上述 PV field 的 polynomial relation。第4步迫使每个 coefficient 为0，再利用原 f₁,…,f_d 在 C(x) 上的独立性，即所有系数为0。

特别注意：c2、c_s、e 等在 B 上成为基域元素，彼此不再独立；此事实不影响步骤5，因为最后恢复的是原 C(x) 的 basis independence，而不是声称 B 上仍有 d 个独立 functions。

## 范围

本命题给出 dimension，不给出 holomorphy 或 denominator budget。每个 mixed species 的 denominator array 必须依照 monomial certificate 另算；实际 separate maps 必须让对应 branches 全纯并清除 poles。未由此推断 CDT inequality 已成立。
