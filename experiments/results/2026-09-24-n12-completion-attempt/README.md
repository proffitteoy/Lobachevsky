# N=12 本轮交付

主报告：`N12_COMPLETION_ATTEMPT_2026-09-24.md`。

**没有完整证明 N=12。** 新增的是定向尝试、适用性核查和有限高度证书。

复现新证书：

```bash
python scripts/probe_pole_coefficients.py
python scripts/finite_relation_certificate.py
python scripts/verify_current.py
```

所有数值通过整数与 Fraction 算术认证。显示对数不参与证明。程序需要 Python 3.10+；不要加 `-O`。

原 metric 证书在上一轮成果包中单独重跑，其日志附在 results/；本包不重复附带原成果包的全部数据。
