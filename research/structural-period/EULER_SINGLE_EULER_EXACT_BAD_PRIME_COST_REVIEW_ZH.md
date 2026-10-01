# 单 Euler 实际 bad-prime 半径：独立审读

2026-10-01。审读 EULER_SINGLE_EULER_EXACT_BAD_PRIME_COST_ZH.md。
SHA256：e2c445e511597ba05e4a17516202bbfb1ca2b7da83141a2a3c2bfc867bc7c441。

**结论：全部通过，无需修订。** 已核对原 EISENSTEIN_HOLONOMY_ZH.md 的整数 nome 坐标和 d_n² 算术输入，以及前一单 Euler 构造/审稿。没有修改被审源，

## 1. 两种 nome 和物理坐标没有混淆

原 q=e^(2πiτ)，r=e^(πiτ)，故 q=r²。H(r)=θ₃(τ)²∈1+rZ[[r]]，原物理变量为 t=λ/16，而非 x=λ。标准整数展开为 t(r)=r+O(r²)∈rZ[[r]]；领先系数1使其 formal inverse r(t) 也属于 tZ[[t]]。

因此原 B_c(t(r))=H(r)G_c(r²) 确是相同物理 Taylor 对象。特别在 p=2，遗漏16会改变局部半径；本稿没有遗漏该归一化。

已审 d_n² bound 给固定清分母后的

v_p(B_(c,n))≥−2 floor(log_p n)−O(1)，

这里 v_p(p)=1，所以 liminf v_p(B_(c,n))/n≥0，半径至少1。原格的建立用 integer inverse 把 r 展开的有限初段转为 t 展开，未引入新的固定 prime 指数成本。

## 2. boundedness 传递足以判定精确半径

若 B 的所有系数 valuation 有统一下界，复合 t(r) 的每阶系数只是有限个 B 系数的整数线性组合，所以仍有同一下界。乘 H(r)^−1∈Z[[r]] 也保持统一下界。因此 B 的系数 bounded 会强制 G(r²)、即 G(q) 的系数 bounded。

这只是 formal coefficient 的 nonarchimedean 有界性论证，不要求 t 在某个半径>1 的圆盘上解析可逆，也没有声称 formal coordinate 自动保留所有 overconvergence 半径。

一旦证明 B 系数不 bounded，就存在 n→∞ 的子列使 valuation<0，故 liminf valuation/n≤0。结合上节的≥0，恰得 liminf=0、R_p(B)=1。这里“不 bounded”不被误解成某个负的线性斜率；它只负责排除正的 liminf。

## 3. 原方向不能把 periodic Lambert 检测全部取消

把 c 扩展为 Z/M 上的函数，在非 units 处置零，并保留 c_(−a)=−c_a。则

A(n)=Σ_a c_a(ζ^(an)−ζ^(−an))=2Σ_a c_aζ^(an)。

特征0离散 Fourier 变换可逆，c≠0 迫周期序列 A 不恒零。这是原代数恒等式，在每一个 p-adic completion 中同样非零，不涉及把 η 关系运输到别的 place。

M 奇时每个模 M 类含正奇数，所以 p=2 时可选最小正奇 d 满足 A(d)≠0。p 为奇且 p∤M 时，CRT 同样保证每个类含与2p互素的正整数，因此可选最小这类 d。每个 proper divisor e|d 仍属于同一允许类别，且 e<d，故 A(e)=0。

于是 A_d(0)=Σ_(e|d)A(e)/e²=A(d)/d²≠0。由于 p 在 (Z/M)× 中，A_d(k) 以 ord_M(p) 为周期。该非零代数数在任意 completion 中的 valuation 都有限，故 p^(−2jh)A_d(0) 的 valuation 趋于−∞。不要求 A_d(0) 在该 place 是 unit，也不需要排除依赖 c 的额外 primes。

## 4. p=2 的 oldform 抵消已完整计入

对 n=2^k d，F_c 的系数为 Σ_(j=0)^k Q_j，其中 Q_j=4^−j A_d(j)。当 k≥1 时，2F_c(q²) 的相应系数为2Σ_(j=0)^(k−1)Q_j。故 G 系数恰为

g_k=Q_k−Σ_(j=0)^(k−1)Q_j，

g_(k+1)−g_k=Q_(k+1)−2Q_k。

若 g_k bounded，则其差也 bounded，递推 Q_(k+1)=2Q_k+(g_(k+1)−g_k) 与 |2|₂≤1 给 Q_k 的统一 bound，和周期非零子列矛盾。不能只看 F 的单个 p²分母而忽略旧形；正文确已处理整条 oldform 组合。

## 5. 奇 p 的完整系数检测

选择的 d 与2p互素，因此 n=p^k d 为奇数，oldform F(q²) 在该序号完全没有项。按 divisor 的 p-adic 部分分类，G 的系数为

g_k=Σ_(j=0)^k p^−2j A_d(j)=Σ_(j=0)^k Q_j。

若 g_k bounded，则 Q_k=g_k−g_(k−1) bounded，仍与固定非零周期子列矛盾。故所有 p∤M、每个 place 的原 B_c 半径都精确为1，且论证不使用 η_c=0。

## 6. 乘入核后的确切 radius

若 p|b，β=a/b 既约，前稿精确公式给

v_p(u_n)=−nκ_p+O(log n)，κ_p=v_p(b)+1/(p−1)。

该 O(log n) 是双边精确误差，不是只有下界。所以

liminf v_p(B_(c,n)u_n)/n
=liminf v_p(B_(c,n))/n−κ_p=−κ_p。

只要 p∤M，原 radius1 已无条件建立，故新 radius=p^−κ_p。互补核另加完全相同的斜率，得到 p^−2κ_p；不会发生未检测的原系数指数抵消。

β=1/4 的 κ₂=3，实际单/双半径确为1/8与1/64。β=1/3、3∤M 的 κ₃=3/2，实际单/双半径确为3^−3/2与1/27。这里仍在同一物理 t 坐标，没有先缩放变量再把规范差异当成改进。

## 7. 移动 good-prime witness 的 kernel unit

原 witness 序号 n=dp，d=2m₀ 固定。p∤b 时，j↦a+bj 在每个长度 p 的整数 block 中恰一次为0 modp，故 0≤j<dp 范围有 d 个 p倍数。p 足够大使所有正整数 a+bj<p²，所以这些因子均恰含一次 p。又 p>d 给 v_p((dp)!)=d。因此 u_(dp) 的 valuation 为0。

这证明原 p² witness 没有被单核乘子抵消；相同 argument 也适用于互补因子。具体 witness 在所有需要的 sufficiently-good primes/ideals上的非零性仍来自原已审首频定理，正文没有借此另造 neutral 输入。

## 8. 固定 place 斜率与移动 prime 总成本的界线

本稿严格加强的是 p|b 且 p∤M 的实际局部 radius。原 p∤M 的 radius1 只表示每个固定 place 没有负的线性斜率，不表示随着 n 增长出现的众多 good primes 的共同分母成本为零。

off-b 核的非负 valuation 不单独证明其为 O(log n)，但当前正文的 on-b radius 定理和 dp witness unit 都不需要这一额外引理。若另行证明 off-b 的双边 O(log n)，可进一步表述这些 fixed-place slopes 不变；仍不能从逐 place 的 O(log n) 跳到全部移动 prime 的全局共同分母改进。

所以本稿提供真实 bad-prime savings，同时保留原 good-prime 首层率与 root 相位障碍。没有完整 adelic 正净量、低成本几何模板或主猜想结论。
