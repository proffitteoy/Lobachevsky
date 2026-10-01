# 周期向量泛函及单关系返回引理独立数学审读

2026-10-01。结论：下列哈希绑定的修订稿在其明确声明范围内通过。全部整数简单极点上的非局部周期 translation 修复、含完整 polynomial correction 的全素数 pole-multiplication 恒等式、单关系下的常数返回及 coefficient-wise 赋值引理成立。分母证书有效。两处过宽的范围措辞已修正，当前无剩余数学阻塞。

这些结论建立精确代数恒等式和一个可用于后续估计的返回接口；没有建立正测度、非零增长行列式、指定实衰减或全地方净负预算。原 fixed-M Lobachevsky 猜想仍未证明。

## 1 审读版本和实现复核

本审读绑定以下文件及 SHA256：

- `PERIODIC_VECTOR_FUNCTIONAL_AND_RETURN_LEMMA_ZH.md`：`e3b69f46dd333a53b483f8ef24e7aaa319b8f9e9dd065e20ed0d5231ab644d56`
- `PROVENANCE.json`：`bfc9be93a5b914903cea3bebfd0c122f813c8c7c9d638927f1de1041b5703112`
- `check_periodic_functional_exact.py`：`90fa3fb4fd1d439ba37c469c93627210ca27a7c1e8fee1143a677692e331262b`
- `exact-checks.json`：`8ac92f21333a12c22856e40e3d7738380d519b89a31200c17e437a49e3c4696a`

修订前报告的 SHA256 为 `f3420844acadc19d3f65b0ffdf2306999ad63a8e71adf9257962908147528d24`；provenance 保留了这个版本及范围修订说明。本审读的通过结论针对上述修订后版本。

已检查原创脚本源码，再独立复跑。2,382项一般实现断言全部通过：translation-tail 285项、prime-tail 1,140项、标签关系612项、polynomial translation 135项、完整 translation 15项、完整 prime identity 60项、分母135项。另有第8节 M=12 的 Q(√3) 两个有理坐标及标签抵消检查通过。标准输出解析后与保存的 JSON 完全一致。

PROVENANCE 所列两个冻结输入和三个输出的字节数、SHA256均匹配。脚本只使用 Python 标准库；没有执行任何上游代码。有限断言是实现核验，全参数结论依据以下数学审读，不能由2,382项断言本身外推。

## 2 固定系数域及泛函定义域

先清 q 的固定有理分母不会改变原齐次零关系。整数 q 对应的 U_q(k) 确实属于 O_K：令 t=ζ+ζ⁻¹，则

    S_k=(ζ^k−ζ⁻ᵏ)/(ζ−ζ⁻¹)，
    S_0=0，S_1=1，S_(k+1)=tS_k−S_(k−1)。

故 S_k 为 t 的整数多项式，负指标由 S_(-k)=−S_k 处理；把 k 换成 ak 并对整数 q 求和即得所需整性。没有把原有理方向改成任意 K 系数独立性问题。

有理函数定义域为 K[x] 与有限多个整数简单极点 principal parts 的直和。分解唯一，故 polynomial quotient、residues 和 aug 均定义明确。S_s（s∈Z）及 M_p 保持这一空间；高阶极点不在当前证明范围内。行列式的乘法发生在取泛函值后的多项式环中，不需要把定义域误当成对有理函数乘法封闭的代数。

H_(0,c)=H_(-1,c)=0 的约定正确。对 r<0，H 的求和严格跳过0，且仍有

    H_(r,c)−H_(r−1,c)=c(r)/r²  （r≠0）。

奇 c 的 H_(-m,c)=H_(m−1,c) 也由换元 k↦−k 直接成立。正文没有用 c(0)/0²，也没有对一般 c 强加奇性反射。

## 3 Bernoulli扩张和完整translation

由 Bernoulli 生成函数逐项求和可得

    Σ_(j≥0) μ_j(c)t^j/j!
    =Σ_(h=1)^M c(h)e^(ht)/(1−e^(Mt))+mean(c)/t。

这里 h=M 代表余类0；被消去的 Laurent 主部恰为 −mean(c)/t。因而(3.1)和(3.2)相符，常数矩 μ₀(c)没有被漏掉。此生成函数描述局部解析 germ，不把发散的几何级数当成真实积分。

