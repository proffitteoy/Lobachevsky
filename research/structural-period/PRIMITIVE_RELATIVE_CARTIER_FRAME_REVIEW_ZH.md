# RELATIVE_CARTIER_FRAME 的独立数学审定

审定日期：2026-09-30。结论：**通过**。未发现需要修改正文的数学错误。审定范围仅为原 forcing 在特征 `p` 下 Cartier 像的固定维表示空间，不包括混合特征运输或 relative endpoint lift。

## 1. 审定对象与依赖版本

审定对象：`PRIMITIVE_RELATIVE_CARTIER_FRAME_ZH.md`

SHA-256：`1e24c9cbed3f0bc283c984c99255226447003537746a3867095e1c61c17a035b`

已对照的冻结 forcing 来源：`PRIMITIVE_RELATIVE_EVEN_ZH.md` §4，特别是式 (4.3)–(4.5)

SHA-256：`fa9e41ff155a9b0458939d3c8d94e5d3b46185df04125ca50e4839bfefd2fb15`

独立复算了根式消去、有限和无穷远 pole、Cartier 局部缩减、系数 Frobenius twist 和维数；没有把测试实例当作全参数证明。

## 2. 振幅的 degree 与 pole 账本

沿用 `R=2r`、`d=2r+1`、偶数 `0≤s≤2r`。由圈降度的最高项，奇多项式 `Q_k` 可取

\[
 \deg Q_k\le d+2k\le4r+1.
\]

其实际系数在 `n` 的奇异步能否约化是另一个格问题，正文已明确设置前提；degree 界本身并不解决这个问题。

### 2.1 多项式 H

`W` 为偶多项式，degree `2d`。写 `W(X)=Σ_(h=0)^d w_hX^(2h)`，则

\[
 H(v)=\sum_{h=0}^d2^{2h}w_hx(v)^{2h}q(v)^{d-h}.
\]

每项都是多项式，degree 至多 `2h+2(d−h)=2d`。因此 `H∈K[v]`、`deg H≤2d`，不需要选择平方根。

### 2.2 第一振幅项的 q-pole

`fQ_k` 为奇多项式，degree 至多 `6r+1`。其一个单项式 `a_uX^u` 在振幅中变成

