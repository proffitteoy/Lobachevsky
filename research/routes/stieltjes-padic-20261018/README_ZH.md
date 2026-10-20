# Lobachevsky 第十路线：续研证明与核验记录

日期：2026 年 10 月 18 日；本版包含继续推进后的完整结果。

**目标状态：Milnor 猜想 B 的一般无条件证明仍未完成。** 本包保留了已经完成推导并交叉审查的中间定理，以及跨实现构造的具体核算。局部调节子单射、正性半判定和条件性辅助小量没有被当作最终证明。

## 项目基准

核查的仓库提交为 [c1415b65b05e3f5e670587fd0ad5226419b377ad](https://github.com/proffitteoy/Lobachevsky/commit/c1415b65b05e3f5e670587fd0ad5226419b377ad)。参照该提交的 [当前证明地图](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/ACTIVE_PROOF_MAP_ZH.md) 与 [数学推进接口](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/docs/research-main-direction-action.md)。

最终必须对每个 \(N\ge3\)，排除 \(I_N=\{1\le a<N/2:(a,N)=1\}\) 上的所有非零有理关系。本路线沿有理节点 Stieltjes 核的分布修正，以及标准半移位量子截面的有限阶算术分离两个接口推进。

## 一、本次完成的主要定理

### 分布修正的完备正性证书

在明确的 \(C([0,\infty])\) 上确界范数中，全部有限有理分布修正的闭包恰好是 Lobachevsky 积分泛函的核。因此，对任意有限有理节点方向 \(Q\)，

\[
L(Q)>0
\quad\Longleftrightarrow\quad
\text{存在有限有理分布修正，使 Stieltjes 分子非负且不恒零。}
\]

所有证书可以枚举，并以有理多项式实根算法核验。对 \(Q\) 与 \(-Q\) 并行搜索，至少一个搜索终止当且仅当 \(L(Q)\ne0\)。这项等价尚未证明每个非零 primitive 输入均能终止。

一个明确的 \(N=12\) 证书，在节点 \((1/12,1/6,1/4,1/3,5/12)\) 上使用整数向量 \((1,-8,12,12,-33)\)。其分子为

\[
P(u)=\frac5{17915904}u(23+5580u+25920u^2)>0\quad(u>0).
\]

结合两条分布零关系，严格得到 \(\Lambda(\pi/12)/\Lambda(5\pi/12)>12/5\)。此不等式未被当作比值无理性的证明。

### 完整局部调节子的无限族有理单射

令 \(K_N=\mathbb Q(\zeta_N)\)、\(V_N=B(K_N)\otimes\mathbb Q\)。证明了完整局部映射 \(D_p:V_N\to K_N\otimes\mathbb Q_p\) 在以下范围内的无条件 \(\mathbb Q\) 单射性。

| 圆分域 | 已选素数 |
| --- | --- |
| \(\mathbb Q(\zeta_{2^k})\)，\(k\ge2\) | \(p=5\) |
| \(\mathbb Q(\zeta_{\ell^k})\)，\(k\ge1\)，\(\ell\ne5\) 为奇素数且 \(\ell-1\) 是二次幂 | \(p=5\) |
| \(\mathbb Q(\zeta_{5^k})\)，\(k\ge1\) | \(p=7\) |

证明逐层分离奇有理简单块，使用精确 trace 规范及有限多对数有理函数在根单位陪集上不可能恒定的事实；不假设有无穷多个 Fermat 素数。分裂素数情形始终使用完整 \(K_N\otimes\mathbb Q_p\)。

### 三次幂族的格同构与三阶检测

令 \(N=3^k\)，

\[
L_N=\bigoplus_{a\in I_N}\mathbb Z\,N([\zeta_N^a]-[\zeta_N^{-a}]),
\qquad S=\mathcal O_{K_N}\otimes\mathbb Z_5.
\]

证明了更强的格同构

\[
25^{-1}D_5:L_N\otimes\mathbb Z_5\overset{\sim}{\longrightarrow}S^-.
\]

因此每个整数系数并非全被 \(5\) 整除的原方向，都有 \(v_5(D_5(\beta))=2\)。对同一标准截面 \(H_\beta(h)=1+\sum b_jh^j\)，前两阶系数在 \(5\) 处整，而 \(v_5(b_3)=-1\)。

这把该族所需的跨实现命题压缩为一个三阶系数的整性命题。**原复周期关系是否强制这个三阶系数整，仍未证明。**

### 首层退化仍可证明有理单射

一般地，若首层矩阵的秩亏小于最小奇有理简单块维数，则完整 \(D_p\) 在 \(\mathbb Q\) 上单射；证明不要求 \(p\nmid|G_N|\)。

在 \(N=37,p=5\) 的严格实例中，空间维数为 \(18\)，首层秩为 \(17\)，最小奇有理简单块为二维，所以有理核仍为零。证明稿附明确的 \(17\times17\) 单位子式和核向量，并由不同算法独立复算。

### 有限 jet 恢复调节子

对整数或 \(p\) 整圆分格中的 \(\beta\)，证明 \(D_p(\beta)\bmod p^M\) 可由 \(H_\beta\) 的 \((M-2)(p-1)-1\) 阶 jet 严格恢复，\(M\ge3\)。公式给出精确的 \(p^M\) 误差理想。任意带 \(p\) 分母的有理 \(\beta\) 需先缩放到此范围。

## 二、已经完成核算的全局连接

| 具体构造 | 严格得到的结果 | 未获得的内容 |
| --- | --- | --- |
| 同一半移位截面的 Borel 延拓 | 显式极点、留数、整数 Euler 跳跃乘子和精确 median 重构 | 整数跳跃乘子不推出截面在有限处整；非零方向的普通形式级数仍发散 |
| 原实关系沿圆分塔取完整 trace 提升 | 零关系合法传到上层，但只位于旧部；相应形式变换在好素数处可逆 | 没有产生新特征方向或更强局部整性 |
| 闭合系数 Frobenius 的真实商 | 原关系消去复 action；首 Borel 极点却靠近原点 | 没有得到 Dwork 整系数同余 |
| 有限截断与共同有理参数 \(q_r\to1\) | 在原关系下有标准截面的复渐近，每个截断也局部整 | 固定 Taylor jet 的局部极限不同，不能交换为标准截面的系数整性 |

比较使用同一个明确乘积及规范化。精确 median 重构使用 Fantini–Rella 已证 Theorem 3.9，并消去其偶修正；未使用其另列的对偶可求和猜想。

## 三、全 \(N\) 有理辅助数与真实分母

构造了显式正有理数 \(R_q(M)\)。在原关系成立时，它趋于 \(1\)，且差值有非零幂次渐近；新素数赋值还无条件保证它最终不等于 \(1\)。

其实际既约分母满足

\[
\liminf_{M\to\infty}
\frac{\log\operatorname{den}R_q(M)}{M^2}
\ge\frac{3N^2}{8\varphi(N)}\|q\|_1.
\]

分子有同样下界，真实高度有同尺度上界。因此原始前缀乘积无法在趋于无穷的大阶上闭合整数小量反证；所有固定有限组整数尺度与固定整数权的乘法外推也有相应的渐近失败证明。该结论未排除有限阶的其他判据，也未排除阶数随参数增长的其他构造。

## 四、阅读顺序

1. [有理局部分离与无限圆分塔](route10_rational_padic_separation.md)：无限族定理、三次幂格同构、秩亏判据、有限 jet 恢复及 trace/Frobenius 检验。
2. [三阶桥梁与有限截断](route10_finite_lift_audit.md)：标准及有限乘积系数、共同参数、极限交换的准确障碍。
3. [分布修正的完备正性证书](route10_distribution_positive_certificates.md)：闭包分类、证书搜索和全整数实例。
4. [精确有理乘积及真实分母](route10_rational_product_bridge.md)：全 \(N\) 辅助数、非零尾项、真实赋值和固定外推。
5. [Borel、Stokes 与精确 median 重构](route10_resurgent_bridge.md)：同一对象的全局解析公式及有限处边界。
6. [\(N=37,p=5\) 独立审查](route10_n37_independent_audit.md)：不同算法的硬证书和有理核论证。
7. [Stieltjes 与全正性基础](route10_stieltjes_notes.md)、[局部整性与首分母基础](route10_padic_notes.md)：前一阶段的完整推导。

## 五、复现与审查

代码仅使用 Python 标准库。分别运行各 Python 文件即可；对应 JSON 记录已随包保存。

| 代码 | 核验内容 |
| --- | --- |
| route10_jet_checks.py | 128 项首层公式、12 项较高赋值首分母公式及 \(N=4,p=149\) 首层消失例 |
| route10_orbit_detectors.py | 圆分商环的精确模 \(p\) 秩与有理特征块 |
| route10_continuation_checks.py | 三次幂首层满秩、\(N=37\) 子式及核、五节点正多项式的独立复算 |
| route10_product_checks.py | 真实素数赋值、高度界、矩恒等式；对数部分另以高精度数值审计 |
| route10_distribution_checks.py | 明确证书、核界、resolvent 乘积及 Bernoulli 分布常数 |

有限计算核验具体常数和实现；无限族、全阶估计与闭包定理由一般证明承担。局部无限族、trace 因子、首层硬证书及 Borel 公式均完成独立交叉审查。

## 六、最终目标的准确位置

正性完备性尚未给出每个 primitive 有理输入的统一终止定理；局部单射尚未给出单个复周期关系到局部整性的传播。这两处都不能省略。

尤其是 \(N=3^k\) 已有完整的三阶局部检测，但所需命题

\[
D_\infty(\beta)=0
\quad\Longrightarrow\quad
[h^3]H_\beta\in S
\]

仍没有获得证明。它若成立即可闭合该族；本包没有假定其成立后宣称目标已证。一般 \(N\) 的 Milnor 猜想 B 仍未完成。
