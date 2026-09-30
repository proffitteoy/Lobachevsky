# Lobachevsky 跨领域研究尝试

阅读 `REPORT_ZH.md`；来源与阅读范围见 `SOURCES.md`。

本包包含完整推导、8 个 cubic Hankel 精确试验，以及原 Rodrigues 归一化因子在五个素数下的完整自动机。

没有证明主猜想，没有完成原 BLOCKER，没有修改远端仓库。

```bash
python -m pip install -r requirements.txt
python probe.py --max-b 5 --out rerun_hankel
python rodrigues_automata.py --primes 2 3 5 7 11 --check-through 120 --out rerun_automata
```

结果对拍中的小数为诊断信息；代数整数范数、嵌入上界、同余和状态转移的判断使用精确整数/有理算术。自动机先由闭合递推证明其覆盖所有阶数，再作有限整数对拍。Hankel 的 8 个测试方向不假定满足周期关系。
