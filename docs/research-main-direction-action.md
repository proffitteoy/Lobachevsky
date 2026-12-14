# 圆分路径主线的审读顺序

[主稿](../proof/MAIN.md)给出推导，[待核验事项](../proof/BLOCKER.md)列明所需假设。审读时可从一个容易核算的等式开始，逐步确认纸面论证和 [Lean](../formalization/README.md)说的是同一个对象。

1. **先固定标记。** 按 [§2，式 (4)–(6)](../proof/MAIN.md#words) 写出 $f_q$，核对字的次序、符号和 $4i$。换到共轭嵌入时，保持同一个有理字向量。要区分常数线上的 $1$ 与商线的标准元。
2. **沿几何构造检查比较。** 按 [§3](../proof/MAIN.md#geometry) 跟踪普通端点、相对上同调、光滑七维簇和切向端点。`Words.recover` 只处理式 (8a) 的字系数。还要查三种实现是否保持所有映射及子商。
3. **对照两次求值。** 逐行核对 [§4](../proof/MAIN.md#nonsplit) 的奇特征公式、共轭比较和 $r_\infty(W_q)=2Rq$。非零行可依赖 $q$。验证 [§5](../proof/MAIN.md#etale) 的整类约化时，将扩张类与上一步的 $W_q(2)$ 对齐。
4. **最后回到指定行。** 先验证在每个有限扩域上不分裂，再用归一化行得到轨道张成。按 [§1](../proof/MAIN.md#test) 逐条核对 [M] 的假设，确认 [§6](../proof/MAIN.md#conclusion) 只对原行使用消失假设。

审读结果应指出所读定理的版本、对应式号、是否已核验上游论证及结论受影响的范围。[证明地图](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md)列出 Lean 对应项。若只检查十二分角，可先用[显式行列式](N12_CURRENT_STATE.md)替代一般谱公式，仍需第 2–4 步的比较和判据。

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
