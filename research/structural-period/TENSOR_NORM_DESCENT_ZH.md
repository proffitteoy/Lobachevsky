# 共轭乘积的有理 Taylor 下降与最高 period 通道的微分模块障碍

2026-09-30。新构造独立核查，本文主结论为自足推导，已通过独立审定；二因子系数域修正已落实，审稿见 [TENSOR_NORM_DESCENT_REVIEW_ZH.md](TENSOR_NORM_DESCENT_REVIEW_ZH.md)。

## 0. 可立即使用的结果与范围

取一个非零有理圆分方向 c，其所有系数共轭的 Eichler 函数 B_σ=H G_σ，H=θ₃(τ)²，t=λ(τ)/16。完整乘积

F(t)=∏_{σ∈Gal(K/Q)} B_σ(t)，K=Q(ζ_M)，d=[K:Q]

确在 Q[[t]]，非零且 D-finite。它不是把未知 period 关系作 Galois 共轭，而是直接对已知 Taylor 系数作共轭后再相乘。

但在原假设 η_c=0 下，**任何 Q(t) 微分算子 P 若使 PF 在目标 cusp 经有限覆盖后亚纯，则 P 必须消去整个 Symᵈ V，V 为 Legendre 齐次二维解空间。特别 P(Hᵈ)=0。** 同一结论允许 P 的系数落在任意有限代数扩张。

所以该具体 Norm 候选不能同时做到：

- 消掉全部较低 log 系数函数并填入目标 cusp；
- 保留展开中 (∏η_σ)Hᵈ 所在的最高 period 乘积通道。

这是真正的全局 annihilator 包含，不是把局部 monodromy 幂误当成 Q(t) 算子。它不宣称 PF 必然恒零，也不排除不同的混合张量不变量、多个乘积相消或改变目标 period 通道后的新构造。

算术方面还得到一项独立改进：从每因子 d_floor(n/2)² 的完整证书出发，乘积的逐素数卷积证书渐近率为谐和数 H_d=Σ_{j=1}^d 1/j，而不是粗乘所得 d。该式是证明了的分母证书，不是实际最小分母的下界。

## 1. 固定规范与已经证明的输入

H(t)=Σ binom(2n,n)²tⁿ，V=span_C{H,τH}。

L₂=∂²+(1−32t)/(t(1−16t))∂−4/(t(1−16t))。

在共同有限模曲线函数域 E/C(t) 上，每个 B_σ 满足

L₂B_σ=h_σ∈E，h_σ≠0。

对应解空间 E_σ=V+C B_σ 给非分裂扩张 0→V→E_σ→1→0。Legendre 部分的微分 Galois 群为 SL₂。这里使用已审 EISENSTEIN_MODULAR_INPUT_ZH.md 附录 B 与 EISENSTEIN_AUXILIARY_RANK_ZH.md §3：标准二维单值表示 Zariski 稠密；cocycle 若是 coboundary，则扣去一次多项式后的 weight−1 模形式在所有 cusps 全纯，迫使其为零，与 forcing 非零矛盾。相同论证在任何有限指数子群仍成立。

所有共轭方向仍是非零有理方向的指标重排，因此上述输入逐个成立。有限代数扩张不能使该非分裂扩张变为分裂：若有限扩张中有 L₂y=h_σ 的代数 particular solution，对有限扩张取规范化迹即得 E 中的 particular solution。齐次 Legendre 群的连通 SL₂ 也不因有限扩域而改变。

本稿采用 H 而非 A=θ₃(2τ)²，去掉原本的代数二倍角 gauge。两者原 cusp 的 Taylor 整数结构、目标 η 不变；若坚持 A，乘积多一个已知代数因子，以下有限代数域版本仍适用。

## 2. Q-Taylor 下降是真的，但最高 log 消失不够

在目标 cusp t₀=1/16 取充分的有限 ramification 坐标 z。已审 S 展开给

B_σ=η_σ H+C_σ，
H=a(z) log z+b(z)，

其中 a,b,C_σ 都在 z=0 全纯，a(0)≠0；常数比例可吸收到 a 中。C_σ=B_σ−η_σH 是同一全局 PV 域中的函数，虽然其 Taylor 常数可以含 period。

