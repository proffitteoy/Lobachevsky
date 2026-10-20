# Rodrigues 线路 1：研究推导与精确核验

基准提交：`proffitteoy/Lobachevsky@c1415b65b05e3f5e670587fd0ad5226419b377ad`。日期：2026-10-18。

**本包没有包含 Milnor 猜想 B 的完整证明。完整分母获胜子列仍未建立。** 包内给出本轮沿原 Rodrigues 主线获得的证明、交叉审查记录及可复核的精确计算。

## 阅读顺序

| 文件 | 内容 |
|---|---|
| [REPORT_ZH.md](REPORT_ZH.md) | 结论、证明梗概、实际分母恒等式、尚未完成的收尾条件 |
| [01_every_order_basis.md](01_every_order_basis.md) | 原含 +r 截止在所有阶数的有理同构；完整字符证明与统一常数 |
| [02_field_and_normalization.md](02_field_and_normalization.md) | 任意固定缩放后的最小数域最终稳定；固定正比例的归一化门槛 |
| [03_arithmetic_and_newton.md](03_arithmetic_and_newton.md) | 一般首活跃方向、两层约消、完整有限处联合公式、Newton 高度方法限制 |
| [REVIEW_ZH.md](REVIEW_ZH.md) | 本轮不同推导实现之间的交叉审查与明确适用范围 |
| [SOURCES.md](SOURCES.md) | 冻结到同一仓库提交的来源链接与标准数学来源 |
| [source_manifest.json](source_manifest.json) | 来源文件路径、固定提交与 Git blob 标识 |

## 精确复算

程序只使用 Python 标准库。建议 Python 3.10 或更新版本；在解压后的目录依次运行以下命令。程序会重新生成同名 JSON 结果文件。

1. `python rodrigues_exact_verify.py`：完整有限和、整基、真实分母 Smith 公式与归一化恒等式。
2. `python audit_rodrigues_basis.py`：独立实现实际代数基矩阵，精确计算 14 个行列式。
3. `python newton_valuation_verify.py`：直接求种子、差分和外插，核对固定素数的精确赋值；包含 t>1 和分母素数重数 e=2。
4. `python crosscheck_results.py`：对照前两个独立实现的所有 14 个重合行列式。

原运行结果已随包保存。所有整数及有理数运算均为精确运算，没有把浮点近似当作非零证明。有限检查只用于查错；一般及无限阶结论依靠正文推导。

主程序中保留了原有理误差证书的函数实现，但当前 `run()` 未调用这些函数。运行成功不表示已经得到完整净证书小于一，更不表示猜想已被证明。

## 依赖与适用范围

每阶同构对所有偶 M≥4、m≥1 成立。最小域稳定中的缩放必须固定，阈值尚未有效化。Newton 方法限制固定 M≥10 与原非零方向，子带要求 L≥ηm、η>0 固定；它不覆盖 L=o(m) 的短带，也不限制真实选择性 radical/gcd 必然很大。

Newton 的实际差分渐近沿用仓库既有种子定理。本轮读取该证明，未重跑其旧 32 阶微分算子的全部符号证书。新增固定素数赋值、平移参数的一致性及 Euler 因子比较已经展开并交叉核查。

包内“交叉审查”指本次工作的独立推导与实现对照，不代表学术期刊审稿或外部专家认证。原仓库的主证明和待证命题未被本次材料改写为“已证明”。

`SHA256SUMS.txt` 记录包内其他文件的 SHA-256；它用于确认文件内容，不承担数学验证。
