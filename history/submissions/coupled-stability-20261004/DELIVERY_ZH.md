# 结构性推进交付：完整分布耦合的统一稳定性

## 已交付结果

完整证明见 `research/routes/coupled-stability-20261004/THEOREM_ZH.md`。

新定理覆盖所有满足 `(p-8)(r-8)>56` 的双奇素因子偶导子 `M=2^e p^a r^b`，`e,a,b>=1`：原 d=2 approach 局部系数在非零原有理方向上非零。核心是最优矩形稳定性常数 7 与包含全部混合素数幂的 Neumann 尾质量。未提高逼近阶数，没有扫描模数或矩阵秩。

一般 Milnor/Lobachevsky 猜想仍未证明；本结果没有解决跨鞍点 source 配对、整数消去 word、完整 CDT 费用或 N=12 的周期关系。

## 仓库与补丁状态

本次新增内容尚未写入远端 PR。当前会话可调用的 GitHub 连接器提供读取动作，没有提供提交、更新分支或 PR 写入动作；本地运行环境也未提供已认证 GitHub CLI。

补丁基于 PR #2 的提交 `dafa42d3ed6d757fada98ab9fddf386875eb5b3b`。它新增五个研究文件并更新 `research/status.md` 的相应对象和证据范围，不修改 `proof/MAIN.md`、`proof/BLOCKER.md` 或旧冻结研究证据。

`research/status.md` 的补丁基线已按 Git blob SHA-1 `0d24d55b5aeca530fce88d5b0f4c82c01d81fba3` 与连接器返回值精确校对。补丁已在这个基线副本上实际执行 `git apply --check` 和 `git apply`，随后重放符号检查，输出与冻结证书逐字节相同。

在上述分支或兼容工作树的仓库根目录，使用随包补丁：

```sh
git apply --check Lobachevsky_结构性推进.patch
git apply Lobachevsky_结构性推进.patch
python research/routes/coupled-stability-20261004/check_symbolic_identities.py --out /tmp/coupled-stability-check.json
```

当前分支有并行改动时，先检查补丁上下文，不使用强制覆盖。应用补丁本身不提交、不推送、不合并 PR。

## 核验边界

34 项精确符号断言已经实际运行，通过的项目是局部卷积/差分恒等式、逆式、邻域素因子限制、取等局部型和尾质量/门槛恒等式。全参数结论依赖正文证明，无外部独立审稿，不声称文献优先权。Python 3.13.5、SymPy 1.14.0。
