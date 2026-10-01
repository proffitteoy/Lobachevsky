# Kubert neutral 全原方向构造：独立审读

2026-10-01。审读 EULER_KUBERT_NEUTRAL_EVEN_PHASE_ALL_DIRECTIONS_ZH.md。
最终源 SHA256：944f290d31643a432bd4935f94b8452116eeaa32805f5750a30a367d56e3259f。
初审源20bde473c0414006b8da33f42ab2417f300cbcedbc0668dd4f4c9cb0278c5da3的最后预算范围过宽；最终版已限定为已证参数和finite-disc协议，已核对修订及最终哈希。

**结论：最终源通过。** 构造确对每个原非零有理奇c给出保持同一η与selected Taylor field的known-zero修正，并得到所述完整Euler非1相位环。未修改被审源，

## 1. 两条精确distribution与normalization

对z^p=w的全部p个根，绝对收敛Li₂/Fourier求和只保留p|m：根和贡献p，而m²贡献p²。因此

Σ_(z^p=w)η_z=p^−1η_w，
Σ_(z^p=w)F_z(τ)=p^−1F_w(pτ)。

G=F−2F(2τ)也给ΣG_z=p^−1G_w(pτ)。所以D_p=T_p−p^−1I满足η(D_pc)=0，以及正文G_(D_pc)=[G_c(pτ)−G_c(τ)]/p。系数为p^−1，不是1或p；此规范已独立复算。

这里是对每个方向恒真的已知zero-period identity，没有将某个未知η_c=0作字符/Galois投影。

C∞是π²乘periodic odd Bernoulli行。若w=e(x)、0<x<1，其全部preimages代表为(x+r)/p，0≤r<p，均不在B₁跳点。直接相加

Σ[1/2−(x+r)/p]=1/2−x，

故C∞T_p=C∞I，C∞D_p=(1−1/p)C∞。原非trivial M-roots及其preimages都不等于1，所以没有漏掉endpoint convention。

## 2. 与doubling重标相容及整条orbit消除

R_N是奇N=pM上的inverse doubling。z↦R_Nz将z^p=w的preimage集合双射到z'^p=R_Mw，故R_NT_p=T_pR_M；自然嵌入I同样相容。

于是ĉ=p/(p−1)(I−T_p)c确有η_ĉ=η_c，且

G_ĉ=[pG_c−G_c(pτ)]/(p−1)。

对每个整数k，R_N^kĉ仍等于同一known-zero修正作用在R_M^kc上。由C∞T_p=C∞I，得到C∞R_N^kĉ=0。这里运算的是已知rational/Bernoulli identity，既不要求η_(R_M^kc)=0，也没有推断那条关系。

B_N=(I−2R_N)^−1是有限geometric sum，故C∞B_Nĉ以及C∞R_NB_Nĉ都为0；这正好杀掉一般两尺度方案的Δ行，不是仅杀C∞ĉ一次就擅自推广。

## 3. full scalar固定的homogeneous部分

A_N+B_N=I保证target的η coefficient仍精确为1。已审coset公式只使用odd level N、torsion index算术和Eichler变换，不要求所有indices primitive，因此适用于ĉ中的旧M-roots。

A_N+2R_NB_N=0给C^N forcing固定。原η_c=0消去∞的log-half-mode，而整条orbit上的C∞消除使constant half-mode也为0。故C^Nf†−f†是Legendre homogeneous解且为o(Q^1/2)，只能恒零。

本环节使用完整原函数空间及同一η，没有把ambient forcing的+1直接提升为scalar固定。

## 4. trace表达与实际Taylor字段

由(I−2R_N)T_p=T_p(I−2R_M)并在两侧取合法inverse，得B_NT_p=T_pB_M，I同样；A亦然。这严格给出

f†=H/(p−1)[pG_u(τ)−G_u(pτ)+pG_v(2τ)−G_v(2pτ)]，

u=A_Mc、v=B_Mc。因此新N-roots完全被trace消掉，selected Taylor coefficients仍属于原K。p−1及finite-order inverse只加入固定rational denominators。

关于最小Taylor field，rational单位重标与Gal(K/Q)的单位作用交换，故这个线性构造等变。下一节的primitive-N非零检测实际上不需要η=0：即使η产生analytic/log项，也不能取消那个非整数primitive exponent。因此构造在全部odd方向上单射，不能仅在一个假设的η-kernel上理解。

由此新Taylor series的Galois stabilizer恰等于原方向的stabilizer；原canonical map也忠实，所以最小Taylor field保持。这里共轭的是已知代数系数数据，没有共轭未知数值η关系。

