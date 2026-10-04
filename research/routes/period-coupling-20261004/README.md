# N12 period coupling、算术 germ 与 moving Hankel：已完成研究源稿

2026-10-04。本包公开从共同 Apéry/Legendre 模型到多 period 外积、moving sieve 和实际 x-Hankel 的证明链。原 N12 及一般 Milnor 有理倍角线性无关性仍未证明。正向构造、条件命题和特定路线的阻碍分别陈述；任何局部全纯性都不被自动替换成 x 平面的全局单值性。

## 原问题与归一化

令 G=L(2,χ₋₄)、L=L(2,χ₋₃)。绝对收敛 Fourier 级数给

Λ(π/12)+Λ(5π/12)=2G/3，
Λ(π/12)−Λ(5π/12)=3√3L/16。

因此原 N12 的非零有理关系归约为 G=ρ√3L，ρ为正有理数；q₁+q₅=0 的方向直接由 L>0 排除。详证见 `common-apery/CORE_PERIOD_AND_MONODROMY_LEMMAS_ZH.md`。这是有理运算归约，不是从代数 Fourier 可逆性推出有理无关。

## 1. Whole-germ 的精确算术成本

`holonomy-cost/SHARP_GERM_DENOMINATOR_ZH.md` 与 `GENERAL_FACTORIAL_GERM_HEIGHT_ZH.md` 给原明确 two-point germ 的全阶前缀分母理想、有效损失，以及 balanced factorial-ratio 的 first-crossing 公式。

对指定 N12 原族，log Norm 的主斜率为13；允许所述次线性次数 exponential-polynomial filters 仍有明确下界。`FIXED_RATIONAL_SPAN_STRONG_SIGMA_ZH.md` 保留固定 rational span 的 strong-σ 限制范围。

这些是 whole-germ/prefix 或明确 type 的结果，不是某个最终 Padé/Hankel 辅助数的最小分母定理，也不排除所有 holonomic relaxed 方法。

## 2. 真正共同周期与低 type 新族

从 `common-apery/COMMON_APERY_GERM_ZH.md`、`C4_LEVEL24_UPGRADE_ZH.md` 开始：C/E 源在同一 Legendre period、明确代数曲线上合并；原目标关系确实使指定目标 cusp 的函数全阶全纯。

`CORE_PERIOD_AND_MONODROMY_LEMMAS_ZH.md` 保留原周期归约、全阶整性、rank4、共轭分支及基函数清极点的完整补充证明。目标函数全纯与整个候选基全纯是不同条件；branch cover 上全纯不自动给 x-plane 全纯。

`new-coordinate/ARITHMETIC_WINDOW_LOG_AUXILIARIES_ZH.md` 给固定 shift 的算术窗口引理、真实 log 辅助与独立性。三次坐标及四次 rational resolvent 的代数构造见 `RATIONAL_RESOLVENT_TRACE_ZH.md`；无限 period monodromy 的问题仍须另外支付。`SHARP_TRACE_DENOMINATOR_ZH.md` 给该真实 trace 的 sharp prefix 分母。

## 3. 已精确闭合的 CDT 预算与路径

- `common-apery/new-budget/NUMBER_FIELD_RELAXED_CDT_ZH.md`：数域平均 relaxed 接口的逐步推导
- `FIFTEEN_FUNCTION_C4_BUDGET_ZH.md`、`SHARP_FIXED_FIFTEEN_PROFILES_ZH.md`：明确15行族的精确费用391/900、相应 type 锐性
- `SAME_RANK_AUXILIARY_DOMINANCE_ZH.md`：同 rank 合法辅助族费用211/900，保留同一几何泛函和侧条件；这是指定族的严格支配，不是原问题不可能性
- `sparse-period-family/SPARSE_PERIOD_ALL_M_DOMINANCE_ZH.md`：稀疏单 period 族的全 M 定理，固定 M31 文件仅作证书重放
- `moving-family/FINITE_JET_SOURCE_FILTER_ZH.md`：有限阶 source filter 的精确式；有限阶 log 抑制不被当作全纯
- `LAMBDA_PATH_CERTIFICATION_ZH.md`：指定路径的 exact Rouché/Bernstein 认证。无认证的早期数值 continuation 和未用到的 LP proposal 表已剔除

最终15行的证书文件只保留已经独立重放的 m=15 记录；数值优化可用于提议，公开的 rational verifiers 无需求解器即可核准已存 certificate。

## 4. 多 period 外积与新的 cusp 耦合

`wronskian/` 保留以下原始构造：

