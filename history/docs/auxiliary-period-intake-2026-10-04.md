# 辅助数算术与共同周期：2026-10-04 接入记录

材料基线 `9a36e5de2a170386ddbd3ae0580b43f9f77001d5`，上版阅读整理为 `00b5fa3`。本批包括五个研究包，原稿的导子、源集、参数、数域及不同辅助数范围均保留。当前结论见[证明地图](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md)，贡献交付见[推进接口](../../docs/research-main-direction-action.md)。以下原追加说明只代表当时登记状态。

## 原阶段说明

## N12 的整数 tensor Jacobi 候选（2026-10-04）

[全阶构造、逐行分母因子与复现](../../research/routes/tensor-jacobi-20261004/README.md)保留原 period，建立两层 tensor 余式同构、2k−3 维实际内部及完整代数 Schur 辅助数。在指定关系假设下，其精确衰减系数为 4log2+8G/π≈5.105076；全部有限处的安全分母 Norm 上界为 (240+16G/π)k²+o(k²)≈244.664974k²。逐行清整在同一完整 Z/U 上给出 logF=6k²+o(k²) 的显式共同因子，所有顶部和 detD 新素数均保留。**仍无正预算，不替换 MAIN，也不完成原猜想。** 新族的分母费用与解析门槛同时降低，不能单独按绝对常数比较证明距离。

## 2026-10-04 已发布的完整辅助数研究

本次候选统一收录于 `research/routes/`，源稿、固定精确检查、依赖和公开文件哈希随同提交。以下各项属于不同辅助数或不同条件接口，不能把常数或局部因子跨族相加。

- [正核、stripe、terminal 与试探空间总入口](../../research/routes/signed-schur-20261004/README.md)：半周期正核、实际共同 border、全部有限处和符号嵌入接口
- [素数分层和 trial 阶段索引](../../research/routes/signed-schur-20261004/TERMINAL_AND_TRIAL_STATUS.md)：逐项给出证明范围、prime 类、剩余高 Smith 层，以及 integer/native/tangential/general 各构造的依赖
- [连续内部与真实分母理想](../../research/routes/parity-denominator-20261004/README_ZH.md)：q-free 内部、Newton 最小共同理想及 q=0 对统一估计的限制
- [原商规范化 prime-mass 必要条件](../../research/routes/normalized-prime-mass-20261004/README.md)：N12 的 18n³ 二择只约束总抵扣需求，不提供所需分母上界
- [共同周期、多源外积与 moving Hankel 总入口](../../research/routes/period-coupling-20261004/README.md)：共同 Apéry 模型、精确 type、PV 独立性、Frobenius 筛、实际非零 Hankel，以及全局解析和指定路线的精确边界；包含无损分片的完整路径证书
- [张量 Jacobi 族](../../research/routes/tensor-jacobi-20261004/README.md)：实际全素数上界约244.665、条件解析率约5.105，完整逐行因子确实同时除分子和分母

整数 Jacobi common-interior 族的完整上界约318.112，对应条件解析率约11.828；其真实内部 determinant 的 Arch 主率已确定。上述两条完整上界均未达到矛盾门槛。原猜想、N12 线性无关性与指定关系下的充分共同理想约消仍未证明。

## 本次实际核验范围

- 六份发布清单共 422 个文件的大小和 SHA-256 与该提交的 Git blob 一致。本机 `core.autocrlf=true`，这 422 个工作区文件均为等价 CRLF 签出；没有改写证据字节或清单。清单哈希核验应使用 Git 原字节。
- 在只含所需 Git 原字节输入的隔离副本运行 `common-apery/independent/check_fifteen_fee.py` 与 `check_fifteen_primal.py`：45 个 dual、2700 条有理不等式，7 个 primal 区间、320 条端点非负断言通过；上下界均为 391/900，输出与冻结 JSON 完全一致。
- 隔离运行 tensor 包的 `verify_tensor_k2.py`：唯一符号 k=2 检查通过，完整 JSON 与冻结结果一致；没有扫描阶数、素数或方向。
- 通过已检视的 `lambda_certificate_data.py` 在隔离 LF 输入上重组路径证书：2,382,379 字节，SHA-256 为 `177e1a9cc9bf8c0111b32f24afdd7923261e1980458fb4cd06fd7d3aed03ae1e`。CRLF 工作副本直接调用该严格字节加载器会因分片长度不同失败；使用 Git 原字节即可重组。此次只验重组完整性，没有重跑 Rouché 路径判定。

环境为 Python 3.12.0rc3；tensor 检查使用本机 SymPy 和 mpmath。现有全阶推导及源稿记录的独立审读被按原范围复用；本次未独立审定全部证明，也未执行所有科学检查器。可复现程序和冻结结果仍在[研究包原目录](../../research/structural-period/README.md#auxiliary-package-index)。没有新增外部文献审读，既有文献登记随远端保留。
