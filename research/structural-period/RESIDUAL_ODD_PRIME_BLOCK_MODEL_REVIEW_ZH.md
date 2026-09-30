# 原 Catalan residual 奇素数首层及干净第二层：独立审定

同一 Catalan residual：[奇素数Gram模型](RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md)、[精确退化因子](RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_ZH.md)、[无限边缘unit子族](RESIDUAL_ODD_EDGE_UNIT_ZH.md)。一般Q(1)、高层Smith及二次规模奇部收益仍未证明。

2026-09-30。全文 §§0–7 数学通过。精确归约仍以原 qR 为对象；最终有限域 Gram determinant 的一般 unit 性没有证明。本审定不增加任何 B² 奇素数预算收益。

## 1. 同一 residual 与 Krawtchouk 恒等式

先补齐从 T_{i+j} 到 T_{i+1} 的步骤。递推 T_m+T_{m+1}=1/(2m+1)² 给出 T_{i+j}=(-1)^{j-1}T_{i+1} 加上有限有理项。对其中每个 1/(2(i+l)+1)²，1≤l<j≤S≤B，乘 Π_i/(2(i+j)+1) 后成为 degree 2B−3 的多项式。因行差分阶 N+a≥2B，交错二项和将其精确杀掉。因此

qR_{a,j}=(-1)^{j-1}Σ_i binom(N+a,i) Π_i f_i/(2(i+j)+1)，

这里 f_i=(-1)^i qT_{i+1} 正是正文对象，不是另一个近似序列。

由生成式直接计算

Σ_j K_j(i)(1-z)^j(1+z)^{U-j}=2^U z^i，

可见所定义取值矩阵确满足 V²=2^U I；它不需要 U<p。用同一 Cauchy–Binet 与 Krawtchouk 基变换，逐行阶乘全部消去后为 2^{SU}F_S²det C_f，列符号积为 (-1)^{S(S−1)/2}，故 (1.2) 精确。奇 p>S 时外因子为单位，principal compression 的界限也正确。

## 2. 首层及 transition rank

最高原奇分母为2U+1<5p，且 p²>7B；乘 p² 后常数 a 消失，只有奇倍数 p、3p 能保留。其交错符号分别为 (-1)^h、−(-1)^h，系数1、1/9，因此 (1.3) 及两个截断投影正确。

Π_i 的 residue 零集是 h−B 至 h−1。因为 B<p，每个相关原因子至多含一次 p；在该零集上 Π 至少有 p²，Cauchy 分母至多抵消一次，所以这些项在 p² 尺度消失。其余 residues 用 Lucas 直接分组；尾 prefix 的下标只取2t或2t+1，得到 (2.1)。常数核对为 C₁⁺=17/9、C₂⁻=26/9、C₂⁺=1+2·8/9+(8/9+1/25)=278/75。最后一项即使没有实际 support，代数定义亦一致。

transition 的有效节点从 h 起连续排列。首次出现后，选相应行列得到 binom(h+u,h+v) 的下三角块，主对角1；Cauchy 右因子及节点权为单位，所以 rank 恰 K_*。已知完整 entries 至少 p^{-2}，该首层 rank 只推出 determinant ≥−S−K_*；不能重复计作新收益。

## 3. clean 窗、carry 和实际遗漏项

U=2B+S−1。要求 (3p−1)/2>U+S 恰为 p>(4B+4S−1)/3，逐列排除了 i=(3p−1)/2−j。较宽窗确不能丢掉这些 Cauchy-pole 项。

其它 Cauchy-pole i=h−j 在第一次 pole 之前，tail p-整，而 Π/(Cauchy) 至少含p；在 p 尺度消失。零集内无 Cauchy-pole 的项至少 p-整，也消失。余下实际节点只有 i=h+t，0≤t≤n=p−B−1；因为 b+a<h，binom(p+b+a,h+t) 恰有一次 carry，不存在可忽略的第二 block 节点。

将分子阶乘除掉唯一 p 并反射剩余阶乘，得到

binom(p+b+a,h+t)/p ≡ (-1)^{t+γ-a-1}(b+a)!(t+γ-a-1)!/(t+h)!。

另一方面，Π/(Cauchy)=2^{2B−1}[(t+B)!/t!]²/(t+j)，且 Wilson 给 (t+B)!²=1/(n−t)!²。这核准 (5.2)–(5.4)，包括所有符号。省去的总体因子由 q、2、(b+a)! 及行列符号组成，确为 p 单位。

## 4. Gram 等价及 factorial 范围

提取共同 (t+γ−S)! 后，行多项式次数 S−1−a，首项1，形成完整 degree<S 基。列乘共同 (t+1)_S 后的基变换 determinant 为 ±F_S，当前 p>S，合法可逆。所得权 w₀ 用 Wilson 反射后恰为

w₀(t)=(-1)^{h+1}/n! · binom(n,t)(t+S+1)_α(n−t+1)_d。

所以 (6.2) 是真实 mod p unit 等价，而非仅实数相似性。

clean 窗给 γ≥2S、d≥1，n=h−d<h，α+d=n+1−2S≥0。t+h≤p−1−d<p；t+γ−a−1≥γ−S≥S 且最高小于p；t+S、b+a、t+j、n 也均小于p。两个上升阶乘的每个因子在1至p−1之间。因此全部节点权是 p 单位，所有清除的阶乘和 F_S 都是单位。唯一 carry 已明确提取，未被后面的单位化隐藏。

权比 (7.1) 的两个 (n−t) 因子、分母 h−t 均正确。完整乘法矩阵可逆不能推出前 S 阶 compression 可逆，实正性也不能推出 mod p 非零，正文的最终开放范围准确。

数学审读版本 SHA256：2d18d4b69688c0c4753837f588b4812bed6dd51034a1b472aa00cfaa404bfe81。排版修正：(5.4) 分母的逗号应改成乘法间隔；不改变公式含义。

最终读回：正文仅更新审定状态/链接；BLOCK 另补同对象 tail-shift 差分步骤并修 (5.4) 乘法间隔，数学结论未变。最终正文 SHA256：e89b5b800d1b5cc95231537c278d485f0fc68b68e8c5f7ade5e25c358782e303。全文审定通过并冻结。
