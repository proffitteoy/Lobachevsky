# ENDPOINT_HOMOTOPY_FERMAT 独立审读

2026-10-01。审读正文 SHA256：
`b6f99cdab613cdbec4d1a58b7fa6fd97d6147bca2c625d6aac4cbfbd81f4e8d2`。
结论：§§0–7 在显示的好素数及参数范围内通过。结果针对完整原 primitive germ 的 endpoint homotopy，不是原 raw A_n 自身的完整局部赋值或非Wieferich素数分布。

## 1. period 与 log 的同一归一化

令 N=Li₂(z)−Li₂(z⁻¹)。逐式微分得

z∂_zN=−log[(1−z)(1−z⁻¹)]=−log u，
z∂_zu=−Y， z∂_zY=X。

因 A=−Y²，J₀=N/Y 满足 J₀′=−(logu+XJ₀)/A；ν′/ν=X/A。因此

[ν(J₀−P(X)logu)]′=−ν[Q(X)logu/A+P(X)/u]，
Q=1+XP−AP′_X。

νJ₀ 的常数自由度确为加性常数，其两端差不依赖所选 period 初值。这里需要在局部盘使用一致 log；好未分歧 p 处使用 Iwasawa log，有 log(u_a)∈pO。源稿未把实数 period 初值等同于某个 p-adic 数。

## 2. Flat 的精度及 p=5 边界

源稿用 Q(X_a)=Q′_X(X_a)=0 得

P(X_a)=0，P′_X(X_a)=1/A_a，P″_X(X_a)=3X_a/A_a²。

所以 P 的前两个非零局部 Taylor 系数 p 整。ν/u 与 ν/A 的 Taylor 系数也 p 整：u_a、A_a为单位，而平方根二项式的分母只有2的幂。三次以后 P 的系数仅付 e≤1 层。

积分后 P 的 tail 第 N 次项（N≥4）至少有赋值 N−e−v_p(N)。对 p≥5 其最小值为3；N=5、p=5、e=1 恰给3，不可误估为4。二次 P 项贡献至少 p³，线性 P 项给显示的 ν_a h²/(2A_a u_a)。

Q 的零阶至少2n。若 e=0，常 log 项多带一层 p，非恒定 log 的第 l 项只付 v_p(l)，积分只再付 v_p(2n+l+1)，最低总次数已足够。若 e=1，则 2n≥p，零阶增长远大于这两个对数损失。故所有 log 项至少在 p³。

还可不依赖单独二阶 Taylor 计算作交叉核验：置 t=u−u_a，a=ν/A、b=1/u，由 (νP)′=a(Q−1) 与 P(u_a)=0，

[ν(J₀−Plogu)]′=b(t)∫₀ᵗa(s)ds−a(t)Q(t)log(u_a+t)−b(t)∫₀ᵗa(s)Q(s)ds。

第一项积分的首项正是 a(0)b(0)t²/2。Q 双积分从次数至少4起，最多付原一层 p 及两个积分指标的 p 分母；p=5、总次数5仍最多损失两层，留 p³。两种证明一致，Flat 通过。

## 3. 完整 Atilde 系数界不是节点值界

对照已审 `PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md` §2 与其 REVIEW §3 的完整 paired 公式，一般变量 X 上有

Atilde_n(X)=−Σ_(j<m)μ_j(X)+(2−H_m)P_n(X)+∫₀¹ℬ_m(P_n)(X,v)dv。

这是多项式恒等式；只在最后指定节点时才用 P_n(X_a)=0。因此可以对整个 germ 作 Taylor，而非从单点估值反推导数估值。

- μ_j 的系数来自整 multinomial 乘 a!b!/(a+b+2)!；因 a+b+2≤2m<p²，Legendre floor 差最多损失两层 p
- H_m 只损失一层，P_n 的整格只损失 e≤1 层
- ℬ_m 是整线性算子，Chebyshev 转基、Laurent 反对称整除、v(1−v) 精确整除均不增加 p 分母；v 次数≤2m−1，积分仅再付一层

故 Atilde 的全部 X 系数≥−2。X=2−u 的整代换及单位平方根 ν 的局部展开保持此界。

