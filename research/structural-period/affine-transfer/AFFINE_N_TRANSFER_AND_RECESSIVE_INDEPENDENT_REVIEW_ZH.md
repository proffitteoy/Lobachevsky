# 同一 Rodrigues 族 n 连接与 recessive 判据：独立数学复核

2026-10-01。结论：**通过，限于冻结稿明确的形式连接、精确几何解与条件性渐近判据。** 未发现推翻后向一次、单链幂零、前向恰 D 次或图空间判据的反例。没有修改源稿、源 provenance 或任何远端内容。

**原 fixed-M Lobachevsky 值的 Q 线性独立仍未证明。** 此审查没有证明实际原 F 分支 recessive，没有计算其绝对指数率、真正渐近连接矩阵或正算术预算。

## 1. 冻结文件与实际依赖

本次审查正文：

- `AFFINE_N_TRANSFER_AND_RECESSIVE_TEST_ZH.md`，16446字节，SHA256 `54e852e0be72527bf142dd03df83f91b2116352f3f67772cefae374de500d149`
- `PROVENANCE.json`，SHA256 `fba71823513525385779e6be2f0a893d0dd238dc7ef0174de5efe5ec29aab567`

已逐项重算 provenance 全部5项的字节数与 SHA256，均匹配。四项前置为：

- 完成族正文 `bdf4100b004a43366d0a7c4c152e4b3c4f91b59fe5eb41fc451b20e67b45b332`
- 完成族独立审稿 `946636c26a8c42cafdaee405a1ba8a6310a42a1d85ffc31423e2eb49b5fa2ba6`
- 边界核正文 `c33e6e5bf38329484ce30e9cc8ba6bcec4ae9343002dacf5aea7452ded9f6c69`
- 边界核独立审稿 `3acaa1548b37ea3edaced559142332631e67b30ea9ce3685943c594fc7df387a`

已阅读这些正文与审稿中实际使用的 degree、完整 moment space、常数 determinant、根处评价、F 分支、端点 monodromy 和单 F 范数门槛。完成族独立审稿对满射证明的补证必须随依赖保留；本次不把原始文献中有误的显示式重新当作无条件输入。源稿明确引用了这项补证，没有只从原四行 rank4 推出完整 determinant。

文件绑定不等于重新认证所有被去重检索材料的所有结论，也不构成文献原创性认证。本稿的新矩阵结论只需已审(1.1)及直接线性代数，无需额外的渐近定理。

## 2. 对象和无穷远规范

固定 M≥3、0≠q∈Z^I，并对全部 k∈I 保留 d_k=q_k、d_(M−k)=−q_k。A(t)=tΦ_M(t)Π_(j∈J_q)Φ_j(t) 单首、平方自由；各非零根为互异单位根。b=m+1、S=1+b+b²、D=mS=b³−1 与前置一致。n≥1，列指标0≤ℓ≤D。

所用完整 g_j 是固定的有理系数严格负 Laurent germs，并非被假定为有理函数。原 F germ 是它们的固定有理线性组合。实际输入为

- deg P_(n,ℓ)=Dn+ℓ，首系数非零；
- ε_(n,j,ℓ)=P_(n,ℓ)g_j−Q_(n,j,ℓ)=O(z^(−n−1))；
- det B_n=δ_n∈Q×，对每个 n 成立。

这些都在完整 D 维空间上使用。g_j 只在 Laurent 域参与以下行变换，不要求全部 g_j 在 β 有有限值。

## 3. 后向转移的 degree 与矩阵顺序

δ_(n+1) 是非零常数，所以 K_n=B_(n+1)^−1B_n 的每个 entry 先已知为 Q[z] polynomial，才可用无穷远阶数限制其 degree。

Cramer 第(i,ℓ) entry 替换的是 B_(n+1) 的第i列。将每个下方行变成 g_j·首行−原行，仅改变总 determinant 的固定符号。未替换列的余项阶为−n−2，替换列为−n−1。

若首行取替换列，其 determinant 项的最高指数为

    Dn+ℓ−D(n+2)=ℓ−2D≤−D。