于是

F=∏(C_σ+η_σH)。                                      (2.1)

最高 log 次数 d 的系数是 aᵈ∏η_σ。设实际零值集合 Z={σ:η_σ=0}，r=|Z|。只要 0<r<d，最高剩余 log 次数为 d−r，其系数精确为

c_top=(∏_{σ∉Z}η_σ) a^(d−r) ∏_{σ∈Z}B_σ。             (2.2)

它是非零函数：a 非零，各 B_σ 非零，且集合外 η_σ 按定义非零。没有以“泛型不抵消”代替证明。

完整 Norm 的系数共轭只是置换因子，故 F∈Q[[t]]；非零性来自各因子非零的形式幂级数整环。σ 与复共轭 σ 的因子可能互为负号，这只使 Norm 含重复平方，不影响 (2.2) 或后文同时平移证明。

### 实际集合 Z 不会等于全部共轭

这一步只用已知有限 Fourier 与 Dirichlet L 值，绝不由 η_c=0 推出其它 η_σ=0。

反设所有单位重标 η_{u c} 都为零。对单位群作复字符 Fourier，任意非零 odd χ 分量都给非零乘数 times

Σ_{a∈(Z/M)^×}χ(a)Li₂(ζ_M^a)
= (f/M) τ(χ*) L(2,bar χ*) ∏_{p|M,p∤f}(1−pχ*(p)),      (2.3)

其中 χ* 为导子 f 的 primitive 字符；χ 的约定换成 bar χ 只会整体换标。各因子非零：Gauss 和非零，Re(2)>1 的 Euler 乘积非零，且 |pχ*(p)|=p>1。非零 odd 向量 c 至少有一个非零字符分量，矛盾。因此在原假设 η_c=0 下确有 1≤r≤d−1。

(2.3) 可直接由删除非单位的容斥与 Li₂ distribution 推得：primitive f 的 Gauss 变换为 τ(χ*)L(2,barχ*)；向 M 加入同素数幂给 f/M，加入新素数给额外 1−pχ*(p)。它是全嵌入检测，不是单嵌入单射。

## 3. 共同 unipotent radical：不假设各扩张互相独立

令 PV 是全部 E_σ 的共同 Picard–Vessiot 域，常数域 C，G 为其微分 Galois 群。每个 σ 的 forcing h_σ 在基域 E 内，故 G 的作用具有形式

v↦g v (v∈V)， B_σ↦B_σ+v_σ，

第二式严格说是先固定一个 quotient=1 的 lift 后的仿射作用；在 G→SL₂ 的核 U 中，它正是纯平移，且 U 固定整个 V。

因此 U 是 V^d 中的 SL₂-稳定向量子群。特征零的代数向量子群是线性子空间，V 为绝对不可约标准表示，所以

U=V⊗T，T⊂C^d。                                      (3.1)

每个坐标投影 T→C 都非零。否则相应扩张的 Galois 群只剩 SL₂ 的代数表示；SL₂ 的有限维表示完全可约，扩张随即分裂，和 §1 矛盾。

这里没有要求 T=C^d。共轭 forcing 之间可以有任意已知线性关系，甚至 E_σ 重复；证明仅需每个坐标投影非零。

文献核查：D. Bertrand, “Unipotent radicals of differential Galois group and integrals of solutions of inhomogeneous equations”, Math. Ann. 321 (2001), 645–666，DOI 10.1007/s002080100243。已读作者预印本 §§1.1–1.2，PDF pp.5–8，特别 Theorem 1.1 和前置向量子群构造。其结论将完全可约两端的扩张之相对 Galois 群识别为使 quotient extension 分裂的最小子模块。本文 (3.1) 及各坐标非零是这个特例的直接证明，不借用该文更深的三层扩张结论。

一手 PDF：https://www.imj-prg.fr/preprints/239.pdf 。原文由上述链接提供。该预印本 PDF 自身未明确标注修订日期，故不虚构版本日。

## 4. 核心全局 annihilator 引理

**引理。** 令 a∈V 非零，I 是任意非空因子集合，|I|=r≤d，令

f_I=a^(d−r)∏_{i∈I}B_i。

