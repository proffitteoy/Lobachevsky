# ordinary平方弦的良好有限域纤维：初等spread与Katz GL(R)

2026-10-01。新的全参数结果，已通过独立审定，见 [PRIMITIVE_ORDINARY_FINITE_FIELD_KATZ_REVIEW_ZH.md](PRIMITIVE_ORDINARY_FINITE_FIELD_KATZ_REVIEW_ZH.md)。依赖本目录已审 [PRIMITIVE_INDUCED_IRREDUCIBILITY_ZH.md](PRIMITIVE_INDUCED_IRREDUCIBILITY_ZH.md) 的char0弦结构。本稿另证good-p几何群，绝不将无限PV群的稳定性当作已知。

## 0. 固定对象和结论

固定M=2^k>=8及一个本原角，R=M/4、e=R+1。将真实弦除leading coefficient正规化为首一g；将平方相位写成H=kappa g²，kappa为原域中的正实非零数。有限常数扩张后可定义全部分支资料；几何群的结论不依赖这一步常数扩张。

存在有限个有理坏素数集合S_M,a，使每个p不在其中、每个相应几何有限域纤维具有：

1. g覆盖群S_e，H覆盖群S_e wreath C2
2. 去掉两条常数/Kummer线的rank2(e-1)局部系统F_p几何不可约
3. 取规范pure perverse对象N_p=F_p(1/2)[1]后，其convolution几何和算术Tannakian群均为GL(e-1)=GL(R)，必要时在定义character的有限域扩张上表述

本稿不证明这一群等于char0 C(n) difference-PV群，不证明circle-dual joint群或实际tensor求值，也不从有限域trace非零推modp分母层非零。

## 1. 不可复合的显式有限坏素数证书

前稿已证明g在C上不可复合。对e的每个非平凡有序因子分解e=ab，a,b>1，作如下有限代数构造。

将可能分解正规化为g=h composed k，其中h、k首一，degree分别a、b，k(0)=0。此时k的全部正次系数必须是g(v)^(1/a)在无穷处展开的正次多项式部分；常项为0。这只用有限个binomial系数，分母是有限整数。称所得唯一候选为k_a。

再从j=a-1到0依次选h_a的系数，使g-h_a(k_a)的v^(jb)系数为0。首一性使这些选择唯一且都在原数域；任何真正分解必等于此候选。令

R_a(v)=g(v)-h_a(k_a(v))。

不可复合性保证R_a不为0，选其一个非零系数eta_a。排除所有构造分母及eta_a非零范数的素因子，并取p>e。则在Fbar_p上任何非平凡分解仍可作相同正规化，仍由相同截断展开和三角算法唯一恢复；但其remainder保留非零系数eta_a，矛盾。

因e的因子分解有限，这给一个有限坏素数集合，在其外gbar几何不可复合。该论证不需要假定整个char0 Galois群自动稳定；也没有参数扫描。

## 2. 几何primitive加transposition直接给S_e

前稿给一个非零simple critical value c，且-c不是critical value。置D(T)=disc_v(g(v)-T)。在固定有限数域E中收纳c，排除g、g′判别式、leading coefficient、c、D′(c)、D(-c)及全部所需分母的非零范数素因子；并取p>2e。

于是gbar、gbar′都保degree且根简单，cbar非零，Dbar在cbar为简单根且Dbar(-cbar)不为0。其局部tame inertia给单个transposition。gbar(v)-t不可约，故几何monodromy传递。

上一节几何不可复合还保证该传递作用primitive。理由是：若有非平凡block system，对应中间函数域。Lüroth给中间域Fbar_p(k(v))；原多项式在无穷处只有一个完全分歧的pole，所以可将这个中间生成元正规化成多项式，并得非平凡gbar=h composed k，与上一节矛盾。p>e确保整个覆盖可分，且所有涉及的degree与无穷分歧均为tame。

最后给出不靠有限群分类的群论：取该transposition在primitive群中的全部共轭，把每一对被交换点作为图的一条边。图的连通分支是群的不变block system，且至少一条边存在，所以primitive性迫图连通。连通图的边transpositions生成完整S_e。因此good-p几何群恰为S_e，尤其2-transitive。

这里是在每个good-p几何纤维独立证明，不把char0 monodromy稳定当作黑箱。

## 3. H的wreath及reduced Ind对象也在good-p成立

在s线上同时看gbar(v)=s与gbar(w)=-s；联合群两投影均S_e，cbar小圈给(transposition,1)。正规闭及满投影迫联合群为S_e×S_e。t=s²再交换两块，得到S_e wreath C2。

