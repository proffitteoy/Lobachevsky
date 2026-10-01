# 最短正向双 origin 词 BABAB：奇 canonical level 全参数排除

2026-10-01 04:17 UTC。已独立审读通过。依赖已审primitive-torsion忠实forcing基及完整OC准则，不进行word/level目录扫描。

## 结论

M≥3奇数，c∈Q^((Z/M)×)为非零奇primitive canonical系数方向（c_(−a)=−c_a）；任意0<β<1，Y=T_(1−β)Tβ f。则BABABY在origin不能经有限覆盖全纯。特别此最短含两个分开的origin块的正向word不能提供新填点。本证明不额外使用η_c=0，当然覆盖原单一η协议。

## 1. 全参数group-ring式

在原完整输入或其实际forcing商中均可取X=A₀、S=A₁，Xv=v。置s=4sin²πβ>0、C=XS。把双Euler四块压成(a,b,κ)，其中κ=(X−z⁻¹)c+(z⁻¹S−I)d。精确递推为

A:(a,b,κ)↦(Xa+(S−I)b,b+κ,κ)，
B:(a,b,κ)↦(a,b,Sκ+F_s a+G_s b)，
F_s=(X−I)²+sX，G_s=(X−I)(S−I)−sI。

从(v,0,0)逐式相乘，word BABAB 给

a=sSv+(1−s)v，
b=s[C+(2−s)I]v，
κ=s[C²+(1−s)C+(s²−3s+1)I]v。                   (1.1)

若实际Y返回可填，已审OC1与OC2特别给forcing中的

P(S−I)b=0，(S−I)κ=0。                            (1.2)

仅用这两条必要条件即足够，无须放弃任何更低log条件来宣称成功。

## 2. 进入真实忠实primitive parity sector

已审 `EULER_PRIMITIVE_TORSION_FAITHFUL_FORCING_BASIS_ZH.md` 的最终源 ec44ddb7… 给canonical实际forcing在level2M的primitive parity(1,0) sector投影

v'=−2U((I−2R)⁻¹c)。

这是非零有理奇系数的pure-axis向量，支撑在(a,0)，a为mod2M奇数且gcd(a,M)=1。其primitive symbols modulo oddness在C上真正独立；X,S均保持该sector。故将(1.1)–(1.2)投影后成立，且可以按实际独立basis比较support。

以下把v'仍记v，系数记d_a∈Q、d_(−a)=−d_a。标准primitive odd-basis内积使X,S酉；P仍为FixX正交投影。

## 3. 所有M≠3：轴支持与有理结构形成矛盾

在torsion列指标上

C(a,0)=(−3a,2a)， C²(a,0)=(5a,−4a)，
SC(a,0)=(−3a,−4a)， SC²(a,0)=(5a,6a)， S(a,0)=(a,2a)。

M奇、a为unit时，除原v以外，这些向量的第二坐标均非0 mod2M，唯一可能例外是SC²项在M=3。模oddness不会将非零第二坐标变成0。

因此M≠3时，(S−I)κ的axis部分严格为

−s(s²−3s+1)v。

v≠0、s>0迫s²−3s+1=0，两个可能值均为有理数域上的二次无理数。

另一方面OC1除去s是

P(S−I)(C+2I)v−s P(S−I)v=0。

两个向量在已证忠实primitive基中的坐标全为Q（包括P的1/M），而s无理，所以两个向量各为0，特别PSv=v。酉范数等号迫Sv=v；本来Xv=v，于是Cv=v。但该odd level2M空间满足C^M=−I，所以v=0，矛盾。

这里对1、s的线性独立性只用于已知有理forcing坐标，没有Galois化未知η关系。

## 4. M=3退化也完整排除

该parity sector的axis奇空间一维，可取v=e_(1,0)−e_(5,0)。精确mod6计算给

SCv=Cv， SC²v=−v。

于是(S−I)κ的axis部分为

−s(s²−3s+2)v=−s(s−1)(s−2)v。

故仅需s=1或2。这不是数值扫描，而是前述全参数多项式的唯一退化分支。

在这两值上s²−3s+1=−1，而且(S−I)Cv=0，遂有

(S−I)κ/s=−C²v−Sv。

Sv=2e_(1,2)，C²v=−2e_(1,4)，所以右侧为2e_(1,4)−2e_(1,2)≠0。两primitive odd-basis符号并非互为±，独立性已证。再次矛盾。

## 5. 范围与算术

定理只处理BABAB这一整族（任意奇M、任意非零canonical奇方向、任意互补参数），不处理任意B^mA^rB^nA^tB^q，也不处理偶M或改变后的neutral输入。

未改原Taylor对象或其分母规范，未产生新填点或新容量。下一建设性任务仍须找通过完整OC1–OC4的更长/不同参数word，或者进入even-level的Fix(SX)机制；不能把某一最高channel核认作成功。

## 阅读导航

[独立审读与准确范围](EULER_SHORTEST_TWO_ORIGIN_ALL_PARAMETER_EXCLUSION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
