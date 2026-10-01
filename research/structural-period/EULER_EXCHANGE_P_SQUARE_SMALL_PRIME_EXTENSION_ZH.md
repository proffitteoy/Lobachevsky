# p² trace exchange 障碍补充：p=3,5 同样排除

2026-10-01。已独立审读通过。此补充保持 `EULER_EXCHANGE_P_SQUARE_TRACE_ALL_PARAMETER_OBSTRUCTION_ZH.md` 的冻结 source 3fe41b64acf6aeaa01be4f08626c512b7801eb4e89a241354d7a0f2d9c65735f 不变，将其结论扩展至所有奇 prime p∤M、奇 M≥3。

## 1. 需要修改的唯一算子步骤

主文 §§1–3 对任意奇 p 都成立：完整 F1/F2 推出

[(r−2)+σr(r+1)]v+2σDv=0，
Dv=P S^(−s)[X T_(−r)(X)(S^(−2)−I)+r H_(−2)(S)]v。

主文 §4 在 p≥7 时先断言 P S^(−s)K=0；对 p=3,5，该断言不必成立。但后续只需要其 M-axis 投影为零。

两个可能额外项 S^(−s−1)v、S^(−s−2)v 的 lower-left 在模 N 下分别为 −3、−5。要同时通过 p 局部 infinity-fiber 投影和 M-axis 投影，必须分别有 pM|3 或 pM|5。因 p∤M、M≥3，两种都不可能。因此

(I⊗A_M)P S^(−s)K=0

对所有奇 p 都成立。V 中 −v 的项仍被 p 投影杀掉，因为 S^(−s) 的 lower-left 为 −1。主文的精确轴公式 (4.5) 完全不变。

## 2. 更强的 weighted-fiber 引理

将 surviving ℓ 按权重从小到大排序。相邻权重相差 L=pM；局部 points 按一个 p-cycle 排列（r<0 时反向即可）。写权重为

w₀,w₀+L,…,w₀+(n−1)L，w₀>0，n=qp+h，0<h<p。

对应局部 p-cycle 的第 j 处，合并后的 W_j 为

j<h： A_j=(q+1)(w₀+jL)+Lp q(q+1)/2；
j≥h： B_j=q(w₀+jL)+Lp q(q−1)/2。

若 q≥1，同组内严格递增，并且

A₀−B_(p−1)=w₀+qL>0。

因此 p 个 W_j 全部互不相同，不可能除 ∞ 一个例外外全部相等。于是 Q_r 不与 t∞ 成比例。

若 q=0 且 h≥2，至少两个不同位置具有严格不同的正权重，其余位置为零。同样不可能除一个位置外全部相等。因此唯一需要单独处理的是 n=h=1。

主文区间计数仍给 h∈{(p−1)/2,(p+1)/2}。故 p=5 已完全排除；p=3 只剩 n=1。

## 3. p=3 的单点例外实际上不能指向 ∞

此时 N=9M≥45，因为 M≥3、3∤M。若 n=1，则 r 不可能多出一个完整 N 周期：该周期已经贡献三个 surviving ℓ。因此只能是最短 signed lift：

r>0：r=(N+1)/2，I=[(1−N)/2,0]；
r<0：r=−(N−1)/2，I=[1,(N−3)/2]。

如果唯一 surviving point 正好为 ∞，必须有

8ℓ+5=kN。

在正 r 区间，k 只能为 −1 或 −3。

- k=−1：ℓ=−(N+5)/8，而且 ℓ−N/3 仍在 I 内；下界等价于 N≥27
- k=−3：ℓ=−(3N+5)/8，而且 ℓ+N/3 仍在 I 内；N≥45 足够

在负 r 区间，k 只能为 1 或 3。

- k=1：ℓ=(N−5)/8，而且 ℓ+N/3 仍在 I 内；上界等价于 N≥21
- k=3：ℓ=(3N−5)/8，而且 ℓ−N/3 仍在 I 内；下界等价于 N≥39

所有被加减的 N/3 都等于 pM，故新点仍满足 8ℓ+5≡0 mod pM，并且是不同的 surviving index。矛盾于 n=1。

若唯一 point 不是 ∞，其 centered vector t_y 与 t∞ 也不成比例，因为 p=3≥3。故单点例外亦排除。

## 4. 合并后的范围

对任何奇 M≥3、奇 prime p∤M、N=p²M、所有偶 r,s 满足 2r≡2s≡1 mod N，以及任何 σ≠0，已审允许的 p² trace 输入 t∞⊗v_M(d) 若满足 exchange 的完整 F1/F2，则 d=0。

因此这条具体 Kubert correction 不能修复任何来自 pM old 层的 exchange 残差。实际 original η、Taylor 字段和完整 F3–F5 的协议都保持；结论没有扩大到任意 ambient new vector 或其他 neutral 族，也没有解决 old pM 在 σ=1,2,3 的可填性。

## 阅读导航

[独立审读与准确范围](EULER_EXCHANGE_P_SQUARE_SMALL_PRIME_EXTENSION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#12-r33真实渐近受限排除与cofactor理想)。
