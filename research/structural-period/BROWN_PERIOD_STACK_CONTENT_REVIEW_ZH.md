# 对整数 B 实际秩、stack 正内容界及 Schur 模型的独立审读

审读日期：2026-10-01。

目标文件：`BROWN_PERIOD_STACK_CONTENT_ZH.md`

核对 SHA256：`8e358f12f0ff04ab5e6eb87bb35269489d2b2451a05239380f05fd02bb152432`

结论：**通过。** 下述核查是针对实际原 B 和完整 stack 的代数核查；没有采用数值扫描推断一般结论。未发现需要改变主命题的错误。

## 1. 一般正 Smith 指数约束

设 \(S=[A;B]\) 的 row lattice 为 \(L_S\)。将 S 作 O-幺模 Smith 变换时，列变换也保持 \(O^N\)，所以
\[
 (L_S\cap O^N)\bmod\pi
\]
的维数确实为非正 Smith 指数的个数。因 B 整且 \(L_B\subset L_S\cap O^N\)，报告 (1.1) 正确。

当 det B 非零时，满格链
\[
 L_B\subset L_S\cap O^N\subset O^N
\]
给长度不等式
\(\sum\max(\lambda_i,0)\le v(\det B)\)。这控制正指数**总量**，与仅用模 p 秩控制**个数**没有混淆。把负指数限于 −2,−1 后的 (1.3) 符号也正确。

## 2. moving window 的算术范围

写 \(a=L-2\ge2\)。由
\[
 2a(J+D)<p\le2aJ+2(a+1)D,
 \quad J\ge(a+1)D/2
\]
得到：

- \(p>4(J+D)=t_{\max}\)
- \(m_{\min}=2(a+2)J\ge2aJ+2(a+1)D\ge p\)
- \(b_{\max}=2aJ+2(a+1)D<2p\)

后一严格不等式甚至不需要完整的大 shift 下界：将 p 替换为其下端即可得到足够强的界。报告中使用的大 shift 条件主要用于 \(m_{\min}\ge p\)。

也可不借旧稿而直接确认 \(p^2>2m_{\max}+2\)：令 \(X=J+D\ge3\)，则 \(p^2>4a^2X^2\)，而
\[
 2m_{\max}+2=4(a+2)X+4D+2\le4(a+3)X+2<4a^2X^2.
\]

由于 \(2n<p\)，中央二项式是单位。Lucas 非零强制 \(\lfloor m/p\rfloor=\lfloor b/p\rfloor\)，结合 \(m\ge p,b<2p\) 正好给出唯一层 1。故 b<p 的零块、b=p 的中央二项式单位边界，以及 (2.3) 都成立。

## 3. 显式 minor 与两侧秩夹逼

按权 \(w=i+aj\) 分组，行权 w 与列权 c−w 配对。对比另一较大行标签 v>w，其对应列权 c−v 与行 w 相加小于 c，所以指定块为零。块下三角方向与报告一致。

每个对角块的 j、l 参数分别为连续整数，故确实是中央二项式 Hankel，而非仅有相同单项大小。报告 (3.1) 公式归一正确。若块长 s，所选指数保证
\(n_0+2s-2\le2J+2D\)，因此公式所有 factorial 参数小于 p；不存在漏掉较大分母参数的问题。

精确上界也正确：定义高权集合 \(2w\ge c\)，低×低块为零，故 rank≤2H_D。因 c>2aD，高权满足
\(i>a(D-j)\ge2(D-j)\)，从而
\[
 H_D\le\sum_{k=0}^{\lfloor(D-1)/2\rfloor}(D-2k)
 =\lfloor(D+1)^2/4\rfloor.
\]

一致主项可以直接重算。用右上角 deficit z=\(w_{\max}-w\)，且 y<2、a≥2，有
\[
 \mu_D(w)=\frac{\min(z,D)}a+O_L(1)
 \quad(0\le z\le yD).
\]
因此下界 minor 总阶数的主项为
\[
 \frac1a\int_0^{yD}\min(z,yD-z)\,dz
 =\frac{y^2D^2}{4a},
\]
而 \(2H_D\) 主项相同。边界误差均为 \(O_L(D)\)，可对整个 y∈[0,2) 一致取值。

## 4. B 的 determinant 成本

若 det B 非零，B 为整数矩阵，模 p 的 nullity 恰好是其正 Smith 指数个数，所以每个至少贡献一层。报告没有将这一 **B 的成本下界** 误当成 stack 的正内容下界。

窗口的 p 长度为 2D，对 y 的方向反转不影响积分。PNT 加统一误差得到
\[
 D^3\int_0^2(1-y^2/(4a))dy
 =(2-2/(3a))D^3.
\]
系数、阶数以及从 Q 到 K 后应乘域次数 r 的说明均正确。条件 det B≠0 必须保留，报告已明确保留。

## 5. A 与 B 最高层重合

在已核实际 residue formula 下，非零 B entry 的 H 唯一为 1；B entry 为零时同一二项式因子使 A 的 residue 也为零。于是所有 entries 同时满足
\(p^2A\equiv\gamma_pB\)，没有把“支撑包含”误加强成比例式。

c₁≠0 及其固定坏 primes 的排除使 γ_p 为单位，因此负二层 rank 与 B mod p rank 完全相同。这的确解释了为何这个窗口的 B 首层单位 minor 不提供另一组独立于已有负二层的约束。

## 6. 同格 Schur 模型

令 \(C=p^2A\)。单位子块 \(C_{11}\) 的逆在 O 中。所用列矩阵 V 是 O-幺模，而且要作用于完整 stack；报告这样做了。

- \(C'\) 模 p 为零来自完整 reduction rank =ρ
- \(B'\) 模 p 为零来自 \(C\equiv\gamma_pB\) 与 γ_p 单位
- A 的左 pivot 可用 O-幺模行操作化成 \(p^{-2}I_\rho\)
- 消去 B 左块只需系数 \(p^2 B_1\in O\)，因此也是真正的 O-幺模行操作
- 右侧剩余块确为 \([p^{-1}A_1;pB_1]\)，而不是把两个块都当成 \([p^{-1}A_1;B_1]\)

在 p∤2M 的原数域处 p 不分歧，可以把 p 与局部 uniformizer 相差一个单位使用。这个条件是从 mod 𝔭 消失写成 p 整除所需的背景；原设置满足它。

继续剥离 −1 层时，B 的 p 因子也不会被允许的幺模操作除掉。因而报告最后要求实际下一 lift/Schur 数据，而不凭首层信息断言正内容消失或巨大，边界准确。

## 7. 与其它新结果的兼容性

本文 moving window 的 p 约在 \(2(L-2)J\) 量级。独立构造的大单位块阈值在大 shift 时约为 \(2LJ+2D\)，所以两者并无冲突：一个描述实际低层重合和 rank 缺陷，另一个在较高 primes 给出部分单位方向。

此外 D=1,J=0 的完整 Smith 障碍在本报告的大 shift 条件之外；它用于否定普遍 factorial-carry shortcut，不能当成本报告窗口内正内容的替代证明。

## 8. 最终状态版读回

已读回仅增加通过状态与本审读链接的最终源 `BROWN_PERIOD_STACK_CONTENT_ZH.md`，SHA256 `703faa62533cce15c0aa6ec82fab292e2e4c6d80d9a87bf30a79c9cac657a14d`。将首句精确反替为原“2026-10-01。新稿，待独立审读。”后，SHA256 恢复为 `8e358f12f0ff04ab5e6eb87bb35269489d2b2451a05239380f05fd02bb152432`。因此数学正文没有改动，原审定继续有效；本批数学冻结。
