# 实际 Rodrigues 投影动力学

基线：`proffitteoy/Lobachevsky@94fed8a6b46f5a982b58cf709dfa53c2b9529525`。

- [研究正文](ACTUAL_RODRIGUES_UNIT_RETURN_AND_RECURRENCE_ZH.md)：一般偶数 M 的原对角序列有理传递；M=12 固定投影在仅有指定零关系时的正密度单位状态返回
- [独立审查](INDEPENDENT_REVIEW_ZH.md)：条件、边界、对角闭合和完整净范数均通过
- [作者精确检查](check_actual_recurrence.py) 与 [输出](exact-checks.json)
- [独立精确检查](check_independent_actual_recurrence.py) 与 [输出](independent-exact-checks.json)
- [来源清单](SOURCE_MANIFEST.json)：六份源文件逐字节核对 Git blob
- [产物清单](PROVENANCE.json)：可复现命令、范围和哈希

全部程序只依赖 Python 标准库。运行：

```sh
python check_actual_recurrence.py
python check_independent_actual_recurrence.py
python build_provenance.py
```

原 q 固定，保留完整 +r 截断。不假设全部嵌入周期为零，不要求所有方向共用成功子列。单位返回定理是实际原序列的条件性全阶结果，不证明零关系存在；它不排除其他子列、投影或一般原猜想。有限检查不作为无限阶密度的证明。

本目录为独立本地研究产物，没有远端写入。
