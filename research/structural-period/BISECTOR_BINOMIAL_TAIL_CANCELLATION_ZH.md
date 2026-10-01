# 一个实际整系数增长滤波：完整移动双层消去，但正尾版本指数增长

2026-10-01。已独立审读通过，准确范围见配套审读。无 Hankel 逆、无数值拟合。这里确实在原 A_n(q) 上取消一整段 moving-prime 双层，随后严格判定该具体正尾构造不能作为小量。

## 1. 比共同窗口更精确的 step residue

先清固定有理分母，固定非零整数方向 q，B₁(q)≠0，排除已审 moving-prime 稿的固定坏素数。固定 n≥1、d≥0，r=n+d。设 rational prime p 满足

2r<p≤3r+1，p²>6r+1。

对任意 0≤j≤d，p>2(n+j) 使原 P_(n+j) 系数p整。前置证明逐字给

p²a_(n+j) ≡ C_p(q)·1_{3(n+j)+1≥p} mod𝔭，𝔭|p，

其中 C_p(q)≠0，且与j无关。低于阈值时径向和没有j=p那项，故double-p首层为0；并非假设全部条目都有同一首层。

若 c_0,…,c_d∈O_K、Σc_j=1，令 integral tails t_j=Σ_(i=j+1)^d c_i。设

k=ceil((p−1)/3)−n。

当1≤k≤d时，精确有

p² Σc_j a_(n+j) ≡ C_p(q)t_(k−1) mod𝔭。 (Step)

因此 top-layer cancellation 的实际条件是该tail在p处为0，不是某个孤立Beta因子为0。

## 2. 用显式 binomial tails 同时取消整段 primes

取 ceil((n+1)/2)≤d≤2n，r=n+d，N=3r+1。定义

t_j=binom(N,3n+3j+1)，0≤j<d，
c_0=1−t_0，c_j=t_(j−1)−t_j (1≤j<d)，c_d=t_(d−1)。

所有c_j都是整数，Σc_j=1。令

F_(n,d)=Σc_j J_(n+j)=Xi+u_(n,d)，u_(n,d)=Σc_j a_(n+j)∈K。

对§1的每个p，2r≥3n+1，故1≤k≤d。在t_(k−1)=binom(N,L)中，

L=3n+3k−2<p，N−L=3(d−k+1)≤3d≤2r<p，
p≤N<2p。

于是 v_p(t_(k−1))=1，直接由三个 factorial 的p层可见。因此(Step)给

v_𝔭(u_(n,d))≥−1 对全部 𝔭|p。 (Cancel)

这取消了每个窗口prime的double-p层，覆盖全原K，而非仅一个selected prime。整数共同格D_r在这些p原有两层，所以可合法除掉∏_(2r<p≤3r+1, good)p：

[D_r/∏p]u_(n,d)∈O_K。

因此在这套全prime显示格中确实取得 h r+o(r) 的log norm节约；其余所有prime仍由D_r清除，没有漏掉新分母。这里不宣称这是最小分母，也没有cofactor numerator的新primes。

## 3. 此正尾版本的真实误差反而指数增长

整体变号使原固定方向J_n最终正。已审 distinct-rate Laplace 给

J_n∼C λ^n/n，C>0，1/16≤λ<1，
ΔJ_n∼−(1−λ)C λ^n/n<0。

t_j均正，所以实际 summation by parts 恒等式给

F_(n,d)=J_n+Σ_(j=0)^(d−1)t_j ΔJ_(n+j)
≤J_n+t_0 ΔJ_n。

若 d/n→δ∈[1/2,2]，Stirling给

lim (1/n)log t_0=F(δ):=3[(1+δ)log(1+δ)−δlogδ]。

F递增，且

F(1/2)=log(3^(9/2)/8)>log16，

最后严格不等式等价于3^9>2^14，即19683>16384。因此 t_0|ΔJ_n|→∞指数地；F_(n,d)最终为负，且

liminf (1/n)log|F_(n,d)|≥F(δ)+logλ>0。

该结论对全部允许M、全部固定非零q（进行整体sign归一）成立，不是某个有限表的坏表现。于是这个真实取消移动分母的正尾 family 严格失败于archimedean小量条件。

## 4. 剩余可能性

给t_j加交错符号仍保留§2每个p的整除性及完整清分母改进，但§3的单号下界不再适用。其真实signed asymptotic、最终非零性和全部嵌入成本必须重新证明，不能根据双层取消就宣称成功。

本构造的价值是把“可能存在moving-prime取消”变成了原数据上确切的整系数无限族，并严密排除其正尾版本。原主猜想仍未证明。

## 阅读导航

[独立审读与准确范围](BISECTOR_BINOMIAL_TAIL_CANCELLATION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