该scalar field结论不意味着完整forcing representation、cover degree或rank没有增长；正文另行登记level4pM，未据此免费减去那些复杂度。

## 5. primitive N部分与精确target/infinity阶

p∤M时，每个primitive M-root的p个preimages中，唯一一个在μ_M内，其余p−1个的order恰为pM。旧I项只支持order M，所以v̂=p/(p−1)(I−T_p)v在primitive N点的coefficient就是−p/(p−1)乘非零旧v系数。不同旧roots的preimage集合不相交，不能互相抵消。

oddness及N奇保证非零primitive支持中存在odd代表a*。选择最小这样的a*<N。最高尺度cusp coefficient at numerator a*只可能来自odd divisors；proper odd primitive支持小于a*而为0。imprimitive参数的numerator与N有公因子，任意正整数倍及加N倍后仍不能成为与N互素的a*。

因此target的a*/(2N)项真实非零，原尺度在2N格点的numerator为even而不能取消。gcd(a*,2N)=1，所以原target阶恰2N，而不只是divides2N。

∞相应项为(N+a*)/(2N)，约去2后分母恰N。结合已经证明的C^N固定，实际∞阶恰N。θ后续integer shifts及half-mode都不可能取消该项。

## 6. 完整Euler返回与真实−1相位

b奇、b∤N使z^N≠1且z≠z^−1。实际C-cyclic空间由C^N−I消掉，所以已审Chebyshev inverse合法。L=lcm(N,b)时full四块压缩给a=v_input、b_block=0、κ=0。

最后target period不是形式上丢弃：其一次跳跃Pβ(0,κ)=0，dyadic原模块target无pole，单值的一次Euler target germ实际全纯，第二次闭target Pochhammer于是为0。故完整scalar (BA)^L Y†=Y†。

L/N是大于1的奇数，故2N-root沿此ordinary-origin返回的phase为−1。A与B^(2N)也固定，base finite cusps可填。

但所有生成元modN winding仍为0。folded core的唯一A-cycle给全部origin cusps的N-root phase1；target宽2N允许N-root延拓。N≥9且∞不填，所以同一物理t=λ/16的root省点R≤25π/32<e继续成立。这不是容量突破。

## 7. actual首频、good-prime witness与辅助p

旧两尺度有效numerator A_eff中的4和−32已审准确。新trace的F(pτ)把Lambert denominator m²变成n²/p²，因此

A†(n)=pA_eff(n)/(p−1)−p²1_(p|n)A_eff(n/p)/(p−1)。

若m*是A_eff首非零index，则n<m*时两项都为0；n=m*时第二项即便p|m*也取更小index而为0，故首频仍为m*、coefficient乘p/(p−1)。没有通过trace免费增加到pm*。

对充分好ℓ∤2pM，divisibility by2、4、p保持，且A†(ℓn)=σ_ℓA†(n)。原首频LCM/Frobenius论证于是给真实首ℓ² witness at t-index2m*ℓ及good-prime leading rate1/m*。Euler kernel在该固定倍数ℓ的index是unit，不能取消它。

ℓ=p或其它固定rational denominators属于另外的有限集合，不能从这个moving-good-prime论证中偷删；原一般LCM界仍给它们至少单位open discs的收敛。

## 8. exact bad-prime成本与最终范围修正

若odd ℓ∤pM，可选(d,2pℓ)=1且A_u(d)≠0的最小d；CRT保证存在。n=ℓ^k d始终odd且不被p整除，trace/dyadic其它scale无项，实际nome coefficient恰为p/(p−1)乘F_u在该index的coefficient。

periodic Lambert boundedness反证因此适用。固定factorp/(p−1)即使ℓ|p−1，也只改变固定valuation，不阻止无界子列；结合原LCM下界和integer nome/H变换，物理t-radius恰为1。

当参数分母为这个odd primeℓ，双kernel实际penalty为2[1+1/(ℓ−1)]logℓ，已超过logR<1。β=1/3、3∤pM的log27例子正确。

初审源最后的“当前协议不能给正预算”未重申上述参数限制，容易覆盖尚未计算的pM内bad primes。最终源已明确：该负预算仅适用于§7已证ℓ∤pM的参数及其它地方原unit finite discs；参数primes在pM内仍须新账本，不在本稿排除范围。

## 9. 认证终点

构造本身对每个原非零有理奇c有效，只用原η_c=0及恒真的Kubert零关系。选定scalar Taylor field保持，但auxiliary torsion/forcing level变为4pM；首频、cover与其它成本不得任意沿用旧值。

已得到实际非1相位环，仍有最终root-N障碍；并未得到rank/cover免费折扣、完整最小分母、任意参数负预算或CDT正净量。