对于 e_r=(x−r)⁻¹，S_1e_r=e_(r−1)。当 r≠0 时，pole-value 差为 −c(r)/r²；当 r=0 时，H_(-1,c)−H_(0,c)=0。因此(4.3)对正、负、零极点均成立。一般整数平移的(4.4)保留跨零边界，亦无缺项。

投影导数 D_c 的符号正确，因为 e_r′(0)=−1/r²。余类0通道必须先删去 a₀/x 再在0求导；正文的 r≠0 规定恰完成此正则化。Π_h S_s=S_s Π_(h+s) 的指标方向也正确。

这是一种依赖完整 pole/residue 数据的非局部操作，不能被解释为原点固定有限普通 jet。其 M 个周期通道不与旧有限-jet no-go 冲突；“有限”也不表示全部输入数据或 pole 数被压缩成固定长度。

polynomial translation 的生成函数恒等式给出

    Λ_c(P(x+1))
    =Λ_(T_(-1)c)(P)−c(0)P(1)+mean(c)∫₀¹P(t)dt。

因此(4.5)、(4.6)的 c(0) 与 mean correction 均不可省略，现稿均已保留。所有 correction 位于 K，原 period coefficient 仍为 −aug(R)X_c；无需引入或假设 shifted period 为零。

## 4 全素数near及far恒等式

P_p c(k)=c(pk) 在 p∤M 时为坐标置换，在 p|M 时为条目0或1的映射；不需要逆映射。T_sP_p=P_pT_(ps)、P_pP_l=P_(pl) 逐坐标成立，且这些是固定标签空间上的算子，不是实际 period 值的 Galois 作用。

M_pR(x)=p⁻¹R(x/p) 把 e_r 送到 e_(pr)，保持 residue 与 aug；polynomial coefficient x^j 乘 p^(-j-1)。对于 r<0，pr<k≤−1 中可被p整除的项恰为 k=pℓ、r<ℓ≤−1。故(5.2)在负指标、r=−1和r=0处同样精确，并非只验证正尾和。

完整(5.4)的 period 项为

    −p⁻²aug(R)X_(P_pc)
    −aug(R)[X_c−p⁻²X_(P_pc)]
    =−aug(R)X_c。

多项式部分由 E_(p,c)(P) 精确补回，有限尾部由 Σa_r C_(p,c)(r) 精确补回。因此 near、far和quotient全部保留时，恒等式对每个素数成立，包括 p|M。

C_(p,c)(r) 是有限和，确在 K 中；Z_(p,c) 是 formal 标签，其真实值为 p∤k 的无穷尾和。后者的代数性和 p-adic 赋值不能由有限和的性质推出。此处仅构造了明示的 pole-multiplication 恒等式，没有取得原 Fauzan Tate-algebra distribution 或其局部整性估计。

σ_p(X_h)=Σ_(pj≡h)X_j 的方向正确，给 σ_p(X_c)=X_(P_pc)。所有标签始终在 M 个变量中，坏素数无需扩大 conductor。固定标签数本身不控制随输入变化的 coefficient denominators。

## 5 关系ideal与单关系返回

σ_p 在 A/(X_c) 上下降的准确条件是 σ_p((X_c))⊂(X_c)。由于 X_c 为非零一次齐次式，此条件等价于 P_pc∈Kc。坏素数时 P_pc可能为0，因而不得在这种情形强加±1；正文的±1结论仅用于可逆的 coprime 算子，范围正确。

原 primitive directions 到周期向量的映射由有限 Fourier 独立性单射，因此对 p∤M 回到有理 q 坐标后确实恢复 P_pq∈Qq。最小稳定线性生成 ideal 由全部指定 prime 算子的 monoid orbit 张成，包含空乘积对应的原 c。这一构造不能把原一个数值零关系扩成全部 orbit 值为零。

第7节返回引理本体成立。若完整 polynomial F=f(X_c)，则仅 ev(X_c)=0 就给

    ev(F)=f(0)=F(0,…,0)∈K。

将全部 formal variables 置零在这里是常数项提取算法，不是对其它真实 periods 的假设。若全部标准 X_h-coefficients 的赋值均至少 L_𝔭，则常数 coefficient 也至少 L_𝔭。该证明不需要 c 的整基扩张、不需要 Fourier 逆矩阵，不对超越数定义有限处赋值。

