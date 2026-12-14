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

- `proof/MAIN.md` 是一般分母的唯一主证明入口。2026-12-14 起采用圆分路径的二维扩张、完整调节子、权二的 $2$ 进实现与指定路径行的二维判据。§§1–6 为条件论证，必须保留有理标记和指定嵌入的区别。
- `proof/BLOCKER.md` 集中维护外部输入、适用性和审读范围。不得由全调节子可逆直接推出第一行上的有理单射性。两份预印本及其圆分应用的独立核验须与 Lean 核验分开记录。
- `formalization/` 是主线的 Lean 工程。以 `Checks.lean` 显示的定理参数和公理依赖为准，区分直接定理和带前提的推论。对称幂加强推论单列于 `archive/routes/symmetric-powers.md`，原路径保留入口。
- 简短状态只维护在 `research/status.md`。证明与代码的对应关系见 `research/structural-period/ACTIVE_PROOF_MAP_ZH.md`，审读顺序见 `docs/research-main-direction-action.md`。更换主线时说明新旧论证的关系，并同步主稿、待核验事项、状态及阅读入口。
- `archive/rodrigues/` 保存上一条主线、六份引理和原分母理想命题。独立稿与可迁移脚本归入 `archive/routes/`，十二分角旧方法在 `archive/n12/`。旧稿中“主线”与“命题 B”须按当时语境阅读，#018 快照停止追加。
- `research/routes/` 下的日期目录、`research/structural-period/` 的证据、`history/` 原始提交和 `experiments/results/` 受控实验保留既有路径和指纹。旧索引的深链接通过兼容锚点进入归档。迁移独立材料须连同复算命令、输入路径与链接一起核验。
- `docs/MAIN_CONJECTURE_PROOF_WITH_GAP.md`、`docs/research-status.md` 仅为兼容入口。阶段日志移至 `archive/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md`，原路径保留入口。文档分工见 `docs/research-plan.md`。

## 辅助技能

- 已全局安装 Pika 数学学习工具包 2.1.3；使用前按需阅读 [工具说明](docs/skill-toolkit.md) 和对应 skill 的 `SKILL.md`。研究记录、计算、文献检索分别优先考虑 `math-research-solve`、`math-science-computation`、`pdf-problem-search`。
- 本机运行工具包脚本使用 `py -3.12`；默认 `python` 是 3.10，不能运行包内部分脚本。
- 仓库的数学问题、证据标准和目录约定优先于通用技能模板。安装不表示已经建立工具专用索引或完成正式研究库迁移；沿用本仓库的 Markdown 阅读层及既有 `docs/`、`notes/`、`literature/`、`history/` 和 `experiments/` 证据，不为文档整理另建替代研究库。
