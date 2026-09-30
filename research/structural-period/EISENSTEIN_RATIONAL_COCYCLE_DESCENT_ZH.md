# 更强下降：原 rational 方向的全 cocycle 实际在 Qπ²

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。原 REPORT §§0–7 的K-valued结论不改；这里记录更强的全参数推论，已通过独立审定。

## 0. 新结果

若原方向 c_j∈Q，则 REPORT 的 R_γ、S_γ 实际属于Q。因此明确规范 G_c−η_c 的 cocycle在Qπ²[τ]_{≤1}，一次清有限生成元分母后在Δ⁻¹Z²；这里不再付出增长圆分域或固定K的额外次数。仍未推出kernel存在非零Kummer character。

## 1. 一个完整 Galois 重标证明

令z=ζ_C。因M|C，α(r)=Σ_jc_j(z^{Cjr/M}−z^{−Cjr/M})属于Q(z)。把所有三角函数写为

T_a(r)=z^{ar}/(1+z^{ar})−½，
B(r)=−4z^r/(z^r−1)²=csc²(πr/C)，
J(r)=−(z^r+1)/(z^r−1)=i cot(πr/C)。

R=(1/(2C²))Σ_rα(r)T_a(r)B(r)，S=Σ_rα(r)Z_rJ(r)。

r=0、C/2处所有带α的原项按REPORT规范为0。任意h∈(Z/CZ)^×作用z↦z^h，都同时把α(r)、T_a(r)、B(r)、Z_r、J(r)分别送到对应的hr项。r→hr是置换，保留两个略去的residue类，故两和被整个Gal(Qζ_C/Q)固定。因此R,S∈Q。

这里σ_h不需要固定每个α(r)：它把α(r)一起变成α(hr)，正是此前固定K证明可以进一步加强的原因。整个论证没有对η或任何未知实数关系做Galois操作。

## 2. 纯有理 Bernoulli 公式，无需圆分域计算

令d≡a⁻¹ modC。记周期B₁在整数处取0，非整数x处取{x}−½；B₂(x)=x²−x+1/6并周期延拓。则

R_C(a)=Σ_j c_j Σ_{k=1}^{C−1}(−1)^k B̄₁(dk/C)
      [B₂({k/C+j/M})−B₂({k/C−j/M})].                (2.1)

证明：在Z/C的DFT约定 f_r=Σ_k f̂_k e(kr/C)下，置T_a(C/2)=0及B(0)=0，有

T̂_a(k)=(−1)^k B̄₁(dk/C)，
B̂(k)=2C B₂(k/C)−1/(3C)，0≤k<C。

第一个由cot的有限sawtooth Fourier式及r→r+C/2得出，第二个由csc²有限Fourier式得出。α的DFT只在±Cj/M处取±c_j，代入 R=(2C²)⁻¹ΣαTB，常数−1/(3C)消去，即得(2.1)。

于是 REPORT 的核判据完全变成两条有理数等式：

R_C(a)=R_C(d)=0。

固定有限生成元一次清分母给Δ⁻¹Z²。不同word参数C所显示的有限和分母会变化，但由cocycle律，最终有理分母被同一Δ整除；不能把未求和的分母当最终分母。

## 3. 群论范围

对非零有理行向量q=(u,v)，总存在非平凡整数unipotent矩阵固定q；这比K坐标比可能非有理更强。但若要用Q(γhγ⁻¹)=qγ(h−1)γ⁻¹构造新kernel元素，还必须证明该h本身位于kerQ。‘q有有理斜率’不提供这一步。即使构造成功，κ(γhγ⁻¹)=κ(h)，所以若h来自旧κ=0核，仍未逃出Kummer核。

因此有理下降真正完成的是：将未知period问题去掉，留下一个固定整数仿射表示的原点稳定子与有限character之间的精确群问题。本文不把这项化简冒称已解决群问题。
