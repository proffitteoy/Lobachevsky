# 原 Bézout–Mellin 上半素数带的两层递归

本包保留同一个 m=0 原域辅助商 b_n=Gamma_n/Delta_n，只分析真实有限矩阵的局部算术。主稿为 [ACTUAL_UPPER_HALF_TWO_LAYER_RECURSION_ZH.md](ACTUAL_UPPER_HALF_TWO_LAYER_RECURSION_ZH.md)。本主稿已通过同目录 audit/ 中的独立审查。审定范围是以下局部递归，不包括尚未证明的全局分母上界。

## 结果与未证明部分

对每个固定 M,q，除固定坏素数和上半带端点的固定宽度外，定义每个 p mod M 剩余类的固定权多项式 W_c，其次数 J_c 给出

    L=max(0,2n−1−floor((p−1)/M)+J_c),  0<=L<=n.

当该类最高系数为单位时，原完整矩阵与内部块的负 Smith 层为

- 完整矩阵：−2 层 L² 个，−1 层 2L(n+1−L) 个
- 内部矩阵：−2 层 L² 个，−1 层 2L(n−L) 个

完整消元后，两个整余块模 p 返回同一原构造的 n−L 阶。因此真实商的赋值是

    v_P(b_n)=−2L+v_P det E_A−v_P det E_D.

这不是宣称真实分母必定等于 2L。若较小原 Gamma_(n−L) 为单位，才保证分母指数至少 2L；其他情况及更高阶余块赋值全部保留。零剩余类也被保留，且矩阵整不推出归一化后的商整。

本包不给完整分母的二次总量估计，不能推出原猜想或此辅助族的普遍失败。原矩阵显示分母 cutoff 之外的 Delta 分子素数仍需另算。

## 已有结果与本批范围

[已发表 arithmetic-integration](https://github.com/proffitteoy/Lobachevsky/blob/a213e4923a476f3ff0ffd3dced9fa65733d6f800/experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md) 命题 4.2 已给边界 Smith 保留界，命题 5.1 已给较窄素数条件下的内部首层 Hankel 分解。二者不重新声称为新结论。

本批给真实上半带中的同时完整/内部两层重数，以及带有明确模 p 限制的较小原阶返回。源的一重项用原有限部分和直接核对；有限 Laurent 形式只是局部极点模型，没有引入新周期或不收敛积分。

全局解析侧使用 [既有精确 Schur 率](../BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md) 的 C_*=4log2+16G_Cat/pi。其对这个原 Bézout 对象及显式有理证书的适用性见 [已审对照](../bezout-mellin-schur-20261003/PRIOR_SCHUR_RATE_COMPARISON_ZH.md)。所需完整 scalar 分母上界仍未证明。

## 可重现的有界核验

依赖 Python 3.12、SymPy 1.14.0。在本目录执行：

```sh
python check_upper_band.py
python check_upper_second_layer.py
python check_upper_remainder.py
python audit/independent_two_layer_check.py
```

固定例子为 M=8,q=(1,−2),n=3,4；M=8,q=(1,−1),n=3；M=12 与 M=10,q=(1,−2),n=3。只检查同一组 34 个素数：

1. 15,266 个原矩阵项的首层等式，以及两个原矩阵的实际模 p 秩
2. 完整跨块消元的两层 Smith 计数；没有逐个首层 Hankel 块独立提升
3. 模 p³ 做完整的两次 Schur 消元，除去对应 p 因子后，12,232 个整基余块项与单独重建的较小原阶模 p 一致

原构造三份代码的固定字节副本在 published/experiments/results/ 下，来源与哈希见 INPUT_PROVENANCE.json。原有算法的复用与本包的全参数代数论证、有限检查和独立审查应分开理解。

## 已有五例的 cutoff 外费用核算

existing-quotient-input-certificate.json 从已发表且独立重建的五例提取原 Gamma、Delta 的精确二次数域坐标，保留来源提交与输入文件哈希。运行 python check_existing_quotient_split.py，重新用 HNF 核算完整分母，再仅试除不超过原 cutoff 的素数。五例中 cutoff 外 Delta 分子均全部进入真实商分母，结果见 existing-quotient-prime-split.json；没有分解这些大余因子，也没有从五例外推全阶行为。

## 独立审查

[独立证明审查](audit/INDEPENDENT_TWO_LAYER_REVIEW.md)及自足的 independent_two_layer_check.py 不导入原构造或作者检查器实现。它从原二次分式重建六个有区分力的例子，分别处理分裂素理想与惰性素数；1,685 个 Laurent 极点模型项和 1,650 个余块坐标通过，同时核对全部 34 个记录例子的层计数。主稿量词、两次消元的单位条件与模 p 返回范围均已审查。
