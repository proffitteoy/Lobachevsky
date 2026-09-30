# p-整 angular primitive 与几何 Top 层的独立审读

相关：[截断 log 整数格](PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md)/[审定](PRIMITIVE_TRUNCATED_LOG_REVIEW_ZH.md)、[angular primitive 首层](PRIMITIVE_ANGULAR_TOP_ZH.md)/[审定](PRIMITIVE_ANGULAR_TOP_REVIEW_ZH.md)、[t=0 条件性最终非零](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md)/[审定](PRIMITIVE_CONDITIONAL_NONVANISHING_REVIEW_ZH.md)。

2026-09-30。审读源稿 PRIMITIVE_ANGULAR_TOP_ZH.md，SHA256
04078b89cd9ee842e34ea051c8db7f6727ced6fbc1f2b987725558842b1ef4ed。

结论：§§1–5数学主链通过，能够合法接入已审 GEOMETRIC_COMPLETE_SUM_ARITHMETIC_ZH.md 的完整 Cartier/Frobenius 首层。未获得完整净量或全部单分母层。

## 1. angular primitive 的局部整性

偶齐次、反射不变使非对角频率均为正偶数；U_{k−l−1}(X/2) 按奇次序是首一整三角基。故整个 P 的 p-整性逐项推出 λ_{kl}/(k−l) 的 p-整性，无需另假设频率与p互素。

Q=1+D(P)的系数也p整，齐次化 Q(2x) 时2x=z+w、r²=zw，不引入新分母；共同对角系数为1。

一般 period–log 分解中 (2−H_m−logα_a)P(X_a) 必须先完整置零。源稿确实这样做了，因此不会凭空保留 H_m 的额外 p 层。

## 2. Euler 边界与全求和层

顶点至少 t 阶消失对 k≤t 的小弧误差给至少一次距离幂，足够趋零；弦上的完整 F 可先除 v^k(1−v)^k，除数首项单位，不增加局部分母。p>t 保证 γ 的分母 p 整；p²>2m+2 保证一次积分只带单p。

故双p首层严格只来自径向 −Σ_{j<m}μ_j。原 Cartesian simplex 提取证明对一般 m 有效：不需要 m=Ln，也不需要此处重新加入 p>2n。

## 3. 方向、Frobenius 与固定坏素数量词

辅助数定义含负号，抵消径向项的负号后，最终首系数为

(-1)^t binom(m,t)ν_p σ_p(B_floor(m/p)(q))。

模p同余、素理想不分歧、Lucas 的 u≥t 单位条件均正确。它是完整 q 求和后的系数，而非逐坐标非零。

“固定坏素数集”的统一性在 Hermite 族中有保证：第5节把 h 限在有限集合，故可一次排掉所有相关非零 B_h(q) 的分母/范数坏素数。在一般无 degree/n 约束的权重类中，应理解为固定 h（或固定有限 h 集合）的陈述，不能允许 h 无界后仍称与全部参数无关的有限集。

## 4. Hermite degree 阈值

R=2s时，m≤(2s+1)n+s且p≥2n+1，故h≤s。

R=2s−1时，利用d偶数得到m≤2sn+s−1<s(2n+1)，故h≤s−1。

因此h≤floor(R/2)精确成立；源稿没有误搬旧H_L族的ceil(L/2)−1阈值。导子kernel的映射保持不变，但可见范围缩小，这一限制已正确保留。

## 5. 依赖范围

本审读使用已审 PRIMITIVE_GRID_DENOMINATOR_ZH.md / PRIMITIVE_GRID_DENOMINATOR_REVIEW_ZH.md 所给 p∤2M、p>2n 时 P 的局部整性；没有再声称未经验证的 Hermite 系数高度或 positivity。源稿的 Top 推广是条件齐备的真实算术接口，但单层剩余、坏素数成本和全嵌入净量仍需另证。

## 最终读回

已读回源稿836def186a2318b60ed8609231c4b4b863ed8d5201e80352fb7765e7fd05c721；仅审定状态及固定h/有限h集合的坏素数量词精确化，符合本审稿意见，其余数学未变。
