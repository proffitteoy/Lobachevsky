# 2幂导子的真实弦单值群与单lobe忠实性：独立审稿

2026-10-01。审读 [PRIMITIVE_CHORD_MONODROMY_ZH.md](PRIMITIVE_CHORD_MONODROMY_ZH.md) §§0–7，初审正文 SHA256：75556d2fe54bd3080282a53ac6bd6978a68423a8d3d72f0c7b6ec1eb7ccebaba。

**最终裁决：全文 §§0–7 通过。** §6曾要求补明有理截面、dt/t规范、finite pushforward及Mellin局部化的同对象识别，终稿现已全部落实；下文保留自足补证。特别不能将§6解读为任意代数扩域后的截面求值忠实，也不能从固定振幅moments独立直接推出C(n)独立。§7的circle-dual tensor、实际bad cyclic闭包和radial extension边界必须保留。

## 1. 全部本原角的dyadic系数

M=4R=2^k，R=2^s，e=R+1为奇数。原弦的齐次直线积在2幂情形用f(X)=2T_R(X/2)写成2v Re(1+(zeta-1)v)^R；除去常数2即为本文g。因此所审对象确为原弦，degree e并未更换。

对唯一2-adic点，v_pi(2)=2R。c=zeta-1满足bar(c)=-c/zeta，故(1.1)正确。0<j<R、j=2^t u时，v_2 binom(R,j)=s-t；奇j的括号是一阶，偶j用1-zeta^(2R-j)给精确2^t。相加得到j+2^t+2R(s-t-1)，当t<=s-1严格为正。j=R时1+zeta^(-R)=1±i的赋值为R，leading coefficient恰为单位。j=0系数1。

除leading unit后首一、全整，余数域F2中两个单位均约化为1，得到v^(R+1)+v。该计算仅用zeta为本原2^k根，不限a=1。

## 2. 不可复合与整化

在特征2若F=h composed k且degree a,b>1，则a,b均奇。h′具有正次数a-1，取其一根beta；F′=(v+1)^R迫k-beta的全部根为1，故k-beta=C(v-1)^b。换v=1+y后F=y^R+y^(R+1)必须只含y^b幂，要求b同时整除相邻整数R、R+1，不可能。

特征0复分解正规化为h,k首一、k(0)=0。Laurent展开G^(1/a)的正次数多项式部分就是k的正次项，常项由k(0)=0固定：h(k)^(1/a)=k+常数+O(k^(-1))。这些系数由G唯一的有理运算给出，因而下降至原系数域。a奇使1/a在Z2，binomial系数全2-adic整；于是k整。逐最高次数减去k的幂求h也只作首一运算，h亦整。约化不丢degree，从而与前段矛盾。这同时排除了仅在C上出现、原域看不到的分解。

## 3. special到generic的几何群

F(v)-t不可约且可分，覆盖连通。t=0局部有一个未分歧根0及v=1处的ramification R：t=y^R(1+y)，导数y^R非零。代数闭余数常数下，局部Galois闭包的inertia对这R个共轭根传递，固定另一个根。全群已传递，因此该点稳定子对其余点传递，全群2-transitive。此论证保留wild inertia，不套tame branch-cycle公式。

special group嵌入char0 geometric group的关键不是笼统“良约化”：首一G(v)-t的Gauss约化判别式非零，因为F′与F-t无共同因子，resultant为非零倍数t^R。故判别式在Gauss DVR是单位，所有根在hensel化后的分裂扩张未分歧，且约化根两两不同。分解群同构于residue splitting group。

可先有限扩张常数使char0分裂域的代数常数完全包含于基域；该正则分裂域的arithmetic group此时与geometric group相同。上述单位判别式在常数扩张后仍保持，special的geometric subgroup因此是char0 geometric group的子群。这里只扩大常数以证明C上的群，不把该扩张当作原K上的免费算术下降。

包含一个2-transitive子群便使char0群本身2-transitive。其degree-e置换表示的reduced标准部分V在C上不可约；可用置换表示的自同态维数等于有序对轨道数2来证明：常数线占一份，余下只能是一个重数1的不可约表示。

## 4. 固定低degree振幅：两种独立证明

实根全部简单，所以每个相邻根区间中恰有一个简单critical point；Rolle给至少一个，而导数总degree e-1已被这些不同区间耗尽。g在lobe上符号固定，g到g²在其值域上一一。

(4.1)将有限复signed measure P(v)dv推到紧区间，全部多项式moments为0，由多项式一致稠密性该measure为0。再按g而非g²推前也为0。n=0同时给原始函数Q的端点Q(a0)=Q(b0)，而g(a0)=g(b0)=0。

已实际核Pakovich，Math. Res. Lett.10 (2003)，印刷第402页Theorem1：在P不可复合及这两个端点等式下，全部moments为0迫Q为P的多项式。以该文P=g、Q′=本文振幅P代入，degree Q<=e-1，所以Q只能常数。定理条件完整匹配，不需要借用一般复合moment conjecture。

另一证明直接在两个逆分支上得到P(v+)/g′(v+)=P(v-)/g′(v-)。有理振幅的恒等式可沿整个monodromy继续，2-transitivity使所有分支值相同；degree界给sum P(v_i)/g′(v_i)=0，特征0下每个值为0。因此P=0。该段只是固定振幅结论，尚未涉及n变系数。

## 5. 平方推前后的纯coset循环向量

在s平面删除0及g的critical values和其负值，使s->t=s²为étale二重覆盖。额外删普通点不会缩小原monodromy像，所以V的不可约性保持。平方推前得到Ind(V)，无需声称它不可约。

