# 原物理参数自伴族：完整 Arch、2/3 整化及全素数预算

2026-10-04。本文只给native新族自己的全局费用，不把旧族318.111548直接借给它。采用同一N12目标period和原共同正密度，所有source、两个实嵌入、完整顶部和实际内部determinant都保留。局部正长度带因子与全局支付相加后，当前安全upper是341.9304278562947，仍比旧族318.111548高；尚无正预算。

## 1. 原生 trial 与真实物理范数

令alpha=1/6，X=x^6,Y=y^6,t=XY,v=X−Y。对K≥0、0≤j≤K，m=2(K−j)，置

`C_j^L=(1−t)^(2j) P_(2j)(v/(1−t))`，
`P_(K,j)^native=C_j^L P_m^(4j+1,alpha−1)(2t−1)`。

Plus用K=k，minus用K=k−1再乘A1=X²−Y²。全部均为有理多项式。沿用R=1+XY取真正边界代表B(P)，令g=B(P)−P；g/R也为有理多项式。

物理域满足 |v|≤1−t，故角Legendre绝对值≤1。令

`F(t)=(1−t)^(2j) P_m^(4j+1,alpha−1)(2t−1)`，degree F≤2K。

精确Jacobi norm为

`∫_0^1 t^(alpha−1)(1−t)F(t)^2dt`
`= Gamma(m+4j+2) Gamma(m+alpha)`
` /[(2m+4j+alpha+1)m! Gamma(m+4j+alpha+1)]`。            (1)

固定alpha的Gamma比值使(1)在所有m,j范围内至多多项式增长。另由Markov，在F的最大点附近有长度c/(K+1)²的区间保持至少半个最大值，而 `t^(alpha−1)≥1`、该区间的(1−t)积分至少其长度平方的一半。因此

`||F||∞²≤C(K+1)^4 ∫ t^(alpha−1)(1−t)F²`。

于是所有原生P的真实sup仅为poly(k)，不用把原dxdy误换成Duffy Dirichlet权。minus的|A1|≤1不增二次率。

## 2. 归一化与边界换基只变次二次项

Legendre角leading coefficient为

`d_j^L=binom(4j,2j)/4^j`，d_0^L=1，

其与旧Chebyshev d_j=4^j/2仅差多项式因子。径向原边界值为

`V_new=P_m^(alpha−1,4j+1)(3)`，`lambda_new=d_j^L V_new`。

用两个正二项式和逐项比较。旧V的项是

`binom(m,i)2^i binom(m+4j,m−i)`；

新V相应项将第一个binomial变为binom(m−5/6,i)，第二个变为binom(m+4j+1,m−i)。有

`c(m+1)^(-5/6)≤binom(m−5/6,i)/binom(m,i)≤1`，
`1≤binom(m+4j+1,m−i)/binom(m+4j,m−i)≤4K+1`。

因此lambda_new与旧lambda在每列上只差poly(k)，所有列相乘得到

`Σ_all log lambda_new=(CJ/2)k²+O(klogk)`，CJ=8log2+2pi。             (2)

模R时角Legendre的Laurent展开具有正系数，leading为d_j^L。因此归一化beta仍是plus原S_j和minus原A_(j+1)的unit三角变换，完整边界det仍为2^k，点态大小仅poly(k)。由(1)(2)，指定关系xi_q=0时真实Schur determinant依旧满足

`log b_native≤−CJ k²+O_q(klogk)`。                                  (3)

### 2.1 raw 实际内部的完整 wedge 率

把T_(2l)展开成Legendre P_(2j)；正交积分给每个系数绝对值≤4j+1。乘上模R的角normalizer比值后，从旧S_l到新beta_j的逆三角系数仍为poly(k)，且只使用j≤l。结合旧全tail下界

`lambda_(K,j)^old≥C_(K,u)/2`，j≤u，

以及新旧lambda的多项式比较，原Legendre边界整列换基后，native的全部实际P/lambda误差仍只有poly(k)范数。于是与旧wedge完全相同，raw D满足

`log|Norm det D_raw|≤(2CJ−8log2)k²+O_q(klogk)`。                     (4)

反向也成立。原生算子满足

`A_alpha=D_(alpha,X)+D_(alpha,Y)+lambda(X+Y)`，
`D_(alpha,X)=X(1−X²)∂²+[alpha−(alpha+2)X²]∂`。

Plus仍用∂XY A恢复f′；原点式变为lambda b0+(1+alpha)f″(0)。Minus的精确恢复式变为

`(lambda X²+2(1+alpha))h0=X² S+2(1+alpha)h0(0)`。

