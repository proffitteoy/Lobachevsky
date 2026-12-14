# Rodrigues 构造的未证命题 B · 完整分母理想的净量趋零

> 2026-12-14 归档。以下保留原稿的时间和判断。现行主线见[圆分路径条件证明](../../proof/MAIN.md)。

阅读导航整理：2026-10-03；数学命题更新：2026-09-30。**状态：未证。** 本页是 [MAIN](MAIN.md) 第 5 节命题 B 的唯一维护位置。换线前的状态记录在[归档状态](../status.md)，替代构造见[推进接口](../research-main-direction-action.md)；不向本页追加候选方法日志。

## 固定对象

固定偶数 $M\ge4$，令 $h=M/2$、$r=\varphi(M)/2$、$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$，并固定由 $\zeta_M=e^{2\pi i/M}$ 确定的实嵌入。记号 $I_M,u_k,U_q,s_j$ 与 [MAIN](MAIN.md) 一致。

对固定 $0\ne q\in\mathbb Z^r$ 记 $Q=\|q\|_1$，采用同一个完整和

$$
A_m=\sum_{j=0}^{3m}\binom{3m}{j}\binom{4m+j}{3m},\qquad
b_m(q)=\frac1{A_m}\sum_{j=0}^{3m}
\binom{3m}{j}\binom{4m+j}{3m}s_{m+j}(q).
$$

$\Delta_{M,m}$ 固定为[引理 3 的显式有理证书](lemmas/03-rodrigues-family.md#rational-certificate)，而非仅用一个未定常数的 $O$ 记号代替。$\mathfrak d(b)$ 是[引理 5](lemmas/05-denominator-ideal.md)定义的完整代数数的真实分母理想。

## 待证命题 B

对每个上述 $M$ 及每个固定非零整数向量 $q$，若

$$
\xi_q=\sum_{a\in I_M}q_a\frac{2\Lambda(\pi a/M)}{\sin(2\pi/M)}=0,
$$

则存在严格递增的正整数序列 $m_j\to\infty$，使

$$
\mathcal N_{m_j}(q)=
N\mathfrak d(b_{m_j}(q))\,Q^r\Delta_{M,m_j}
\bigl(M/2+\Delta_{M,m_j}\bigr)^{r-1}\longrightarrow0.
\tag{B}
$$

量词顺序是先固定 $M$，再固定 $q$，在关系假设下寻找子列。子列允许依赖 $M,q$；不要求不同方向或分母共用子列。对一个方向，误差、非零性和全部有限处的估计必须作用于同一子列、同一个 $b_m(q)$。$q$ 不得随 $m$ 改变。现有非零首项已保证关系假设下充分大 $m$ 的 $b_m(q)\ne0$。

## 可以核对的等价预算

令 $H_{\mathrm{fin},m}(q)=\log N\mathfrak d(b_m(q))$。由于 $M,q$ 固定且 $\Delta_{M,m}\to0$，沿同一子列有

$$
\log\mathcal N_m(q)=H_{\mathrm{fin},m}(q)+\log\Delta_{M,m}
+r\log Q+(r-1)\log(M/2+\Delta_{M,m}).
$$

因此 (B) 等价于 $H_{\mathrm{fin},m_j}(q)+\log\Delta_{M,m_j}\to-\infty$。新增[引理 6](lemmas/06-sharp-rodrigues-certificate.md)证明了同一个固定证书的正首项

$$
\Delta_{M,m}\sim c_Mm^{-s_{\rm cert}}\log m\,4096^{-m},\qquad c_M>0,
$$

其中 $s_{\rm cert}=(r+1)/h$ 对所有偶数 $M\ge6$ 成立；$M=4$ 时 $s_{\rm cert}=3/2$。所以 (B) 也**等价于**沿同一子列

$$
H_{\mathrm{fin},m_j}(q)-m_j\log4096
-s_{\rm cert}\log m_j+\log\log m_j\longrightarrow-\infty.
$$

此前仅凭误差的单边上界，这种表达只能作为充分条件；此次充要性来自原固定 $\Delta$ 的已证正首项，并非从 $O$ 记号逆推。该等价改写没有提供 $H_{\mathrm{fin},m}(q)$ 的上界。真正验收对象仍是 (B)，完整分母理想的无限阶估计仍未建立。

## 完成标准与当前边界

必须给出不预设主猜想的无限阶证明，覆盖每个固定偶分母与每个可能的关系方向，并控制完整求和后的分母理想。若使用每阶 Smith 公式，须进一步证明其不变量随阶数的估计足以给出 (B)。常数可以依赖固定的 $M,q$。

现有材料提供每阶精确计算、完整余项的非零首项和衰减证书，但未提供上述无限阶分母估计。有限表格、有限高度排除、辅助系统正规性或单个素数处的赋值，都没有完成该命题。一般猜想的证明状态因而保持为未证。

命题 B 是当前选定构造的条件性收尾任务；把它集中在这里，不表示其他研究路线已经被否定。来源为 [Rodrigues 报告式 (19)—(22)](../../experiments/results/2026-09-26-rodrigues/REPORT_ZH.md)。

[闭合核查](../../experiments/results/2026-09-30-closure-review/CLOSURE_REVIEW_ZH.md)说明：在 MAIN 已有引理下，目标猜想成立会使本命题前提无实例，本命题成立又推出目标；这种条件性约化不表示缺口已经变小。对每个固定假定关系，在确证辅助数非零的某阶得到严格净量小于1，也可完成对应反证，但这仍须覆盖全部固定对象，有限方向扫描不够。

新增[素数幂局部结果](../routes/rodrigues-arithmetic.md)控制指定轨道上的一个素数处，局部成本是对数尺度；它既未给其余有限处上界，也未排除本命题所有子列。固定精度自动性的一般桥接已被显式反例否定，实际构造的特殊无限阶预算仍开放。

## 已审的首活跃素数带限制

2026-10-03。对这里同一个固定数域 $K$、固定非零整数方向 $q$、同一个完整 $b_m(q)$ 及原正误差证书，已审[首活跃带定理](../../research/structural-period/third-prime-band-20261003/FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md)证明：对每个固定偶数 $M\ge10$，$\mathcal N_m(q)<1$ 的阶 $m\le X$ 至多为 $O_{M,q}(X^{3/4})$ 个；事实上原预算在该稀疏例外集之外指数增长。证明使用原 primitive 基的正弦 Vandermonde、实际整数尾和的单源零点平均，以及真实分母的全分支下界，不假设周期零关系，也不要求正规化数在相关素数处为单位。

这项结果不排除无限稀疏获胜子列，不改变命题 B 的子列量词，也没有证明命题 B 为假或原猜想成立。它仅限制本固定构造可能成功的阶。新[第三素数区间定理](../../research/structural-period/third-prime-band-20261003/ACTUAL_THIRD_PRIME_BAND_THEOREM_ZH.md)另对 $M\ge14$ 控制 $T_m/4<p\le T_m/3$ 的真实分母差额平均；该差额结果不等于完整规范化内容或绝对范数预算。
