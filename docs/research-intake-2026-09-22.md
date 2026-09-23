# 2026-09-22 研究成果接收记录

## 输入与保存

- 原始成果包：`Lobachevsky_research_directions.zip`，SHA-256 `513f8466d813d7a2d6cedd0bc3679ffca1349e205feafd14f1ab9d1b2c43e508`。
- 原始推导：`research_derivations_zh.md`，SHA-256 `371d9b9f0f7f49d7da98011b1bd0b560050cb066c16fca993c49acd841f5dc61`。包内同名正文与该文件逐字节一致。
- 计算脚本、原始结果和计算记录保存于 `experiments/results/2026-09-22-research-directions/`。原始输入保留在仓库根目录。

## 已有成果与证据级别

推导正文提出 $N=8,12$ 的特殊值精确约化、$N=5$ 的共轭矩阵障碍，以及 drum 半扭角高度、全局最大值、大 $n$ 渐近和有理角分类等方向。连续候选基的形式实验覆盖 $3\le N\le400$。这些是后续证明工作的输入，不等于一般情形的定理。

已有计算记录显示：`check_formal_bases.py 3 400` 的 398 个分母与保存的 JSON 结果一致，`bad []`；数值脚本的约化和导数残差很小，固定种子 60 个随机样本均未超过候选最大值。计算环境为 Windows x64、CPython 3.12.0rc3、SymPy 1.14.0、mpmath 1.3.0。证据等级为有界计算检查；数值结果没有区间算术证书。

## 研究状态

Milnor 猜想的一般命题尚未得到证明。drum 全局最大值推导仍需独立逐步审稿；形式秩计算只覆盖有限的 $N$ 范围。成果包引用 Futer–Guéritaud（arXiv:1004.0440v2）和 Ben Barber（arXiv:2104.15057v2），其全文尚未在本仓库独立核查。Chesebro 等论文的 Theorem 1 与推导采用的体积表达相符；文中将唯一全局最大值等列为数值观察。

下一步按 [主要方向行动文档](research-main-direction-action.md) 推进，先把候选关系、允许的系数域和一般 $N$ 的证明目标写成精确命题，再寻找统一的结构证明或明确的反例判据。