rank-e置换表示去掉常数线得到不可约L。因为cbar在L为reflection、在负拉回为恒等，两者不同构；index2推前Ind(L)几何不可约。完整H置换表示去掉两条平方cover常数/sign线恰为这个F_p，不是另一个同rank的候选。

所有结论在Fbar_p上成立。为在某个有限域上定义全部coefficients、characters及half Tate twist而扩大有限常数域，不改变几何群。坏有理素数集合仍有限。

## 4. 非零singular support没有乘法稳定

char0的非零singular support是

S={kappa c_i²: c_i为g的critical values}。

所有g critical points在相邻simple实根之间，c_i实且非零，kappa>0。因此S为有限非空正实集合。若zS=S，则z为正实，有限置换又给z为根单位，所以z=1。

这项性质也有显式finite spread。先排S中不同元素之差及各元素的范数素因子，使它们在good-p保持不同且非零。对S的每个非恒等置换pi，候选乘数z由一对元素之比决定。char0中不可能同时满足z s_i=s_pi(i)，故至少一个对应代数差非零；排其范数素因子。有限个置换只增加有限坏素数。

因此good-p的Sbar也没有非平凡乘法稳定，F_p及其middle-extension perverse对象不可能与非平凡乘法translate同构。这里使用的是全部非零branch squares，不能只用某一个最大值在有限域中谈大小。

## 5. 两端特征及convolution维数

取辅助素数ell不等于p，用Qbar_ell系数。在t=0，F_p的+1、-1特征各e-1次；在无穷，特征为全部2e次单位根除去+1、-1，各一次。由于p>2e且finite covering的全部ramification indices为2或2e，均为tame，局部monodromy半单。

每个非零critical point给一次simple ramification。critical squares若相同，局部monodromy是对应互不相交transpositions之积，drop为其个数。被删的常数/sign两线在非零位置都unramified，故drop不减。总共有e-1个critical points，因而

sum_(x in G_m) drop_x(F_p)=e-1。

所有Swan为0。G_m的Euler characteristic为0，故底层middle-extension sheaf的compact Euler characteristic为-(e-1)；perverse位移[1]将其变为正e-1，Katz convolution fiber dimension恰e-1。不能把原lisse rank2(e-1)冒称convolution维数。

F_p来自有限置换系统的直和因子，取标准有限阶算术结构后pure weight0；middle extension保持纯性。N_p=F_p(1/2)[1]为Katz规范pure weight0 perverse对象，且几何不可约，不是Kummer sheaf。

## 6. Katz Theorem17.1的全部条件

选order 2e的primitive Kummer character chi，在足够大有限域上定义；因为e>=3，chi不是±1。

对F_p twist by L_chi后，0处特征chi、-chi均不为1，所以没有unipotent部分。无穷的特征被chi^(-1)相乘，原谱中chi恰出现一次，因此恰有一个特征1，半单Jordan块为Unip(1)。再以t->1/t交换两端，得到

F(0)_unip=Unip(1)，F(infinity)_unip=0。

第3节给几何不可约，第4节给无非平凡乘法translate，第5节给纯性、非Kummer及维数e-1。于是Katz作者稿Convolution and Equidistribution第81–82页Theorem17.1逐项适用，得到几何和算术convolution群均为GL(e-1)。

Kummer twist是乘法convolution的tensor自同构，因为mu^*L_chi=L_chi external-product L_chi且单位delta_1保持；inversion也是乘法群自同构。因此这个群结论可传回原N_p。没有声称它可无条件跨到char0差分PV群。

## 7. 有限坏集合与结论边界

有限坏集合包括：固定系数分母；p<=2e；第1节每个candidate-composition remainder的所选非零系数范数；g、g′判别式；c、D′(c)、D(-c)的范数；第4节support差和乘法置换测试的非零范数。全部只依赖固定M及角，不依赖n。若需同一M全部本原角，取有限并仍有限。

本稿新增的是ordinary对象在good-p的严格Katz GL(R)入口。与circle GL(r+1)相比，R=2r；r>1时两derived ranks不同可成为后续joint群研究的输入，但本稿没有完成char0桥、Goursat前提或实际tensor周期核。r=1同rank情形尤其不能自动排除对角关系。

原raw的modp² lift、系数state与triangle pairing、所有嵌入净量仍是独立账目。

一手定理：[Katz作者稿](https://web.math.princeton.edu/~nmk/mellin329.pdf)，Chapter17，Theorem17.1，第81–82页。已逐读其pure、translate及两端unipotent条件；本稿不使用其后等分布章节替代跨特征PV稳定。
