# 计算任务

复核 `Lobachevsky_research_directions.zip` 中两组可复现计算：

1. 在有理数域上重新计算 (3\le N\le400) 的形式分布关系商空间维数、互素指标秩和连续指标秩，并逐条比对 `formal_basis_results.json`。
2. 在 65 位十进制工作精度下重新运行小分母约化、drum 体积导数、极值与渐近公式检查，并比较重新生成的 JSON 与包内 `numerical_checks.json`。

目标是验证保存的有限计算记录与脚本一致。该任务不检验 Milnor 猜想的一般情形，也不把浮点检查提升为证明。
