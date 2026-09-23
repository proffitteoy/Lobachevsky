# 2026-09-23 新增研究资产接收记录

本次接收三组成果包及各自独立正文。六份原件保存在仓库根目录；三份 Markdown 与对应 ZIP 成员逐字节相同。复现所需脚本与结果按组保存于实验目录。此处登记提交材料的结论和证据范围，不构成独立数学审稿或首创性认定。

| 组别 | 正文及 SHA-256 | ZIP 及 SHA-256 | 复现材料 |
|---|---|---|---|
| 证明推进 | [progress_2026-09-23_zh.md](../progress_2026-09-23_zh.md)，72f01e47b7c32ff7b0d822f266c38ad58f8ae9e6d899ae445cd4cde2fce083b8 | [lobachevsky_progress_2026-09-23.zip](../lobachevsky_progress_2026-09-23.zip)，6a200f087d087c936ecf63ad3739cdec3db18d3defba5c91ec046a2414b59bb2 | [progress](../experiments/results/2026-09-23-progress/README.md) |
| 跨领域笔记 | [research_note_zh.md](../research_note_zh.md)，9634ad88803ae1b75687faa4f52b954ba15e78cda20fa36be46fcf5431faa1ee | [lobachevsky_crossfield_2026-09-23.zip](../lobachevsky_crossfield_2026-09-23.zip)，6dcfc72221b805ba5d8379a7395d94e176f05e2552eba68de2c48e58003c45bc | [crossfield](../experiments/results/2026-09-23-crossfield/README.md) |
| 续推 | [continuation_2026-09-23_zh.md](../continuation_2026-09-23_zh.md)，c1da7aba9249a37fe73be619c4c29a8a914231ed68c905f97570d4e8ed46356b | [Lobachevsky_continuation_2026-09-23.zip](../Lobachevsky_continuation_2026-09-23.zip)，5f8b16cf7cccbe1e3463303222ae69ce24a2dfb4bbc662b485df06d155e305d5 | [continuation](../experiments/results/2026-09-23-continuation/README.md) |

三个包均声明以仓库提交 6cb3d972d71fd1b350e88e189add75aded1d2b84 为基线，未修改远程仓库。本地此前的成果接收记录见 [2026-09-22 记录](research-intake-2026-09-22.md)。

## 主线成果与关系

证明推进文档给出真实函数值的显式有限高度非零定理：当支持为前 $m$ 个指标、整数系数高度不超过 $H$ 且 $N$ 超过给定阈值时，线性形式有正的下界。它还给出素数幂分母的连续形式基证明、整数格商群 Smith 分解，以及一般分母形式空间与跨分母关系的论证。其包内结果报告对 19 个不超过 400 的非平凡素数幂、8 组模板和 1,208 个小盒向量作过相应检查。

续推文档在同一主线上给出较低的显式阈值 $N\ge16J^{HJ(J+1)/2}$，并为满足首矩和对数矩平衡条件的系数给出二次高度范围、四个有理多项式符号证书，以及依赖 Matveev 对数线性形式定理的条件性推论。它也给出素数幂形式基、一般分母形式维数和 Fourier 系数域的论证。包内结果报告精确检查了 192 个不超过 1000 的素数幂、26 个指定合数、38 个小分母代数模型及四个符号证书；其余 mpmath 检查为数值自检。续推与证明推进有大量重叠，阅读时以各自定理的阈值和证明为准，不把同一有限检查重复计为独立证明。

两份文档都明确未解决 Milnor 猜想 B：它要求每个固定 $N$、全部互素指标、任意整数高度的非零性。形式商的基定理不能推出真实求值映射单射。一般合数的连续形式基仍待结构证明。

## 跨领域分支

跨领域笔记给出径向调和延拓的有限零点数论证、边界二阶非退化命题、四面体体积的强凹性估计、drum 临界曲线的 genus 1 模型及 20 个单位根坐标点的分类，并讨论体积变分与坐标 $K_2$ 符号的关系。包内脚本报告符号、圆分域精确计算和 mpmath 数值自检。这里的“单位根坐标点”不是椭圆曲线群律下的扭点；几何与椭圆周期联系也未给出 Milnor B 的有理无关性。

## 证据状态与后续

原件与复现文件已归位；本次未重跑脚本、未逐式独立审稿，也未取得或逐篇核对新增引用的外部全文。包内 JSON 和 README 反映提交者的运行报告；精确计算仅覆盖记录的有限对象，高精度 mpmath 检查没有区间误差证书。需先检查解析证明的常数、量词和边界情形，再对照 Milnor 1983 等文献判断形式结构的优先权。后续研究任务见 [更新后的行动文档](research-main-direction-action.md)。