若 h=pt，则 G=νAtilde 的 k≥2 Taylor 项为 p 整，乘 p 后模 p 全消，而线性项为 t p²G′(u_a)。Flat 的变化更高阶，所以相同式合法用于完整 νJ_n。Taylor 证明没有把 Q′高阶零与 Atilde 导数混为一谈。

## 4. domain variation 的符号与全部因子

实际未归一化面积积分的运动边界含一条射线和一条弦。固定原 Fn 后，本原角的射线上 Fn=r^(2m)Q_n(X_a)=0，所以射线通量严格为0。

沿弦 t(v)=(1−(1−c)v,σv)，速度为 v(−σ,c)，正向切向为(c−1,σ)。det(速度,切向)=−(1−c)v，而 1−r²=2(1−c)v(1−v)。因此角导数为

−(1/2)∫₀¹Fn(chord)/(1−v)dv。

νJ 等于面积积分除固定 σ_base，且 du/dθ=2σ，所以导数系数为 −1/(4σσ_base)=−ν/A。原 P=Q=0 使 FullLog 的同点导数为0，故同式也给 G′。

Fn 在两端的 Hermite 零阶保证截断边界极限合法。没有从一个未知 period 数值关系推出参数微分关系。

## 5. M=4 常数及全窗口

Fn=(2xy)^(2n)/b_n，b_n=(2n)!/(4^n(n!)²)。在 x=1−v、y=v，

∫Fn/(1−v)=4^(2n)(n!)²(2n−1)!/(4n)!。

乘 −ν/A=−1/4，恢复正文 M4D。对 p≥5、ceil(3p/4)≤n≤p−1，Legendre 各项为 0、1、3，故该导数赋值恰−2；所有 factorial 参数小于 p²。

h=2^p−2=2p q_p(2)。Taylor 后 C_(p,n) 的额外因子2是单位，故显示系数恰为单位。完整 Δ 的赋值≥−1；pΔ模p非零恰等价 Δ 赋值−1，若零则 Δ 整。

## 6. M=3 常数及全窗口

同一 H₃ 在原弦为 (3√3/2)v(1−v)(1−2v)。令 I 为文中剩余积分，以 v↔1−v 对称化再用 t=1−2v，得到

I=4^(−2n)B(n+1/2,2n)
 =(2n)!(2n−1)!(3n)!/[n!(6n)!]。

与 (27/4)^n/b_n 及 −ν/A=−1/3 相乘，恢复正文 M3D。对 p≥11、ceil(5p/6)≤n≤p−1，四个 factorial 的 p 次数依次为0、1、2、5，净值−2。p∤3，故再乘 h=3p q_p(3) 后的显示系数为单位。Δ 的单层判据与 M4 相同。

## 7. 分布边界与文献核查

已实际读取 Graves–Weiss, arXiv:2503.19144v1 的 Introduction 及 Theorems 1–3：
https://arxiv.org/html/2503.19144v1
其 Introduction 明确区分尚未解决的无条件无限性与 Silverman 的 abc 条件性增长结论；所述推广定理也显式带 abc 假设。本审读不把这些条件性结果用于本稿任何同余或密度推论。Silverman 出版社全文入口本次返回403，未将其冒称为本次已读全文。

全文数学不需改动。原 raw 第一copy仍含其它 weight/coefficient/Frobenius 校正；本稿没有证明其与当前 endpoint homotopy 的合成不消去。因此这里的精确 Wieferich 判据不能直接转成原辅助数的密度障碍或一般构造的否定结论。

## 8. 最终读回与 canonical germ 澄清

最终源 SHA256：`b2b3320d85ff047a74b6d3cf29835a27d8714f22be3de6097bd36ab44206f5b0`。改动只有首段审定状态/链接及 §7 的一段 germ 澄清。将这两处恢复后，hash 精确回到初审的 `b6f99cdab613cdbec4d1a58b7fa6fd97d6147bca2c625d6aac4cbfbd81f4e8d2`。

新增句正确区分有限域端点值与指定完整 paired u-germ：一个值可写为 Frobenius 像，并不强制这个固定 germ 的参数导数为零。正文 M4D/M3D 的单位首层恰说明其 p²νAtilde 导数非零；没有把离开节点可任意修改的代表与本 germ 混同。

其余数学逐字未变。最终读回通过，正文和本 review 冻结。