对任意 P∈E[∂]，若 P f_I=0，则 P 消去 SymᵈV 的全部乘积解，特别 P(Hᵈ)=0。

**证明。** 由 (3.1)，可选 t=(t_i)∈T，使所有 i∈I 的 t_i≠0。有限个真超平面的并不能覆盖复向量空间 T。这是存在性的线性代数证明，不需知道其它 period 值。

对任意 s∈C，U 中有平移 u_s，满足

u_s(B_i)=B_i+s t_i a， u_s(a)=a。

微分 Galois 作用固定 P 的系数并与微分交换，所以

0=P[u_s(f_I)]
 =P[a^(d−r)∏_{i∈I}(B_i+s t_i a)]。

右侧为 s 的次数 r 多项式。比较 s^r 得

(∏_{i∈I}t_i)P(aᵈ)=0，因而 P(aᵈ)=0。

再对 G 的 SL₂ 商取全部轨道，得到 P 消去 SL₂·aᵈ 的张成空间。标准表示的 d 次对称幂不可约，aᵈ 为非零最高权型向量，其轨道张成 SymᵈV。乘积实现 SymᵈV→PV 非零且 SL₂-等变，所以由不可约性也是单射。于是 P(Hᵈ)=0，证毕。

该引理没有把 B_i 的解析延拓当作代数系数共轭；使用的是同一 PV 域内、固定基域及所有复常数的微分 Galois 自同构。η_i 在这个动作中固定。

## 5. 对实际 Norm 的结论及真正边界

设原关系 η_c=0。由 §2 有 0<r<d。若 PF 在目标 cusp 有限覆盖后亚纯，则其最高剩余 log 的系数必须为零。

对微分算子作用 f(z)(log z)^m，最高 log 次数 m 的系数就是 P f(z)；微分打到 log 的项只降低次数。这个断言对 meromorphic 系数及 t 对 z 的链式微分同样成立。因此由 (2.2)，

P[a^(d−r)∏_{σ∈Z}B_σ]=0。

§4 随即给

SymᵈV⊂ker P，尤其 P(Hᵈ)=0。                        (5.1)

在 (2.1) 中，全部 η 的乘积的系数原本是 Hᵈ；(5.1) 说明此通道在 PF 中已整体消失，而不只是最高有限 jet 消失。

等价地，若一个基域微分模块商把 (2.2) 的整函数系数送为零，其 kernel 必含 SymᵈV。任意有限代数 gauge、有限覆盖或改写成一阶系统都不能避开此包含。

**范围必须保留：**

1. 本文不证明 PF=0。P 可以留下较低齐次次数或 forcing 商中的非零函数；它是否仍携带足以反证的另一种 period 多项式，需要重新构造与证明。
2. 本文不排除多个不同 Norm / mixed tensor 的线性组合，其最高剩余 log 系数可能不再是单一乘积，§4 的最高平移项可能相消。此处正是未来更广候选需要检验的明确接口。
3. 本文不把局部 N₀^d 当作全球 Q(t) 微分算子，也不把 N₀ 的 invariant quotient 免费视为算术下降。
4. 所谓“保留最高 period 乘积”在本稿有精确定义：保留 tensor filtration 中 SymᵈV 的像，或在 (2.1) 的固定规范中保持 P(Hᵈ)≠0。它不是对数值 ∏η=0 本身作形式除法。

## 6. 逐素数完整乘积分母证书

先乘一个固定整数清 c 的分母。已审原输入满足

d_floor(n/2)² · [tⁿ]B_σ ∈ O_K，且 ord₀ B_σ≥2。

记 d_m=lcm(1,…,m)。对 N≥2d 和素数 p，定义

E_p(N)=max{e₁+⋯+e_d : e_i≥0整数，2Σ_i p^{e_i}≤N}，
D_N=∏_p p^{2E_p(N)}。                               (6.1)

则 F 截至 N 的全部系数被 D_N 清为整数。理由：卷积项 n₁+⋯+n_d≤N，n_i≥2；其 p 分母指数至多 2Σfloor(log_p floor(n_i/2))，取 e_i 为这些整数即落入 (6.1)。最后系数既代数整又有理，故为 Z。N<2d 时系数全零，可取 D_N=1。

