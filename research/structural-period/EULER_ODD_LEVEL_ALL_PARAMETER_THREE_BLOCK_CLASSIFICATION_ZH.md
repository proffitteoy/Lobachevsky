# 奇 level 任意互补 Euler 参数的三段词完整分类

2026-10-01 03:37 UTC。完整分类已独立审读通过；保持先前六分之一完整排除稿冻结。

## 0. 精确结论

M≥3奇数，f为非零canonical primitive圆分方向，**只假设原一条η_c=0**，故原f的target实际阶恰M。任意0<β<1，Y=T_(1−β)Tβ f。对任意整数m,n,r，

B^m A^r B^nY 在origin经有限覆盖全纯

当且仅当以下之一成立：

- r=0 且 M|(m+n)
- r≠0 且 M|m、M|n

特别所有BAB⁻¹候选在任意互补参数下均排除；不仅β=1/2或1/6、5/6，也不需c_(4a)=−c_a。没有把原origin步长放大成Mr。

本定理仅分类一个origin块的三段词，不分类任意长交错词；偶M未覆盖。

## 1. 任意实际可填返回都满足的有限 forcing 必要条件

记W为实际代数forcing h=L₂f的有限分支空间，Φ忠实，X,S为origin/target酉矩阵，X^M=S^M=I，h=Φv，Xv=v。令P=M⁻¹ΣX^j、T=Σ(M−1−j)X^j，z=e(β)、s=2−z−z⁻¹>0。

对任意word的完整双Euler forcing向量w=(a,b,c,d)，置

k=(X−z⁻¹)c+(z⁻¹S−I)d，R=P(S−I)k。

若对应Y返回可填，已审完整forcing最高log必要性给R=0。于是N_h=log(D₀^M)/M在该向量上为

N_h w=(p,k,0,0)，
p=P(S−I)b+(T/M)(S−I)k。                            (1.1)

这里Δ²w=(M²R,0,0,0)=0，故logarithm只保留Δ/M。又

(X−I)p=−(S−I)k。                                  (1.2)

完整forcing返回的单log函数必须为常数：Y可填与L₄Y=Θ²K(h)给Θ²a(x)=0。两次origin周期的精确规范和非零Taylor multiplier遂使第一次实际Euler period Pβ(p,k)为常数。

局部target注入引理对**所有**0<β<1成立：P_(β,1)q=0 ⇒ Sq=q。其理由是source forcing非整数target指数λ>−1，局部Beta multiplier B(λ+1,1−β)非零；详见 `EULER_SIXTH_PARAMETER_FULL_ORIGIN_EXCLUSION_ZH.md` §3。该引理没有用β=1/6，也没有用z+z⁻¹=1。

由(1.2)，(B₁−I)(p,k)=(0,(1−z⁻¹)(p−Sk))。因此q=p−Sk为S固定，进而

SXp=p。

对于本奇M canonical forcing，正确level2M torsion作用给(SX)^M=−I_W，两个parity sector均包括在内，见同稿§4。因此p=0，且(1.2)同时给Sk=k。

左乘P到(1.1)，使用R=0，便得到最关键的实际函数必要行

P(S−I)b=0。                                        (1.3)

这里既没有强迫full四块坐标固定，也没有假设period row满秩。它从真实scalar可填推出，并在实际forcing quotient中成立。

## 2. 三段词的第二块完全显式，与左侧target次数无关

令H_n(S)=(S^n−I)/(S−I)，按Laurent多项式解释，适用于全部整数n。初始e=(v,0,0,0)。完整D₁迭代给

K(D₁^n e)=s H_n(S)v，

同时其a=v、b=0。D₀作用时c,d不变，所以每一步b增加同一K；负整数亦通过逆迭代成立。最后D₁^m不改变b。因此

第二块 b(D₁^m D₀^r D₁^n e)=r s H_n(S)v。           (2.1)

这不是有限word扫描，亦不要求r为M倍数。

若r≠0且该返回可填，(1.3)、(2.1)给

0=rs P(S−I)H_n(S)v=rs P(S^n−I)v。

s>0且Pv=v，所以PS^nv=v。S酉、P为正交投影，范数等号迫

S^nv=v。                                          (2.2)

## 3. 从实际forcing固定回到唯一原η关系下的canonical阶

(2.2)给δ=B^nf−f为Legendre齐次解。原η_c=0使B^M f=f。选正整数q使M|nq，则

(I+B^n+⋯+B^((q−1)n))δ=0。

B^n在Legendre二维齐次空间上unipotent，上述算子所有特征值为q，因此可逆，δ=0。这里调用已独审 `EULER_FULL_MONODROMY_ZH.md` §7.3 的精确阶定理：canonical 非零 primitive 方向在唯一 η_c=0 下，target 收敛展开含非零 primitive 指数 a₀/M，gcd(a₀,M)=1，故实际最小 target 阶恰为 M，不只是某个 nominal torsion level。于是 M|n。任意改过输入或加入 oldform-neutral 的对象不自动适用这个精确阶结论。

此处只用原η_c这一个数值关系，没有把任何其它torsion η置零，也没有作用Galois共轭。

M|n使B^nY=Y，所以B^mA^rB^nY=B^mY。已审pure-target返回origin定理给该枝可填当且仅当M|m。反向M|m,n时各步均固定指定Y，当然可填。

若r=0，则word直接为B^(m+n)，同一已审定理给M|(m+n)。分类完成。全部整数符号均包括：H_n 对负 n 是 Laurent 多项式，D₀ 的负 r 用逆迭代；n=0 自动属于 M|n，此时只需 M|m；m=0 且 r≠0 时只需 M|n；m=n=0 时任何 r 均是原点固定返回。r=0 独立按 M|(m+n) 处理。

## 4. 六分之一period问题的最终意义

原六分之一自由符号最高核是真实的，但只是最高层的kernel。最高层消失后，其全部剩余有限部分若同时满足可填，就会触犯(1.3)的finite-forcing正交投影障碍。故不存在需要另假设未知period独立性的剩余非零方向。

该结论不计算每个E_n的数值，也不证明某个单独E_n transcendental。它证明整组log¹条件无法与非退化三段word同时成立。

## 5. 真正尚未排除的机制与可执行接口

### 5.1 偶level

若共同level使(SX)可能有eigenvalue1，中心符号环节只能推出p∈Fix(SX)，不能推出p=0。这给具体下一步：在**实际**共同forcing模块中先计算E∞=ker(SX−I)，再在允许的原/neutral像内联立

R=P(S−I)k=0，
p=P(S−I)b+(T/M)(S−I)k∈E∞，
(S−I)(p−Sk)=0。

通过这些完整有限forcing必要式后，才值得计算target整数simple-pole残数及真正Euler finite parts。必须保留实际quotient和原单一η协议；不能以自由symbol里的E∞存在便声称有实际候选。

### 5.2 至少两个分开的origin块

对更长word如B^m A^r B^n A^t B^q，第二块b为多次origin增量之和，(2.1)不再是单一rsH_n(S)v。当前通用必要条件仍为p=0、Sk=k（特别P(S−I)b=0），但不同增量可能代数抵消，本稿未判其真实kernel。

可执行的下一步是对**整族参数**递推完整(a,b,K)，先求上述实际forcing行的kernel/cokernel；不应继续扫描β=1/6的单origin三段词或更多小conductor。

当前定理不证明这些替代机制成功，也不保证容量/算术净量改善。主猜想与任意长mixed-word稳定子仍未完成。

## 阅读导航

[独立审读与准确范围](EULER_ODD_LEVEL_ALL_PARAMETER_THREE_BLOCK_CLASSIFICATION_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
