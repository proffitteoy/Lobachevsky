# 当前研究状态

整理：2026-10-03；材料基线 `e7ed256`（2026-10-03）。**一般主猜想未证。** 本页只记录当前结论；逐轮过程见[历史记录](../history/README.md)。

## 目标与原主证明

目标是全部有理角 Lobachevsky 值的预期有理线性关系，定义见[问题说明](../docs/problem.md)。固定目标数族、系数域和非零有理方向，只在指定实嵌入假定原周期为零。

[MAIN](../proof/MAIN.md)保持有理约化 → 原 Rodrigues 完整和 → 完整误差及最终非零 → 整数范数这一条条件链。[BLOCKER](../proof/BLOCKER.md)仍缺同一完整和的真实分母净量沿无限子列趋零；最新限制没有改变这一量词。

## 已建立的输入与确切停点

| 同一对象 | 当前可用的输出 | 尚未完成 |
|---|---|---|
| [原 Rodrigues](structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 每阶真实分母算法、指定素数幂局部等式；首活跃带使原预算的获胜阶计数为次线性；同对归一化不改善预算；实际初值及 Newton 外插最终非零已补齐 | 指定素数带内的选择性 radical／gcd、原分子与归一化的渐近约消、同一无限子列全费用；无限稀疏子列仍开放 |
| [原域 Mellin 商，固定 m=0](structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) | 同一商非零、有理 Schur 证书；已核实强常数约 7.437563 的二次衰减适用，其余嵌入只付线性高度；实际上半带两层递归 | 完整 scalar 分母的二次上界；异常余块、高层、小素数和归一化新素数全部保留 |
| [全局 source transport](structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) | 全 source 闭合与 saddle ordinary 已补齐；实际齐次运输及一个认证的非零齐次配对；局部 leading coefficient 的范围扩展 | 实际 source 配对、合法同时整数 word、共同可用叶与全部 CDT 条件；齐次配对不能替代 source 配对 |
| [角平分线／dense](structural-period/ACTIVE_PROOF_MAP_ZH.md#bisector-dense) | 同周期小量、完整五状态、基本解矩阵及实际 Frobenius 层 | 有净收益的周期分离行、移动极点与全域高度 |
| [Euler](structural-period/ACTIVE_PROOF_MAP_ZH.md#euler) | 完整原点条件、剩余周期行、受限词族排除和真实系数域门槛 | 新实际可填闭路及全地方曲面／能量费用 |
| [Brown 双线性矩阵](structural-period/ACTIVE_PROOF_MAP_ZH.md#brown) | 周期闭合、真实共同模、对角及条件近素数层 | 同阶 moving minors 的单位条件、共同模全素数费用和本族预算 |

Hankel、一般滤波参数的二维 Mellin、合流矩、投影、primitive、量子及几何路线继续可复用，见[方法总览](methods-overview.md)。本轮没有更换 MAIN 的构造。

## N12 的整数 tensor Jacobi 候选（2026-10-04）

[全阶构造、逐行分母因子与复现](routes/tensor-jacobi-20261004/README.md)保留原 period，建立两层 tensor 余式同构、2k−3 维实际内部及完整代数 Schur 辅助数。在指定关系假设下，其精确衰减系数为 4log2+8G/π≈5.105076；全部有限处的安全分母 Norm 上界为 (240+16G/π)k²+o(k²)≈244.664974k²。逐行清整在同一完整 Z/U 上给出 logF=6k²+o(k²) 的显式共同因子，所有顶部和 detD 新素数均保留。**仍无正预算，不替换 MAIN，也不完成原猜想。** 新族的分母费用与解析门槛同时降低，不能单独按绝对常数比较证明距离。

## 后续贡献的交付位置

在[推进接口](../docs/research-main-direction-action.md)选择固定对象。原 Rodrigues 接入完整子列估计；Mellin 接入同一 m=0 商的真实分母门槛；transport 接入原 source 的实际配对、word 和全费用。已补齐的非零性与 source closure 不再列为待证。

## 证据与限制

本次同步、整理原稿及已有独立审读，检查阅读层公式、链接和原件字节；没有重新运行全部研究包或重新审定全部历史证明。来源与复算命令见[结构目录](structural-period/README.md)和[实验入口](../experiments/README.md)。

- 有限核验、固定精度自动性、矩阵非退化和等价改写均不证明点值无关。
- 指定实周期关系不能作 Galois 共轭，也不能免费运输成有限处零关系。
- 原 Rodrigues 的稀疏获胜阶限制不排除无限稀疏子列；整个整数的高度收费未解决选带费用。
- Mellin 的压缩满秩只限制参考 Jacobi 边界修正的直接移植；Brown cofactor module 的费用仍不能冒充该商的 scalar 分母。
- 全字词的齐次盲区与固定有限探针目录的有理盲区有不同量词；均不是主猜想反例。两奇素数 rectangular 唯一性仍须保留 corrected distribution coupling。


## 2026-10-04 已发布的完整辅助数研究

本次候选统一收录于 `research/routes/`，源稿、固定精确检查、依赖和公开文件哈希随同提交。以下各项属于不同辅助数或不同条件接口，不能把常数或局部因子跨族相加。

- [正核、stripe、terminal 与试探空间总入口](routes/signed-schur-20261004/README.md)：半周期正核、实际共同 border、全部有限处和符号嵌入接口
- [素数分层和 trial 阶段索引](routes/signed-schur-20261004/TERMINAL_AND_TRIAL_STATUS.md)：逐项给出证明范围、prime 类、剩余高 Smith 层，以及 integer/native/tangential/general 各构造的依赖
- [连续内部与真实分母理想](routes/parity-denominator-20261004/README_ZH.md)：q-free 内部、Newton 最小共同理想及 q=0 对统一估计的限制
- [原商规范化 prime-mass 必要条件](routes/normalized-prime-mass-20261004/README.md)：N12 的 18n³ 二择只约束总抵扣需求，不提供所需分母上界
- [共同周期、多源外积与 moving Hankel 总入口](routes/period-coupling-20261004/README.md)：共同 Apéry 模型、精确 type、PV 独立性、Frobenius 筛、实际非零 Hankel，以及全局解析和指定路线的精确边界；包含无损分片的完整路径证书
- [张量 Jacobi 族](routes/tensor-jacobi-20261004/README.md)：实际全素数上界约244.665、条件解析率约5.105，完整逐行因子确实同时除分子和分母

整数 Jacobi common-interior 族的完整上界约318.112，对应条件解析率约11.828；其真实内部 determinant 的 Arch 主率已确定。上述两条完整上界均未达到矛盾门槛。原猜想、N12 线性无关性与指定关系下的充分共同理想约消仍未证明。
