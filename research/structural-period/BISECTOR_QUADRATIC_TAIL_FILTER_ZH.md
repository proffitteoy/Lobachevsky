# 低高度 quadratic tails：原 period、真正小量及整段移动双层取消同时成立

2026-10-01。已独立审读通过，准确范围见配套审读。与失败的binomial-tail family不同，这里的全部coefficients只有polynomial高度。它提供同一原对象的完整无限辅助数，但现有显示范数预算仍不足，不能视为主猜想证明。

## 1. 显式整数coefficients，保留period 1

固定M及非零整数原方向q，整体变号使J_n(q)的最高端point首项正。取d=d_n、r=n+d，使d/n→delta≥1/2，delta有限，并要求2r≥3n+1（边界delta=1/2可取d=ceil((n+1)/2)）。

定义

t_j=9(n+j+1)²−1=(3(n+j)+2)(3(n+j)+4)，0≤j<d，
c_0=1−t_0，c_j=t_(j−1)−t_j (1≤j<d)，c_d=t_(d−1)。

显式地，c_0=2−9(n+1)²；中间c_j=−18(n+j)−9；c_d=9r²−1。因此c_j∈Z且Σc_j=1，并有Σ|c_j|=O(r²)。

同一实际form为

F_n=Σ_(j=0)^d c_j J_(n+j)(q)
=J_n(q)+Σ_(j=0)^(d−1)t_j ΔJ_(n+j)(q)
=Xi_q+u_n，u_n=Σc_j A_(n+j)(q)∈K。 (Form)

没有归一化division或新Hankel numerator primes。

## 2. 真正的全窗口、全prime-ideal cancellation

先假设B₁(q)≠0，排除前置moving-prime证明的固定坏primes。对每个

2r<p≤3r+1，p²>6r+1，

及每个𝔭|p，exact step residue给

p²u_n≡C_p(q)t_(k−1) mod𝔭，
k=ceil((p−1)/3)−n，1≤k≤d。

因为p≠3，所以p只能是3(n+k)−1或3(n+k)+1。因此

t_(k−1)=[3(n+k)−1][3(n+k)+1]

恰含一个p因子。于是v_𝔭(u_n)≥−1。该论证是原完整A_n上的顶层取消，覆盖全部𝔭|p。

令P_r为窗口中good rational primes的乘积。原完整格D_r=2T L_(3r+1)L_(6r+1)在这些p恰含p²，因此

(D_r/P_r)u_n∈O_K。 (Lattice)

所有其它primes仍由D_r处理。PNT给

log Norm((D_r/P_r)O_K)=8h r+o(r)，h=[K:Q]。

这相对于该最高index r的完整moment格节约h r+o(r)；没有声称优于原低index n的D_n，也没有把此显示格当成实际最小ideal。

若B₁(q)=0，前置step首层已经为0，此窗口的same single-p上界仍成立；因此(Lattice)亦可取固定坏集合外全部窗口primes。此时“新增取消”不能归功于filter，它来自原方向已知首层消失。

## 3. 同一实际filtered error仍指数趋零且最终非零

已审原渐近给J_n∼C lambda^n/n，C>0，1/16≤lambda<1。于是

ΔJ_(n+j)/J_n→(lambda−1)lambda^j 对每个固定j。

对全部n足够大、j≥0，原渐近还给一致上界

|ΔJ_(n+j)|/J_n≤C'lambda^j n/(n+j)。

而t_j/n²=9(1+(j+1)/n)²−1/n²。在j<d=O(n)中它一致有界；d→∞。故由geometric domination和逐固定j极限，

Σ_(j=0)^(d−1)(t_j/n²)ΔJ_(n+j)/J_n
→9Σ_(j≥0)(lambda−1)lambda^j=−9。

所以

F_n∼−9n²J_n∼−9C n lambda^n。 (Actual)

这是真实signed form的非零渐近，不只是绝对值upper bound。最终F_n<0且F_n→0，真实指数仍lambda。

在指定原关系Xi_q=0的假设下，u_n=F_n是最终非零的原K小代数数。

## 4. 全部实嵌入和净量边界

整数coefficients在所有embeddings相同。各σ运输后的原J序列有固定最大率lambda_sigma<1；Σ|c_j|=O(r²)给所有filtered error趋0。所以

σu_n→−Xi_sigma，全部conjugates bounded。

此处没有共轭任何未知period关系。最终非零只由指定embedding的(Actual)提供。

但是该完整显示证书的指数成本为8h(1+delta)，principal gain为log(1/lambda)≤log16。delta≥1/2迫前者≥12h，因此这套新格尚不能赢norm。新的真正收获是取消移动prime层、保period、非零小量、bounded conjugates四项已经同时成立；进一步必须降低同一u_n的实际完整denominator，或构造真正更快而同样有算术控制的filter。

## 阅读导航

[独立审读与准确范围](BISECTOR_QUADRATIC_TAIL_FILTER_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
