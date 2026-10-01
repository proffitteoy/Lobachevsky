# Ordinary-Hilbert bilinear auxiliary：精确 period rows、uniform nonzero 与固定尺寸 inverse

2026-10-01。已独立审读通过。全程使用完整F=Φ_M∈Z[y]，d=degF=2r，原q与Ξ_q不变。本构造是bilinear pairing，不冒充positive Gram。

## 1. Exact matrix与真正remainder

写原kernel Q_q/F，Q_q=Σq_aν_a F/(y²−2cosθ_a y+1)，degQ_q≤d−2。以dy配对row functions

−logy，F(y)y^i (0≤i<D)

与column functions

Q_q(y)/F(y)，y^j (0≤j<D)。

得到

G=[[Ξ_q,v_fᵗ],[v_g,C]]=A+Ξ_q e₀e₀ᵗ，
A=[[0,v_fᵗ],[v_g,C]]∈Mat_(D+1)(K)，
(v_f)_j=1/(j+1)²，
(v_g)_i=Σ_a (Q_q)_a/(i+a+1)，
C_(i,j)=∫₀¹F(y)y^(i+j)dy。                           (1)

C是ordinary Hilbert moments的固定degree Christoffel transform，positive definite且rational，与q无关。没有额外logarithmic period。

在Hilbert space L²([0,1],Fdy) 中，令f=−logy/F、g=Q_q/F，P_D为degree<D polynomials的orthogonal projection。则

a_D(q):=v_fᵗC⁻¹v_g∈K，
Ξ_q−a_D(q)=〈f−P_Df,g−P_Dg〉。                       (2)

这是实际bilinear remainder，不假设它有固定符号。因为F在[0,1]正且roots全在外部，f∈L²；g在任何未碰F roots的Bernstein ellipse Eρ内解析。对1<ρ<ρ_*，polynomial approximation与Cauchy–Schwarz给

|Ξ_q−a_D(q)|≤C_(M,q,ρ)ρ^(−D)。                      (3)

各embedding同理，定义对应实际integral Ξσ，不共轭未知实relation。

## 2. Exact weighted Galois equivariance

令a_D(a)为q等于第a个unit direction时的(2)。primitive upper representatives a,g取1≤a,g<M/2、gcd(a,M)=gcd(g,M)=1。令ν_g=sin(2πg/M)/sin(2π/M)，且ε(g,a)使ga≡ε(g,a)(ga)^+ modM。

因为C、v_f和moment运算均rational，且

σ_g(Q_a)=ε(g,a)Q_((ga)^+)/ν_g，

严格有

ν_g σ_g(a_D(a))=ε(g,a)a_D((ga)^+)。                  (4)

于是weighted embedding matrix收敛到

R_(g,a)=Cl₂(2πga/M)/sin(2π/M)。                       (5)

这里只对代数approximants应用σ；(5)的各entries是独立定义的actual real periods。

## 3. Regulator matrix非奇异，故approximants eventually为Q-basis

把列a改成signed inverse representative，仅改变determinant一个非零sign，(5)变成odd convolution matrix。其odd Dirichlet-character eigenvalues为

λ_χ=[2sin(2π/M)]⁻¹ Σ_(u∈(Z/M)* ) barχ(u)Cl₂(2πu/M)。

若χ由primitive oddχ*、conductor f诱导，则

λ_χ= [f/(2iM sin(2π/M))] τ(barχ*) L(2,χ*)
       ∏_(p|M,p∤f)(1−p barχ*(p))。                  (6)

证明：先对Li₂作primitive finite Fourier transform，得到τ(barχ*)L(2,χ*)。对额外的unit restrictions按squarefree divisors作Möbius inclusion–exclusion；root-of-unity distribution Σ_(j=0)^(t−1)Li₂(z e^(2πij/t))=t⁻¹Li₂(z^t)给因子(f/M)∏(1−p barχ*(p))。odd parity使Li₂的cos部分消失，故除以i得到Cl₂。所有级数绝对收敛。

τ非零，L(2,χ*)由绝对收敛Euler product非零，且|pχ*(p)|=p>1，所以每个factor非零。因此R非奇异。

结合(3)–(5)，存在D₀(M)，所有D≥D₀时代数embedding matrix非奇异。因此

{a_D(a)}_(a primitive upper) 是K的Q-basis，
a_D(q)≠0 对每个非零rational q。                     (7)

