# 外 Wronskian 在共同代数域上的精确微分阶数

2026-10-03。使用本包已证明的完整PV核；只计算真实微分rank，不推数值独立性或正预算。

## 定理

固定r≥2，共同代数域取A=K_{r−1}⊗C，既定base分支如前。令

B_r=μ^k W_x(H₀,…,H_{r−1})，k=r(r−1)/2。

则B_r在A上的最小首一齐次标量微分算子的阶数恰为

m_r=1+2r+binom(r,2)=binom(r+2,2)。

前三个非平凡阶数为6、10、15。它们是在A上的阶数；若回到C(x)，不能忽略[A:C(x)]。

## 1. 完整Galois orbit的有限生成集合

齐次基底取F、Z=τF，Wronskian W(F,Z)=1/(2πiμ)。记D_j^F、D_j^Z为在B_r的determinant中仅把第j列替换成F、Z的结果；记E_ij为将第i、j列分别换成F、Z的结果。

完整PV核允许各列H_j独立平移任意c_jF+d_jZ。determinant的多线性说明三个以上被替换列的项为0，因为它们来自同一个二维齐次解空间。因此全部Galois orbit包含于

V_r=Span_C{B_r,D_j^F,D_j^Z,E_ij : 0≤j<r,0≤i<j<r}。    (1)

反过来，一次平移差分给每个D，一次F平移和另一次Z平移的二次差分给E。故(1)恰为orbit的C线性张成。

## 2. 代数项E_ij的独立性

写s_j=L₀H_j。因H_j=x^{a_j}+…、a_j=3·2^j且p=x⁻¹+O(1)，有

s_j=a_j² x^{a_j−2}+…。

任意source子族的首阶互异，所以其Wronskian非零。行消元和齐次Wronskian给

E_ij=± μ^{k−1}(2πi)⁻¹ W_x(s_l:l≠i,j)。              (2)

r=2时右侧空Wronskian按1记。于是E_ij∈A，且首阶精确为

N_r−a_i−a_j，N_r=Σa_l。

不同pair的a_i+a_j互异，因为它们是两个不同2次幂之和。因此binom(r,2)个E_ij在C上线性独立。

## 3. 2r个一次项的独立性

D_j^F的首阶为N_r−a_j：将j列的指数替换为0，Vandermonde仍非零。因此D_j^F在C上线性独立。

由共同源行消元，可将B_r写成

B_r=Σ_{i<j} C_ij(x)(H_iH′_j−H′_iH_j)，C_ij∈A。

令C(x)为对应skew cofactor矩阵。假定某常数线性组合

Σ c_jD_j^F+Σ d_jD_j^Z + a(x)=0，a(x)∈A。

利用全部H_i,H′_i在P=A(F,F′,τ)上的代数独立性，先比较H′_i的系数，得到

C(x)c+τ C(x)d=0。

τ超越于A（基点log monodromy），所以C c=C d=0。这又使对应纯F组合分别为0；第一个首阶论证给c=d=0，最后a=0。

因而2r个D项在加入全部代数E项后仍独立。

## 4. 二次项与最小阶数

B_r对独立变量H_i,H′_i是一个非零二次多项式，而D项至多一次，E项次数0。因此B_r不能落在其余项的C线性张成中。由(1)，orbit维数恰为m_r。

最后把orbit维数和最小标量阶数接起来，无须额外猜cyclic vector：若一个A系数阶数m算子杀B_r，它杀全部Galois conjugates，其局部解空间最多m维，故m≥m_r。反之，取V_r的任意C基底f₁,…,f_{m_r}，其Wronskian非零，算子

y↦W(f₁,…,f_{m_r},y)/W(f₁,…,f_{m_r})

是首一m_r阶算子；Galois变换只对基底施以常数矩阵，所以该算子的系数被整个G固定，属于A。它杀B_r，证明最小阶数恰为m_r。

## 使用范围

这给出B_r、B′_r,…,B_r^{(m_r−1)}在A上的线性独立性。普通导数只引入系数索引的固定移动和整数乘因子，所以三列LCM上界允许固定offset后仍有效。实际CDT函数族还须选定同一curve/坐标、全部嵌入与合法maps，并清除地图所及点的有限极点。

不能把m_r直接当成C(x)阶数，也不能只凭二次增长rank断言type/rank预算有利。
