# Level48 四个获准 cusps 的 η-unit 子格：仍有 order8 的便宜 log

2026-10-03。本稿只解指定四单位子族，不声称穷尽 level48 全部 η-units；不以此单项结果宣称新的四-cusp period构造已经被完整CDT支配。

## 1. 结论先行

考虑已提出的period组合所指定的四个cusps：原base ∞、原target0、τ=1/3、τ=1/4。对四单位

P4(τ)，P6(τ)，P4(2τ)，P6(2τ)

取整数幂乘积。要求在四点的order均为0，所得完整整数kernel是

(a,a,a+3b,2b)，a,b∈Z。

因此全部这种单位恰为 Q_eta^a R_eta^b，其中

Q_eta=P4(τ)P6(τ)P4(2τ)
 =η₄⁻¹η₈⁴η₁₂⁻¹η₁₆⁻⁴η₂₄²，

R_eta=P4(2τ)³P6(2τ)²
 =η₈⁻³η₁₂⁴η₁₆⁶η₂₄⁻⁹η₄₈²。

它们均已在共同 level48 full character field K₁内。首项为

Q_eta=1+q⁴−2q⁸+4q¹⁶−q²⁰−6q²⁴+…，
R_eta=1+3q⁸−4q¹²+3q¹⁶−12q²⁰+15q²⁴+…。

非恒定该子族单位的最高 ord_q(U−1) 恰为8，由 R_eta及其任意非零整数幂达到。

所以 log R_eta 是新的四-cusp场景里仍合法的低成本输入：

d_{⌊n/8⌋}[xⁿ]log R_eta∈Z。

这是一层、全素数的type1/8，没有隐藏的2、3指数分母。

## 2. 正确处理 forgetful 和 source 两种分歧

冻结level24单位是

P4=η₄⁻¹η₆⁴η₈⁻⁴η₁₂，
P6=η₆⁻⁴η₈⁹η₁₂⁻⁶η₂₄。

它们的已证level24 cusp orders（依次c=1,2,3,4,6,8,12,24）为

P4: (0,0,2,−1,2,−4,1,0)，
P6: (0,0,−3,1,−3,8,−3,0)。

令 W_N(c)=N/gcd(c²,N)。同τ forgetful map的局部分歧由相应width比给出。τ↦2τ 的source map则不同：对约分后的a/c，设g=gcd(2,c)，source denominator为 c/g，且

e_source=g²W₄₈(c)/[2W₂₄(c/g)]。

特别地：

- c=3：W48=16，source denominator3，W24=8，e_source=1；旧单位forgetful分歧则为2
- c=4：W48=3，source denominator2，W24=6，e_source=1；必须使用source cusp1/2的order0，不能误用level24的c4 order
- c=1：source仍target0，e_source=1，orders均0
- ∞：source仍∞，e_source=2，orders仍0

因此约束矩阵按 (P4,P6,P4∘2,P6∘2) 排列恰为

∞: (0,0,0,0)，
0: (0,0,0,0)，
1/3: (4,−6,2,−3)，
1/4: (−1,1,0,0)。

后两行方程给 b_old=a_old、2c_old−3d_old=2a_old。整数性强制 d_old为偶数，从而参数化为(a,a,a+3b,2b)，没有漏掉指数或有限index。

## 3. 直接 level48 η-order 公式的独立交叉核

对 η-product U=∏_{δ|48}η_δ^{e_δ}，直接使用

ord_{a/c}U=(W₄₈(c)/24)Σ_{δ|48}e_δ gcd(c,δ)²/δ。

结果在每个给定denominator的numerator class上相同。Q_eta、R_eta的order表为：

c=1: (0,0)
c=2: (0,0)
c=3: (0,0)
c=4: (0,0)
c=6: (0,0)
c=8: (2,−2)
c=12: (0,0)
c=16: (−4,8)
c=24: (2,−6)
c=48: (0,0)。

实际零极点只剩c8、c16、c24三类。full χ₁₂ character cover在cusps无分歧，因此这些orders可直接用于K₁的两个character lifts。

两单位η指数都满足Σe_δ=Σδe_δ=Σe_δ/δ=0；对应乘积∏δ^{e_δ}的squareclasses都是3，所以在Γ₀(48)上字符是χ₁₂，在既有K₁上已单值，无需额外cover。

## 4. 子格内最高order8是精确结论

若a≠0，则Q_eta^aR_eta^b的q⁴系数是a，必非零，其order恰4。

若a=0、b≠0，则R_eta^b的q⁸系数是3b，必非零，其order恰8。

所以该四单位整数幂子格内不可能有非恒定unit首order>8。这个结论没有涉及子格外的其他η-product，也没有涉及任意单位的加法组合。

## 5. 全素数 profile、局部log与独立性范围

η-product的q指数为0，且整数正负幂Euler factors均为整数unit。因此

Q_eta∈1+q⁴Z[[q]]，R_eta∈1+q⁸Z[[q]]。

整数逆坐标q(x)保持这些性质。展开log(1+u)，得到logQ_eta的一层type1/4、logR_eta的一层type1/8。对(logR_eta)^j，更一般有

(∏_{h=1}^j d_{⌊n/(8h)⌋})[xⁿ](logR_eta)^j∈Z。

四个获准cusps处order0意味着unit在那里取有限非零值，因此log germ局部全纯。对一个将这四个指定lifts填入的单连通合法domain，η-units在H中无零极点，所以基点log分支可在整个domain继续。仅凭cusp-order表并不替代对任意非单连通候选domain的全局单值性核验。

另外，c8和c16处的两log monodromy vectors分别为2πi(2,−2)、2πi(−4,8)，determinant=8≠0。由此logQ_eta、logR_eta在C(K₁)上代数无关。这只验证这两个log及其不同monomials的独立性；与period组合混合后的精确rank仍需另外证明。

## 6. 对新period构造费用的实际意义

新增τ1/3和τ1/4的可填性确实同时限制旧P4/P6方向，但放到真实level48后，τ2 pullbacks留下上面的两个独立单位。不能沿用“旧两方向被杀”来断言同域已无便宜log baseline。

当前严格结论是存在同field、在四个指定cusps均可填、type1/8的log R_eta；还不是完整的同rankCDT支配证书。若后续作比较，必须把新period族与该survivor放在相同解析maps、相同rank及正确数域embeddings下计算。

## 7. 重放

`check_four_cusp_eta_units.py`独立用Fraction计算两种ramification和直接η-order，核整个整数kernel、η指数的三条等式，以及40阶整数q-products。

输出：`FOUR_CUSP_ETA_UNITS_CHECKS.json`。未读取网络，未改冻结包。
