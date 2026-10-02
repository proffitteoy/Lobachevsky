# 原 Rodrigues 标量内容与 Casoratian

- `SCALAR_CASORATIAN_CONTENT_RECURRENCE_ZH.md`：完整中文定理、证明、条件性预算及准确停点
- `INDEPENDENT_REVIEW_ZH.md`：独立代数、解析与137惰性分支审查；它审查其中列出的数学主张，不声称覆盖任何后续改动
- `check_scalar_content.py`：精确有理数、实圆分整基/HNF复算
- `exact-checks.json`：冻结运行输出，含符号齐次块证书与真实分母理想检查
- `PROVENANCE.json`、`SHA256SUMS`：输入、输出与复算记录

复算：`python check_scalar_content.py`，需要 Python 3 和 SymPy。不访问网络，不计算未知周期的近似值。

新结果是实际标量降维、真实大素数归一化内容等式、原证书所需的小素数分母差额；不是原猜想的完成。
