# Pika 数学研究辅助技能

本机安装日期：2026-09-22。工具包版本：2.1.3。用户选择全局安装，六个技能位于 `C:/Users/84025/.codex/skills/`，各项目均可调用。新会话可重新发现这些技能；安装状态不代表数学结论得到验证。

## 本仓库如何使用

| 技能 | 版本 | 用途 |
|---|---|---|
| `math-research-solve` | v3.1.6 | 继续数学研究，管理证明、证据、失败路线及研究记录 |
| `math-science-computation` | v1.11.4 | 选择计算后端，组织可复现的精确或高精度计算 |
| `pdf-problem-search` | v1.12.2 | 在指定论文中定位定义、公式、命题与证明 |
| `manage-personal-knowledge` | v1.11.2 | 协调笔记与论文库的配置、检索和资源管理 |
| `obsidian-vault-notes` | v1.13.3 | 读取和维护笔记、数学排版及笔记链接 |
| `math-coach` | v1.12 | 针对所缺理论基础进行练习和讲解 |

例如：`使用 $math-research-solve，依据本仓库 docs/research-plan.md 研究 N=5 的情形，区分已证结论和待证步骤。` 或：`使用 $pdf-problem-search，在 literature/sources/lai-li-2025.pdf 中定位 Theorem 1.5 的条件。`

实际调用时先阅读对应 `SKILL.md`。本仓库的原始命题、系数域和证据标准继续以 `AGENT.md`、`docs/problem.md` 为准。保留现有目录结构；本次没有创建 MRS 项目、导入研究记录或启动数学实验。

## 配置与原包

- 原包：根目录 `pika_math_learning_toolkit-2.1.3.zip`，保留原样。
- ZIP SHA-256：`bf9b392baaf9ccd6b120bda9b9eced86154b3fde414effb5a7f1315279cbeebd`。
- 完整解压目录：`.local/pika-math-toolkit/2.1.3/`，包含安装器及原始 `payload/`；该本地副本与诊断日志由 Git 忽略。
- 知识根目录：本仓库；笔记库：`notes/`；PDF 库：`literature/`，递归包含 `sources/`。安装器只将顶层 `literature/` 识别为本仓库的候选论文库，因此未使用 `literature/sources/` 作为配置入口。
- `notes/.obsidian/.gitkeep` 只保留安装器要求的目录标记。未安装 Obsidian 应用，也未移动现有笔记或论文。`docs/` 仍是项目说明目录，不在笔记库内。
- 主配置：`%APPDATA%/manage-personal-knowledge/config.json`；状态及安装报告：`%LOCALAPPDATA%/manage-personal-knowledge/`。显式选择主技能的默认路径，避免安装器自身的 `pika_math_learning_toolkit` 默认位置与运行时不一致。
- 套件管理的笔记配置：主配置同目录下的 `obsidian-vault-notes.json`。为支持独立调用笔记技能，另用原生配置命令生成 `%APPDATA%/obsidian-vault-notes/config.json`；两份配置指向相同笔记库和同一状态目录。切换默认知识库时应同步更新两处。
- Codex 桌面应用可能将 AppData 路径解析至应用的 `LocalCache`；以命令和安装报告返回的位置为准。

全局安装表示所有项目都能调用技能，**不会自动将其他项目加入当前知识库**。在其他仓库使用时先明确资料路径，不要默认检索或写入本仓库。

## 本机验证与限制

本机 Windows x64、Python **3.12.0rc3**。包内 321 项 SHA-256 校验通过；六个技能的 305 个文件与原始 payload 逐字节相同，自带清单中的 14 项安装检查通过。独立运行 doctor 返回 `healthy`、`installed_integrity: verified`，日志见本地 `.local/pika-doctor.log`。默认知识库状态和独立笔记技能的配置发现也已验证。

包声明支持 Python 3.10，但本机 3.10.11 实际运行 `math-coach` 时因 `from datetime import UTC` 失败，安装器已回滚。改用现有 Python 3.12 后完成安装。**工具包脚本统一使用 `py -3.12`，不要使用本机默认的 `python`。** 该解释器是本机已有的候选发布版本；这里只报告实际通过的安装检查，未验证完整科研业务。未修改工具包源码或系统 Python 默认设置。

安装检查覆盖文件完整性、配置、术语、命令入口和清单声明的策略检查，不等于完整科研流程测试。安装器发现 `pdftotext` 命令；未发现 Mathematica、SageMath、primecount 命令，未验证相应 MCP 能力。未安装新的计算后端。

笔记索引、PDF 索引和资源注册均未建立；需要索引的检索流程尚未就绪。开展实际检索时再按任务范围准备相应索引或使用直接 PDF 检索。

## 检查与维护

在仓库根目录的 PowerShell 中执行：

```powershell
$toolkitConfig = Join-Path $env:APPDATA 'manage-personal-knowledge/config.json'
$toolkitState = Join-Path $env:LOCALAPPDATA 'manage-personal-knowledge'
py -3.12 -B '.local/pika-math-toolkit/2.1.3/install.py' --doctor --config $toolkitConfig --state-dir $toolkitState
py -3.12 -B 'C:/Users/84025/.codex/skills/manage-personal-knowledge/scripts/manage_kb.py' status --json
```

若 `.local` 副本不存在，先将原 ZIP 完整解压到上述路径。升级、修复和卸载继续使用原安装器，并保持同样的配置与状态参数；替换现有技能前先审阅差异和备份。套件安装器管理其两份配置，不自动维护额外的原生 Obsidian 默认配置。原包和已安装 payload 不作接收端源码修改。
