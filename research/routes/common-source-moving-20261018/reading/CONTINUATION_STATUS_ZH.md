# 线路七继续研究：已闭合的证明、实际辅助数与尚未取得的原猜想收尾

> 阅读维护：2026-10-20。来源：[逐字节原件](../CONTINUATION_STATUS_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


> 本稿保留继续研究过程中的结构汇总。随后建立的正向有理 Padé 构造与实际一重 LCM 范数终点，见 [ROUTE7_ONE_LCM_NORM_ENDPOINT_ZH.md](ROUTE7_ONE_LCM_NORM_ENDPOINT_ZH.md)。其中已经解决了一个具体移动族的合法极点包与二次权重费用；所需严格负全共轭率仍未证明。

日期：2026-10-18。基线为仓库提交 c1415b65b05e3f5e670587fd0ad5226419b377ad。

本稿接续用户要求继续完成证明后的研究。原目标保持为全部 N≥3 的 Milnor 猜想 B。本轮没有得到原猜想的无条件证明；已完成的是以下若干明确构造的结构、算术与解析判定。不得把这些判定写成原猜想已经完成。

本次阅读顺序：本稿；CONTINUATION_WRONSKIAN_RANK_ZH.md；CONTINUATION_ADELIC_ACCELERATION_ZH.md；CONTINUATION_MULTICUSP_GEOMETRY_ZH.md。REPORT_ZH.md 及此前三份证明保留为上一阶段记录；涉及尚未完成的相对阶数、完整自然阵列、普通 n 型分母等状态，以本轮续稿为准。

## 1. 最强的固定函数结论已经不只针对一张自然阵列

取非零原始整数方向 c，令 U=U_c，m_* 为其首个非零指标。固定不同的正整数 d_j，并采用已证的共同 Legendre 周期 F、参数 x 和函数 H_j=F g_U(d_jτ)。源域记作 E=K(x)(S_j)，K 为实圆分域。

本轮先证明了完整源的 Eichler 类独立性：一个常数线性组合若是余边界，其原函数减去一次多项式便是权 −1 的模形式。Bol 恒等式保证其在所有尖点全纯；负权最大值原理迫使它为零。不同源的第一项次数 m_*d_j 两两不同，再迫使原线性组合为零。这给完整联合单值化的独立二维平移核，不依赖某个未知周期已经非零。

因此，任意阶外 Wronskian 都有严格行消去式

$$
B_r=\sum_{i<j}(-1)^{i+j+1}C_{ij}B_{ij},
\qquad B_{ij}=x(1-16x)W_x(H_i,H_j),
\qquad \theta B_{ij}=\frac{H_iS_j-H_jS_i}{1-16x},
$$


其中 C_{ij} 是明确的整代数源 Wronskian。在源域 E 上，实际独立的自然微分空间维数为 binom(r+2,2)。当 d_i+d_j 两两不同，B_r 的最小相对微分阶数也等于这一数值。后一个数值不自动等于 K(x) 上的最小阶数。

更进一步，设 P 为完整 Picard–Vessiot 场。在原关系成立时，旧共同圆盘的群 G_M=〈T,U_M〉固定 H_j 及 θH_j，只对齐次解作 SL₂ 作用。由固定域和有理函数极除子论证，得到

$$
\{f\in P\cap K[[x]]:f\ \hbox{holonomic 且在 }G_M\hbox{ 下单值}\}
=E[H_j,\theta H_j]\cap K[[x]].
$$


这是一项有明确范围的分类：函数必须处于这个现有微分方程的完整有理函数域内。

## 2. 固定 n 次幂也不能消掉真正的两层分母

对任意固定非代数多项式辅助元 f∈E[H_j,θH_j]，令 j 为它实际依赖的最小 dilation 下标，t=m_*d_j。对任意固定非零整数多项式 P(T)，本轮证明存在固定 k>0、P(k)≠0，使全部充分大的好素数 p 都满足

$$
n_p=pt+k,
\qquad v_{\mathfrak p}([x^{n_p}]f)=-2,
\qquad v_{\mathfrak p}(P(n_p))=0
\quad(\mathfrak p\mid p).
$$


这里是实际 x 系数的赋值，归一化 v_𝔭(p)=1。见证的核心响应为

$$
A_j=F\frac{\partial f}{\partial H_j}
 +(\theta F)\frac{\partial f}{\partial(\theta H_j)}.
$$


齐次 SL₂ 与独立平移保证 A_j 不属于 E，因而它有无限多个非零正次系数。选取其中一个不使 P(k) 为零的 k。随后在 x 中使用 q(x)^{pt}≡q(x^p)^t mod p，得到

$$
p^2[x^{pt+k}]f
\equiv\frac{U(pm_*)}{m_*^2}[x^k]A_j\pmod{\mathfrak p},
$$


右端在全部 p 上方素理想中为单位。较大 dilation、两个坏项的乘积和 p² 指标都在更后的次数，不能参与本窗口。

因此每个合法的固定混合证书 C P(n)∏_h lcm(1,…,⌊b_hn+c_h⌋)，必须至少有两列 b_h≥1/t。普通 n^{e_i} 因子包含在这一结论内。此处先固定 f、次数、代数系数和 P，再令 p 趋于无穷；移动辅助族没有被偷换成固定族。

将这一实际分母下界与同图上的整代数源基线结合，现有 CDT 固定函数接口获胜的必要条件是 S>2/(m_*d_max)，而旧共同圆盘满足 S≤log R_M<2/(m_*d_max)。详细续稿还逐项处理了 CDT 的径向修正；其中先用有限秩截断积分建立整源基线，避免错误地把对大秩合法的半径直接用于小秩。

该结论排除了这个固定 PV 函数域在旧圆盘上的相应证书。它没有排除新的曲面、域外的新积分、移动辅助对象或不同的整数范数机制。

## 3. 已有真正的线性素数阶 moving Hankel

固定任意 r≥2 个 dilation，令 t_j=m_*d_j、A=Σ_jt_j、T=t_1+t_2，B_r(x)=Σ_n b_nx^n。本轮证明全素数三 LCM 上界，并证明完整 Taylor 前缀的实际分母理想满足

$$
\log N\mathfrak D_n=[K:\mathbb Q]
\left(\frac2{t_1}+\frac1T\right)n+o(n).
$$


这控制的是完整前缀的共同分母。它不等于单个最终行列式的分母，不能用来预先排除行列式专属约消。

同时，对全部充分大的好素数 p，置 b_p=A+(p−1)T、s_p=b_p+1，则实际辅助数

$$
\Delta_p=\det(b_{i+j})_{0\le i,j<s_p}
$$


满足 Δ_p≠0 且 v_𝔭(Δ_p)=−3s_p，对每个 𝔭|p 成立。证明把矩阵乘 p³ 后在模 𝔭 下变成首个非零反对角线可见的矩阵。阶数 s_p=Tp+O(1)，不是只得到一个抽象非零子式。

分析部分进一步区分了共形导数、普通 Taylor 收敛半径与倒数围道的容量。实际 Heine 围道公式必须保留这些区别。旧单零点曲面上的整系数非有理代数函数 F((M/4)τ)/F(τ) 给出一个直接基线：如果某个合法围道的倒数像容量小于 1，它自己的整数 Hankel 就会最终全为零，从而被 Kronecker 判据迫为有理，矛盾。因此该类绝对值容量估计不给出所需小量。这是对估计方法的限制，不是实际带符号行列式的下界。

## 4. 一个不能被忽略的对照例：原始频率限制在哪里起作用

不能把适用于任意奇周期源的结构定理直接写成 Milnor B 的证明。下面有一个完全精确的对照。

令 χ 为模 3 的非平凡字符，定义奇的 6 周期整数序列

$$
V=(0,-1,5,0,-5,1),
\qquad
V(m)=4\mathbf1_{2\mid m}\chi(m/2)-\chi(m).
$$


绝对收敛重排直接给

$$
\sum_{m\ge1}\frac{V(m)}{m^2}=0,
\qquad g_V(q)=g_\chi(q^2)-g_\chi(q)\ne0.
$$


第一式中，偶数项的贡献为 4·(1/4)Σχ(n)/n²，恰消掉后一项；第二式的 q 一次系数是 −1，保证不是零函数。相应 Fg_V 在指定目标尖点无条件全阶全纯，但仍有非零源、非平凡全局延拓、其他坏尖点和真实算术分母。

它不是 Milnor B 的反例。N=6 的允许频率只有 a=1，而 V 的 Fourier 表达还含非原始频率 a=2。这个对照说明：完成共同源、局部全纯、Wronskian 非零或有理 Tate cocycle，仍需要一项真正使用原始频率限制的收尾论证。

## 5. 全部实际尖点分支的修复与固定域

完整 PV 群为 V⋊SL₂。任取一个齐次投影非平凡的尖点 unipotent。它的全部实际模群共轭的 Zariski 正规闭包就是整个群：投影先给 SL₂，再与平移群作交换子便得到全部平移。

所以，一个 PV 有理函数若在一个尖点的全部 continuation 分支经各自有限覆盖后普通亚纯，就属于代数源域 E。等价的充分条件是在同一上半平面函数中，修复该尖点完整模群轨道的每一个实际有理 lift。

只选每个尖点等价类的一个 lift、只消有限对数前缀、逐尖点另减周期多项式，均不满足这个假设。现有原关系只保证指定目标的消去，尚未推出全部共轭的消去。

## 6. 新结果与旧仓库结果的归属

原仓库已经有 N=12 的精确相对 Wronskian 阶数与完整平移核，也已经有一般有理方向的完整 Tate cocycle、有理下降和固定整数格。本轮不把这些既有结论重新计为突破。相关旧文为：

- research/routes/period-coupling-20261004/wronskian/EXACT_WRONSKIAN_DIFFERENTIAL_ORDER_ZH.md。
- research/routes/period-coupling-20261004/wronskian/FULL_PERIOD_PV_AND_WRONSKIAN_INDEPENDENCE_ZH.md。
- research/structural-period/EISENSTEIN_EXPLICIT_COCYCLE_ZH.md。
- research/structural-period/EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md。

本轮推进包括全 N 的类注入证明、完整固定 PV 函数分类、混合分母的实际位移素数见证、线性素数阶 Hankel、合法围道及移动截断费用，以及简化的有限部与实际分支计算。完整一般证明在三份续稿内；精确有限核验的作用是发现公式错误，不能替代这些一般证明。

## 7. 尚未得到的最终一步

本轮仍未构造出在原关系假设下、对任意 N 和任意非零原始整数方向都满足严格负完整预算的非零代数辅助数，也未证明原关系必然强制全部实际尖点分支同时可去。因此，没有可以诚实写在 Milnor B 后面的无条件证毕。

还未被本轮定理排除的研究范围包括：真正新的关系专属全局曲面；不属于现有 PV 场的新积分；具有统一阶数控制的 moving 构造；以及作用于同一个实际行列式的复相位抵消。它们是尚待证明的数学内容，不能靠延长有限扫描或重命名局部全纯性来代替。

原始算术 holonomy 判据：Calegari–Dimitrov–Tang，The linear independence of 1, ζ(2), and L(2,χ−3)，特别是 §§7–8，https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf 。共同源的标准 theta 归一化与背景文献见 GENERAL_N_SOURCE_ZH.md。
