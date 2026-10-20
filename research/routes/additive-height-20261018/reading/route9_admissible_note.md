# 线路 9 的第二轮正向修复：权 −3 的可容许 Eisenstein 扩张

> 阅读维护：2026-10-20。来源：[逐字节原件](../route9_admissible_note.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


## 0. 本文确实修复了什么

上一轮的权 −1 椭圆截面在某个尖点有二次对数项，因此无法通过 Tate 乘法坐标亚纯延拓。本轮保留同一 Eisenstein 源、同一固定整周期和同一指定 Lobachevsky 周期，将它放入正确的权 −3 系数系统。下面逐项证明：所得秩三对象是全部尖点处可容许的有理混合 Hodge 结构变分；联络具有代数 de Rham 模型，所有 Fourier 系数只需固定的有限素数集合；原关系使指定尖点的一个 Q(2) 扩张分裂。

这是一个实际的结构修复。它没有证明该指定尖点的分裂强迫全局变分分裂，因而没有完成 Milnor 猜想 B。

## 1. 固定数据与纯权的改正

固定 N≥3，q∈Z^{I_N}，并使用 route9_cusp_note.md 唯一规定的 HV 归一化。记

$$
L_N(q)=\sum_{a\in I_N}q_a\Lambda(\pi a/N),\qquad
E_q=\sum_{a\in I_N}q_a\phi_{3,0,a/N},\qquad D=24N^3.
$$


旧附录已经从生成元严格证明 Dξ_{E_q}(γ)∈ZX⊕ZY，并构造

$$
H_q=(\tau F_q'-F_q)X+F_q'Y,
\qquad \widehat H_q=H_q-\frac{iL_N(q)}{2\pi^2}X,
\qquad \widehat H_q'=E_q(\tau)(\tau X+Y).
$$


在 Γ(N) 上，有 Ĥ_q(γτ)=γĤ_q(τ)+ξ_{E_q}(γ)。令 e 是新基向量，在 V_Q=QX⊕QY⊕Qe 上定义

$$
\rho_q(\gamma)=
\begin{pmatrix}\gamma&D\xi_{E_q}(\gamma)\\0&1\end{pmatrix}.
$$


这保存 ZX⊕ZY⊕Ze。将二维核赋为 H(2)，其中 H 是权 +1 的标准椭圆上同调变分。它的权为 −3；对 v_τ=τX+Y，有 F^{−1}H(2)=Cv_τ，F^{−2}H(2)=H(2)_C，F^0H(2)=0。

定义混合对象的权滤过 W_{−3}=QX⊕QY、W_0=V_Q，并令

$$
F^0V_\tau=C\bigl(e+D\widehat H_q(\tau)\bigr),\quad
F^{-1}V_\tau=F^0V_\tau+Cv_\tau,\quad F^{-2}V_\tau=V_C.
\tag{1}
$$


式 (1) 在 Γ(N) 作用下相容，因为 e+DĤ_q 是 ρ_q 等变向量，而 v_{γτ}=(cτ+d)^{−1}γv_τ。每个分次权层都是相应的纯 Hodge 结构，因此定义了有理混合 Hodge 结构。

此外，d(e+DĤ_q)=DE_qv_τ dτ 落在 F^{−1}，dv_τ=X dτ 落在 F^{−2}。这逐项证明 Griffiths 横截性。分次权层沿用椭圆上同调与 Q 的极化，故变分分次可极化。

## 2. 全部尖点的可容许性：二次项现在合法

取任意尖点的局部上半平面坐标，宽度 w=N。旧附录的标量原函数展开为

$$
G(\tau)=\frac A2\tau^2+\beta\tau+\eta+O(e^{2\pi i\tau/w}),\qquad A=D\,a_0(E_q|\gamma)\in Q.
$$


对应的向量是

$$
H_G=(\tau G'-G)X+G'Y
=\left(\frac A2\tau^2-\eta\right)X+(A\tau+\beta)Y+O(\tau e^{2\pi i\tau/w}).
\tag{2}
$$


其延拓单值矩阵在二维核上为 T_w，并在 e 上附加

$$
H_G(\tau+w)-T_wH_G(\tau)
=\left(\frac{Aw^2}2-w\beta\right)X+AwY.
$$


这也是整向量；特别 β∈Q。令 n=w^{−1}log ρ_q(T_w)。直接计算上三角矩阵的对数得到

$$
nX=0,\qquad nY=X,\qquad ne=-\beta X+AY.
\tag{3}
$$


注意 n^3=0，但 A≠0 时 n^2e=AX≠0。这不要求 A 消失。

定义相对单值滤过

$$
M_{-4}=QX,\qquad M_{-2}=QX\oplus QY,\qquad M_0=V_Q,
\tag{4}
$$


中间整数层按不变方式补齐。于是 nM_r⊂M_{r−2}。在 Gr^W_{−3}=H(2) 上，n 将 Gr^M_{−2} 同构到 Gr^M_{−4}，中心恰好是 −3；在 Gr^W_0 上，n=0 且相对滤过集中于 0。故式 (4) 满足相对单值滤过的全部定义。

Hodge 滤过的延拓同样可直接计算。由式 (2)、(3)，

$$
\lim_{\operatorname{Im}\tau\to\infty}
e^{-\tau n}\bigl(e+H_G(\tau)\bigr)=e-\eta X+\beta Y,
\qquad e^{-\tau n}v_\tau=Y.
\tag{5}
$$


误差只是指数衰减乘一个至多二次多项式。更具体地，写 G=Aτ²/2+βτ+η+f(t)，则正则化第一向量精确为 e−(η+f(t))X+(β+f'(τ))Y，所以它在 t=0 全纯；第一向量的 e 系数恒为 1，故滤过的秩不发生下降。

因此 canonical extension 的 Hodge 子丛全纯延拓，式 (4) 提供相对单值滤过。这证明本变分在每个尖点处可容许。定义和判据参见 Hopper 附录 B；同一类全局可容许 Eisenstein 扩张也由 Hain Proposition 18.7 描述。

原权 −1 方案失败的确切原因由此可见：权 −1 的二维核要求相对单值中心为 −1，ne 的 Y 分量与相对滤过不相容；权 −3 的核允许 e→Y→X 依次落在 0、−2、−4 层。

## 3. 显式代数 de Rham 联络

在上半平面局部定义

$$
\omega=\frac{\tau X+Y}{2\pi i},\qquad
x=\frac{X}{(2\pi i)^2},\qquad
\eta_{\rm dR}=x+\frac{E_2(\tau)}{12}\omega,\qquad
e_{\rm dR}=e+D\widehat H_q(\tau).
$$


这里 E_2、E_4 使用常数项为 1 的通常归一化。记 g=cτ+d，E_2 的变换公式给出 ω(γτ)=g^{−1}γω(τ)、η_dR(γτ)=gγη_dR(τ)；这些是标准椭圆 de Rham 丛的模形式框架。令 Q=e^{2πiτ}，θ=Qd/dQ。使用 θE_2=(E_2²−E_4)/12，直接求导得到

$$
\begin{aligned}
\nabla e_{\rm dR}&=D E_q\,\omega\,\frac{dQ}{Q},\\
\nabla\omega&=\left(\eta_{\rm dR}-\frac{E_2}{12}\omega\right)\frac{dQ}{Q},\\
\nabla\eta_{\rm dR}&=\left(\frac{E_2}{12}\eta_{\rm dR}-\frac{E_4}{144}\omega\right)\frac{dQ}{Q}.
\end{aligned}
\tag{6}
$$


式 (6) 中的 2πi 已全部被标准 Betti–de Rham 比较的基变换吸收。右侧系数为有理数与 K=Q(ζ_N) 中模形式的 Fourier 系数。旧附录已证明，对全部尖点 γ，有 6N³(E_q|γ)∈Z[ζ_N][[Q^{1/N}]]；所以 DE_q|γ 的系数为代数整数。E_2/12 和 E_4/144 只引入 2、3。因此固定模形式框架中的联络系数属于 O_K[1/(6N)] 的 Fourier 展开，且 Betti 格的分母仍然只需 D。

式 (6) 通过标准模形式丛和 Gauss–Manin 联络在 Y(N)_K 上给出代数联络；这里的代数性使用代数模形式与 q 展开原理，不能仅由复解析 monodromy 的整性推断。尖点处的对数延拓已经由第 2 节显式证明。

这个固定分母声明针对联络和 monodromy。它没有宣称双重原函数的全部 Taylor 系数也具有固定分母；积分产生的 n² 分母仍然存在。

## 4. 指定尖点保留下来的精确周期

在 ∞ 处，a_0(E_q)=0，F_q 及 F_q' 指数趋于零，因而

$$
\lim\widehat H_q=-\frac{iL_N(q)}{2\pi^2}X.
$$


此处 nX=0、nY=X、ne=0。取极限混合 Hodge 结构中的 ker n=QX⊕Qe，得到

$$
0\longrightarrow Q(2)\longrightarrow K_q
\longrightarrow Q(0)\longrightarrow0,
\qquad
F^0(K_q)_C=C\left(e-\frac{iD L_N(q)}{2\pi^2}X\right).
\tag{7}
$$


在 Betti 基 X 下，Ext^1_MHS(Q(0),Q(2)) 表示为 C/Q。故 K_q 分裂恰好要求 −iD L_N(q)/(2π²)∈Q。该数为纯虚数，因此 K_q 在有理 MHS 中分裂，当且仅当 L_N(q)=0。

因此原关系确实带来一个额外的、可精确陈述的 Hodge 性质：指定尖点的 Q(2) 极限扩张分裂。

另一方面，q≠0 时全局变分非分裂。旧附录的 Bernoulli 矩阵可逆性保证存在一个尖点 A≠0；此时仿射 cocycle 在局部 coinvariant H/(T_w−1)H 中的 Y 分量为 Aw≠0，所以连底层有理局部系统都不能分裂。

这留下了严格的特殊化问题：对于此特定水平 Eisenstein 子空间，式 (7) 的分裂是否能排除第 2 节中任意非零 A？可容许性、代数 de Rham 模型与固定整性现在均已建立；它们本身没有给出该特殊化单射性。

## 5. 底域、尖点剩余域与三种不同的分裂

上面的显式代数模型稳妥地定义在 K=Q(ζ_N) 上的 Y(N)，选择 Weil 配对和 split Tate 框架后，指定尖点是 K 有理的。这与 Huber–Kings 的全水平模曲线设定完全相同：其 §1.1 先固定底域 Spec Q(μ_N)，再选取同底域的尖点。

若改用通常的 X_1(N) 有理模型，基曲线可以定义在 Q 上，但指定尖点的域仍须追踪。对 N≥5，Mascot §2.3 Example 2.3.4 给出：粗模尖点 ∞ 的剩余域为 K^+=Q(ζ_N+ζ_N^{−1})，它由 (C_1,ζ_N) 与 (C_1,ζ_N^{−1}) 经反演相识别而来。带标记 ζ_N 和 split Tate 坐标的框架在 K 上。

这个下降不会将式 (7) 变成 K^+ 上的普通 Q(2) 扩张。反演 u↦u^{−1} 在椭圆 H^1 上作用为 −1，所以两个极限权层在下降时保留 K/K^+ 的非平凡一维 Artin 角色 ε。若相关扩张已经获得该下降，其底层负权对象是 Q(2)⊗ε。把 ε 丢弃，再引用 untwisted K_3(K^+) 的秩，是改变了对象。

等价地，在 rational motivic/étale 范畴中，保留 ε 的限制—转移识别对应 K_3(K)⊗Q 的反不变部分。此处是原来的圆分方向；它不会因基曲线具有 Q 模型而消失。

应明确区分以下三个命题：

1. ρ_q 定义的有理 VMHS 全局分裂；非零尖点残数已经严格排除这一点。
2. 对应圆分 motivic 扩张分裂；motivic 基与全部嵌入的 regulator 可以研究它。
3. 式 (7) 在选定复嵌入的 Hodge 实现分裂；原关系只给出这个命题。

本文没有将第 3 条自动提升为第 2 条或第 1 条。代数联络的存在也不提供这个提升。Conrad 的 q 展开原理在这里检测的是模形式/联络的系数域；它没有将一个复周期等式变为全部嵌入的周期等式。

同样，Hecke 对应的表面自映射公式不能省略尖点标签。权三的 T_p E_q=p²E_q+E_{D_pq} 含 diamond 分支；该分支将标记 ζ_N 变为 ζ_N^p，故在指定复尖点的特殊化中出现 L_p(q)。即使所有这些点属于同一个算术闭尖点的共轭族，单个复实现的分裂仍然没有给出其他共轭实现的分裂。

## 6. 同一可容许范畴中的明确校准反例

仅凭可容许性、代数联络、固定整周期、指定尖点残数为零和指定尖点极限 MHS 分裂，不能推出一个 Eisenstein 变分全局分裂。这可以在本轮的同一归一化内直接验证。

对每个 N≥3，令 u=1/N，并取

$$
E^*=\phi_{3,u,0}-\phi_{3,u,u}.
$$


在 ∞ 处，两项的常数项相同，所以 a_0(E*)=0；同时两项的第一个指标均非零，所以 C(E*)=0。由第 1–4 节的原样构造，它具有固定 24N³ 整周期、代数 de Rham 联络以及全部尖点可容许性。在标准切向基点处，A=β=η=0，所以极限 MHS 是 Q(0)⊕Q(1)⊕Q(2)。

然而，E* 的 Q^{1/N} 系数为 −N^{−2}(1−ζ_N)≠0；而经 S 变换后的常数项为

$$
a_0(E^*|S)=a_0(\phi_{3,0,-u}-\phi_{3,u,-u})=-B_3(u)/3\ne0.
$$


因此其局部 coinvariant 非零，全局有理局部系统非分裂。

这不是 Milnor 猜想的反例：所有原 horizontal 源 E_q 都只有整数次 Q 展开，而 E* 具有非零 Q^{1/N} 项，所以它不在该子空间。它精确说明接下来的定理必须实质使用原 horizontal 支撑条件；仅扩大一般 VMHS 的结构定理不足以完成证明。

## 7. 核查一个看似已经填平缺口的文献断言

Hopper arXiv:2208.01153v2 第 32 页、式 (9.1) 后，写出

$$
\operatorname{span}_{Q}\{\operatorname{Li}_m(\zeta):\zeta\in\mu_N\}
\simeq K_{2m-1}(O_N)\otimes Q,
$$


并据此断言单个 Hodge 周期的有理关系和 motivic 扩张关系完全相同，引用 Goncharov 1998 的 [24]。此处已经核对原文公式，使用的是 Li_m 的记号；若将它解释为数值空间的单射声明，就需要下述额外论证。

但所引 Goncharov 原文第 4 页式 (9) 证明的是形式二面体空间

$$
D_{w,1}(\mu_N)\simeq K_{2w-1}(Z[\zeta_N,N^{-1}])\otimes Q.
$$


同一页明确只给出数值空间 Z_{w,m}(N) 是 D_{w,m}(μ_N) 的商。原文的形式空间并没有被证明向数值周期空间单射。其 Introduction Conjecture 1.1 也明确保留对应数值周期陈述为猜想。

对 m=2，这个数值跳步恰好包含当前目标：

$$
\operatorname{Li}_2(e^{2\pi ia/N})
=\pi^2B_2(a/N)+2i\Lambda(\pi a/N),
$$


模去 (2πi)²Q 后实部消失，数值扩张的有理独立性就是这些 Lobachevsky 值的有理独立性。所以该文第 9 节的这一句不能用作当前猜想的既有证明；第 12 节建立在形式/动机关系上的 Hecke 作用也不能据此被当作数值关系自动传播的证明。本文只使用其不依赖这一步的 VMHS 定义与局部延拓框架。

## 原始来源

1. R. Hain, The Hodge-de Rham Theory of Modular Groups, arXiv:1403.6443v3, Proposition 18.7（可容许扩张与 Eisenstein 类，PDF 第 70 页）。https://arxiv.org/pdf/1403.6443
2. E. Hopper, Polylogarithm Variations and Motivic Extensions of Q by Q(m), arXiv:2208.01153v2, Appendix B（可容许性定义），§9（上述必须保留缺口的数值断言），§12（Hecke 作用）。https://arxiv.org/pdf/2208.01153
3. A. B. Goncharov, Multiple polylogarithms, cyclotomy and modular complexes, MRL 5 (1998), 497–516; arXiv:1105.2076。Introduction Conjecture 1.1、Introduction §3、式 (9)。https://arxiv.org/pdf/1105.2076
4. J. Heumann, V. Vatsal, Modular symbols, Eisenstein series, and congruences, JTNB 26 (2014), 709–756。所有源、定标与 cocycle 归一化详见旧附录。https://www.numdam.org/item/JTNB_2014__26_3_709_0.pdf
5. N. Mascot, Moduli-friendly Eisenstein series over the p-adics and the computation of modular Galois representations, Research in Number Theory 8 (2022), article 48。§2.1 的模型及 §2.3 Example 2.3.4 的尖点域与反演。https://link.springer.com/article/10.1007/s40993-022-00329-6
6. B. Conrad, q-expansion principle, Theorem 3.3。定理明确在包含 Z[1/N,ζ_N] 的系数环上使用，不能把只含 Z[1/N] 的系数环直接代入。https://virtualmath1.stanford.edu/~conrad/248BPage/handouts/qexp.pdf
7. A. Huber, G. Kings, Degeneration of the l-adic Eisenstein symbol and of the elliptic polylog, arXiv:math/9712295，§1.1 与 §1.3 的底域和指定尖点。https://arxiv.org/pdf/math/9712295

## 证明状态

已证明：权 −3 的全局混合 Hodge 结构变分、全部尖点的可容许性、固定整 monodromy、显式代数 de Rham 联络、指定尖点的 Q(2) 扩张及原关系的精确分裂含义。

尚未证明：该指定尖点扩张的数值分裂强迫 q=0。任何援引 Hodge 实现完全忠实、Hecke 传播或数值 polylogarithm 基的后续论证，均需独立证明该关键步骤。
