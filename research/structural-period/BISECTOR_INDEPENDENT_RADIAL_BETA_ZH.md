# 独立径向指数：同一period的两参数族和真正Jacobi/Beta增量

2026-10-01。已独立审读通过，准确范围见配套审读。这里不再对耦合circle index作Hankel或CRT求逆；保留原bisector angular Q_n，独立改变radial exponent。给完整代数余项、全prime格和一条explicit Jacobi moment接口。尚未找到赢得范数的径向filter。

## 1. 原period严格保持为1

记m₀=3n+1，Q_n=1+D(P_n)=W_U^n(s₀+s₂X²)为已审原angular权重，n≥1。对独立整数h≥0定义

J_(n,h)(theta)=(sin theta)^−1∫_(rotated triangle)
 r^(2(m₀+h))Q_n(2x/r)/(1−r²) dxdy。

即在原F_n上乘r^(2h)，不是重解circle系统或改变theta。原P_n在两角端点仍为0，circle mean仍为1，所以同一个角分部积分给

J_(n,h)=Xi(theta)+A_(n,h)(U)，A_(n,h)∈K。

更具体，m=m₀+h、q(v)=1−Vv(1−v)，若P_n=Σp_(2k+1)X^(2k+1)，置

R_(n,h)(v)=Σ_(k=0)^(m₀−1)p_(2k+1)U^k q(v)^(m−k−1)=q(v)^h R_(n,0)(v)。

则完整余项是

A_(n,h)=−(1/2)Σ_(j=1)^m j^−1∫₀¹q(v)^(j−1)dv
 −∫₀¹(2v−1)²R_(n,h)(v)/[v(1−v)]dv。 (A)

R_(n,h)在两个端点为0，故第二项是polynomial integral。没有半角扩域或vertex inverse。相同simplex展开保证全部系数属于原K。

## 2. 同一对象的完整有限处格

P_n的系数仍由2T L_(2n)清除，与h无关。公式(A)中polynomial degrees至多2m−2，外部j≤m，而且2n≤m。因此

D_(n,h)=2T L_(3n+h+1)L_(6n+2h+1)

同时清掉A_(n,h)及其原域integer directions，包含全部finite primes。所有Galois embeddings把U送到对应原角，原有rational source、P_n和formula(A)一起运输。

若h/n→kappa，则logD_(n,h)=(9+3kappa)n+o(n)。该格仍是上界，不是实际最小ideal。

## 3. 独立radial方向的精确Beta increment

由(r²−1)/(1−r²)=−1，径向多一步直接变成无pole的polynomial integral。置w=2v−1，q(w)=(U+Vw²)/4，

H_U(w)=U²V³ w²(1−w²)²/16，β_n=∫_(-1)^1 H_U(w)^n dw，
E_n[f]=β_n^−1∫_(-1)^1H_U(w)^n f(w)dw。

rho径向积分恰给

A_(n,h+1)−A_(n,h)
=−β_n/[4(3n+h+2)]·[s₀ E_n(q^(h+1))+U s₂ E_n(q^h)]。 (Delta-h)

核算：Q_n(√U/√q)=H_U^n q^(−3n)(s₀+s₂U/q)，simplex的rho积分为1/[4(m₀+h+1)]，余下q幂为q^(h+1)。因此常数和powers均对应原积分。

令x=w²，E_n正是Beta(n+1/2,2n+1) probability average，故

E_n(q^h)=4^(−h)Σ_(j=0)^h binom(h,j)U^(h−j)V^j
 (n+1/2)_j/(3n+3/2)_j。 (Jacobi)

这是实际radial increment的完整row，非孤立Beta猜测。固定n时h是一个真正的affine Jacobi/Beta moment index；circle state只有两个fixed coefficients s₀,s₂。式(Jacobi)的4^h不能独立当作必付dyadic成本：原v坐标的q(v)整多项式与§2格已保留全部取消。

## 4. 两参数原小量的全角真实率

固定有理kappa≥0，在使h=kappa n整数的无限n子列工作。原physical phase乘rho^(2h)q(w)^h，因此max仍在rho=1，并只需在z=w²∈[0,1]最大化

z(1−z)²[(U+Vz)/4]^kappa。

log的二阶导严格负，所以有唯一critical z_kappa∈(0,1)，由

U+[V(1+kappa)−3U]z−V(3+kappa)z²=0

给出。kappa=0时z=1/3；kappa>0时z>1/3。真实率为

lambda_kappa(U)= [U²V³/16] z_kappa(1−z_kappa)²
 [(U+Vz_kappa)/4]^kappa /min{4U²,4V³/27}。 (Rate)

与基本稿相同的circle inverse Laplace，结合radial endpoint和两个w Gaussian，给

J_(n,kappa n)(theta)∼C_(theta,kappa)lambda_kappa(U)^n/n，C_(theta,kappa)>0。

dominant amplitude没有被忽略：物理angular z*=U/q(z_kappa)≤6U/(U+2)<(8+U)/3，且z*>0，所以两种circle分支的原dominant linear polynomial仍严格为正。M3常数S_n分支单独同样为正。

kappa>0时0<lambda_kappa(U)<lambda_0(U)<1，因此全部角的A_(n,h)均趋于各自−Xi，所有原方向的其他conjugates bounded。

## 5. 任意原关系方向的非零范围

基本稿证明kappa=0时全部本原角rates两两不同。有限个lambda_kappa(U_a)连续依赖kappa，所以对每个固定M存在epsilon_M>0，使0≤kappa<epsilon_M时这些rates仍两两不同。

因此对任意这样的有理kappa，以及任意固定非零原integer direction q，唯一最大率项主导，J_(n,kappa n)(q)在上述无限子列最终非零。在指定原关系Xi_q=0时，A_(n,kappa n)(q)即为同一原K的最终非零小量。

本稿没有声称任意大kappa时cross-branch不同角的rates仍不会相等。新增radial参数的全部方向nonvanishing不能无说明继承。

## 6. 单纯径向移位尚不改善现有norm证书

在z=1/3代入phase，得到

lambda_kappa(U)≥lambda_0(U)[(U+2)/6]^kappa
≥(1/16)·3^(−kappa)。

所以指定embedding的gain最多log16+kappa log3，而显示finite-place成本为h_K(9+3kappa)，h_K=[K:Q]。两者差严格正。这个结论仅关闭“直接增加radial monomial且沿用§2格”的证书。

真正新的入口是(Delta-h)/(Jacobi)：可以在独立radial方向设计有explicit Beta moments的Rodrigues或integral filters，同时period系数由filter在1的值准确控制。它不等于原coupled n-Hankel矩阵，也不自动继承其平方滤波界。完整denominator cancellation与新filter的真实signed/nonzero渐近仍须另证。

## 阅读导航

[独立审读与准确范围](BISECTOR_INDEPENDENT_RADIAL_BETA_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
