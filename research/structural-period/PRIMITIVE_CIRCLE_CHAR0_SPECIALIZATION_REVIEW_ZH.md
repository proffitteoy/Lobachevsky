# 特征零卷积群比较桥：第1–3节独立审读

2026-10-01。初审源 PRIMITIVE_CIRCLE_CHAR0_MELLIN_BRIDGE_ZH.md，SHA256 3578e8b2bf72fc54ee5ddecb0e62d51d6b08776a9f9bf01eac679e6a3ec64b8e；终源 d29844764c3b0778dbd8d4590ede2ebcefaa325e46d5205b6b19bdaa6b445dc9 已读回，trait 上运输的 perverse 心限定已落实。本审稿只覆盖第1–3节；Mellin/PV 比较第4–6节见另份专门审稿。主论证通过，范围如下。

1. 核读 Gabber–Loeser 原文印刷第505页、§§3.5–3.7 的相应命题和证明。一维 int 对象同时属于无 Kummer quotient 与无 Kummer subobject 两类；其 !、* 卷积分别保持相应性质且均 perverse。image(!→*) 于是仍 int。局部化等价保留该满子类的 Hom，因此可用有限六运算图计算 fixed mixed tensor，不需要跨特化选取最大 negligible 子对象。

2. 核读 Sun arXiv:1511.01393v1 Proposition4.1.1 的陈述与证明、Remark4.1.3。其固定 stratification/有限 mod-ℓ simple constituents 的 adic derived 等价，确提供同一有限图的 Hom 比较；不是只在每个 ℓ^n 分别缩小 base 再错误取无限交。此处对象源自数域的有限覆盖与有限阶局部系统，在一个固定有限表达式中选有限系数环及有限数据，符合使用范围。

3. Proposition4.1.1 明言保留 standard t-structure。转成 perverse t-exactness 需要使用两个几何纤维的同一 stratum 维数，不能把 trait 上的绝对 perverse 维数直接视为纤维维数。终稿已通过 generic restriction 的等价从复纤维运输 perverse 心；然后由 stratum 的 *、! restriction base change 与两纤维维数相同证明 special restriction 保留该心。有限图上的 kernels、cokernels、images 随之保持。该选择明确排除了误用 trait 绝对 perversity 的位移问题。

4. 源 Betti 对象及本节只取的有限 tensor 表达式均有有理模型。Artin/adic comparison 加有限构造的系数扩张给 Hom 维数比较；无需给任意复数 period 值定义有限域特化。对每个固定 tensor 可有自己的有限坏素数集，足以用于反证。

5. 特征零 N 在 negligible 商中仍简单且非零，其生成群的标准表示 faithful irreducible。连通 unipotent radical 的固定空间由 normality 对全群稳定，故 radical 作用平凡，faithfulness 迫其平凡。这个 reductivity 证明对本对象成立，没有泛称任意 perverse 卷积都半单。

6. proper reductive 子群的 mixed-tensor invariant 数量严格增加，Chevalley line 加 equivariant complement/projector 的证明正确。必须容许 dual 和有限直和。只特化这一有限表达式，便与良好有限域的完整 GL 群矛盾。因此，在上述 perverse 心限定落实后，第1–3节确证明 char0 convolution GL(r+1)。

本审稿不证明差分 PV 结论、ordinary 与 circle 的联合群、实际 period 列的忠实性、实际 Ext quotient 或任何有限处理想改善。也不把固定 mixed tensor 特化提升为所有 tensor 共用同一坏素数集。
