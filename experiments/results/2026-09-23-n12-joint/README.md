# N12 joint attack recovery package

这是 2026-09-23 在 `proffitteoy/Lobachevsky@f96e160` A/B/C/D 四线结果之后进行的 N=12 联合收口攻击恢复包。

先读 `N12_JOINT_ATTACK_2026-09-23.md`。

最强有限阶结果：`d=m=32` 的 arithmetic-aware Type-I 构造恢复出两组整数形式
`3164 S1 - 3359 S2` 与 `-503 S1 + 534 S2`，原 exact-GMP 运行的严格 Cauchy 上界分别约为 `0.00804109` 和 `0.01718844`，目标系数行列式为 `-1`。

严格状态：有限阶已经跨过算术阈值，但尚未证明存在无限趋零序列，因此 N=12 仍不能登记为已证明。

复现 `d<=24`：

```bash
g++ -O3 -std=c++17 scripts/exact_lll.cpp -lgmpxx -lgmp -o scripts/exact_lll
python scripts/weighted_typeI.py --d 20 --m 20 --radii .75,.85,.95,1.00 --output results/reproduced
```

`d=32` 从零构造 exact 整数核较慢；原运行依赖已经生成的 kernel checkpoint。恢复包保留原 exact 结果摘要并明确标记完整辅助向量未从已恢复工具输出中取回。
