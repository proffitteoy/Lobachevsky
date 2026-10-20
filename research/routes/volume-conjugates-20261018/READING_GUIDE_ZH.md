# 线路⑤ 体积乘积：同域平方根与相对范数

整理：2026-10-20。**一般 Milnor 猜想 B 仍未证明。** 本页按数学对象维护当前停点；完整推导、旧版本与验证归属分别保留。入库和有限复算不替代全阶数学审定。

从 [当前完整正文](continuation/reading/README_ZH.md) 开始阅读；[本批接入与验证边界](../../../history/docs/ten-route-intake-2026-10-20.md) 说明原件、已拉取 PR 和恢复方法。

## 当前结果与适用边界

初轮 TeX、四份附录、审读、冻结程序和结果完整保存；两版 35 页 PDF 的逐页提取文本一致，保留根目录提供的可读 PDF，压缩包内另一渲染件与仅用于排版的 16 MB 字体退役。此选择不支持“无字体离线重建原 PDF”的声明。

初轮得到二次幂权的额外 2 进整除、同域代数整数平方根、真实共轭高度与差值结果式。续篇在合法奇采样下给同域单位 $V_m$、$A_m=(V_m-1)/\ell\in\mathcal O_{E_m}$，并在原关系假设下得到真正非零的相对范数 $R_m=N_{E_m/K_m}(A_m)\sim c m^{-(2J+1)}$，$c\ne0$。非主纤维极限常数与符号有完整分类。

其他固定基域嵌入的实际正增长另有定理；不能未经统一余项核算推广到全部移动嵌入。相对范数趋零、平方根降低高度与绝对整数范数小于一是三个不同结论。

## 尚未完成的命题

须对同一非零代数整数的全部基域嵌入给获胜估计；目前相对范数收缩尚未产生绝对整数范数矛盾。

## 完整正文与发展关系