这不是原one-row period Q-independence结论：一般不能对未知numerical relation应用σ，且(7)只针对有限D的代数approximants。

## 4. Actual cofactor ideal：保留非对称结构

令s=−a_D(q)、z_f=C^(−T)v_f=C⁻¹v_f。D≥D₀时detA=s detC≠0。rank-one stack格

Γ={x:Ax∈O_K^(D+1)，x₀∈O_K}

使用相对Minkowski covolume（基准O_K^(D+1)为1）。与已审module argument完全相同，但A⁻¹第0行现在是s⁻¹(1,−z_fᵗ)，所以

|Norm(detA)|covolΓ=|Norm(s)|/Norm(𝔍)，
𝔍=O_K+sO_K+Σ(z_f)_i O_K。                           (8)

z_f为rational vector，与q无关。若指定Ξ_q=0，则(3)使s在该embedding指数小；其它embedding中σ(s)=−a_D(σ-direction)=Eσ−Ξσ，保持未知Ξσ的实际情况。

## 5. Growing inverse化成固定d×d整数block

置N=D+d，H_N=(1/(i+j+1))_(0≤i,j<N)。其inverse为整数矩阵，显式formula为

(H_N⁻¹)_(i,j)=(-1)^(i+j)(i+j+1)
 binom(N+i,N−j−1)binom(N+j,N−i−1)binom(i+j,i)²。

令B为basis {1,y,…,y^(d−1),F,yF,…,y^(D−1)F}在monomials中的coefficient matrix。B整数unitriangular，因此

T=B⁻¹H_N⁻¹ ∈Mat_N(Z)。

令P_D为T的前d行、后d列构成的d×d block。Jacobi complementary-minor identity给detP_D=±detC/detH_N，所以detP_D是非零整数。通过block elimination，C⁻¹的全部分母整除detP_D；这不是对任意压缩作unimodular假设，而是对完整H_N B的inverse取精确complementary block。

这里P_D的尺寸d固定，不随D增加。其entries由上述integer Hilbert inverse与固定F的整数除法明确给出；不含Cauchy permanent。

## 6. Log vector只付一个LCM，而非两个

令m_log=(1/(j+1)²)_(0≤j<N)。H_N⁻¹m_log是−logy在degree<N polynomial空间的L² projection系数。shifted Legendre L_n∈Z[y]满足

∫₀¹L_n²dy=1/(2n+1)，
∫₀¹(−logy)L_n dy=(-1)^n/[n(n+1)]（n≥1）。

n=0贡献1。因为n与n+1互素，n(n+1)整除ℒ_N。故

ℒ_N H_N⁻¹m_log∈Z^N。

在H_N B的方程中把前d个basis系数置0，并通过后d个moment方程的自由项补齐，固定block P_D求解即给

ℒ_N det(P_D) z_f∈Z^D。                              (9)

这直接支付log projection的实际分母。再取固定C_q使Q_q coefficients整，且注意degQ_q≤d−2，则C_qℒ_N v_g全整。所以安全地

C_qℒ_N²det(P_D) s∈O_K，
−logNorm(𝔍)≤r[2logℒ_N+log|detP_D|]+O_(M,q)(1)。       (10)

(8)仍是exact arithmetic identity；(10)只是一个明确但可能不sharp的upper，不能把cofactor primes丢掉。

## 7. 已解析的arith结构与尚未胜出的常数

由于F|y^M−1，B⁻¹的entries按固定M的division recurrence一致有界。integer Hilbert inverse formula给maxentry≤2N·256^N，故

log|detP_D|≤dD log256+O_M(logD)。                     (11)

因此本构造已经把整个cofactor问题降到linear-in-D高度与固定尺寸P_D的精确content，消除了旧D²层面的未知permanent。

但当前安全bound(10)还不能胜出。即使假装detP_D没有任何成本，两个LCM的norm费仍为2rD，而Bernsteinellipse参数对unit-circle roots满足ρ_*≤3+2√2、logρ_*<2。于是用(3)、(10)直接组成的充分指数仍为正。不能把(7)的nonzero或(11)的linear height误报成已证明Milnor conjecture。

真正剩余的是(8)中固定-block cofactor ideal的精确prime cancellation，以及是否能加强同一bilinear error；不是再计算growing squared-Hilbert determinant或遗漏new primes。

## 阅读导航

[独立审读与准确范围](BROWN_CYCLOTOMIC_BILINEAR_HILBERT_AUXILIARY_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。