(6.1) 也给无需扫描的精确证书闭式：给总 e=ds+r，0≤r<d，凸性使 Σp^{e_i} 的最小值为

(d−r)p^s+r p^{s+1}。

因此 E_p(N) 是满足 2[(d−r)p^s+r p^{s+1}]≤N 的最大 ds+r。这是上述证书的 exact p-adic optimization，不声称实际系数没有抵消。

固定 d、N→∞：若 p>√(N/2)，只能 e_i∈{0,1}，故

E_p(N)=min(d, floor((N−2d)/(2(p−1))))。

由层求和与素数定理，

Σ_{p>√(N/2)}2E_p(N)log p
=2Σ_{j=1}^d θ((N−2d)/(2j)+1)+o(N)
=N H_d+o(N)。                                       (6.2)

小素数总贡献≤2dΣ_{p≤√(N/2)}log_p(N/2)log p=O_d(√N log N)=o(N)。因此

log D_N=N H_d+o(N)。                                (6.3)

与粗界 d_floor(N/2)^(2d) 的 rate d 相比，真实卷积分配将证书降为 H_d。d 本身固定但随 level M 增大，H_d~log d+γ；不能把此率当与 M 无关。

对固定 P∈Q(t)[∂]，清其有限有理函数分母并改写为 Z[t,Θ] 后，PF 的系数分母由 D_{N+O_P(1)} 控制，渐近率仍至多 H_d。这样没有引入 t↦Ct 的指数缩放成本。清分母的多项式可以新增零点并改变局部阶，不能抹去 (5.1)；若坚持不清的 P，则其有限极点和 rational Taylor denominator 必须另计。

## 7. 微分阶、覆盖与 CDT 成本：不虚报一张可用矩阵

在共同 forcing 模曲线域 E 上，每因子 rank3，故 tensor ambient rank≤3^d，F 的 cyclic rank≤3^d；重复共轭可能降低，不能把上界当最小阶或独立函数数。

取 principal level 4M。对复函数域，

D=[C(X(4M)):C(t)]=(4M)^3/12 ·∏_{p|4M}(1−p⁻²)。

推前至 C(t) 的 ambient rank≤D3^d。为保证全级模曲线及全部 forcing 的定义域，取 K′=Q(ζ_{4M})，d′=[K′:Q]≤4d。先在 K′ 定义的曲线上构造，再作 Q restriction of scalars，安全上界是 d′D3^d；F 的 Q-Taylor invariance 有望使实际阶更低，但本稿不把未经核准的下降因子免费除掉。一个阶 s 的既定算子作用 F 不使其 cyclic ambient rank超过原上界。

若暂不满足目标填点，只能使用原始 q-disk。r=q^(1/2) 为原坐标，t=r+O(r²)，该标准模板导数为1；Q下降本身并未提供正的 log capacity。Norm 降到 Q 也没有把缺失的 holomorphic continuation 自动补齐。

若另有人为 PF 构造了真实可填模板，则必须逐项提交：实际 Q(t) 独立行数 m、整数行数 u、完整行级分母 profile、所有极点和分支、闭盘能量积分。整数行基线仍为 E≥uS；证书 (6.1) 本身不足以决定 τ♯，因为 τ♯ 依赖每一行/每一层，而不是单一总分母率。

本候选要求保留的最高 period 通道已经被 (5.1) 排除，所以不存在一张同时具有“本指定通道+该填点”而尚待代入数字的 CDT 矩阵。这里停止于精确 module 障碍，比捏造一个能量预算更强；对于 P 杀最高通道后留下的其它函数，CDT 能量问题仍开放，不能沿用本稿结论排除。

## 8. 下一可测试接口

单一 Norm、其正整数次幂、以及包含重复因子的单一共轭乘积，只要每个相关扩张非分裂，均落入同一平移引理。真正避开这个引理需要让最高剩余 log 系数的最高 unipotent 平移部分先恒等相消，例如不同 tensor monomials 的 determinant / alternating contraction；这与简单选择有限 jet 条件不同。

下一步应先计算该 contraction 是否在 SL₂ invariant 中、是否已变成已知 Wronskian/forcing 代数项，以及能否仍保留目标 period 信息；再算其整 Taylor 格与真实域。本文没有把这个候选接口登记为已成功构造。