若首行取未替换的第j列，最高指数为

    D(n+1)+j−(D−1)(n+2)−(n+1)=j−D+1≤1。

因此每个 polynomial entry 的 degree≤1。这一步使用的是形式 Laurent 阶数，不是边界上的未证明一致渐近估计。若i=D，所有未替换 j≤D−1，后一个上界降为0，故 slope matrix V_n 的第D行严格为零。Cramer 的行列索引和这一结论一致，没有把最后一列误作最后一行。

得到 K_n=U_n+zV_n，且 detK_n=δ_n/δ_(n+1) 为非零常数。特别 U_n=K_n(0) 可逆。

## 4. Rank D、单链幂零及前向精确次数

将 B_n 的下方行变为 ε_n 后，按首行展开。第ℓ列贡献的最大指数为ℓ−D。只有ℓ=D可能贡献常数，而且其常数项只能是 P_(n,D) 的最高系数乘 H_n[:,0,…,D−1] 的 determinant，再乘固定符号。δ_n≠0 遂强迫该 D×D minor 非零，因而 rank H_n=D。

对精确 polynomial identity B_n=B_(n+1)(U_n+zV_n) 应用同一、与n无关的 Laurent 行变换，得到 ε_n=ε_(n+1)(U_n+zV_n)。比较 z^(−n−1)，U_n 项不能贡献，得到

    H_n=H_(n+1)V_n。

于是 rankV_n≥D；结合 slope 最后一行零，rankV_n=D。

N_n=U_n^−1V_n 的次序正确，因为 K_n=U_n(I+zN_n)。det(I+zN_n)=1 给 charpoly(N_n)=x^(D+1)，故 N_n 幂零。rankD 意味着 kernel 一维，Jordan 块恰一个，因而 N_n^D≠0、N_n^(D+1)=0。

因此

    T_n=(I+zN_n)^−1U_n^−1
       =Σ_(j=0)^D(−zN_n)^jU_n^−1。

最高系数非零，前向 degree 恰为D。两向 matrices 均无有限z极点；这只是 polynomial matrix 的结论，不删除原函数的 branch cuts 或端点。

## 5. 周期无关的系数与固定维数递推

对 B_(n+1)K_n=B_n 在z=0取值、求一次导数，直接得到源稿(4.1)，其中 B_(n+1)′U_n 的乘法次序正确。因为 affine degree 已先证明，值和导数足以确定全部 K_n，未作截断近似。

从 (z^k−t^k)/(z−t)=Σ_(h=0)^(k−1)z^(k−1−h)t^h，逐项得到 Q(0)=Σp_kμ_(k−1) 及 Q′(0)=Σp_kμ_(k−2)。所需 moment 数不超过下一层最大 polynomial degree D(n+2)，均为有限有理计算；不涉及目标周期或完整函数在β的发散值。

Bn1=BnT_n，所以行解的顺序是 x_(n+1)=x_nT_n。相应标量消元向量为 eℓ、T_neℓ、T_nT_(n+1)eℓ等，源稿的乘法顺序正确。D+2个向量在D+1维空间内依赖，只给每个n的局部 scalar relation；不能据此声称其首尾永久非零或 coefficients 属于Q(β)(n)。源稿没有作后一断言。

更换固定完整 germ 基只对所有 B_n 同左乘一个常数可逆矩阵，K_n 因而不变。此不变性不适用于未经说明的 n-dependent 换基。

## 6. 指定根、实际 F 行和连接坐标

简单根α处，A(t)^N U(t) 的(t−α)^N系数为 A′(α)^N U(α)。伴随导数的符号及 N! 因子遂给 (E_N*U)(α)=(−A′(α))^N U(α)。逐层应用原伴随次序，得到 P_(n,ℓ)(α)=(−A′(α))^(Sn)α^ℓ。

β非零且是简单根，所以 c=(−A′(β))^S≠0，首行恰为c^n v。由 Bn1=BnT_n 得 vT_n=cv；等价地 vK_n=c^−1v。它是公共左特征向量，不是右特征向量，也不是未经证明的极限谱。

