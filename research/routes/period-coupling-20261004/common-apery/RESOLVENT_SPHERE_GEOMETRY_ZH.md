# 四分支 algebraic resolvent 的 genus-0 参数与潜在坏点

2026-10-03。参数由主研究线程给出，本文件核验其 geometry、type 和限制。

## 1. Rational parametrization

对 global cubic coordinate u 的三根 x_j，令

g_j=(r_j/(1−x_j)+r_j/(1+3x_j)+r_j+s_j)/4
   =(3+4x_j−3x_j²+w_j)/(4r_j)，G=Σg_j。

所选原 germ 的 G(0)=3。置 t=(G+1)/u，再置 v=4/(t−2)。相应 quartic relation 变为

u³[u(t⁴+8t²−192t+592)−4(t−2)³]=0，

故其非退化 irreducible component 有显式 birational parameter

u=v/D(v)，D(v)=v⁴−2v³+2v²+2v+1。

反向 G=ut−1，因此这是 genus-0 normalization 的显式证明，不只是 Riemann–Hurwitz 的推测。

在所选 base，v=0，u=v+O(v²)。D(0)=1，故 u(v)∈vZ[[v]]，其 inverse v(u)∈uZ[[u]]。所有已证明的 u-Taylor denominator types 在这个 base change 下原样保持；特别是 local Tr₃H4 的 d_n² 类型无新增指数 bad-prime cost。

## 2. Ramification

u′(v)=−(v−1)(3v³−v²+v+1)/D(v)²。

u=0 的 preimages 是 v=0（unramified）与 v=∞（ramification3）。u=1/4 的 preimages 为

(v−1)²(v²+1)=0，

所以 v=1 ramification2，v=±i unramified。其余三个 simple critical points 是 3v³−v²+v+1 的根，映到旧 cubic coordinate 的 κ₁,κ₂,κ₃。

总 ramification 是2+1+3=6，符合 degree4 genus0 map。

## 3. 原 cusp bad values 的 preimages

- u=1/4：v=1、±i
- u=1/3：D(v)−3v=0，约为 −0.07069598687±0.75874495678i、1.07069598687±0.75874495678i
- u=∞：D(v)=0，约为 −0.36602540378±0.36602540378i、1.36602540378±1.36602540378i

目标 u=1/12 的 preimages 是 D(v)−12v=0：

0.101875012670582，2.63017579489830，−0.366025403784439±1.89685956553281i。

目前只有从 v=0 沿正实路径达到最近根 0.101875… 的指定 target branch 已获得原 period relation 的可去性。不能单凭 r-sign 推断另外三个 target preimages 也可去。

## 4. Algebraic resolver 的作用边界

这张 sphere 消除了所选 r-sign pattern 的四分支代数障碍，但 H 仍是 Legendre/Eichler local system 的 multivalued section。由不同 paths 达到同一个 ordinary point 的两个 branches，可能相差非零 homogeneous period。

因此原 κ 的某个 unramified v-preimage 仍可能是 local Tr₃H 的 square-root singularity：代数 branches 交换时，period branches 未必是同一个解析 germ。不能仅因 inverse roots/radicals 已被 resolver 组织好，就宣称这些点全部 apparent。

实际少量高精度 ODE continuation 的检查见 `TRACE_PERIOD_NUMERICAL.json` 及其 refinement。该检查专门比较 coalescing pair 的 U4、V 值和导数，并使用实际 G/L 进行诊断；它不把数值比值视为原 Q-linearity hypothesis 的证明。
