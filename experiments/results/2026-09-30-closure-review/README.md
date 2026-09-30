# 证明闭合核查

这不是主猜想证明。先读 `CLOSURE_REVIEW_ZH.md`；本包记录收尾尝试失败的明确原因。

`bridge_countermodel.json` 对应一般推论的反例，不是 Lobachevsky 函数的反例。
`main_budget.json` 对应实际 Rodrigues 有限和的30个精确主判据；有限结果不排除无限子列。

要求 Python 3.11 或以上、requirements.txt 中的依赖。为保留冻结结果，先复制整个目录到新的工作目录，再运行：

```bash
python check_bridge_countermodel.py
python check_main_budget.py
```

这两个脚本会写入工作副本中的同名JSON。依赖代码从上一研究包逐字节复制，未改变数学构造；外部包预先安装后，计算不需要联网。
本包没有远端写入脚本，没有GitHub提交。MANIFEST.json记录除自身外的文件SHA256。
