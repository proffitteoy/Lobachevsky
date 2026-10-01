# 低高度 quadratic tails 独立审读

2026-10-01。审读 BISECTOR_QUADRATIC_TAIL_FILTER_ZH.md，SHA256 d6b24a04e8214502bb7123b38a868f38bcde6bfd917d16d0c04e02be22c24147。**完整算术消去、同一period、真实小量及全部共轭结论通过，无需数学修订。** 源稿保持不变，

## 1. 规范与实际原对象

正文明确固定非零整数原方向q。任意固定非零有理方向可先乘一个固定整数清分母；这不改变原关系问题或任何指数。如果坚持保留未放大的原q，显示清分母整数须另乘这个固定因子，不能将它删去。只改变固定O(1)费用。

t_j=9(n+j+1)²−1给c₀=2−9(n+1)²、中间c_j=−18(n+j)−9、c_d=9r²−1。直接telescoping核准Σc_j=1。对n≥1及d≥1，前d个系数均负、末项正，甚至有Σ|c_j|=2c_d−1=18r²−3；故系数确只有polynomial大小。

summation by parts给正文(Form)，它作用于同一个完整原J_n(q)=Xi_q+A_n(q)。period coefficient仍精确为1，未除以新整数或任何cofactor，也未换成孤立Beta序列。

## 2. cutoff index及p=3(n+k)±1的精确offset

对于2r<p≤3r+1、p²>6r+1的good p，前置完整A step公式适用于全部indices n,…,r：系数P_i在p整，非径向积分至多一层p；径向只有当3i+1≥p时才有唯一j=p的double-layer。

2r≥3n+1和p>2r给k=ceil((p−1)/3)−n≥1；p≤3r+1给k≤d。若p=3l+1，则n+k=l；若p=3l+2，则n+k=l+1。因此p恰是3(n+k)+1或3(n+k)−1，而不是未经offset核准的3(n+k)。

所需tail正是t_(k−1)=[3(n+k)−1][3(n+k)+1]。两个因子中一个等于p，另一个为p±2。p≠2,3且p足够大时，另一个是p-unit，所以v_p(t_(k−1))=1。此论证不需要失败binomial family的d≤2n条件；任意有限δ≥1/2均覆盖。

对每个𝔭|p，实际p²u_n首层等于C_p(q)t_(k−1)，故为0。good p不分歧，v_𝔭(p)=1，所以v_𝔭(u_n)≥−1同时对全部上方素理想成立。

## 3. B₁=0与全部primes的合法显示格

B₁(q)≠0时排除其非零norm的固定prime因子，使原step首层在全部𝔭上为unit。若B₁(q)=0，Frobenius residue本身恒为0，所有相关原entries已至多single-p；因此同一上界及清分母结论成立。这个分支只须排除导子、2及原固定规范的坏primes，不对零norm作“排除其prime因子”的无意义操作。正文正确指出此时不是filter新创造了该层消失。

原D_r=2T L_(3r+1)L_(6r+1)清全部A_(n+j)(q)，因其indices≤r。c_j都是整数，不增加任何新分母。每个窗口good p在D_r恰有两层；上述全ideal结论允许同时将每个p减一层。其它primes不改，故(D_r/P_r)u_n∈O_K是一个真正全局清分母式。

logD_r=9r+o(r)，窗口prime product的log为r+o(r)，有限固定坏集合及p²阈值不改变leading项。因此显示principal ideal的log norm确为8h r+o(r)。没有把局部节约无证当成actual最小分母，也没有把相对于D_r的节约误称为优于较低index n的D_n。

## 4. 每个固定非零方向的真实signed小量

已审distinct-rate结果给J_n(q)∼Cλ^n/n，整体sign调整后C>0、1/16≤λ<1。对每个固定j，ΔJ_(n+j)/J_n→(λ−1)λ^j。

更重要的是该渐近给所有m≥n足够大的一致上下界：|J_m|≤2Cλ^m/m、J_n≥Cλ^n/(2n)。由ΔJ_m=J_(m+1)−J_m，遂得|ΔJ_(n+j)|/J_n≤C'λ^j n/(n+j)，常数与j无关。

d/n→δ有限使j<d时t_j/n²统一有界；δ≥1/2又保证d→∞。将有限和补成带indicator的无限和，受固定可求和geometric sequence控制，可严格用dominated convergence。每个固定j的t_j/n²趋9，因此极限为9(λ−1)Σλ^j=−9。

J_n/(n²J_n)=1/n²→0，得到完整实际渐近F_n∼−9n²J_n∼−9C nλ^n。系数−9严格非零，不是绝对值upper bound或对finite table的推断。故F_n最终为负并趋0，principal指数仍是λ。

该证明适用于每个固定非零q，包括B₁(q)=0；不允许q随n变化。δ边界1/2通过指定ceil选择满足原精确窗口约束；任何其它有限δ≥1/2也无额外例外。

## 5. 原关系与全部实嵌入

只有在指定Xi_q=0的原假设下才使用u_n=F_n，得到最终非零的原K代数小量。没有将此未知关系施Galois。

对其它embedding，先使用实际代数运输恒等式σA_m(q)=J_(σ),m−Xi_σ。运输后的固定有限角组合仍有所有rates<1，故|J_(σ),m|≤C_σλ_σ^m/m。整数c_j在所有embeddings相同，Σ|c_j|=O(r²)、r=O(n)，所以

|Σc_jJ_(σ),(n+j)|≤C_σ O(r²)λ_σ^n/n→0。

又Σc_j=1，遂σu_n→−Xi_σ，全部共轭bounded。这里保留各embedding自己的真实constant period，没有假定其它Xi_σ为0。

## 6. 显示net预算仍严格不够

r/n→1+δ，所以当前完整显示清分母的norm指数为8h(1+δ)。principal衰减收益为log(1/λ)≤log16，另有的polynomial n因子只给O(log n)而不改指数。

δ≥1/2使成本≥12h，故该显示证书的leading净量仍为正，不能推出整数norm矛盾。这不排除actual最小分母更小，也不声称所有后续低height filters失败。

真正已同时获得的是：同一原period、原完整A上的整段移动层消去、最终非零指数小量、全部bounded共轭及polynomial系数。它确比两种指数增长的binomial-tail family更进一步，但不是原主猜想证明。
