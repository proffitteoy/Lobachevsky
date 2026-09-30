# 单分母 Cartier 降阶的独立审稿

相关：[Cartier 下一层](GEOMETRIC_CARTIER_NEXT_REDUCTION_ZH.md)、[素数窗口](GEOMETRIC_PRIME_WINDOW_BOUND_ZH.md)、[简单极点归一化](GEOMETRIC_SIMPLE_POLE_NORMALIZATION_ZH.md)、[高极点统一格反例](GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_ZH.md)。各稿有对应独立审定。

2026-09-30。全文审定通过。M=8 的首项符号已按本审稿修正并读回。最终源 SHA256：`e75047b4dfa384b36a55729472cf24f4e341bf7a6058e14c10bb11a95b4d36f7`。审阅源： [GEOMETRIC_CARTIER_NEXT_REDUCTION_ZH.md](GEOMETRIC_CARTIER_NEXT_REDUCTION_ZH.md)。

## 1. 有限合成与有理 Cartier 的语义

有限负二项式恒等式逐项复算正确。\(H/g\) 确为多项式：原本原顶点的 \(H_L\) 都消失，且 \(g=\alpha v(1-v)\) 在两端各为简单零。故完整 (Combine) 的左侧为多项式；右侧两项可各有有限极点，不能分别进行未标定积分。

作者的 \(\mathcal K_p\) 是不取系数 \(p\) 次根的 Cartier 提取，系数线性；在有理函数域上对应 Frobenius twist 后的标准 Cartier。任意 exact differential 的系数在被选中的指数处为零，因此 \(\mathcal K_p(dR)=0\)，不要求 ordinary 条件。

## 2. 非中心项的严格消去与完整余项

除以 \(T^{u+1}\) 后，单项为 \(z^Aw^Bdv\)，有 \(A+B+2=2hp\equiv0\)。于是
\[
 d(z^{A+1}w^{B+1})=(A+1)(z'w-w'z)z^Aw^Bdv.
\]
\(z'w-w'z=\zeta^a-\zeta^{-a}\) 在当前好素数处为单位。\(A+1\equiv L(n-j)\)，且 \(2n<p\)、\(p\nmid L\)，故唯一非 exact 下标为 \(j=n\)。中心系数为正 \(b_n\)，并有 \((g-1)^{-u-1}=(-1)^{u+1}T^{-u-1}\)，所以 (Center) 的符号和系数通过。

\(\mathcal K_p(Rdv)\) 等于两个多项式微分之差，确实没有剩余有限极点。其系数可以从无穷远 Laurent 展开提取，且
\(\deg_\infty R\le2m-2t-2\) 给输出次数至多 \(2h-2\)。因此最多 \(2h-1\) 个系数，积分分母均为 \(p\)-单位。径向的 \(S_h\) 与中心项中的 \(\mu_{h-1}\) 精确相减，留下 \(S_{h-1}\)。完整 (ReducedNext) 和 (h1) 均通过。

## 3. M=8 首项的符号修正

\(H=4s_av(1-v)(1+\beta_av(1-v))\)、\(\kappa_a^2=6-4X_a\) 均正确。但 \(g-1\) 的二次首系数为 \(-\alpha_a\)，所以
\[
 [v^{p-1}]_\infty R=-\frac{t\kappa_a^t}{\alpha_a},
\]
不是原稿的正号。将此代入 \(-[v^{p-1}]_\infty R/(2D_{t,u})\)，再用 \(u=1\)、\(t\equiv1/2\pmod p\)，得到
\[
 \boxed{pA_{n,2n,a}\equiv-\frac{(6-4X_a)^n}{2-X_a}\pmod{\mathfrak p}.}
\]
这是同一 \(J=bJ_0+A\) 归一化下的符号，不能靠把完整辅助数 \(a(q)=-\sum q\nu A\) 的另一个负号混入坐标式来改变它。两处修正不改变后续方向比或非零结论。

## 4. 无限子列与真实预算范围

两个坐标的比仍为 \(\varepsilon_0^{2-4n}=\varepsilon_0^{1-p}\)。若 \(p\equiv3\pmod8\)，\(\varepsilon_0^p=1-\sqrt2=-\varepsilon_0^{-1}\)，比为 \(-3-2\sqrt2\)。在惰性剩余域中，\(1,\sqrt2\) 线性独立，故完整非零整数方向的和只会在 \(p\) 同时整除两个系数时消失。排除有限固定坏素数后确有 \(v_{\mathfrak p}(a(q))=-1\)。对 \(p\equiv7\pmod8\)，比例为 1，所指出的再消去现象也正确。

每个 \(n=(p+1)/4\) 只定位一个素数，范数贡献为 \(O(\log n)\)，没有得到线性有限处成本。\(\kappa=2\) 的最小角端点率至少 \(4/(\sqrt2-1)^2>23\)，而共同 period 系数指数率为 16；当最小角系数非零时，归一化误差指数增长。作者没有把该无限非零子列误写成净量突破。

最终结论：通用 Cartier 降阶与无限子列赋值机制成立；上述符号已修正读回，可以冻结。一般剩余 Laurent 系数的非零分布、小素数层和完整净量仍未闭合。