\[
 a_u2^u x^u q^{(s-1-u)/2}\frac{vq'}{1-q}.
\]

指数为整数；`u≤6r+1` 给出 `q` 的 pole 阶至多

\[
 (u+1-s)/2\le3r+1-s/2.
\]

在 `q=0` 处，`1−q=1`，不会增加 pole。其余可能的有限 pole 来自

\[
 1-q=2b_\theta v(1-v),
\]

故仅在 `0,1` 各至多一阶。原式中的 `v` 等因子确实能进一步消去部分 pole，但保守地保留二者不会影响正确性。

### 2.3 第二振幅项的 q-pole

`WX^(2k)` 为偶多项式，degree 至多 `2d+2k`。令其中单项式为 `a_hX^(2h)`，`h≤d+k`，则第 `j` 项在 `v` 上为常系数乘

\[
 x^{2h}q^{s/2+j-1-h}.
\]

其 q-pole 阶至多

\[
 h-s/2-j+1\le d+k-s/2\le3r+1-s/2.
\]

这里取 `j≥1`、`k≤r`。分母 `dn+s/2+j` 与 `v` 无关，因此不影响几何 pole，却可能影响实际 p-adic 整格；正文对此没有遗漏。

### 2.4 无穷远

可以不借用带根式的 `X(v)`，直接计算上面两类已消去根式的单项式。

第一类在∞的增长次数至多

\[
 u+(s-1-u)+\deg_\infty\frac{vq'}{1-q}=s-1,
\]

因为最后一个有理因子的分子分母 degree 都为2。第二类至多

\[
 2h+(s+2j-2-2h)=s+2j-2\le s+2d-2.
\]

计入 `dv` 自身在∞的二阶 pole，得到统一界

\[
 \operatorname{pole}_\infty(c_kdv)\le s+2d.
\]

故正文式 (1.3) 的完整 pole 账本成立。

## 3. Cartier pole 缩减

在局部参数 `u` 中写 `ω=Σ_j a_ju^jdu`。只有 `j=ep−1` 的项留下，输出局部指数 `e−1`。若输入 pole 阶至多 `m≥1`，那么 `j≥−m`，输出 pole 阶至多

\[
 1+\left\lfloor\frac{m-1}{p}\right\rfloor
 =\left\lceil\frac mp\right\rceil.
\]

输入若 regular，则被读取的指数至少为 `p−1`，输出也 regular，所以不会产生新的 pole。这里有限点和∞均适用；点和局部参数都应取其相对 Frobenius twist，正文有明确说明。

令 `n=ap+b`、`0≤b<p`。`H^b` 不增加有限 pole。在假设 `p>3r+1+s` 下，有 `p>3r+1−s/2` 及 `p>s`，故四个允许的有限 pole 经 Cartier 后均至多为简单 pole。

无穷远输入界为

\[
 2db+s+2d\le2dp+s.
\]

于是输出界

\[
 \left\lceil\frac{2dp+s}{p}\right\rceil\le2d+1.
\]

`s=0` 时可得更好界 `2d`，但正文使用统一上界 `2d+1` 完全合法。

## 4. 2d+4 维 frame

在好素数下，`q^[p]` 次数为2、平方自由，且与 `V(V−1)` 互素。任一有理微分若仅在这四个几何有限点有简单 pole，可唯一作部分分式

\[
 \left(P(V)+\frac{a_0}{V}+\frac{a_1}{V-1}
 +\frac{a_2+a_3V}{q^{[p]}(V)}\right)dV.
\]

后面三个有理部分在∞至多一阶 pole。`P(V)dV` 在∞ pole≤`2d+1` 等价于 `deg P≤2d−1`，即最多 `2d` 个多项式坐标。因此总维数为

\[
 2d+2+2=2d+4.
\]

作为允许全部这类 pole 的 ambient 空间，其维数在上述好约化条件下恰为 `2d+4`；真实 forcing 的 Cartier 像可能是更小子空间，所以正文写“至多”准确。`q` 不分裂时，分子 `a_2+a_3V` 同样给出原剩余域上的两个坐标，不需扩域或选择某个根。

若不抽出 `H^[p]^a`，而 `0≤a≤A`，可进一步明确取∞ pole≤`2d(A+1)+1`，从而完整像共同落在至多

\[
 2d(A+1)+4
\]

维的空间。这只是对正文“有界 a”表述的显式量化，不是必需的修订。

## 5. 相对 Cartier 的系数规范

正文定义

\[
 \omega=\sum_{i=0}^{p-1}r_i(v^p)v^i\,dv,
 \quad\mathcal K_p(\omega)=r_{p-1}(V)dV
\]

是剩余域 `k` 上线性的规范。target 坐标 `V` 经相对 Frobenius 拉回到 `v^p`，常数经恒等映射拉回。故若 `g(v)=Σ a_jv^j`，则

\[
 g(v)^p=\sum a_j^p v^{pj}=g^{[p]}(v^p)
\]

并且

\[
 \mathcal K_p(g^p\omega)=g^{[p]}(V)\mathcal K_p(\omega).
\]

所以正文的

\[
 \mathcal K_p(H^n c_kdv)
 =H^{[p]}(V)^a\mathcal K_p(H^bc_kdv)
\]

正确。特别地，振幅系数在抽取时没有被擅自开 p 次根；`q` 的两个 pole 则被送到 `q^[p] (V)=0`。

例如 `K_p(a v^(p−1)dv)=a dV`；若改用识别 target 后的 absolute Cartier，系数才写成 `a^(1/p)`。正文分别说明两种规范，未混用其系数作用。

## 6. 好素数与算术边界

`q` 的首项系数为 `2b_θ`，判别式为 `−4sin²θ`，且 `q(0)=q(1)=1`。因此正文给出的固定坏素数排除足以保持本文使用的几何条件；此外必须沿用原 `f`、常数分母等坏素数排除。

以下边界均须保留，正文已有正确警示：

1. 所用 `n` 的完整振幅系数必须先在真实整格中可约化；`Q_k` 和 `dn+s/2+j` 的奇异因子不能由 pole 缩减删除
2. 固定维 frame 不保证矩阵满秩、目标配对非零或 nonkernel 密度
3. 固定维 frame 不保证计算复杂度独立于 `p`，也不消除移动有限和
4. `K_p(dF)=0` 不确定 relative 端点差；加入 `G(v)^p` 保持微分却可能改变端点值。因此需要原特征零/p-adic lift 指定 primitive 和边界数据
5. 圈一维 ε 共振的 Smith 正规形没有自行构造这一混合特征 relative lift
6. 差分消去 period 常项后，恢复原完整余项必须保留该常项和初值
7. 本结论不产生 raw p-adic 单位性、一般非零密度或最终 B²/线性范数净收益

## 7. 审定结论

对指定 hash 的正文，全部所声称的固定维 Cartier 像结论成立。特别是 `3r+1−s/2`、`s+2d`、`ceil(m/p)` 和 `2d+4` 四个关键界经独立复算一致；相对 Frobenius twist 的系数和 pole 规范也一致。

建议按当前数学内容冻结。可在不改变结论的情况下补入 §4 的有界 `a` 显式维数，但非通过审定所必需。不能把本次通过审定的范围升级为 mixed-characteristic relative endpoint lift 已完成。

## 8. 状态版精确差分读回

2026-10-01，已完成终版差分核验。最终源 hash 为 `0bb5e3f91d1a926b6e1fba9c206d00337fa0807ce5634ccdc3379bcf660b0f94`。把首段“全文通过独立逐式审定，见 …”这一句精确替换回“初审状态句”后，重新计算 SHA256 恰得本审稿的原审读源 `1e24c9cbed3f0bc283c984c99255226447003537746a3867095e1c61c17a035b`。因此已验证此次只有状态/链接一句变化，数学正文逐字不变，源审成对冻结。本读回不冒称重复执行了前审者的全部独立推导。