在 `X=i sqrt(2(1+alpha)/lambda)=iO(1/k)` 求值，再用偶多项式Chebyshev展开与Markov，仍仅付多项式因子。因此(4)实际上是等号至O_q(klogk)。这是raw有理内部的Arch率；它尚未支付其全局分母。

## 3. 全局2、3清除量必须显式支付

Angular Legendre用2^(2j)清整。径向任意系数是整数binomial乘 `binom(m−5/6,s)` 的和。对p=2、3，该后者的分子各项均为p-unit，因此

`v_p binom(m−5/6,s)=−s−v_p(s!)`。

对p>3它是p-integral。故安全且只含2、3的径向clearer为

`c_rad(m)=6^m 2^(v2(m!)) 3^(v3(m!))`，
`c_(K,j)=2^(2j)c_rad(m)`。                                            (5)

(5)保证cP、cB(P)、cg及cg/R全整。它不是声称所得整多项式primitive：可能有真odd content，任何抵扣都要另外证明。

两sector恰有 `Σm=2k²`、`Σ2j=2k²`。用v_p(m!)=m/(p−1)+O(log(m+1))，得到

`Σ_all log c_(K,j)=2 log(24sqrt3) k²+O(klogk)`。                     (6)

记D_int为整列cg的真实Gram，则严格有

`det D_int=(prod c_j)^2 det D_raw`。

两嵌入Norm额外费用为

`4Σlogc_j=8log(24sqrt3) k²+O(klogk)`
`         =29.81887979745600…k²+O(klogk)`。                          (7)

这项不能因为分子和分母形式上都含列尺度就免费消除；raw entries在2、3确有poles。只有在原完整整block中另证共同因子后才能抵扣。

## 4. 原全素数clearer及第一层 F 仍合法

整列cg与旧族有同一degree，原c_j顶部行clearer及ell_k底部clearer因此逐项适用。真正b仍精确是

`b_native=Z_native/[C_k det(ell_k D_int)]`。

已证 `log C_k=60k²+o(k²)`、`s logell_k=96k²+o(k²)`，两个嵌入合计312k²。加入(4)(7)，未作high-prime抵扣的完整upper为

`[312+2CJ−8log2+8log(24sqrt3)]k²+o_q(k²)`
`=359.9304278562947…k²+o_q(k²)`。

原第一层F可以在native新族重新证明。具体见 `DVR_DEGREE_KERNEL_TRANSFER_ZH.md`：p>3的raw列全整，精确高physical系数kernel自动是DVR直和项；其Q维数等于旧canonical lowdegree维数。无需旧G0坐标在p处可逆。故原全部高prime类仍有logF=6k²+o(k²)，Norm省12k²，降至

`347.9304278562947…k²+o_q(k²)`。                                   (8)

该步骤保所有2、3、小prime、detD新numerator primes和完整顶部。

## 5. 原生plus反射的新增正长度共同因子

采用 `SELFADJOINT_EIGENLATTICE_RESONANCE_ZH.md` 已审的实际反射与lift结论。对高带p≡1mod6，n=(p−1)/6、r=4k−n，native plus有

`L_+=k−floor(r/2)`

个原始独立列，其模p反射后的quotient每变量degree≤N−r−2。写真实f=fbar+p h。对原moments逐项：

- E_L整，因为fbar乘boundary和W1仍达不到pole指数n，p h的single pole也被支付
- D_LL整，因为bar×bar和bar×h均无pole，而p²h×h至多double pole
- D_LH至多single pole，K完全保留

完整底部rank证书故给plus至少2L_+共同p层，作用于原Z和真实U。另一sector可保旧nu_-；两sector D严格正交，因此可以在同一个block合并。新增量相对于plus旧nu_+=k−r为

`2L_+−nu_+=k+(r mod2)`。

这里只有p≡1mod6类，不能当成全部高prime。PNT按模6求和给新增rational factor

`Σ_(p≡1 mod6) [k+(r mod2)]logp=3k²+o(k²)`。

其Norm省6k²。当前安全、完整、同一新辅助数的upper最终为

`logNorm den(b_native)`
`≤[294+2CJ−8log2+8log(24sqrt3)]k²+o_q(k²)`
`=341.9304278562947…k²+o_q(k²)`。                                   (9)

这是对native新族的完整账，不是拿旧318.111548减去新局部因子。两者属于不同辅助数。

## 6. 仍开放的真实改进

(9)尚未胜过旧族，更未接近CJ。可改变结论的数学输入包括：native整多项式格的实际odd/2,3共同因子、完整Mellin矩的真实normalizer抵扣，以及minus的更多全阶反射配对。固定条数coefficient strips不等于固定rank，不能只凭“degree超出3”就把minus缺陷计为O(1)。本稿未支付任何这样的未证收益。