- `MULTIPERIOD_WRONSKIAN_ZH.md`：实际共同源与外积、全素数分母界
- `FULL_PERIOD_PV_AND_WRONSKIAN_INDEPENDENCE_ZH.md`：完整齐次 PV 底场上的独立性与外积三角独立性
- `EXACT_WRONSKIAN_DIFFERENTIAL_ORDER_ZH.md`：固定 r 的精确最小 scalar order
- `DYADIC_CONTENT_NORMALIZATION_ZH.md`、`SHARP_WRONSKIAN_PREFIX_HEIGHT_ZH.md`：真实整 content 及 sharp whole-prefix 算术成本
- `COUPLED_CUSP_CONSTRUCTIONS_ZH.md`：多源耦合与 Bol 恒等式给出的全阶指定 cusp 修复；同时保留合法 log-unit 基线
- `MOVING_WRONSKIAN_HEIGHT_ZH.md`：moving r 的完整高度，而非免费除去 normalizer
- `FROBENIUS_EULER_SIEVE_ZH.md`、`EULER_SIEVE_TARGET_RAMIFICATION_ZH.md`：半线性 sieve 与目标的真实增长分歧

这些是实质的新函数族、独立性、整性和指定解析延拓定理；尚未构造通过全部全局能量与费用的解析地图。

## 5. 真正 moving 辅助数及其解析缺口

`moving-sieve/ACTUAL_NONZERO_MOVING_HANKEL_AUXILIARY_ZH.md` 给真实非零 Hankel 辅助数和完整有限处分母证书。`ALL_PRIME_DELAYED_PERIOD_REPAIR_ZH.md` 保留延迟修复的全局系数分母与 level；它们不能因为不入一个有限 jet 就被省略。

`ADDITIVE_SIEVE_AND_EXACT_LOCAL_RANK_ZH.md`、`UNIFORM_RAMIFICATION_ENERGY_AND_FINITE_JETS_ZH.md` 给确切局部 rank、分歧和有限 jet 可观测性。`ONE_WITNESS_PRIME_AND_EXACT_HANKEL_COMPRESSION_ZH.md` 区分实际 x-Hankel 与未乘 F 的 q-Hankel。

`fixed-block/EXACT_FIXED_BLOCK_Q_HANKEL_ZH.md` 仅对该 q-only 辅助数给固定尺寸精确式及正增长，不被用来宣布真实 F-sensitive x-Hankel 失败。完整 q/x 区别及剩余解析任务见 `FINAL_RESEARCH_ADDENDUM_ZH.md`。

## 6. x 平面的真实 monodromy、jump 与有限可观测性

`x-hankel/FINITE_PREFIX_GLOBAL_MONODROMY_ZH.md` 保留真实函数的 global continuation 条件。`jump/`、`spectrum/` 给精确局部 jump、有限 channel 和明确范围内的谱障碍；没有把 capacity 上界当作 Hankel determinant 的下界。

`channel-next/UNCONDITIONAL_SAME_JET_TARGET_COMPLETION_ZH.md` 构造与指定有限 origin/target jets 相同的无条件 completion。它说明那些具体有限窗口尚未检测到原关系；不宣称所有 finite-jet 方法不可能。`GAUGED_PARITY_PENCIL_AND_NORM_ZH.md` 明确保留实际 F 非偶及相应 gauge 的影响。

## 7. 复现与无损证书分片

标准精确检查使用 Python 3、SymPy、mpmath；涉及旧 certificate 提议器时还可需要 NumPy/SciPy。固定 JSON 结果是相应推导的回归，不代替全阶证明。公开整理未重跑全部数学计算。

路径证书的原始 JSON 为2,382,379字节，SHA-256：

`177e1a9cc9bf8c0111b32f24afdd7923261e1980458fb4cd06fd7d3aed03ae1e`

现按原 nodes/segments 两数组的顺序无损分片到 `common-apery/lambda-certificate-data/`，每片不超过140KB。`lambda_certificate_data.py` 验证各片 SHA、顺序、长度，再重建与原 JSON **逐字节相同**的数据并验证上述 SHA。`certify_lambda_path.py` 自动读该接口，数学验证逻辑不变。`PUBLIC_CERTIFICATE_STORAGE_CHECK.json` 记录静态重组结果；没有借此声称再次运行了较长的 Rouché verifier。

`PERIOD_COUPLING_RELEASE_MANIFEST.json` 记录全部公开文件的字节与 SHA。原始独立审稿往来、私有运行路径、探索性进度日志和未进入完成核验范围的草稿不在公开证明包中。
