# N=12 最后阻塞：2026-09-24 交付

先读 `N12_FINAL_BLOCKER_2026-09-24.md`。

本包证明弱全阶 Type-I 趋零定理，并给出明确反例说明“非零目标投影”不足以推出目标实数形式非零。**没有证明 N=12 无理性。**

新有限成果包括 `(d,m)=(40,40)` 的两组加权格形式，以及一辅助多项式构造在 `m=16,32,64,96,128` 的十个形式。后者的两个 Taylor 实现已交叉核对；保存的精确有理上界、投影、行列式及实数非零性区间均已复核。

运行已保存结果的验证：

```bash
python scripts/verify_delivery.py
python scripts/verify_counterexample.py
python scripts/certify_restored.py
```

重建一辅助多项式有限证书：

```bash
python scripts/projected_typei.py
```

格搜索需要 GMP 开发库及 C++ 编译器：

```bash
g++ -O3 scripts/lll_gmp.cpp -lgmpxx -lgmp -o scripts/lll_gmp
python scripts/typei_fast.py --cases 40:40 --weight 0.9
```

`(48,48)` 搜索超时，未产出候选。搜索的浮点 Gram–Schmidt 只用于选择精确整数行操作；数学证书依赖独立的整数／Fraction 验证。不要使用 `python -O`。

本包未包含编译后的二进制文件、第三方论文或字体。来源哈希与每个交付文件的哈希见 `MANIFEST.json`。远程仓库未修改。
