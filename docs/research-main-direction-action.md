# 圆分路径证明的审读顺序

[主稿](../proof/MAIN.md)在每个分母上只追踪一个非零有理列 $q$。[待核验事项](../proof/BLOCKER.md)列出外部输入。审读时可按下面五个问题检查同一个 $q$ 从头到尾是否保留了原意。

1. **为什么要指定第一行？** 代入开篇十二分角的实列 $(B,-A)^{\mathsf t}$，再看 [§1](../proof/MAIN.md#test) 需要排除的有理列。分清全矩阵可逆和单行在有理向量上的单射。
2. **第一行读到的是否正是原来的数？** 在 [§2](../proof/MAIN.md#words) 逐项核对字的次序、常数线和商的有理标记、$F^2$ 提升以及 (6) 的 $4i$。
3. **变换端点后还保留同一个扩张吗？** 复算 [§3 的三字恢复](../proof/MAIN.md#geometry)。再按[四步比较](../proof/MAIN.md#realization)核对上链、动机态射、子商和整类。Lean 的 `Words.recover` 只验证字系数等式。
4. **哪一步才得到算术非分裂？** [§4](../proof/MAIN.md#nonsplit) 用共轭两侧的同一有理标记算出 $2R_Nq$。[§5](../proof/MAIN.md#etale) 还需检查逐层实现检测的是 $W_q(2)$ 的类，且限制到有限扩域后仍非零。
5. **比较前后哪些数据固定？** [§6.2](../proof/MAIN.md#marking) 只平移有限标记。核对[组内下界](../proof/MAIN.md#sizes)只假设原行消失，[跨组上界](../proof/MAIN.md#transfer)使用同一份数据。若从[式 (E)](../proof/MAIN.md#distance)出发，另查标签的对偶方向和先固定时刻、再取尺度极限的顺序。

记录每项所用版本、假设、式号和核验范围。[主稿与 Lean 对照表](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md)区分了已经检查的推论及仍需提供的输入。

## 旧路线索引

原文的同名章节、命题与估计见[完整归档](../archive/research-main-direction-action.md)。以下保留旧稿引用的定位。

<details>
<summary>展开旧稿的章节定位</summary>

<a id="gaussian-lattice"></a> [十二分角的格点行列式](../archive/research-main-direction-action.md#gaussian-lattice)

<a id="actual-row-content"></a> [原 Rodrigues：选带约消与稀疏获胜子列](../archive/research-main-direction-action.md#actual-row-content)

<a id="transport-interface"></a> [全局 source transport：原配对、整数 word 与 CDT 全费用](../archive/research-main-direction-action.md#transport-interface)

<a id="coupled-stability-interface"></a> [完整分布耦合：当前局部单射范围与可扩展部分](../archive/research-main-direction-action.md#coupled-stability-interface)

<a id="source-retraction-interface"></a> [统一 source 投影：原周期行、算术 Taylor 与单一换叶词](../archive/research-main-direction-action.md#source-retraction-interface)

<a id="dense-interface"></a> [Dense：同一原方向的周期分离与实际成本](../archive/research-main-direction-action.md#dense-interface)

<a id="euler-interface"></a> [Euler：实际闭路、完整周期行与全地方账本](../archive/research-main-direction-action.md#euler-interface)

<a id="brown-interface"></a> [Brown：同一双线性矩阵的共同模预算](../archive/research-main-direction-action.md#brown-interface)

<a id="mellin-schur-interface"></a> [固定 m=0 的原域 Mellin 商：强 Schur 率与 scalar 分母门槛](../archive/research-main-direction-action.md#mellin-schur-interface)

<a id="mellin-prime-mass-interface"></a> [原商的 prime-mass 必要二择](../archive/research-main-direction-action.md#mellin-prime-mass-interface)

<a id="saturated-fusion-interface"></a> [饱和有理内部的新商：本商约消、解析界与系数融合](../archive/research-main-direction-action.md#saturated-fusion-interface)

<a id="complete-schur-interface"></a> [新 Schur／Jacobi：同一完整分子分母的方向专属约消](../archive/research-main-direction-action.md#complete-schur-interface)

<a id="period-coupling-interface"></a> [共同周期／trace／moving Hankel：原关系专属的全局解析输入](../archive/research-main-direction-action.md#period-coupling-interface)

<a id="catalan-determinant-interface"></a> [N12 周期对齐行列式：突破已有证书的算术障碍](../archive/research-main-direction-action.md#catalan-determinant-interface)

<a id="natural-schur-interface"></a> [一般自然矩阵：同一无限子列的全处约消](../archive/research-main-direction-action.md#natural-schur-interface)

<a id="hankel-punctured-interface"></a> [Legendre 压缩与穿孔插值：新对象的非零和完整费用](../archive/research-main-direction-action.md#hankel-punctured-interface)

<a id="dense-zero-hankel-interface"></a> [密集零点与 Hankel 矩阵](../archive/research-main-direction-action.md#dense-zero-hankel-interface)

<a id="borromean-capping"></a> [十二分角的几何补面](../archive/research-main-direction-action.md#borromean-capping)

<a id="volume-regulator-interface"></a> [一般体积／regulator：有理方向的指定坐标机制](../archive/research-main-direction-action.md#volume-regulator-interface)

<a id="source-filter-interface"></a> [全源正凸滤波：当前验收命题](../archive/research-main-direction-action.md#source-filter-interface)

<a id="additive-height-interface"></a> [加法滤波与移动高度：当前验收命题](../archive/research-main-direction-action.md#additive-height-interface)

<a id="stieltjes-padic-interface"></a> [Stieltjes／p进检测：当前验收命题](../archive/research-main-direction-action.md#stieltjes-padic-interface)

</details>
