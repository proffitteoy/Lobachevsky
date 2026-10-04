# 延迟 cusp 修复与同一谱矩阵：精确零 moments 的兼容引理

2026-10-03。结合本包已经独审的标准 cusp 三角修复与全 cut TV 定理。

取 N=6p²，令 H_p 为原 one-witness source，H_p^repair 为 STANDARD_2364_AND_C5_TRIANGULAR_REPAIR_ZH.md 的最终函数。二阶shift后的 signed measures 分别记 ν_p、ν_p^repair。

**结论。** 存在固定 c,C>0（可依赖固定 κ），使

||ν_p^repair−ν_p||TV ≤ C exp(−cp)，

且

∫t^j d(ν_p^repair−ν_p)=0，0≤j≤N−2。

从而本文任何以0至N阶 x-jets形成的 monomial、Chebyshev 或 Geronimus transformed actual matrix，修复前后严格相同。固定维 effective channel 也严格相同，而不仅在范数上接近。

**证明。** 新增项是固定个数的 gχ(q^{d})，其中 d≥N，d=O(N)，系数为 Oκ(N)。展开 integrator index m 后，由 elementary TV bound，

||ν_{gχ(q^d)}||TV
 ≤Σ_{m≥1}m^{-2}·[C(dm)^{-1}e^{-c√(dm)}]
 ≤C d^{-1}e^{-c√d}。

乘 O(N) 系数、对固定个数项相加，得 O(e^{-c√N})=O(e^{-c′p})。两边都是已认证 whole-cut 的真实 signed measures，TV级数绝对收敛。

所有新增 source 的 first q-order>N，F 是整数unit、q(x)的order为1，故 [x^j](H_p^repair−H_p)=0 对j≤N。由二阶shift moment identity得到所列精确零 moments。

最后，原 n×n Hankel（n=3p²+1）的所有entry使用指数≤N，exact congruences、fixed basis及同一个 Schur formula都只读这些entries，因此全部精确不变。新的 η、P无需重选：仍可使用原 baseline 的 fixed arch 基。

## 意义与限制

这个引理把“新 cusps 确实填好”与“有限辅助数完全不变”接在同一 whole-cut 模型上。修复可以改变继续路径和局部可填性，同时对当前有限谱矩阵严格不可见。其全局高度、真实指数分歧以及其它返回lifts并未因此消失。

若新 continuation 能支持更好的合法 contours，仍可能提供同一个辅助数的新估计；但不能仅因零 moments 或小TV就丢掉既有 quadratic capacity factor。固定通道仍需要本问题特有的估计。
