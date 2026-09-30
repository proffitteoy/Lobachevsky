# Lobachevsky 算法整合交付

基线：b698cfa1cf68de0f7ae27d200df00d46eaccab00（#026）。

## 远端状态

已创建 research/bezout-joint-smith-20260930 分支，但创建 Git commit 的调用被工具安全检查拦截。再次读取确认该分支仍指向 #026，没有新提交或 PR；主分支未改动。这里交付的是已完成并复算的增量，不是已合入成果。

## 内容

- changes.patch：8 个文件的 Git 增量（7 个新增，1 个状态页修改），不改 MAIN、BLOCKER 或旧实验。
- repo-overlay：本轮文件及两份哈希完全一致的既有 Mellin 依赖，按仓库原路径排列。它是增量目录，不是整个私有仓库。
- full-exact-results.json：本轮完整精确整数结果；Git 补丁仅包含较小摘要及完整记录数组哈希。
- delivery-check.json：本地补丁应用和摘要校验记录。

## 应用

在干净的 #026 或已建分支工作区，先检查再应用：

```bash
git apply --check /path/to/changes.patch
git apply /path/to/changes.patch
```

没有覆盖本地未提交工作的指令。补丁已在独立基线状态页副本上通过 git apply --check，应用后 8 个文件与交付内容逐字节一致。

从仓库根目录复算（Python >=3.11，SymPy 1.14.0）：

```bash
python experiments/results/2026-09-30-arithmetic-integration/verify.py --out new-results.json --details new-details.json
```

Windows 已安装 Python 3.12 时可用 py -3.12 替代 python。输出路径须不存在；旧证据的覆盖需要显式 --overwrite。冻结摘要做过无损 JSON 紧凑排版；应比较解析后的数据与记录数组哈希，不要求排版字节相同。Python 版本字段可能随复算环境改变。

先读 repo-overlay/experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md。所有全阶结论是报告内给出证明的本轮推导，未完成独立同行审定。主猜想、原 Rodrigues BLOCKER 和新二维族无限阶净预算均未证明；23 个新族净证书没有一个小于 1。
