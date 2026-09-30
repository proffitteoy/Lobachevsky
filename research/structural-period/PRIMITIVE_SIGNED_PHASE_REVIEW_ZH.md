# signed 原周期相位与局部 density 的独立审稿

相关：[signed真实率主稿](PRIMITIVE_SIGNED_SADDLES_ZH.md)、[相位审定](PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md)、[有效判零审定](PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md)、[全方向率旗标](PRIMITIVE_SIGNED_DIRECTION_FLAGS_ZH.md)、[旗标审定](PRIMITIVE_SIGNED_DIRECTION_FLAGS_REVIEW_ZH.md)。

2026-09-30。审读源 PRIMITIVE_SIGNED_SADDLES_ZH.md，SHA
5606afe857cbee7585f674f4a6e7521d070da2b31241805e023ab9096b7e35bc。

结论：§§1–5、7–8 的数学相位/density链通过。需要两处范围/记号精确化：原实际s_n序列只有最终固定s，故固定s全n恒零只能推出原族最终恒零；(7.5)外候选应记E₀=𝒫λ₀，不能先与已删去零群后的E_*混用。有效holonomic/indicial部分由另一审者独立审核，本审稿不代替其裁决。

## 1. 原齐次化和 Cramer 组合未被改换

f关于0的奇偶性与degree R一致，故r^R f(2x/r)确为齐次多项式，h=2yr^Rf相应degree d=R+1。对实际s_n，三角形参数(x,y)=ρz_a(v)给Jacobian s_aρ，消掉原归一化1/s_a，得到原稿(1.1)的ρ^{2dn+s+1}与r_a^s，没有少径向幂。

暂时固定s的模型即使s不等于早期s_n也仍为合法实泛函；它仅在s=s_n时等于原对象。Cramer把所有S_n系数依赖准确吸入R个圆周相位W^n。Δ_i的行替换已含cofactor符号，不需另乘(−1)^i。D_n由有序区间上的正Vandermonde积分严格为正。

## 2. 正临界值和边界

h由互异实过原点直线相乘；弦不经过原点，故不同非平行因子的有限根不会重合，平行因子只贡献非零常数。端点v0、1分别由原边界根给出。log H的二阶导数严格负，因此每lobe唯一非退化峰。

每块有R+1个二次方向（v加R个x_j）和一个ρ=1的线性endpoint方向。ρ>0时Φ_ρ=2dΦ/ρ>0，所以唯一正临界值确为E=G∏_{j≠i}M_j。其余边界均相位0；振幅唯一潜在pole也在那里，不在正相位slab上。

## 3. 整个(0,E)解析与全阶消失

固定闭slab远离0和E后，全部平方根分母与g^{-1}远离奇点。只有ρ=1可能接触边界，边界梯度除最大点外非零。所写Y分母在slab严格正，YΦ=1且Yρ在ρ1为0，解析flow保持边界并局部平凡化紧纤维。紧性给共同复参数邻域，积分因此实解析。

推前无原子：原signed measure有有限全变差并对Lebesgue绝对连续，全部level以及端点原像是零测集。于是同E群的局部零germ经解析恒等定理变成整个区间零density，再加无原子，确能推出固定s模型所有n的moments为0。这里没有遗漏flat但非零的指数尾。

## 4. 代数 Morse germ、β和π

局部Morse坐标可由代数平方根单位及解析逆函数选定，正导数为sqrt(2/κ)。令u²=y后完整相加2^{R+1}分支，两个Jacobian的1/2与两分支相消；剩余偶部是解析代数函数。

径向消元的Jacobian为ρ/[2d(1−w)]。二次方向积域满足∏(1−y)≥1−w；三角变换将它变成sum t≤w。因此density指数是β=(R+1)/2，而非β−1。

标准simplex归一化Cβ=π^β/Γ(β+1)，其monomial矩比为prod(1/2)_α/(β+1)_{|α|}，所以全部归一化Taylor系数严格代数。全局ℓ_i=πe_i再给一个π。源稿的πCβ、Watson首项π^{β+1}及除D_n后的单个π全部正确。

## 5. 全Laplace阶和真实群选择

D_n的唯一最大点Vandermonde为正，leading A_D及π^βP^n n^{-β}正确；后续只有整数1/n幂。群germ首阶K给numerator n^{-β−K−1}，除后确为πAλ^n n^{-1−K}。

(7.5)的幅度比也逐项核准：Δ_i/Δ=L_i(X)，圈变量a_i少一个，边界变量给r^s sqrt(2/κ_v)/[2d(1−r²)]。内和为S_*/sqrtπ。但应将这个最外候选群记为E₀，只有其非零后才E_*=E₀；若只首项零须继续完整germ判别。

## 6. 实际degree的最终稳定

每个系数的cofactor仅有R个二次方向，没有ρendpoint；density为w^{γ−1}、γ=R/2，源稿π·π^γ/Γγ正确。R1时直接是w^{-1/2}代数germ，不需虚构负维积分。除D_n后首项sqrtπ A M_i^{-n} n^{1/2−K}，故每个非恒零系数最终非零。反射对称使最高稳定degree偶数。

固定s分支可以全n精确为零；原s_n早期可能更小，所以原实际几何序列只得到“从某一项起恒零”或所述最终渐近。请在结果摘要明确这一点。

本稿不判断signed积分一定非零，也不把circle变号与triangle符号混同。它确实将相同正指数的全阶抵消化为同一固定s模型的精确density问题；结合另外的有效判零审核后，可用于原族真实渐近分流，但完整算术净量仍未解决。

## 7. 最终正文读回与冻结

已读回最终源稿 SHA256 `35ed5b5513554f053dabfcadc0dc155758c6129e6e87d5c9ba493e17cd154417`。§0 已将原实际次数序列的零分支限定为从某一项起恒零；§7 最外候选使用 E₀，并只在相应首项非零后识别 E₀=E_*。两项审定条件已全部落实，正文相位、局部 density 及全部渐近常数通过终审。

新增 §6.1 的平方代换正象限闭球与 §8 的 Euler 算子换测度不改变本审稿核准的局部相位公式。后一个换测度的单项式倍率 (γ+|α|)/γ 与两套归一化 Dirichlet 矩逐项吻合；有效消去的完整原文适用性依[有效判零独立审定](PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md)的裁决。本文范围内不再有待修订项。