实际单lobe的g值符号固定，所以相应两个逆分支之差位于同一个s coset，另一个coset分量为0。子群的作用在第一份V上的轨道张成全V；交换sheet的一个loop再给另一份。故该具体cycle的轨道张成Ind(V)。论证针对完整cycle而非一个标量振幅。

de Rham侧是这个cycle局部系统的dual。有限置换表示有自然非退化不变配对，可识别其reduced部分与dual，但不能省略这一对偶约定而把函数谱当作cohomology谱。

## 6. §6必须使用的精确同对象补证

### 6.1 有理截面，不是任意代数扩域截面

若一个定义在C(t)上的有理de Rham截面与该cycle的period germ为零，继续loop后截面在同一基点仍是同一截面，而cycle沿轨道移动。轨道张成整个dual fiber，所以截面为0。

这里不可把C(t)任意扩大为代数函数域后仍声称同样结论：有限monodromy在分裂覆盖会变小乃至平凡，原循环性不再适用。本稿最终需要的C(n)关系经过Mellin对应恰产生C(t)有理截面，故无需该错误强化。

### 6.2 Jacobian与dt/t的准确规范

令H=g²（固定非零尺度不影响以下结论），t=H(v)。实际moment为

I_j(n)=integral H(v)^n v^j dv，0<=j<=e-2。

在普通fiber取有理截面

a_j(v)=H(v)v^j/H′(v)=g(v)v^j/(2g′(v))。

因为dt/t=H′(v)dv/H(v)，a_j乘dt/t正好拉回v^j dv。这是同一积分的投影公式，不是另一个density模型。每个g=s coset中sum a_j=(s/2)sum v^j/g′(v)=0，故两个coset的常数分量分别消失，截面确属于Ind(V)的de Rham部分。

若rho_j(t)dt为实际lobe推前的紧支撑density，则与cycle配对的a_j等于t rho_j。因而n对应作用于a_j的-Theta；等价地，作用于rho_j的分布算子为-(Theta+1)=-partial_t composed t。漏掉这一个1会换掉实际moment关系。

### 6.3 有限推前、middle extension和点支撑

在G_m上，H从A1去掉g的零点给有限映射。有限覆盖的直接像是相应局部系统的middle extension；可在每个branch value分成局部v-v0映到(t-t0)的幂映射检查：常数特征部分全纯，非平凡特征部分为非整数Puiseux，均无附加point-supported submodule。Jacobian density来自源端regular微分，恰给此延拓，不是随意允许有极点的更大meromorphic extension。

在当前char0实单根情形，非零critical point局部ramification为2，Jacobian的非平凡指数是-1/2；因此也可直接检验其属于middle extension。D算子作用仍留在该模块中。

有限g直接像的常数线经平方推前分成平凡及半整数Kummer两个rank1部分。在Mellin约定n=-Theta下，其t^k截面分别被某个n+k或n+k+1/2消去，故是C[n]-torsion；局部化至C(n)全部消失。不可据此删除其它finite-pushforward成分。

### 6.4 尾moment零只可能留下0处distribution

清n分母后设sum p_j(n)I_j(n)=0对全部充分大整数n。把每个lobe measure按H推前为紧支撑distribution，并对其作用p_j[-partial_t composed t]，所得T仍紧支撑且有限阶。它的所有高阶moments为零。

若从N开始为零，则t^N T的全部moments为零；紧支撑distribution的Fourier–Laplace变换是整函数，全部Taylor系数为零迫其为0。因此t^N T=0，T支撑于0。限制G_m后为0，得到对应a_j有理截面的period germ为零。

由6.1和middle extension无点子模，该模块元素为0，而不是仅在某个普通点数值为零。

### 6.5 同一Mellin/Aomoto空间的basis

已实际读Loeser–Sabbah作者稿§1.2第7–8页Theorem1.2.1、Lemma1.2.2及§1.3第11页(1.3.2)–(1.3.3)：t对应shift，-t partial_t对应n；局部化后与源端扭曲de Rham复形由投影公式同构。此处源端连接正是d+2n dg/g，微分形式就是v^j dv。

其polynomial exact算子是g Q′+(2n+1)g′Q。Q degree h时最高项系数为h+(2n+1)e，在C(n)中非零；故唯一降度到degree<=e-2。g的各简单根处的有理pole也可用generic参数的非零局部系数递推消去，得到同一basis。由e个有限punctures及无穷远的rank1 Euler characteristic，generic H1维数e-1，H0为0，与此basis一致。

所以模块元素零在Mellin局部化后恰给sum p_j(n)[v^j dv]=0。basis独立迫所有p_j=0。这才证明C(n)上的moment行忠实；不是从§4的常数系数独立跳跃所得。

## 7. 结论范围及终修要求

全部2幂导子M>=8、全部primitive角、每个真实单lobe均在上述证明范围内。可证明ordinary moment行C(n)求值忠实，但未证明和圈dual选定解tensor后的求值仍忠实，未证明不同角/不同lobe组合的循环性，也未定位原radial extension中的具体bad闭包。

初审要求将§6中“代数de Rham section”收紧为C(t)有理截面，并明确6.2–6.5的同对象规范；终稿已全部落实。其它数学无需修改；数值例子或有限样本均未用于本审定。

最终逐段读回（2026-10-01）：正文§6已落实C(t)有理截面、Jacobian截面a_j、每coset trace零、dt/t与dt的Euler移位、middle extension无点子模及Kummer局部化范围；其它数学未变。正文最终 SHA256：4b2672d9dde9daf4a9bd67309ede71f2689f98a8904ab94cd6415b86c3e3ab2c。全文通过并冻结。
