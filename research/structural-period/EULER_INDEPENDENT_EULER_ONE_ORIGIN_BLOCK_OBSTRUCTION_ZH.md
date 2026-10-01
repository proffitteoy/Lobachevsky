# 两个独立 Euler 参数下 B A^r B 的全参数 forcing 障碍

2026-10-01。已独立审读通过。改变实际 kernel 为 T_γT_β，0<β,γ<1，不假设 γ=1−β。本文证明 prime level4p 的已审 (+1,−1) sector中，任意非零 origin-fixed forcing input、任意整数r，B A^r B 都不能产生 origin可填返回。没有 character投影关系或 finite scan。

## 1. 独立参数的完整压缩矩阵

记 z=e(β)、w=e(γ)，
t=(zw)⁻¹，u=z⁻¹+w⁻¹，f=1−u+t=(1−z⁻¹)(1−w⁻¹)≠0。

第一次 Euler full blocks保持 REPORT 的 B₀、B₁。第二次 full blocks为

D₀=[[B₀,B₁−I],[0,I]]，
D₁=[[I,0],[B₀−w⁻¹I,w⁻¹B₁]]。

对 k=(X−z⁻¹)c+(z⁻¹S−I)d，直接乘矩阵得到

A^j：a′=X^j a+H_j(X)(S−I)b+T_j(X)(S−I)k，
      b′=b+jk，k′=k；
B：  a′=a，b′=b，k′=tSk+Fa+Gb，

F=X²−uX+tI，G=X(S−I)−tS+(u−1)I。                 (1.1)

所有integer signs仍按 Laurent H_j、T_j定义。t=1 时正好退回已审 complementary recurrence。

## 2. 所需 forcing 条件仍是必要条件

本节只使用必要性，不声称已重新证明一般双参数的全部 original低log iff。

对 finite algebraic forcing，任意 β,γ 的系数恒等式仍为

L_(β,γ)Y=Θ²(T_γT_βh)，
L_(β,γ)=Θ⁴−x(Θ+1/2)²(Θ+β)(Θ+γ)。

D₀ 与 γ 无关。对其origin整数次绕圈作已审有限差分，最高项仍由 R=P(S−I)k决定；R=0 后，linear origin term来自第一次实际period pair (pvec,k)，
pvec=P(S−I)b+(T/n)(S−I)k。

第二次 origin multiplier 的 ordinary Taylor diagonal (γ)_n/n!处处非零；它在各log polynomial上也是可逆的triangular operator。因此 Θ²后的可填性仍迫 R=0及第一次period P_β(pvec,k)为常数。可能的“forcing本身为constant”例外在当前 global-odd actual module中不存在。

随后只用第一次 Euler 的实际 target局部注入和已审增长界，正如 even criterion §2，得到 (SX)pvec=pvec。当前 S^p=−I无Fix(S)，于是必有

F1=(XS−I)k=0， F2=P[(S−I)b−k]=0。                 (2.1)

这些必要条件没有以γ=1−β为前提。后文仅证明 (2.1) 不可能，所以无需省略或假设任何 original low-log row。

## 3. Prime odd module 的完整 origin compression

令 P=p⁻¹ΣX^j，Q=PSP在Fix(X)上的压缩。该空间由全odd axis A_c与全odd affine B_d张成。记 Dd_b=d_(b/2)，则直接平均给

Q A_c=−B_(Dc)/p， Q B_d=A_(D⁻¹d)。

所以

Q²=−I/p， Q* =−Q。                                 (3.1)

这是整个 origin-fixed space的恒等式，不局限于某个character。actual S=−S_p 的符号已经计入。

## 4. B A^r B 的第二 forcing 行精确降为两标量

初值 a=v、b=k=0，Xv=v。经过右端B及A^r，

a₁=v+fT_r(X)(S−I)v，b₁=rfv，k₀=fv。

再经过左端B得到

k₂=f[tSv+v+FT_r(X)(S−I)v+rGv]。

利用 PX=P、PF=fP、T_r(1)=r(r−1)/2，完整F2等于

f[A_r Q+B_r I]v，
A_r=(r−1)(t−rf/2)，
B_r=fr(r+1)/2−rt−1。                              (4.1)

由 (3.1)，非零kernel至少要求

pB_r²+A_r²=0。                                     (4.2)

## 5. Unit-circle 参数把可能情形严格限制为共振

写 a=π(β+γ)、δ=π(β−γ)，s=sin a，d=2(cos a−cosδ)<0，
α=cos a−rd/2。

除去非零phase e^(−ia)，(4.1) 的两标量为

Â_r=(r−1)(α−is)，
B̂_r=−(r+1)α+i(r−1)s。

若 r≠1，(4.2) 的imaginary部分迫

(r−1)αs[(p+1)r+(p−1)]=0。

最后一个因子对整数r从不为零。若s≠0，必须α=0，但(4.2)的real部分此时是

−(p+1)(r−1)²s²≠0。

所以s=0。由0<β+γ<2，只有β+γ=1，即 complementary case。此时f=σ=4sin²πβ>0，(4.2)迫

rσ=2，因而r≥1。                                    (5.1)

r=1则A_r=0、B_r=−u，只可能u=0；该情形可包含noncomplementary参数。

## 6. r=1 情形由第一 forcing 行立即排除

u=0 时 k₂=f(C−I)v，C=XS。F1要求(C−I)²v=0。C unitary，故Cv=v；又Xv=v，遂Sv=v。S^p=−I迫v=0，矛盾。

## 7. 全部 complementary resonance 的正性排除

只剩 r≥2、σ=2/r。直接将 (1.1) 化简得

k₂/f=[X^r+(2/r)X T_r(X)](S−I)v
      =L_r(X)Cv−rv，
L_r(X)=X^(r−1)+(2/r)T_r(X)。                        (7.1)

若F1成立，则Ck₂=k₂。令h=Cv−v，利用Xv=v及L_r(1)=r，比较

Re⟨Cv,k₂/f⟩=Re⟨v,k₂/f⟩

严格得到 Re⟨h,L_r(X)h⟩=0。

但对ξ=e^(iθ)，θ≠0，直接用有限Fejér和得

r Re L_r(ξ)
 =(2r−1)cos²((r−1)θ/2)
  +cot²(θ/2)sin²((r−1)θ/2)。                       (7.2)

θ=0取连续值r²。右边除了ξ=−1、r even的可能零外处处正。X的阶为odd p，所以−1不在其spectrum。于是L_r(X)的Hermitian part正定，迫h=0。又Cv=v、Xv=v使Sv=v，与S^p=−I矛盾。

所以所有可能的 (5.1) 均被排除。

## 8. 结论与未覆盖范围

对prime odd faithful forcing module的任何非零v∈Fix(X)，包括axis、affine、两者任意complex组合，任意0<β,γ<1及任意整数r，B A^r B 的F1/F2不能同时为零。

这说明直接去掉complementarity不会提供这个最短winding2的origin-return。它不排除多于一个分离origin block的words，不排除不同外侧B powers，也不替代其它kernel的完整period审查。

没有新fixedloop、root预算或CDT增益。对新kernel需保留全部原η条件与算术账本，不能因(1.1)允许complex coefficients就宣布已绕过旧的forcing限制。

## 阅读导航

[独立审读与准确范围](EULER_INDEPENDENT_EULER_ONE_ORIGIN_BLOCK_OBSTRUCTION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