β在原F切口域内，故f=g_F(β)=2iT_q 是合法指定分支值。q_(F,n)=u_F乘下方D行，则 e_(F,n)=(f,−u_F)B_n(β)。因此 e 行服从相同递推，并且其连接行严格为(f,−u_F)，与n无关。T_q=0只将它变成(0,−u_F)。Q_F 的有理系数和β的代数性保留；没有将未知f作Galois传播，也没有评价其它发散的完整 germs。

## 7. Recessive 图空间的正确 domain

相对明确几何解的条件 c^−n e_n→0，与 c^−n q_F,n→fv严格等价；f=0时仍需证明后者趋0。

R_c={a:c^−n aB_n(β)→0} 对固定行向量的线性组合封闭，因此是线性子空间。首坐标单位行不属于它，因为归一化后的解恒为非零v。若R_c两个元素有同一下方坐标，其差是首坐标单位行的倍数；只有零倍数才可能recessive。因此投影至后D坐标单射，像W是子空间，并存在唯一linear functional L:W→C使R_c为图。

这只证明图的存在，既未证明W=C^D，也未证明L=0。原F的准确充要条件是−u_F∈W且f=L(−u_F)，包括两个独立待证要求。删去一个 algebraic fundamental coordinate 不能代替它。

二维负测试的 K、U^−1K′、det、nilpotent rank/index及T(1)均直接相符。v=(1,1)固定，(0,1)按2^n增长；因此代数首坐标为0仍可增长。源稿已明确它不是原Padé family、原degrees或Lobachevsky反例，这个限制必要且正确。

## 8. 真正渐近基与端点分支

如果将来另证存在适合目标增长过滤的实际渐近基Y_n，且完整 resonance blocks、polynomial/log prefactors等已处理，则 Γ=B_nY_n^−1恒定：下一步右乘同一T_n后在逆矩阵中按反序抵消。原F在该基中的坐标是(f,−u_F)Γ。

源稿的坏方向列条件只能在这种真正按目标衰减空间分解的渐近基中使用，不能把任意fundamental matrix的若干单独增长行随意贴成“坏方向”后忽略它们之间的消去。按源稿所列的完整渐近/共振处理前提理解，(7.2)正确表达必须另外证明的连接系数消失；这里没有认证该前提已实现。

原射线积分的端点、0处可积log及β以外的切口仍在实际F余项中。已审局部正向 monodromy 差为2πiB_α log(z/α)，规范log在α取0；沿固定路径到β后，其值为log_path(β/α)。因为α≠β，该log不可能为0。B_α≠0，故差乘首行后确实是固定非零常数倍c^n v，而Q、K、T均不变。

所以这种monodromy相连的两个分支至多一个相对c^n recessive；它们的差不可能也recessive。此论证不能判定原径向分支究竟是否为那一个，更不能给原目标余项绝对下界。

## 9. 绝对指数预算与最终范围

沿用已审单F证书，有限处斜率为2D/a，其它共轭高度斜率为B_arch+2D/a。ν=φ(M)，目标与复共轭模相同，故所需充分门槛为

    λ>2D/a+(ν−2)(B_arch+2D/a)/2
      =νD/a+(ν−2)B_arch/2。

源稿(9.1)与之相符。relative o(c^n) 不推出任意正的绝对λ；即使|c|≤1，也未自动得到满足此门槛的指数率。未改变规范、未除content、未引入合法新列组合，就不能从转移形式中扣减这些费用。

认证内容：后向 affine transfer、rankD单链nilpotent、前向精确degreeD、有限有理moment公式、同一完整F行的固定维数系统、指定根公共几何解、准确连接行及带domain的recessive图判据、实际端点分支的几何增量。

未认证内容：实际W或L、渐近Γ、n-有理的固定scalar recurrence、极限谱/Perron/Birkhoff假设、原分支的signed decay、满足范数门槛的λ、最简content、正预算或原猜想。本次不需要数值周期或有限n扫描，未进行这些操作，也无远端写入。