| 文档 | 完整阅读 | 原件 |
|---|---|---|
| continuation/README_ZH.md | [全文](continuation/reading/README_ZH.md) | [原始字节](continuation/README_ZH.md) |
| continuation/route5-audit/ARBITRARY_SAMPLING_AND_ROOT_DIVISIBILITY_ZH.md | [全文](continuation/route5-audit/reading/ARBITRARY_SAMPLING_AND_ROOT_DIVISIBILITY_ZH.md) | [原始字节](continuation/route5-audit/ARBITRARY_SAMPLING_AND_ROOT_DIVISIBILITY_ZH.md) |
| continuation/route5-audit/FIBER_ASYMPTOTIC_REVIEW_ZH.md | [全文](continuation/route5-audit/reading/FIBER_ASYMPTOTIC_REVIEW_ZH.md) | [原始字节](continuation/route5-audit/FIBER_ASYMPTOTIC_REVIEW_ZH.md) |
| continuation/route5-audit/FIBER_CONSTANT_CLASSIFICATION_REVIEW_ZH.md | [全文](continuation/route5-audit/reading/FIBER_CONSTANT_CLASSIFICATION_REVIEW_ZH.md) | [原始字节](continuation/route5-audit/FIBER_CONSTANT_CLASSIFICATION_REVIEW_ZH.md) |
| continuation/route5-audit/FIBER_POLYNOMIAL_FILTER_REVIEW_ZH.md | [全文](continuation/route5-audit/reading/FIBER_POLYNOMIAL_FILTER_REVIEW_ZH.md) | [原始字节](continuation/route5-audit/FIBER_POLYNOMIAL_FILTER_REVIEW_ZH.md) |
| continuation/route5-audit/FIXED_BASE_NORM_GROWTH_REVIEW_ZH.md | [全文](continuation/route5-audit/reading/FIXED_BASE_NORM_GROWTH_REVIEW_ZH.md) | [原始字节](continuation/route5-audit/FIXED_BASE_NORM_GROWTH_REVIEW_ZH.md) |
| continuation/route5-conjugates/FIBER_CONSTANT_CLASSIFICATION_ZH.md | [全文](continuation/route5-conjugates/reading/FIBER_CONSTANT_CLASSIFICATION_ZH.md) | [原始字节](continuation/route5-conjugates/FIBER_CONSTANT_CLASSIFICATION_ZH.md) |
| continuation/route5-conjugates/FIXED_BASE_NORM_GROWTH_ZH.md | [全文](continuation/route5-conjugates/reading/FIXED_BASE_NORM_GROWTH_ZH.md) | [原始字节](continuation/route5-conjugates/FIXED_BASE_NORM_GROWTH_ZH.md) |
| continuation/route5-conjugates/ODD_SCALE_NORM_AND_DIVISIBILITY_ZH.md | [全文](continuation/route5-conjugates/reading/ODD_SCALE_NORM_AND_DIVISIBILITY_ZH.md) | [原始字节](continuation/route5-conjugates/ODD_SCALE_NORM_AND_DIVISIBILITY_ZH.md) |
| continuation/route5-continuation/GENERAL_DYADIC_INTEGRALITY_ZH.md | [全文](continuation/route5-continuation/reading/GENERAL_DYADIC_INTEGRALITY_ZH.md) | [原始字节](continuation/route5-continuation/GENERAL_DYADIC_INTEGRALITY_ZH.md) |
| continuation/route5-fiber-polynomial-budget.md | [全文](continuation/reading/route5-fiber-polynomial-budget.md) | [原始字节](continuation/route5-fiber-polynomial-budget.md) |
| continuation/route5-multisampling-fiber-constants.md | [全文](continuation/reading/route5-multisampling-fiber-constants.md) | [原始字节](continuation/route5-multisampling-fiber-constants.md) |
| continuation/route5-multisampling-small-conjugates.md | [全文](continuation/reading/route5-multisampling-small-conjugates.md) | [原始字节](continuation/route5-multisampling-small-conjugates.md) |
| initial/route5-audit/CRT_RESULTANT_REVIEW_ZH.md | [全文](initial/route5-audit/CRT_RESULTANT_REVIEW_ZH.md) | [原始字节](initial/route5-audit/CRT_RESULTANT_REVIEW_ZH.md) |
| initial/route5-audit/DYADIC_SQUARE_ROOT_ZH.md | [全文](initial/route5-audit/DYADIC_SQUARE_ROOT_ZH.md) | [原始字节](initial/route5-audit/DYADIC_SQUARE_ROOT_ZH.md) |
| initial/route5-audit/HEIGHT_CLIPPING_REVIEW_ZH.md | [全文](initial/route5-audit/HEIGHT_CLIPPING_REVIEW_ZH.md) | [原始字节](initial/route5-audit/HEIGHT_CLIPPING_REVIEW_ZH.md) |
| initial/route5-audit/SPECTRAL_HEIGHT_REVIEW_ZH.md | [全文](initial/route5-audit/SPECTRAL_HEIGHT_REVIEW_ZH.md) | [原始字节](initial/route5-audit/SPECTRAL_HEIGHT_REVIEW_ZH.md) |
| initial/route5-conjugates/CRT_RELATIVE_RESULTANT_ZH.md | [全文](initial/route5-conjugates/reading/CRT_RELATIVE_RESULTANT_ZH.md) | [原始字节](initial/route5-conjugates/CRT_RELATIVE_RESULTANT_ZH.md) |
| initial/route5-regulator-height-lower-bound.md | [全文](initial/reading/route5-regulator-height-lower-bound.md) | [原始字节](initial/route5-regulator-height-lower-bound.md) |
| initial/route5-spectral-height-dyadic-N.md | [全文](initial/reading/route5-spectral-height-dyadic-N.md) | [原始字节](initial/route5-spectral-height-dyadic-N.md) |

<a id="missing-attachments"></a>

## 证据可用性

必要证明、冻结代码、结果和来源清单均已保存或按相同 SHA 复用；原有“通过／独立复核”陈述保留原归属。除下列本次范围外，其余科学程序未重跑。

本路线本次执行字节、来源映射、Markdown 与无 ZIP 恢复检查；未复跑原科学生成器、扫描、区间运输或全部验收器。

[统一来源及恢复收据](../../../history/docs/ten-route-intake-2026-10-20.json) 定位全部程序、最终结果、历史快照和重复来源；[只读校验／恢复工具](../../../history/docs/verify_ten_route_intake_20261020.py) 不执行任何研究附件。
