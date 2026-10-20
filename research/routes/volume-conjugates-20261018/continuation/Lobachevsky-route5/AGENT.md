# 本项目约定

默认用中文记录研究。开始工作先读 README、docs/problem.md、research/status.md；涉及证明时再读 proof/MAIN.md 和 proof/BLOCKER.md。

- 研究对象为 Lobachevsky 函数有理倍角值的 Milnor 猜想；同名的 K 理论、结理论及 Ricci 曲率问题不纳入本项目进展。
- 保留根目录《猜想命题.md》作为用户原始材料。纠错或补充先记入 docs/，不要静默改写原始材料。
- 严格写明系数域。不能由代数系数的可逆变换直接断言有理线性无关性的等价。
- 区分已证明定理、文献转述、本地推导、数值证据和待核实事项。注明作者、年份、版本、定理编号或页码、来源链接。
- 预印本的首次提交日期、修订日期、正式发表年份分别记录。网页摘要不等于已审读全文。
- 数值实验记录精度、算法、搜索界、残差及运行环境；PSLQ 未发现关系不构成线性无关性证明。
- 不覆盖旧实验结果，不改动无关文件。修改研究文档时同步检查文献索引、引用数据库和进度说明。
- `.local/` 只用于隔离运行。交付的研究报告、必要代码和结果证据必须保存到 Git 可追踪目录并补齐研究入口，不能只留在被忽略的目录；提交前检查文件是否被忽略以及迁移后的链接和哈希。

## 阅读与维护边界

- `proof/MAIN.md` 是唯一的一般分母主证明入口，只保留有理约化、固定 Rodrigues 构造及整数范数反证这一条依赖链。必要计算放入 `proof/lemmas/`。
- `proof/BLOCKER.md` 集中维护唯一主线未证命题的完整量词、固定对象和验收条件；不得把有限计算或等价改写登记为完成。
- 候选方法、失败接法、成本比较放入 `research/routes/`；简短状态只维护 `research/status.md`。更换主线须明确说明新旧构造与判据的关系，并同步更新 MAIN、BLOCKER 和状态。
- `archive/` 提供特例、提交和实验的分类导航。原始提交及清单受控实验继续保留在 `history/` 和 `experiments/results/` 的既有路径；#018 旧主稿快照停止追加研究。
- `docs/MAIN_CONJECTURE_PROOF_WITH_GAP.md`、`docs/research-status.md` 仅为兼容入口；`docs/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md` 是阶段日志，不承担主证明功能。

- 当前结构研究按对象维护在 `research/structural-period/ACTIVE_PROOF_MAP_ZH.md`，全方法接口维护在 `docs/research-main-direction-action.md`；`research/structural-period/README.md` 是主题和证据目录。当前页更新相应方法段，不按轮次追加。
- 逐轮发展放在 `history/`。旧节深链接通过原路径的兼容锚点进入历史；证据正文、审读、程序和来源清单继续留在原路径，不因主题分类改动其字节或指纹。

## 辅助技能

- 已全局安装 Pika 数学学习工具包 2.1.3；使用前按需阅读 [工具说明](docs/skill-toolkit.md) 和对应 skill 的 `SKILL.md`。研究记录、计算、文献检索分别优先考虑 `math-research-solve`、`math-science-computation`、`pdf-problem-search`。
- 本机运行工具包脚本使用 `py -3.12`；默认 `python` 是 3.10，不能运行包内部分脚本。
- 仓库的数学问题、证据标准和目录约定优先于通用技能模板。安装不表示已经建立工具专用索引或完成正式研究库迁移；沿用本仓库的 Markdown 阅读层及既有 `docs/`、`notes/`、`literature/`、`history/` 和 `experiments/` 证据，不为文档整理另建替代研究库。

