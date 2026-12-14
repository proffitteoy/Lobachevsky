# $N=12$ 当前状态

[一般分母的条件证明 §6](../research/routes/cyclotomic-fixed-line.md#conclusion)也适用于 $N=12$。截至 2026-12-14，所依赖的两项预印本输入尚待独立核验。记 $A=\Lambda(\pi/12)$、$B=\Lambda(5\pi/12)$，$v_3,v_8$ 分别为正理想四面体和正理想八面体的体积。分布公式给出 $4(A-B)=v_3$ 和 $6(A+B)=v_8$。因此 $A,B$ 在 $\mathbb Q$ 上线性无关，等价于 $v_8/v_3$ 无理。[两个标准体积与十二分角](../research/routes/turks-head-volume.md)

## 两平方和与有理 Hankel 行列式

以 $r_2(n)$ 计有序带符号的两平方表示，令 $T_j=\frac14\sum_{n\equiv j\bmod12}r_2(n)/n^2$，$j=1,5$。则 $v_8/v_3=3(T_1+T_5)/(T_1-T_5)$。在[平滑截断](../research/routes/gaussian-lattice-20261212/smooth.md)上混合不同次数，再减去截断外的取值，沿充分大素数阶 $d$，两侧逼近 $T_1/T_5$ 的误差达到 $\asymp d^{15/4}e^{-\pi\sqrt d/3}$。所选线性和的对数分母为 $\Theta(\sqrt d\log d)$，没有得到比值的最简分母下界。若有零关系，同时闭路的完整行列式仍需 $(1/2+o(1))d^2$ 的对数分母。[有理约化](../research/routes/gaussian-lattice-20261212/README.md) · [原行列式](../research/routes/gaussian-lattice-20261212/hankel.md) · [混合权与闭路](../research/routes/gaussian-lattice-20261212/cycles.md) · [复算](../experiments/README.md#gaussian-lattice)

<a id="geometric-capping"></a>

## Borromean 环补空间中的补面问题

固定体积为 $2v_8$ 的 Borromean 环补空间 $M$。以尖点为顶点取正向理想四面体，允许它们在 $M$ 中重叠。若所有面在甲板群作用下按相反的边界定向配平，就得到度数为 $d$ 的整数尖点循环。它的 $n$ 个四面体总亏损为 $\delta=n v_3-2d v_8$。尖点四面体的交比属于 $\mathbb Q(i)$，所以每块体积都严格小于 $v_3$，从而 $\delta>0$。若 $2v_8/v_3=p/s$ 为有理数，正亏损至少为 $v_3/s$。因此，只要造出一列完整循环使**总亏损**趋于零，即可证明特例。[整数循环与体积下界](../research/routes/turks-head-volume.md#borromean-integral-cycles)

| 构造 | 得到的结论 |
|---|---|
| 四条中心边的连通开放链 | 取 $k=q^2\to\infty$，中心边在同一个源复形中依次经过 $\infty,0,1,1/q$ 并围成四边形。两条配面闭路给出不交换的甲板变换。已接入的 $O(k)$ 块合计亏损为 $O(1/k)$，外侧仍有未配面。[四条边星的连接](../research/routes/borromean-edge-length-balance.md#connected-four-stars) |
| 八块的一度闭链 | 在统一的群标记下已核验全部 32 个有向面记录。该例给出固定正亏损 $8v_3-2v_8$，也给后续配面对照用的完整样例。[面配对与次数](../research/routes/borromean-matrix-audit.md#baseline) · [m2 标记的群成员判据](../research/routes/borromean-matrix-audit.md#parity) |

**待解决的是把开放链的外侧面配完，并使新增块计入后的总亏损仍趋于零。** 对上述四边形，一个充分条件是用正向尖点四面体补完配对，保留四条中心边原有的内部配对和绕数，并使其余源边满足 $\sum_e(\nu_e-6k_e)L_e=0$。这里 $\nu_e$ 是沿边计入的二面角个数，$k_e$ 是绕数，$L_e$ 是截断长度。此时全链总亏损至多为 $\frac{\pi}{3}\log(q/(q-1))$。[四轴候选与闭合条件](../research/routes/borromean-edge-length-balance.md#four-axes) · [独立选择端点与绕数](../research/routes/borromean-edge-length-balance.md#separate-scales)

## 另外两种几何构造

- **共同闭全测地切面。** 切开两个标准端点的有限盖再拼接，在同一座流形上得到完整表示的体积和与其共轭表示的有向体积差。关键的未决问题是指定块数下该差能否为零。不同块数比的流形不能有共同有限盖，这已排除一类覆盖对称性解释。[体积和与体积差](../research/routes/common-closed-surface.md#signed-hybrid) · [有限盖的限制](../research/routes/common-closed-surface.md#commensurability)
- **Turk’s head 链环。** 记链环补空间的体积为 $V_m$。Dehn 填充已给出 $0<4mv_3-V_m=O(1/m)$。要用这个小量推出无理性，仍需证明无穷多个 $V_m$ 属于同一个固定分母的群 $(\mathbb Z v_3+\mathbb Z v_8)/D$，或给出其他通往两个标准体积的论证。[链环体积与剪拼](../research/routes/turks-head-volume.md) · [锥角闭路与体积](../research/routes/turks-head-cone-periods.md)

## 算术约化与尚待证明的估计

9 月 25 日的证明稿把目标化为 $S_1/S_2$ 的无理性，构造了相应的整数形式。Route 2 缺少对式 (14) 的独立估计。对其中两个指定超几何函数生成的单调有理 Gram 矩阵，须证明整数第一最小值 $m_d\to\infty$。等价式 $m_d\to\infty\Longleftrightarrow S_1/S_2\notin\mathbb Q$ 刻画了这一步。另两种足够的结果是，在同一无限子列上构造两组独立整数形式且二者的认证上界共同趋零，或在一个方向上构造实际非零且上界趋零的形式。[单篇算术证明稿及条件性完成证明](N12_PROOF_WITH_GAP.md)

该稿第六至八节给出正滤波逼近的半周期有限代数基、充分大素数阶的代数非退化、局部赋值和整数行平衡。要从这些有限代数近似控制真实值，仍缺全处高度估计或直接的实数下界。第九节把调节子的范数条件写成分母理想条件。有限阶修正可以消项，整指数修正遇到模素数共振，从一个实关系推出模幂类消失仍待证明。[正滤波、素数阶与调节子](N12_PROOF_WITH_GAP.md)

10 月 7 日接入的周期对齐行列式使用另一个辅助族。对每个非零有理方向，十二个基块的行列式分别非零。避开依赖于方向的有限例外后，可取得无限非零素数子列。本族完整净上界的二次系数约为 $22.780372$，仍为正。[行列式原稿](../research/routes/catalan-determinant-20261007/REPORT_READABLE_ZH.md) · [证明地图](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant) · [所需估计](research-main-direction-action.md#catalan-determinant-interface)

一般分母有独立的[连续证明](../proof/MAIN.md)及[完整分母估计缺口](../proof/BLOCKER.md)。专题原报告、有限复核、哈希及上一阶段的推广条件可由[实验索引](../experiments/README.md)、[历史库](../history/README.md)和[圆分路线阶段记录](GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)查阅。
