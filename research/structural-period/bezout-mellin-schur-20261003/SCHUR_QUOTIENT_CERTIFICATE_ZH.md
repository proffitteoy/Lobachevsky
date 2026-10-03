# 同一Mellin商的Schur正证书：只支付边界解析高度

2026-10-03。沿用同目录正参考Gram稿的固定m=0原域Bézout–Mellin对象。下面始终使用同一个b_n=Gamma/Delta及其真实完整分母理想，特别保留Delta分子产生的任意大素数。新增的是更强的同对象解析界与一个明确的二次分母充分门槛；该分母门槛尚未证明，原猜想仍开放。

## 1. 记号与真实Schur结构

固定M、q、K、h、r、Q、lambda、正则化系数界Z_*。置

    A=Z_*M³Q/64, c0=lambda hQ>0,
    N=(n+1)², s=2n+1, t=n²,
    C_n=(1/[1+M(i+j)])_(0<=i,j<=n), H=C_n tensor C_n,
    U_(ij,a)=1_(i−j=a), T_n=U^T H^(-1)U.

T_n为s阶有理正定矩阵。以下detT和trT均指实际T_n，而不是一个粗略上界。

在已发表的整可逆双曲线基下，真实Gram矩阵和有限代数矩阵分别为

    G_sigma=[[G_E,F],[F^T,D_sigma]],
    A_sigma^0=[[G_E−lambda Xi_sigma J,F],[F^T,D_sigma]],

J是边界反序配对矩阵，J²=I、||J||=1。内部D_sigma正定，detD_sigma=sigma Delta>0。令

    S_sigma=G_E−F D_sigma^(-1)F^T>0.

则

    sigma b_n=det(S_sigma−lambda Xi_sigma J).       (1)

只有Xi_id=0被假定；其他Xi_sigma不被设为零。这个Schur恒等式及商的代数性来自同一个原有限矩阵，不更换辅助族。

## 2. 参考Schur补与正性比较

对H作同一双曲线换基，记其内部块H_int和边界Schur补S_H。边界按权差重新排列时，有精确恒等式

    S_H^(-1)=T_n,
    detS_H=1/detT_n,
    detH_int=(detH)(detT_n).                       (2)

证明：变换后的周期因子TU（此处第一个T是换基矩阵）恰为上方一个置换矩阵与下方零块；逆分块矩阵的边界块等于Schur补的逆。将其代入U^T H^(-1)U即得(2)。

已证0<G_sigma<=A H在同一基下仍成立。对任何边界向量x，Schur补的变分式是

    x^T S_sigma x=min_y (x,y)^T G_sigma(x,y).

取参考H的最小化向量并比较二次型，得到

    0<S_sigma<=A S_H.                             (3)

没有要求两个内部逆矩阵相同，也没有把非正的有限代数矩阵本身当作Gram矩阵。

## 3. 完整行列式扰动界

**定理1。** 同一个b_n可取完全有理界

    B_s=A^s/detT_n,
    C_s=det(A I_s+c0 T_n)/detT_n.                 (4)

指定关系下|b_n|<=B_s；全部实嵌入中|sigma b_n|<=C_s。因此

    Q_s=N d_K(b_n) B_s C_s^(r−1)                 (5)

是合法完整证书。

**证明。** 关系嵌入中(1)等于detS_id，(3)给B_s。对任意实c，由J²=I及S_sigma>=0，

    −(S_sigma+|c|I)<=S_sigma−cJ<=S_sigma+|c|I.

合同归一化后全部特征值落在[-1,1]，故

    |det(S_sigma−cJ)|<=det(S_sigma+|c|I).

再用(3)、|lambda Xi_sigma|<=c0及正定行列式的单调性，得到det(A S_H+c0I)，即(4)。J不定并不破坏这个夹逼。

完整分母满足精确式

    N d_K(Gamma/Delta)=|N_K/Q Delta|/N(Gamma,Delta). (6)

所以(5)没有删除Delta的任何分子素数。证毕。

### 点态比较链

迹形式给C_trace=(A+c0 trT_n)^s/detT_n，而C_s<=C_trace。迹形式的商证书与前一份完整Gram证书Q_full满足

    Q_trace/Q_full
      =|N Delta|/[A^(rt)(detH_int)^r]<=1,          (7)

因为在每个嵌入都有0<D_sigma<=A H_int。因此

    Q_s<=Q_trace<=Q_full

逐阶成立。这个真实改善来自在原实际内部Gram上取Schur补；不是把归一化分母遗漏掉。

## 4. 其他嵌入只需要线性解析高度

