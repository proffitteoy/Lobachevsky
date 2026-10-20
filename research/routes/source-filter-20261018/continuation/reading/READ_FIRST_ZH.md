# 线路 8 续篇阅读入口

> 阅读维护：2026-10-20。来源：[逐字节原件](../READ_FIRST_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。

**一般 Milnor–Lobachevsky 猜想 B 未证明。** 本包保存本次已完成的组合路线定理、完整推导、精确核验与剩余范数问题。

首先阅读 [REPORT_ROUTE8_CONTINUATION_ZH.md](REPORT_ROUTE8_CONTINUATION_ZH.md)。它按证明逻辑排列：

1. 每个实共轭都合法的有限源重选；
2. 原数域中的实际代数辅助数；
3. Cauchy 端点消去、全部实根与正二类核；
4. 完整两割线与 Hilbert 主值及无穷尾部；
5. 一般 N 的有理正凸外点修复和明确误差率；
6. 全阶二进制约消、大奇素数两层约消、相邻短差与外点整数；
7. 最终真实分母理想的未完成不等式。

主要新证明位于 notes-filter-analysis、notes-signed-kernel、notes-general-filter、notes-source-reduction、notes-filter-integrality、notes-filter-arithmetic、notes-contiguous-arithmetic 和 notes-filter-budget 八份笔记。

## 精确复核

在本目录执行：

~~~bash
python3 audit_route8_contiguous_symbolic.py
python3 audit_route8_final_exact.py
~~~

第一项在多项式环 Q[m,M,j] 中精确核查全参数恒等式，参数代入次数为零。第二项核查一个明确的局部反例，只证明该实例，不作渐近推断。两者只需 Python 标准库。

其他 Python 与 JSON 文件保留此前阶段的实施核验。它们的对象与作用范围写在对应笔记和脚本中。旧 endpoint-filter 数据不是本次新相邻正凸构造的参数扫描；历史浮点诊断不构成无限阶证明。

## 基线与审核

项目基线固定为：

https://github.com/proffitteoy/Lobachevsky/tree/c1415b65b05e3f5e670587fd0ad5226419b377ad

SOURCE_REFERENCES.json 给出依赖文件的固定链接及源标识。完整项目依赖可以从这些链接查看。本包中的数学笔记、计算脚本和数据均按当前文件编入 MANIFEST_ROUTE8_CONTINUATION.json。

REVIEW_ROUTE8_CONTINUATION.json 记录内部独立数学审核与精确核验的范围。没有进行外部同行评审或形式化验证。

REPORT_ROUTE8_ZH.md 和其余早期笔记作为第一阶段材料保留；本次新结论和未完成事项以续篇为准。原研究中的自然矩阵、Mellin、圆分迹等对象没有与新滤波器互换解析率或分母预算。

## 当前结论

本次已完成一般 N 的真实全源指数逼近、全部嵌入收敛及充分大阶同时非零，并取得实际算术约消。完整分母理想相对于该误差率的严格负预算仍未证明，所以本包不是 Milnor 猜想 B 的完整证明。