修订后补充的充分条件 F∈K+(X_c) 同样成立：F=a+X_cG 时，原关系给 ev(F)=a，且 a=F(0)。同一个 coefficient-wise 下界立即传给 a。K[X_c]返回因此只是充分条件，不是必要条件。

构造若含除法，最终 polynomial 身份和实际 coefficient denominators 必须先独立证明。给未知 period 分母的 rational expression 取“常数项”不能自动使用本引理。得到 K 中的 a 以后可以对 a 取共轭或范数；但 a 的其它共轭大小仍须另估，原 Ξ_c=0 不可共轭成其它 period 坐标为零。

## 6 两处范围修订已通过

初稿将“最终仍含 X_w、w不在Kc中”直接列为不能返回 K 的失败模式，按字面过宽。反例

    F=1+X_cX_w

虽不属于 K[X_c]，原单关系仍已给 F=1。修订稿已加入 K+(X_c) 条件及这个反例，并将失败模式限于模(X_c)化简后仍有未被已证关系处理的非恒定标签。它也不声称刻画所有额外数值关系可能提供的返回方式。

初稿第8节由其它 period 非零直接写成“不能单独作代数数”，可能混淆非零与非代数。修订稿现明确：仅由这些条件不能把 near、far各自当作已证明的代数数；非零本身不意味着非代数。该修改正确保留了实际 affine relation 仍未排除的范围。

## 7 M12返回和分母证书

M=12、q=(1,−2) 的周期表、P₅q=(−2,1) 及正弦归一化一致。独立精确计算给

    H_(5,c)=−284/225+15√3/16，
    H_(1,P₅c)=−1，
    C_(5,c)(1)=−11/9+15√3/16。

near 与 far 的 q 坐标系数分别为 (2/25,−1/25) 和 (−27/25,51/25)，相加为 (−1,2)=−q。常数部分也满足 −1/25−11/9=−284/225。因此(8.1)确实只留下原 X_c。

在原假设 x−2y=0 下，Ξ_(P₅q)=−3y≠0，只用 y>0 即可得到；没有共轭未知零关系。这是条件下的恒等式检查，不证明原零关系存在，也不证明各中间块非代数。

对于第9节，|r|≤N 的定向有限和分母均由 L_N² 清除。Bernoulli recurrence 的归纳确给 (j+1)!B_j∈Z；展开 μ_j 后，j+1 的分母由 L_(d+1) 清除，全部 B_k（k≤d+1）的分母由 (d+2)! 清除，另保留明确的 M 因子。因此

    D_poly(M,d)=M L_(d+1)(d+2)!

是有效的充分证书，连同 d_R、d_c 给(9.2)的完整 coefficient-wise clearing。X_c 的系数同样由 d_Rd_c 清除，没有遗漏 period coefficient 的分母。

共同 clearing C_R 对 h×h determinant 的成本为 C_R^h；放大 M_p 的 polynomial coefficients 另需安全因子 p^(d+1)，pole 界变成 pN。正文均已记账，也未把 factorial成本、坏素数 M成本或 h次方成本当成固定常数。此证书只给安全清分母，不给正内容收益或有用的净预算。

## 8 准确结论和未完成事项

本稿完成了以下限定任务：

1. 在明确的整数简单极点定义域中，以有限周期非局部通道修复完整 translation，保留 polynomial、零极点及跨零边界
2. 对所有素数建立含 near、far和polynomial correction 的精确标签恒等式
3. 证明仅原一个零关系下的 formal 常数返回与 coefficient-wise 赋值传递，无需 invariant scalar quotient
4. 给出显式充分分母证书及一个精确 M=12 返回检查

尚未建立任何有用 auxiliary family 的非零常数项、适当实衰减、其它嵌入的完整界或全部有限处净负预算。本文选择的 Bernoulli扩张不继承原 compact moment 正性，也不继承 Fauzan 的正权、local root-count 或数值常数。既有 Bezout正化、向量状态、orbit-product和split-prime路线的不同权限与费用仍须分别处理。

本审读未修改被冻结的报告、脚本、结果或来源文件，未远程写入，未安装、构建或运行第三方项目。原猜想未证明。