参考Schur补满足S_H<=H_E。边界参考Gram的对角元是1，以及每个j=1,...,n出现两次的1/(2Mj+1)。故正定行列式的单调性和Hadamard给

    c0^s<=C_s
       <=(A+c0) product_(j=1)^n [c0+A/(2Mj+1)]². (8)

右侧也是便宜的全有理上界；小阶时它不一定比迹界小，真正的点态改进链使用(4)的精确行列式界。

对固定M,q，由(8)

    0<=log C_s−s log c0
       <=log(1+A/c0)+(A/(M c0))(1+log n).         (9)

因此log C_s=s log c0+O_(M,q)(log n)=O_(M,q)(n)。正则化高度仍保留在A与c0内，但只按边界规模支付，不按n²内部维数重复收费。

## 5. 参考行列式提供明确二次衰减

本节只涉及可显式计算的参考矩阵，不使用未知周期或真实分母估计。令alpha=1/M，令C_[n]表示n阶M-step Hilbert矩阵；令

    J_[n](i,j)=int_0^1 x^(M(i+j))(1−x^M)² dx,
    R_n=n!(n+1)!/[(alpha+n)_n(alpha+n+1)_n].

则精确有

    detJ_[n]=R_n detC_[n].                       (10)

一个直接推导如下：对权X^(alpha−1)，首一正交多项式可用Rodrigues式

    p_n(X)=X^(1−alpha)/(alpha+n)_n
               ·d^n/dX^n[X^(n+alpha−1)(X−1)^n]

构造；分部积分证明正交性，直接在1处求值得p_n(1)=n!/(alpha+n)_n、p_n'(1)=n(n+alpha)p_n(1)。Gram行列式的两次Christoffel恒等式为

    detJ_[n]/detC_[n]
      =p_n(1)p_(n+1)'(1)−p_n'(1)p_(n+1)(1).

该恒等式可由在Vandermonde中增加两个评价点、展开并用正交性积分得到；两点合并时取导数。代入端点值并约去2n+alpha+1即为(10)。整体测度因子1/M在比值中消去。

因为对0<=X,Y<=1有

    (1−X)²(1−Y)² <=(1−XY)²<=1,

内部参考Gram满足J_[n] tensor J_[n]<=H_int<=C_[n] tensor C_[n]。结合(2)得到全阶有理界

    (detC_[n])^(2n) R_n^(2n)/(detC_[n+1])^(2n+2)
    <=detT_n
    <=(detC_[n])^(2n)/(detC_[n+1])^(2n+2).        (11)

为读出二次主项，Cauchy乘积与Stirling给

    log detC_[n]=−2log2·n²+k_M n+O_M(log n),
    k_M=log(2pi/M)+2(1−1/M)log2,
    logR_n=−4log2·n+2log n+O_M(1).

第一式的线性项可独立核对：与alpha=1的Hilbert行列式比较，分母对数差为2(1−alpha)n log2+O_M(log n)；不能只保留一个粗O(n)后直接对相邻阶相减。

于是存在固定C_M，使

    4log2·n²−C_M n log(n+1)
       <=logdetT_n
       <=12log2·n²+C_M n log(n+1).               (12)

(4)、(12)特别给出原指定关系下的全阶衰减上界

    log B_s<=−4log2·n²+O_(M,q)(n log n).          (13)

没有宣称(12)两端是精确极限；改进参考行列式的主常数是另一个问题。

## 6. 原猜想的完整正向接口

在原单关系下b_n非零。现已得到同一辅助数、原域K、全部嵌入和全部有限处的明确证书(5)。一条足够的新增算术命题是：对每个固定可能关系方向，存在epsilon>0和同一趋于无穷的子列n_j，使

    log N d_K(Gamma_(n_j,0)/Delta_(n_j,0))
       <=(4log2−epsilon)n_j².                   (14)

结合(9)、(13)便得到Q_s→0，产生非零整数范数矛盾。也可以直接使用精确detT_n和(4)争取比(14)更宽松的实际阈值。

(14)尚未证明。所有Delta新素数、所有小素数和分歧分支都在它的左侧；不能用仅对原矩阵的显示LCM或首极点层代替。旧Rodrigues族的点态障碍也不能移植到这个不同的商。

## 7. 有界精确核验

五组原对象仍为M=8的n=1,2,3及M=12的n=1,2，q=(1,-2)、m=0。检查(2)、(6)、(7)、(10)、(11)，以独立Smith恢复真实商分母，并在两个实嵌入中精确比较(4)的上界。

精确行列式移位证书的对数分别约255.2442、920.9780、2317.3881、419.9193、1523.6965；都优于同阶迹商界和完整Gram界，仍全部大于1。有限核验不承担(12)–(14)的无限量词，也不把这些方向标成真实零关系。
