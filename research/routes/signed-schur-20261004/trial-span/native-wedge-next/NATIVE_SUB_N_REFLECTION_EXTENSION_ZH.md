# 同一 unit 反射的 p≤M 延伸：额外指数107/442

2026-10-04。作为 `NATIVE_PRIMITIVE_REFLECTION_WEDGE_ZH.md` 的独立附篇。只用主稿已经证明的完整角/Jacobi恒等式；不引入 Frobenius alias，不作 prime/rank 扫描。

## 1. 为什么 p>M 不是必要条件

主稿局部定理只需

    (p−1)/2<l<p,  l≤M,
    m=M−l≥0,  m_L=M−p+1+l<p.

因此在 p≤M 时，加上偶角的上界

    l≤2p−M−2                                                (1)

即可保证 m_L<p；(1)也保证l<p。存在合法角的渐近范围恰为2M/3<p≤M。两个Jacobi次数仍小于p，故所有原恒等式与primitive证明逐字有效。

特别地，高径向的整数参数依然是

    m+2l+1=p+m_L,

从而在t=1仍有Lucas-unit binom(p+m_L,m)。若

    m_L≤h_p 或 m>h_p,

则区间乘积 c=(α+m)_d/(m+1)_d 是p-unit，两整列在提尽全部scalar前后都p-primitive。后一个分支是两φ各自非unit，但c为unit，不能简称为“nonunit比例”。

本附篇不要求λ modp非零。构造是完整整数多项式格的显式扩张，随后应用整边界/quotient映射；实际Z/U的平方恒等式只用特征零基变换。

## 2. 全范围的精确偶整数计数

为同时覆盖本附篇与主稿，可对任何M和p≥5定义

    B_M(p)=min(M,p−1,2p−M−2),
    L_p=floor((p−1)/4),
    R_M^lo(p)=max(0,floor(min(B_M(p),h_p−M+p−1)/2)−L_p),
    R_M^hi(p)=max(0,floor(min(B_M(p),M−h_p−1)/2)−L_p).

R^lo数m_L≤h，R^hi数m>h；二者互斥。若B_M(p)<0或小于低端，max自动给0。主稿的M<p<2M区间有B_M=M；本附篇p≤M则有B_M=2p−M−2。

对M=2k与M=2k−2，两sector的精确端点差O(1)。O(1) pairs/prime加总为O(k)的log index误差；有限端点偏移也不影响二次项。

## 3. p≡1 mod6 的新增区间

令x=p/k，4/3<x<2。m_L≤h支为空；m>h支的每sector pair主项为

    k min(3x/4−1,1−x/3).

两线在x=24/13相交。所以

    C_add,1
      =∫_(4/3)^(24/13)(3x/4−1)dx
       +∫_(24/13)^2(1−x/3)dx
      =2/13.                                                  (2)

## 4. p≡5 mod6 的新增区间

m>h支只在4/3<x<3/2存在，其每sector主项为

    k min(3x/4−1,1−2x/3).

相交点为24/17，这个小三角的面积为1/204。

m_L≤h支在3/2<x<2存在，每sector主项为

    k(2x/3−1),

面积为1/12。故

    C_add,5
      =∫_(4/3)^(24/17)(3x/4−1)dx
       +∫_(24/17)^(3/2)(1−2x/3)dx
       +∫_(3/2)^2(2x/3−1)dx
      =1/204+1/12=3/34.                                      (3)

(2)(3)中两个sector倍数2已经与各mod6 prime类的密度1/2抵消。

## 5. 合并后的真新wedge收益

本附篇p≤M与主稿p>M对每个sector严格分开；在两个sector端点略错开的O(1)窄区间，使用第2节统一精确计数即可，不会重复。

所有pair仍在同一p内互不相交，不同p仍按primary扩张合并。因此完整构造给

    log I_k^all
      = [167/231+2/13+3/34] k²+o(k²)
      = (98531/102102) k²+o(k²).

    Z_prim=(I_k^all)² Z_all,
    U_prim=(I_k^all)² U_all,
    b=Z_all/(C_k U_all).

对应二次域Norm的实际收益为

    4 log I_k^all=(197062/51051) k²+o(k²)
                 =3.860100683630… k²+o(k²).

与独立全scalar收益4C_odd=3.073490865521…同时使用合法；两者不会重复。本稿不声称p≤2M/3没有新指数：该范围只是当前m_L<p这一证明的自然边界，若要继续需新的高次数/Frobenius别名分析，不能直接外推上述公式。

## 6. 固定检查

主稿同目录脚本另外固定检查：

- M=8,p=7,l=4↔2：p<M，两φ各含p，但c unit
- M=12,p=11,l=6↔4：p<M，两φ皆unit

每例都逐系数核验完整反射、scalar除尽后的unit比例、整数shear除p、实际plus/minus correction及quotient的整数性。没有计算任何rank或determinant，也不把固定fixture当作全阶证明。
