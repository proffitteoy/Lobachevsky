# 原两行自适应内容研究

主稿：`ADAPTIVE_TWO_ROW_CONTENT_AND_SIGNED_GAIN_ZH.md`

全阶结果：
- 实际固定本原行 $(4,-3)$ 的完整归一化有符号误差获得 $1/m$ 改善
- 任意两行系数的真实分母与完整范数预算
- 局部 Smith 内容界、全局同余格指数、CRT 本原存在性（无免费高度界）
- 完全饱和输出格、零分子核及非零分子投影理想的精确公式
- 共同单位/共同尺度的完整证书严格不变

原猜想未证明；新的 $1/m$ 是次指数收益，没有单独突破已有指数高度障碍。部分饱和与带成本的相对单位选择保留为开放项。核心主稿及补记均已通过独立审查，结论范围见 `INDEPENDENT_REVIEW_ZH.md`。主稿末尾的待审说明保留为写作时状态，由该独立审查记录更新。

复算：Python 3 与 SymPy，运行 `python check_two_row.py`。输出在 `exact-checks.json`。另运行 `python check_signed_budget.py` 复算完整有符号积分的严格有理尾界及实际净证书比较，输出在 `signed-budget-checks.json`。后者会先运行主精确套件。有限检查不推断渐近约消。

补记：`Q_ADAPTIVE_AND_ACTUAL_CONTENT_ADDENDUM_ZH.md` 给出方向依赖本原族及已支付系数成本、有界行的新旧内容支持关系、完整有符号有理证书。四个实际有限方向中三个证书相对改善，一个变差；新证书本身全部仍严格大于 1。

原 Type-I 来源按固定提交 `113a3354b5a32c24ad41f1199f60ead2c9394190` 只读获取；文件的 Git blob 和 SHA-256 记入 `PROVENANCE.json`。无远程写入。
