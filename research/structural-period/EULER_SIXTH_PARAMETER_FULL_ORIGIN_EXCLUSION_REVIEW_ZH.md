# 奇 level 六分之一候选完整排除独立审读

2026-10-01。审读 EULER_SIXTH_PARAMETER_FULL_ORIGIN_EXCLUSION_ZH.md，SHA256 e8ea89241508aa7760354d23afcb46af060e49140a9ad267df5f2112e22bd770。**定理在所述范围内通过，无需数学修订。** 原源未改动，

结论严格限于奇 M≥3、非零 canonical primitive奇方向 c_(4a)=−c_a、β=1/6或5/6及 word BAB⁻¹。其实际 origin返回不能经任何有限覆盖全纯；不推出其它参数、偶level、更长word或完整主猜想。

## 1. 已审局部接口的精确使用

配套 EULER_SIXTH_FIRST_EULER_CONSTANT_OBSTRUCTION_ZH.md（源 a03ffaa6d9cee48debed1ca54ec2d6d68a5e6e4c49c7617bcda77405adce37e6）的独立审稿已逐项证明：完整 origin logarithm 给(p,k,0,0)；Pβ(p,k)为origin ordinary analytic；若Y_g可填，则 Θ²所杀的例外仅容许 forcing 单log coefficient 为常数，故 Pβ(p,k)本身为常数；其target差恒零通过实际局部Pochhammer注入得到 q=p−Sk 是S固定向量。

局部注入仅作用于当前真实代数forcing：target非整数指数λ>−1，Euler Beta对角非零，整数simple-pole项另行保留。没有采用 full period map满秩、未证period独立性或形式符号独立性。

## 2. 关键 parity 恒等式确在完整level2M成立

按已审torsion convention，列指标作用为

X=[[1,−2],[0,1]]，S=[[1,0],[2,1]]。

相乘得 SX=[[1,−2],[2,−3]]=−I+N，N=[[2,−2],[2,−2]]。直接乘积 N²=0，且所有entries偶。

因此对每个奇M，整数矩阵恒等式为 (SX)^M=−I+MN；不是只在modM成立。MN每项均被2M整除，故在mod2M上恰为−I。这个计算覆盖全部torsion点及两个parity sectors，无须假定轴点或primitive支持后再补齐其它轨道。

在奇符号空间中 e_(−a,−b)=−e_(a,b)，所以该word的M次方作为整个空间的operator确为−Id。某些自反torsion符号在奇商中为0，不造成例外。

## 3. 为什么该operator恒等式能下降到实际forcing

明确取 level2M 普通torsion符号到实际函数的线性映射

e_(a,b) ↦ L₂[H E_(a/(2M),b/(2M))]。

REPORT §6 的两个实际函数变换给 X,S 的纯torsion permutation，外加 H、τH 的齐次cocycle项；这些项都被同一个单值 L₂消去。因此该映射确为两个生成元的 equivariant map。E_(−p)=−E_p也保证它经过奇符号商。

原 canonical普通/2-old输入先用 G_w=F_w−4Σ_(z²=w)F_z精确改写为level2M轴向量，未改变指定函数或forcing。故其实际分支空间W是上述 equivariant 像的一个不变子空间。完整operator恒等式 (SX)^M=−Id遂传到实际像并限制到W，无需自由符号独立。

这一步是“恒等式向quotient下降”，不是“某个符号向量非零向quotient下降”。所用 X,S 仍是已核自由lifts T²,U₂的 monodromy；没有将模群中心−I的另一theta character规范偷偷套入。equivariance直接来自实际 H E_p变换及L₂杀齐次项，所以符号负号已经有实际函数依据。

## 4. 从局部必要条件到实际非零矛盾

origin固定关系为 Xp=p−Sk+k=q+k。因为Sq=q，立即有 SXp=q+Sk=p。结合实际 (SX)^M=−Id，得到 p=−p，所以p=0（特征0）。

再次直接求和：PT=M(M−1)P/2；又候选最高核给P(S−I)k=0。于是

Pp=−P(S−I)u=−v+Pu。

p=0给Pu=v。W的monodromy有限，确可同时酉化X,S；因此P是正交投影，u=S⁻¹v给||u||=||v||=||Pu||。Pythagoras分解迫(I−P)u=0，从而u=Pu=v。

所以Sv=v，原本又有Xv=v，进而SXv=v。再次应用同一实际operator恒等式，v=−v，故v=0。

指定实际v确非零：canonical非零c给非零f，f在origin全纯且f(0)=0。若L₂f=0，Legendre ordinary analytic解空间是一维CH；H(0)=1迫f=0，矛盾。该非零论证在真实函数空间进行，不借用formal-symbol非零。

## 5. 可填到常数的例外和全部log条件

本证明正确保留了Θ²的常数kernel：Y_g可填只迫完整 forcing log¹ coefficient 为常数，不能先将该常数置0。一次Euler所有非零Taylor multiplier将“为常数”保持为“为常数”，再由target monodromy差得到必要条件。以上矛盾消灭的是整个常数像可能性，故这个例外没有遗留漏洞。

因此对任何非零候选，完整可填条件不可能全部成立。如果配套ρ₃、ρ₂已为0，实际剩余log¹函数必仍非零；若它们未同时为0，高层已经排除。不要求指出第一个失败的n，也不宣称某个单独E_n是超越数或与原period线性独立。

## 6. 最终评级

完整排除通过，包括full-level parity、实际quotient下降、局部Euler注入、常数例外及正交投影最后一步。证明不额外使用η_c=0，因此覆盖只假设原单一η关系的研究范围，却没有对它作任何Galois/字符投影。

不能推广为任意β、任意neutral修正、偶M、任意mixed word或完整scalar stabilizer的排除，也没有新增几何模板或CDT证书。正文保留这些边界，正确。
