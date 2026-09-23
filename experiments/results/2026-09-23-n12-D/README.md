# N=12 阻塞 D 成果包

主文：`N12_BLOCKER_D_2026-09-23.md`。

内容：精确 0–∞ 连接矩阵、108 局部基变换、整数全局 monodromy、非分裂扩张、八维/十五维函数域独立性、分支敏感的覆盖障碍、全阶安全 LCM 分母、单割域及二次分歧拉回的几何检验。

**未完成：正的 arithmetic-holonomy 容量差；没有证明 N=12 猜想。** 未修改远程仓库。

运行（Python 3.10+；本次实际环境见结果 JSON）：

```bash
python -m pip install -r requirements.txt
python scripts/check_connection.py
python scripts/check_monodromy.py
python scripts/check_geometry_and_denominators.py
```

`results/` 保留本次已运行的原始输出。精确断言和高精度非区间数值比较在主文中分开说明。报告不附带第三方论文全文。