## 9. 二因子共轭试验：剩余 forcing 可以非零，但可填性变为无条件

本节是独立的二因子模型：B₁、B₂ 的 Taylor 系数被某个代数系数域自同构互换，H∈Q[[t]]，两因子的非分裂 rank3 输入仍成立。实际 primitive M 的完整 Gal Norm 未必只有两个不同因子；本节不把二因子结论直接推广到 d>2。

设 η₁=0、η₂≠0，F₂=B₁B₂，P∈Q(t)[∂]，并假设 PF₂ 在目标 cusp 经有限覆盖后亚纯。§5 给

P(aB₁)=0，P(Sym²V)=0。

### 9.1 绕开 target a 的非代数 Taylor 规范

不能声称 a 在原点有代数 Taylor 系数；事实上它是另一 cusp 的 Legendre 解，原点有 log。本节不对 a 作系数 Galois 共轭。

对 aB₁ 取共同微分 Galois 群的作用。给任意 g∈SL₂，取其 lift；它把 aB₁ 送为 (ga)B₁+(ga)v，v∈V。后一项已被 P 消去，因为属于 Sym²V。标准表示的轨道张成 V，故

P(VB₁)=0，特别 P(HB₁)=0。                            (9.1)

现在 HB₁ 是原点的代数 Taylor 函数，H 的系数有理。对精确形式恒等式 P(HB₁)=0 作合法系数域自同构，得 P(HB₂)=0。这一步不对 η 作任何共轭。

再用同一个微分 Galois 轨道及已杀掉的 Sym²V，得到

P(VB₂)=0。

综上 P 消去整个子空间

W=Sym²V+VB₁+VB₂。                                   (9.2)

### 9.2 残余确为代数函数

共同 Galois 群任意元素把 B_i 变为 B_i+v_i，v_i∈V。因此

g(F₂)−F₂=v₁B₂+v₂B₁+v₁v₂∈W。

由 (9.2)，g(PF₂)=PF₂。PV 不变量定理给 PF₂∈E，故 PF₂ 是 t 的代数函数。本节只假设某个系数域自同构交换两因子，并未假设它们构成完整二次 Norm，因此 PF₂ 的原点 Laurent 系数一般只在某固定数域 L，不必在 Q。任一 C(t) 代数关系展开成有限个 Taylor 单项式的线性依赖，这些单项式系数都在 L；有限维列空间存在复依赖即存在 L 依赖，故 PF₂ 代数于 L(t)。再由 L/Q 有限，得到 PF₂ 代数于 Q(t)。若两因子另外构成完整二次 Norm，其系数才可直接判在 Q。

结论比“最高 period 通道消失”更强且范围更窄：**二因子模型中，任何这样的有理 P 输出都是无条件在有限代数覆盖上亚纯的代数函数。原关系没有给它新增的 cusp 可填性。** 它可以非零；这里没有把代数函数当作零函数。

非零 residual 的可能性也可由 unipotent degree 理解：F₂ 在共同平移下有真正二次项 t₁t₂ a²，而 W 中每项至多一次平移。故 F₂∉W。W 的有限维解空间存在 annihilator；在共同 forcing 域上取其 Wronskian 算子即可得到非零的 PF₂。若要求 Q(t) 算子，还须将 W 的全部代数底域共轭一并纳入其 annihilator；这一步可以扩大核，本文不未经检验就保证该下降算子的输出仍非零。

### 9.3 d>2 尚未闭合之处

若 d>2 且恰一个 η 为零，同法确能由 P(a^(d−1)B_i)=0 推得 P(Sym^(d−1)V·B_i)=0，并用原点 H^(d−1)B_i 的系数共轭得到所有 i 的同类结论。

但这仅控制 forcing 次数≤1 的层。Norm 的较低 log 系数含 B_iB_j、B_iB_jB_k 等及真实 η 的加权组合；没有证明这些高层全部被 P 消去。不能把二因子的 (9.2) 当作任意 d 的结论。下一关是这些 subset 层的共同 Galois 稳定核及其算术下降，而非再假定全部 period 都为零。
