# 审读范围与复算方法

> 阅读维护：2026-10-20。来源：[逐字节原件](../REVIEW.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。本文记录本次研究中的内部交叉审读和有限复算；不将其表述为外部同行审定，也不认证尚未完成的 Milnor 猜想 B 证明。

## 1. 数学审读

| 审读记录 | 实际范围 | 结论 |
|---|---|---|
| [算术分工对解析稿的审读](../audit/REVIEW_ARITHMETIC_ANALYTIC.md) | Chebyshev 乘积与有符号余项、arcsine determinant、真实权比较、全嵌入余项及范数量词 | 核对范围内通过 |
| [解析分工对算术与位移稿的审读](../audit/REVIEW_ARITHMETIC_AND_DISPLACEMENT_BY_ANALYTIC.md) | 任意边界秩外幂展开、清分母因子、位移符号、惯性、共享共振块与参考反例 | 核对范围内通过 |
| [解析验证器独立代码审读](../audit/REVIEW_ANALYTIC_VERIFIER.md) | 严格有理常数包围、指数上界、参考 Schur/迹/AM–GM 及程序的实际证据范围 | 核对范围内通过并复算 |
| [整合报告独立审读](../audit/REVIEW_INTEGRATED.md) | 临界系数、固定参数与嵌入条件、全处局部指数及实际反例的量词 | 无阻断性问题 |

三个分工独立阅读和交叉核对，仍属于同一研究会话内的审查，不能替代外部审稿。全阶结论依赖证明正文，有限程序不承担无限子列或渐近量词。

## 2. 审查后的明确修正

- 固定权小值集分割采用 $(n+1)^{-L}$，覆盖 $n=1$ 的表述边界。
- 局部单非单位因子的简式仅在清分母指数为零时省去前因子；一般情形保留 $\varpi^{-\ell s}$。
- 当局部分母上界为零时，不再把达到上界等同于边界求和为单位。
- 明确区分整个残数多项式 $W_c=0$ 与单个系数为零；实际 M12 实例的整性由整个残数组为空推出。
- 明确原精确有理 $C_s$ 至少与新的 AM–GM 替代界同样紧，不声称取二者最小会改善原精确界。
- 整合表格将既有迹界与本轮对数余项精化分开；位移稿的结尾同步链接本轮更弱的充分分母接口。

最终组装统一了文件名和 Markdown 数学定界符，并补齐记账定义、来源与复算记录；未改变审读通过的核心恒等式和不等式。文件指纹见 [MANIFEST.json](../MANIFEST.json)。

## 3. 可重复执行

三个脚本仅需要 Python 3 标准库。从仓库根目录执行：

1. `python research/routes/bezout-mellin-20261018/check_analytic.py --output analytic-results.json`
2. `python research/routes/bezout-mellin-20261018/check_arithmetic.py`
3. `python research/routes/bezout-mellin-20261018/check_displacement.py`

正式复算在本包目录中执行，结果为 [analytic-results.json](../analytic-results.json)、[arithmetic-results.json](../arithmetic-results.json)、[displacement-results.json](../displacement-results.json)。第二个脚本原样输出 Python 字典字面量；归档 JSON 使用标准库 `ast.literal_eval` 读取后写出，未更改检验器。环境、参数及证据范围见 [VALIDATION.json](../VALIDATION.json)。

所有决定 PASS 的运算都是精确整数或有理数。显示的 $C_*$ 小数来自已列明来源及严格有理包围；本包不采用浮点符号判断证明不等式。

## 4. 没有完成的验证目标

本包没有重建未知关系方向在无界阶数上的完整 scalar 分母，没有证明所有有限处的实际边界求和具有足够赋值，也没有提供满足临界门槛的无限子列。既有原域构造与奇分母约化作为明确冻结的前置输入使用，不声称本次三个脚本重新证明了它们。
