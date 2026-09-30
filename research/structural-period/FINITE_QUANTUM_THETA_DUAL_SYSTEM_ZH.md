# 有限配对的每个块确满足完整双系统

相关：[有限配对正文](FINITE_QUANTUM_THETA_PAIRING_ZH.md)、[divisor与插值审定](FINITE_QUANTUM_THETA_INTERPOLATION_ZH.md)、[收敛与系数格审定](FINITE_QUANTUM_THETA_ARITHMETIC_REVIEW_ZH.md)、[逐项双系统](FINITE_QUANTUM_THETA_DUAL_SYSTEM_ZH.md)及[审定](FINITE_QUANTUM_THETA_DUAL_REVIEW_ZH.md)。

2026-09-30。补充FINITE_QUANTUM_THETA_PAIRING_ZH.md；这里直接计算约化dual递推，不从总和已等于I逆推单块。

## 1. 节点归一化随μ移位的严格关系

令

H_i^μ(v)=D_T(v_i)T^{-Aα_i²/2−μα_i}ℓ_i(v;κ_μ)，κ_μ=T^{μ−(A+k²)/2}。

节点值为H_i^μ(v_j)=δ_ij D_T(v_i)T^{-Aα_i²/2−μα_i}。

μ→μ+1时，κ变为Tκ，节点i的值乘v_i。函数vH_i^μ(v)也具有乘子Tκ v^{-D}，并有相同全部节点值。因此在非共振处，由已经证明的theta插值唯一性，

**H_i^{μ+1}(v)=vH_i^μ(v)。**  (shift1)

这是不同theta线丛间的准确移位，不是把ℓ_i当成μ无关。

置S_i^μ(v)=W(v)H_i^μ(v)、G_i(μ)=CT_R S_i^μ(v)，R=T^{-ρ}。则G_i正是主稿的\widetilde B_i，(shift1)给G_i(μ+j)=CT_R v^jS_i^μ(v)（j∈Z）。所有有限移位在同一合法圆取零模。

## 2. dual准周期与加权环域

由主稿φ_T、D_T及H_i的精确automorphy，S_i满足原核的对偶rank-one关系

(1+Hv)^k S_i^μ(Qv)=Q^μ C_−(v)S_i^μ(v)，

Q=T^{-1}、H=T^{-1/2}，C_−是约化系统的明确多项式。于是

P_−^red G_i
 =CT_R[(1+H^{-1}v)^k S_i^μ(v)]
  −CT_{QR}[(1+H^{-1}v)^k S_i^μ(v)]。

记J(v)=(1+T^{1/2}v)^kS_i^μ(v)。从主稿(W)直接列出其可能极点：

- 外侧来自(-T^{1/2}v;T)_∞^k，位置v=−T^{-j−1/2}。R<1而QR=T^{r/k−1}的指数在(−1,−1/2)，故两圆间只可能跨j=0这一k阶极点，恰被J的权重完全消掉
- 内侧来自(-T^{r+1/2}v^{-n};T)_∞，其最大极点半径T^{(r+1/2)/n}<R，因为r<k/2。它们全部在小圆内，不被此次变形跨过
- H_i在C*全纯；其它因子没有新增极点

故J在闭环域R≤|v|≤QR全纯，紧环域Cauchy定理给

**P_−^red G_i=0。**

这一步明确保留并消去了唯一被跨极点；没有把固定anchor本身的非零dual缺陷遗忘。修复缺陷的是有限theta周期配对系数G_i。

## 3. q侧同时成立

μ→μ+τ时T^τ=e^{-2πi}=1，所以κ不变、ℓ_i不变，而显示的节点Gaussian/character因子乘

T^{-τα_i}=e^{2πiα_i}=c_i。

因此G_i(μ+τ)=c_iG_i(μ)。主稿q块B_i(q,L)=φ_q(c_i)Σg_m(c_i,q)L^m的系数相邻商恰为约化b(c_iq^{m−1})/a(c_iq^m)，故把该character相乘后，

**P_+^red[B_i(q,e^{2πiμ})G_i(μ)]=0。**

同时μ→μ+1不改变L，因此第二节也给

**P_−^red[B_i(q,e^{2πiμ})G_i(μ)]=0。**

每个显示项都属于完整双系统的亚纯解，而不仅总和如此。各项可以在Abel共振格有极点；其在真实I中的相消由主稿精确插值恒等式保证。这里不宣称D个显示项线性独立。

## 4. 算术边界

固定整数μ时，主稿的固定圆分q整数块和固定Puiseux T整数Laurent块有明确归一化。这里新核准的齐次系统相容性不改变边界：这是模双有限配对格，不是原Rodrigues w整数格，也没有把根单位处的联合径向抵消变成逐块有限值或固定次数下降。

原始源稿指纹用于确认审定版本；路径与行文整理后副本指纹见本目录MANIFEST.sha256。
