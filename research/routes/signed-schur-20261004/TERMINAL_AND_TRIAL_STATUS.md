# Stripe、terminal 与小内部 trial：公开研究源稿索引

2026-10-04。本批保留已完成全阶推导的科学源稿、明确的条件命题、固定反例与复现程序。原 Milnor rational-angle Lobachevsky 线性无关性问题仍未解决。本索引区分不同辅助数；下列费用不得跨族相减，不把局部 mod p 结果解释成完整高阶 Smith 费用已经受控。

## 1. Stripe 的实际层与全部顶部

- `stripe-joint-next/GENERAL_CORNER_EFFECTIVE_PAIRING_ZH.md`：任意宽度中央 corner 的实际第一 Schur 层、自配对及 boundary cross；保留与其他深层 radical 的互耦
- `stripe-joint-next/PROGRESSION_TWO_RADICAL_PAIRING_ZH.md`、`GENERAL_HALF_PERIOD_TWO_RADICAL_ZH.md`：指定 progression 的精确 radical、下一配对和真实例外
- `stripe-joint-next/PERIODIC_WEIGHT_FROBENIUS_CLOSURE_ZH.md`：整数周期权的闭包与高度接口，不把实绝对值当作分母高度
- `stripe-band-recursion/FROBENIUS_BAND_TWO_LAYER_CANCELLATION_ZH.md`、`ALL_RESIDUE_PRIME_BAND_EXTENSION_ZH.md`：原矩阵整层的 Frobenius 重写及完整两层局部分母上界，保留未知 positive Smith 质量
- `stripe-band-recursion/PROVED_FOUR_LAYER_ACTUAL_BOUND_ZH.md`、`arm-next/EXACT_ARM_RADICAL_AND_SECOND_IMAGE_ZH.md`：已证明 progression 的第二 image 与四层实际抵扣
- `stripe-band-recursion/SOURCE_SEPARATED_OBSERVABLE_SMITH_BOUND_ZH.md`、`inert-next/`：保留不同 source 与惯性类的可观测 rank；不把 A1 的结论直接用于 A7
- `stripe-band-recursion/ALL_CLASS_FIRST_TOP_FROBENIUS_ZH.md`：正确 Frobenius 共轭下的第一顶部；深层回馈仍保留

这些文件给出真实联合上界的已证部分，并没有给出所有剩余高 Smith 费用足够小的最终定理。固定 witness 程序说明其对应具体命题的范围，不承担渐近外推。

## 2. Terminal 的高度与严格边界

- `stripe-terminal-height/ALL_ORDER_TERMINAL_HEIGHT_CERTIFICATE_ZH.md`：完整终端高度证书
- `stripe-terminal-height/third-boundary/PROGRESSION_THIRD_BOUNDARY_NO_NEW_CANCELLATION_ZH.md`：指定第三 boundary 层的准确结论
- `stripe-joint-next/jacobi-unit/JACOBI_SQUARE_RECURRENCE_AND_LIMIT_ZH.md`：所用 Jacobi 二次矩递推与局部单位接口

必须区分有理模 p 模型与真实 p-adic lift；本批未把前者的 determinant 赋值代替后者。

## 3. 原整数 Jacobi 小内部族

主入口为 `trial-span/INTEGER_JACOBI_COMMON_INTERIOR_ZH.md`。

- `trial-span/mellin-factorization/EXACT_MELLIN_HIGH_PRIME_COMMON_FACTOR_ZH.md` 给同一实际完整整数 block 的共同因子
- `trial-span/lattice-content/PRIMITIVE_INDEX_SUBQUADRATIC_THEOREM_ZH.md` 证明本族多项式格 primitive index 只有次二次费用
- `trial-span/wedge-norm/LEGENDRE_TAIL_BOUND_ZH.md`、`INVERSE_TRACE_AND_EXACT_ARCH_RATE_ZH.md` 与 `trial-span/wedge-height/CAUCHY_LEVERAGE_FULL_WEDGE_BOUND_ZH.md` 给真实整体 wedge 与反向恢复

将兼容的已证项合并，本族完整双嵌入分母上界为

318.11154805883876 k²+o_q(k²)，

指定关系嵌入的解析衰减为 CJ k²，CJ=8log2+2π≈11.82836275165915。两者仍有巨大差距。

## 4. 完整高带接口与中带限制

