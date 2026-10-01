# 双积分辅助：低rank整period、饱和radical与真实corner障碍

2026-10-01。已独立审读通过。原M、q、Ξ_q不变。此稿只建立新的结构和必须保留的Schur/arith对象；不移植一变量exterior error。

## 1. 双积分及log-period的精确消去

由compact integral有

Ξ_q=∫_[0,1]² R_q(xy)dxdy，R_q(u)=Q_q(u)/Φ_M(u)。

写R_q(u)=Σ_(n≥1)a_n u^(n−1)，a_n=Σθ qθ sin(nθ)/sinθ₁。a_n周期M且平均为0。对非负a,b均为M倍数，

I_(a,b)=∫∫x^a y^b R_q(xy)dxdy
={Ξ_q−Σ_(n=1)^a a_n/n²，a=b；
  [S₁(b)−S₁(a)]/(b−a)，a≠b，}
S₁(t)=Σ_(n=1)^t a_n/n。                              (1)

证明：积分项为Σa_n/[(n+a)(n+b)]。a=b时利用周期性平移；a≠b时partial fractions中的共同Dirichlet-convergent log sum严格相消。没有新增Li₁或log2 period。

用已审固定sign correction把R_q换成R_q^+=Q²S/Φ_active；其与R_q之差为固定polynomial，所以(1)的period coefficient不变，只有明确代数moment项改变。R_q^+在[0,1]非负且除有限点外正，在全部实embedding同样成立。

## 2. Period matrix全Smith单位与显式饱和basis

取整数basis f_(i,j)=x^(Mi)y^(Mj)，0≤i,j≤D，N=(D+1)²。其positive Gram满足

G=Ξ_q B+A，A∈Mat_N(K)，
B_(ij,kl)=1_(i+k=j+l)。                              (2)

按weightd=i−j分组。每组沿(i,j)→(i+1,j+1)是一条链，选其起点作为representative，并选所有相邻差

g_(i,j)=f_(i,j)−f_(i+1,j+1)
=x^(Mi)y^(Mj)(1−(xy)^M)，0≤i,j<D。                  (3)

每条链的“起点+相邻差”是integer-unimodular basis；合并全部链仍unimodular。representatives共k=2D+1，(3)共D²。因B只依赖weight，

B ~_Z diag(P_k,0_(D²))，

P_k是weightd与−d配对的permutation matrix。因此B非零Smith factors全部为1，rank恰为2D+1，radical lift (3)整且饱和。这个结论对所有primes成立。

## 3. Radical的实际普通Hilbert tensor block

(3)的product把分母清掉：

W(u)=(1−u^M)²R_q^+(u)∈K[u]，
C_(ij,kl)=Σ_a W_a/
[(M(i+k)+a+1)(M(j+l)+a+1)]。                         (4)

所以C为固定多个ordinary-Hilbert Kronecker products之和，而非log moment矩阵。cross block也因一个1−u^M清除Φ_active而为明确polynomial moments。C在全部embedding正定。

(4)不自动给出sum的inverse或Smith；不能把单个Hilbert inverse的整性转移给这一加权和。

## 4. 物理corner必须保留

令X=x^M、Y=y^M，则full polynomial space为0≤i,j≤D的X^iY^j，而radical为(1−XY)P_(D−1,D−1)。它在真实corner(1,1)为0。

令S_G为G相对于radical block C的Schur complement，作用在k个chain representatives上。每个representative在corner的值为1，记ℓ=(1,…,1)ᵗ。则

λ_corner(D):=min_{p(1,1)=1,deg_X,deg_Y≤D}∫p²dμ
=1/(ℓᵗS_G⁻¹ℓ)。                                    (5)

这是整个Schur矩阵的一个确切constrained mode，不能当作exterior-root evaluation。

若R_q^+(u)在u=1的零阶为h（固定、非负），则在corner附近density与
X^(1/M−1)Y^(1/M−1)[(1−X)+(1−Y)]^h可比。因此tensor Jacobi endpoint-Christoffel估计给常数c,C>0使

cD^(−4h−4)≤λ_corner(D)≤CD^(−4)。                     (6)

上界用全square固定Jacobi weight控制；下界限制到一个固定corner小square，并用[(1−X)+(1−Y)]^h≥(1−X)^h(1−Y)^h，再应用degree-D tensor endpoint norm。所有constants只依赖固定M,q、embedding。

因此至少一个Schur eigenvalue不能按exp(−cD)衰减。但k随D增长，(6)没有决定其余mode或detS_G；不能仅据一个corner mode宣布整个family失败。

## 5. 全部cofactor成本的一条精确公式

在第2节的unimodular basis中写

A=[[A_E,U],[Uᵗ,C]]，S=A_E−U C⁻¹Uᵗ。

在指定Ξ_q=0时，A=G正定，故C、S、A均非奇异。period constraints等价于x_E∈O_K^k。这里明确令Γ={x∈K^N:Ax∈O_K^N，x_E∈O_K^k}。定义full module

𝔍=S O_K^k+O_K^k+U C⁻¹ O_K^(D²) ⊂ K^k。

相对covolume均以对应O_K^n为1。与前述finite-module proof相同，严格有

|Norm(detA)|covolΓ=|Norm(detS)|/covol(𝔍)。            (7)

所以radical growing determinant的leading容量不能免费计入；真正需要一并控制的是整个k×k Schur spectrum与(7)的actual cofactor module，含detC带来的新primes。

固定sign-correction的coefficient分母和各embedding constants在后续growing-rank determinant/lattice预算中必须保留；“固定”不自动意味着总费用为O(1)。

本稿没有证明这些growing-rank对象的完整arith/capacity不等式。它只确认了无新增log period的双积分构造、全Smith单位的低rank B、显式饱和radical及不能回避的corner mode。用完整Φ_M(xy)-ideal替换(3)可把零集移出真实square，但会改变complement与moment inverse问题；不能作为同一matrix的免费替换。

## 阅读导航

[独立审读与准确范围](BROWN_BIVARIATE_PERIOD_UNIT_SPACE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。
