# Lobachevsky：原 source 的全局连接续推

先读 `REPORT_ZH.md`。这是数学推导和可复核的精确输入包，不是一般猜想的完整证明。

```bash
python -m pip install -r requirements.txt
python checks.py
```

默认写入 `results.recomputed.json` 并验证冻结精确字段，原 `results.json` 不会被覆盖。114项精确断言属于有限实现核验；全参数/全阶的结论由报告证明。另含一次明确标记为非区间计算的数值诊断。未改动远端。

报告中的 `[xi^j]` 是幂级数系数，而非j阶导数。B连接行只在原三维齐次Taylor扇区评价；不应套给未经原点正则性处理的完整source状态。