- `trial-span/second-pole-layer/ACTUAL_SECOND_POLE_INTERFACE_ZH.md`：实际第二层，包含真实 lift
- `trial-span/top-residue/ACTUAL_TOP_RESIDUE_AND_JOINT_DENOMINATOR_ZH.md` 与 `COMPLETE_TOP_AND_FORMAL_CAUCHY_IDENTITY_ZH.md`：全部顶部和形式 Cauchy 投影；后一个文件同时包含原始全阶数学推导
- `trial-span/formal-cauchy-next/`：Green 转移、完整 Hilbert 三角式及有限 residue core。core 的低阶表示是模 p 接口，不是完整高 p-adic Smith 压缩
- `trial-span/middle-band-lower/`：真实中带 Schur 恒等式、带明确前提的费用下界及自动单位性的固定反例；未证明所需坏 prime 总质量界

这些接口目前没有带来额外已核准的二次共同因子。

## 5. 一般偶 conductor 的共同正密度

`trial-span/general-common-positive/GENERAL_SIGNED_CONSTANT_COMMON_INTERIOR_ZH.md` 构造固定偶 M≥6、实 cyclotomic field K 上的新共同内部族。若 d=[K:Q]，其安全全素数上界为

d[25M/2+CJ−4log2] k²+o_q(k²)。

它是新辅助数，原周期、所有嵌入和全部有限处分母均保留；奇 conductor 的转换不包含在这条陈述内。

## 6. Native 自伴族及其真实约消范围

- `trial-span/selfadjoint-native-next/SELFADJOINT_EIGENLATTICE_RESONANCE_ZH.md`：原物理参数自伴反射、raw 格共振与真实共同因子
- `NATIVE_GLOBAL_ARCH_AND_ALL_PRIME_BUDGET_ZH.md`：显式支付2、3整数化后，该阶段上界341.9304278563
- `trial-span/native-content-next/`：全阶 odd scalar content 的准确主项，包括实际 correction 的恢复
- `trial-span/native-wedge-next/`：先除 scalar 后的真正反射 whole-wedge 因子；小带结果包含在更大带结果内，不得重复相加。已证合并上界约334.9968363
- `trial-span/native-lift-next/JOINT_LIFT_SYLVESTER_REDUCTION_ZH.md`：不假设 H0 可逆的真实 lift 吸收；剩余是实际 regular lower border，尚无新增二次收益
- `trial-span/native-regular-joint-next/SOURCE_MODULE_AND_NATIVE_BORDER_ZH.md`：真实 source module 和完整 regular border 的已证接口
- `trial-span/selfadjoint-native-next/PRIMITIVE_WEDGE_BUDGET_FLOOR_ZH.md`：指定 displayed clearer 即使全格 primitive 化仍有306.5663706的二次下限。它不是最终辅助数最小分母的下界

## 7. 两种独立的新反射构造

- `trial-span/dual-plus-next/DUAL_PHYSICAL_PLUS_FAMILY_ZH.md`：α=1/6 与5/6 的双 plus 方案，安全上界335.9304278563。`PERIOD_NEUTRAL_DIFFERENCE_BASELINE_ZH.md` 只限制可同时用于所述无条件差族的统一结构证书，不排除 product numerator 的专属共同理想
- `trial-span/tangential-native-next/TANGENTIAL_ANTI_NATIVE_FAMILY_ZH.md`：单密度 δ=X∂X−Y∂Y 的新 anti 族，同样给335.9304278563安全上界。附录 `TANGENTIAL_NATIVE_FILTRATION_AND_EXCEPTIONS_ZH.md` 保留 k=1、k=2,p=43 的真实例外。没有把旧 minus 的性质免费搬入新族

上述新族仍未优于原整数族的318.111548，也没有正预算。

## 8. 已另行发布的 tensor 族与本批补充

完整入口见相邻的 [`tensor-jacobi-20261004`](../tensor-jacobi-20261004/README.md)。本批 `trial-span/tensor-mellin-next/ROW_SHARP_COMPLETE_BLOCK_THEOREM_ZH.md` 及其固定 checker 给真实逐行共同因子，最终上界244.6649744645，解析衰减5.1050759545。它与以上 Jacobi 族是不同辅助数，不能只比较绝对分母系数就宣称更接近解决猜想。

新的、尚未纳入完成核验范围的 native-tensor 推导不在本批中。

## 9. 核验与复现

本批源稿在公开前已有逐式独立核验。独立审稿往来和探索性草稿不作为公开科学定理正文；固定程序及其 JSON 结果保留在相应目录。程序可依赖 SymPy、mpmath；它们通常会重写同目录的结果 JSON。公开清理只做路径/名称、可移植性及语法检查，没有借此重新声称运行了所有数学测试。

`TERMINAL_TRIAL_RELEASE_MANIFEST.json` 给本批公开字节与 SHA-256。不同阶段的较弱定理保留作证明链；最新数值以本索引所列兼容组合为准，不得重复累计同一共同因子。
