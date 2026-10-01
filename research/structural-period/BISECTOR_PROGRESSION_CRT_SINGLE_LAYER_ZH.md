# 实际 single-p pivots 的同时 CRT：整段双层全部去掉，系数高度明确为 exp(r)

2026-10-01。已独立审读通过，准确范围见配套审读。仅用原K中的tails和actual increments，无 Hankel inverse。本稿建立全prime整格、全embedding界及非零选择；所得显示范数证书仍为正，不宣称完成原猜想或证明实际优化不可能。

## 1. 把真实increment pivots放在不会制造别的double-p层的progression

取increment index k≡1 mod35。则k+1≡2 mod35，所以

3(k+1)−1≡0 mod5，3(k+1)+1≡0 mod7。

对k充分大，这两个数都是composite。另一方面，对任意r≥k+1、p>2r的good prime，前置step residue说明ΔA_k(q)的double-p层只可能出现在

p=3(k+1)−1 或 p=3(k+1)+1。

因此上述progression的每个increment在每个充分大good p>2r都满足

v_𝔭(ΔA_k(q))≥−1 对全部𝔭|p。 (No-double)

这适用于全部固定原方向q，不要求B₁(q)≠0。

## 2. 该progression里仍有真正single-p unit pivots

ACTUAL_INCREMENT_OBSERVABILITY 的证明有两个直接且需明确的扩展：

(a) primitive-state窗口可扩大为 p/6+C<k<p/2−C。因为x=(3k+1)/p在(1/2,3/2)内时

v_p(B_k)=floor(2x)−floor(x)=1；

且p>2k仍保证S_k系数整、圆周平均1保证primitive。高于p的一层之外无贡献，因为p²>6k+2。

(b) 把output行改取间隔35的indices。limiting observation matrix使用R_infty的35次幂。所有正且互异的eigenvalues的35次幂仍两两不同，ell仍在每个eigenline上非零。故新的observation determinant仍是非零K(k)函数。沿k≡1 mod35取seeds，排掉p=5,7后，固定次数的模p exceptional-root计数保持成立。

因此存在仅依赖M,q的固定常数H₂>H₁>0和有限bad-prime集合，使r充分大时，固定长度的index集合

J_r={k:r−H₂≤k≤r−H₁， k≡1 mod35}

对于每个good rational prime 2r<p≤3r+1、每个𝔭|p，至少有一个k∈J_r满足

v_𝔭(ΔA_k(q))=−1。 (Unit)

选择H₁足够大使全部k<p/2−C；因p≤3r+1，r−H₂>p/6+C对大r自动成立。H₂−H₁容纳原模p例外次数所需的固定数目seeds和全部sampled outputs。于是所有primes共用同一个fixed-size block。

## 3. 一个明确的同时 CRT，系数不是未经估计的存在量

先固定非零整数原方向q。置n=floor((2r−1)/3)、d=r−n；用QUADRATIC_TAIL_FILTER的原域auxiliary u_r^(base)，其period系数1，并且

v_𝔭(u_r^(base))≥−1 对所有上述p和𝔭|p。

令P_r为这些good rational primes的乘积；log P_r=r+o(r)。

对每个p，(No-double)使a_(p,k):=pΔA_k(q)在p上方全部local rings整；(Unit)说明它们在O_K/pO_K中生成单位理想。p不分歧，因此该环是有限域的直积，逐𝔭求解再CRT即可找到 residues e_(p,k)∈O_K/pO_K，满足

Σ_(k∈J_r)e_(p,k)a_(p,k)=−p u_r^(base) mod pO_K。

对每个固定k再对所有rational p作CRT，得e_(r,k)∈O_K，匹配这些residues。取O_K一个固定整基，令每个坐标代表处于[0,P_r−1]，则对全部实embeddings

|σ e_(r,k)|≤C_K P_r。 (Height)

这是真正的同时系数height上界：J_r大小固定、C_K固定，没有隐含随r变化的指数。

定义

u_r^(0)=u_r^(base)+Σ_(k∈J_r)e_(r,k)ΔA_k(q)。

它仍是period coefficient1的原K form。每个窗口p处，乘p后余项为0 modp，故u_r^(0)在全部𝔭|p整。所有其它primes由原D_r清除，因为e_(r,k)整且k+1≤r。因此全prime合法格为

(D_r/P_r²)u_r^(0)∈O_K。 (Full)

相对于原highest-index格，整个窗口两层均已去掉；log Norm((D_r/P_r²)O_K)=7h r+o(r)。

## 4. 严格的非零选择，不假设CRT选中的form非零

固定任选k_r∈J_r。原真实distinct-rate渐近保证ΔA_(k_r)(q)=ΔJ_(k_r)(q)最终非零。另取

u_r^(1)=u_r^(0)+P_r ΔA_(k_r)(q)。

(No-double)使新增项在全部窗口prime处整，所以(Full)也适用于u_r^(1)。两者之差非零，故可在K中作exact zero test，选择

v_r=u_r^(0) 若u_r^(0)≠0，否则取u_r^(1)。

这样v_r最终无条件非零，并始终是同一Xi_q的period coefficient1 form。选择不需要测试未知period，也不把有限精度近零当成exact zero。

## 5. 全embedding预算及当前的严格停点

各embedding运输后的原direction有固定ratelambda_sigma∈[1/16,1)。同一exact form给

σv_r=−Xi_sigma+E_(sigma,r)。

Quadratic base error为poly(r)lambda_sigma^(2r/3+O(1))；J_r中的indices为r−O(1)，而(Height)和额外P_r项给

|E_(sigma,r)|≤exp[(max{(2/3)loglambda_sigma,1+loglambda_sigma}+o(1))r]。

因为lambda_sigma≥1/16>e^(−3)，最大值总是1+loglambda_sigma。故

|E_(sigma,r)|≤exp[(1+loglambda_sigma+o(1))r]。 (Arch)

在指定Xi_q=0的假设下，v_r非零且适用指定embedding的(Arch)。若该lambda<e^(−1)，这证明其指数小量；其它embeddings必须按max{0,1+loglambda_sigma}计入，不能一概继续称bounded。

把实际全prime格(Full)与这些arch界结合，所得显示证书指数是

7h+1+loglambda_id+Σ_(sigma≠id)max{0,1+loglambda_sigma}。

即使取最有利的lambda_id=1/16及其余bounded，这个数也至少7h+1−log16>0。因此这套受控CRT构造仍未给norm contradiction；正的是这个明确证书的预算数值，不是实际v_r norm的下界，也不证明所有更好的CRT选择不存在。

真正新增的是：同一原sequence、全部q方向、全部窗口primes、完整两层取消、明确同时coefficient height、全embedding代价及exact nonzero选择已经闭合。进一步需要更小的CRT/插值height或其它实际prime层的可用结构。

## 阅读导航

[独立审读与准确范围](BISECTOR_PROGRESSION_CRT_SINGLE_LAYER_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
