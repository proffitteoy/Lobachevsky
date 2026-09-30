# 本原权重完整关系方向非零性的独立审稿

相关：[截断 log 整数格](PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md)/[审定](PRIMITIVE_TRUNCATED_LOG_REVIEW_ZH.md)、[angular primitive 首层](PRIMITIVE_ANGULAR_TOP_ZH.md)/[审定](PRIMITIVE_ANGULAR_TOP_REVIEW_ZH.md)、[t=0 条件性最终非零](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md)/[审定](PRIMITIVE_CONDITIONAL_NONVANISHING_REVIEW_ZH.md)。

2026-09-30。源稿 PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md，SHA256
ee31d1f8cf43b6f1029967437adf65441bdccc91f68736dbd3cc4395ae9e0175。

结论：全文数学通过。它真正闭合 primitive 简单极点族在全部假定关系方向的最终非零性；不证明完整范数净量。

## 1. 每个充分大 n 的移动素数，不只是子列

m_n=(R+1)n+O_M(1)来自既有 Hermite degree 的上下界。对任意固定1≤h≤floor(R/2)，有2h<R+1，故稿中两条严格比例边界间确有固定区间。PNT 在每个足够大的 n 上给 p∼n；实际 floor(m_n/p)=h、p>2n、p²>2m_n+2及避开固定坏素数同时成立。

已审完整 Top 的非零代数首系数给每个 p 上素理想赋值−2，故a_n(q)本身非零。此推导没有只检查单坐标，且 n₀ 可以依固定 M,q。

## 2. kernel 阈值和全部例外

取负本原轨道的判别正确：4|M时保持原轨道，否则与原轨道不交，所以R分别为φ/2或φ。

独立逐素数复算得到

φ(M)/dχ=φ(f)∏_{p|M,p∤f}(p−1)。

4∤M时该整数至少2，H=φ/2覆盖全部odd字符。4|M、M>4时φ被4整除，漏出H=φ/4恰要求此偶整数为2；primitive odd conductor只能3或4，且f外只能有素数2。故确切得到纯2幂的χ_{−4}，或2^a3^b（a≥2,b≥1）的χ_{−3}，各为唯一有理方向。两者不在同一M上形成二维混合kernel。

## 3. Gauss 缩放和常数

对源稿 Möbius Gauss 和逐项求和，k=(M/(df))v产生的净比例确为df/M，而非其倒数。故常数是

τ(χ*)/(2i)·(f/M)∏(1−pχ*(p))·L(2,barχ*)。

因此两个实际例外分别为4G/M，以及9√3 L(2,χ_{−3})/(2M)。Euler乘积在s=2绝对收敛非零；实quadratic情形每项正。无需调用任何尚未证明的Catalan无理性。

## 4. 量词和依赖边界

未知period关系仅在原指定嵌入假定。用于kernel的Galois/Fourier操作只作用于已明确的有限代数首系数；源稿未共轭未知period关系。

漏向本身的原Clausen组合已经非零，因此任何假定关系方向必在可见部分。M4单period情形是明示的条件性空假设，不冒充辅助数本身的无条件非零。

本证明只需已审GRID在p>2n、p∤2M处的局部整性，及ANGULAR_PRIMITIVE_TOP，不依赖新TRUNCATED_LOG系数改善。也不要求权重positivity。剩余仍是同一辅助数的实小量和全范数预算，源稿对此边界准确。

最终读回：源稿63f7210ce2acce327e901328a0c89ac095cb666cbb509652f6382e688a98a0f7仅增加审定状态/审稿链接，数学未变，可以冻结。
