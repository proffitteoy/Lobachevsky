# 独立双参数的一 origin block 障碍：独立复核

结论：PASS，源无需修改。2026-10-01。

源 EULER_INDEPENDENT_EULER_ONE_ORIGIN_BLOCK_OBSTRUCTION_ZH.md
SHA256：a41d1a5f137e56881c6923bdfa140ca08bf1511045cf8e93fca8c7ecf81aa4e8。

## 实际两次 Euler 与必要条件

从 REPORT 的第一次 B₀、B₁ 和第二次 moving multiplier w^−1 直接相乘：a,b 在 target step 不变，而 k 的 a coefficient 为 (X−z^−1)(X−w^−1)，b coefficient 为 (X−z^−1)(S−I)+(z^−1S−I)(1−w^−1)，c,d coefficients 合并为 tSk。这逐项给出所写 F、G；t=1 时退回既审式。origin D₀ 不变，所以所有正负 A^j 的 Laurent H_j、T_j 公式仍有效。

第二次 origin convolution 在整数 Taylor/log sector 上是三角算子，最高 log 的 diagonal 为 (γ)_n/n!，0<γ<1 时全部非零；相关原点 exponents 非负，因此没有负指数 beta integral resonance。已审 finite-difference 的最高 R row 及随后的一次实际 period 常数必要性因而不依赖 complementarity。后续只用第一次 β Euler 的 target 注入与既审增长界，得到 (SX)pvec=pvec。当前 S^p=−I 排除 Fix(S) 及 constant forcing 例外，所以原文 F1/F2 仍为必要条件。此处没有宣称重做了独立双参数的完整 original low-log iff。

## origin compression 与全部整数 r

在实际 prime primitive odd 模型中，Fix(X) 恰为 axis coefficient arrays 与各非零 horizontal affine line 的常数数组。actual S=−S_p 的符号给 Q A_c=−B_Dc/p、Q B_d=A_D^-1d。counting norm 中 affine line 有p个点，因此同时有 Q²=−I/p 与 Q*=−Q。由 faithful primitive basis，这些是实际 functions 的 compression，而非 free-symbol 假设。

直接代入右 B、A^r、左 B，利用 PX=P、PF=fP、T_r(1)=r(r−1)/2，得到 F2=f(A_rQ+B_rI)v。该 polynomial-in-r formula 对负整数及 r=0 同样有效。非零 kernel 必要求 pB_r²+A_r²=0。

令 a=π(β+γ)、δ=π(β−γ)，d=−4sin(πβ)sin(πγ)<0。除共同 phase 后的两个 coefficients 与源相符。r≠1 时 imaginary part 的额外因子 (p+1)r+(p−1) 对整数r不为零；若 sin a≠0，只可能 α=0，而 real part 严格非零。因此只剩 β+γ=1，且 rσ=2。r=0、负r不可能满足；r=1 单独对应 u=0。

## r=1 与 complementary resonance

r=1、u=0 时 k₂=f(C−I)v，F1 给 (C−I)²v=0。C unitary，无非平凡 Jordan 部分，因此 Cv=v；结合 Xv=v 得 Sv=v，与 S^p=−I 及 v≠0 矛盾。

对 r≥2、σ=2/r，将 (X−I)²T_r=X^r−I−r(X−I) 代入即得 (7.1)。令 h=Cv−v，则 k₂/f=L_r(X)h。若 Ck₂=k₂，unitarity 给 Re⟨h,L_r(X)h⟩=0。

Fejér identity 可直接由 T_r(ξ)=(ξ^r−1−r(ξ−1))/(ξ−1)² 化成原文两个平方项。已另作 r=2,…,8 的 exact Laurent polynomial 核验作为支持检查；一般证明使用该 geometric-sum 恒等式。ξ=1 的值为r²；非1时两个非负项同时为零，仅可能 ξ=−1 且r偶。X 的阶为奇p，排除此点。因此 Hermitian part 严格正，迫 h=0，再次导致 Sv=v 的矛盾。

## 范围

批准 prime level4p 指定 sector 中任意非零 complex origin-fixed input、任意整数r、任意0<β,γ<1 的 B A^r B forcing 排除。外侧 B powers 固定为1，只含一个分离 origin block；没有将其扩展为其它 words 或所有独立参数 Euler kernels 的完整 stabilizer 定理。没有新 fixed loop 或预算增益。
