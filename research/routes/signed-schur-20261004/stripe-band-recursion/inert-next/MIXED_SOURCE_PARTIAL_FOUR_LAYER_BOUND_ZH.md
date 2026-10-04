# A7 未闭合时也可使用的完整 mixed-source 分母上界

2026-10-04。把同目录A1第二boundary定理直接作用到原完整辅助数；不要求A7第二image，不删任何source、原top或新numerator prime。

固定全带素理想𝔭|p。所有source按实际offset分为A1与A7两组。消去全部h0、h1单位方向后，内部均为p²H，cross均为pZ。原p²D的剩余Smith指数h≥2。分别将A1、A7两组（含所有对应共轭source）的h降序排列。

定义

P1(j)=A1组最大的j个(h−2)之和，P7(j)=A7组最大的j个(h−2)之和，P1(0)=P7(0)=0。

令t1为A1组实际共同Z modp的rank上界。已证：p≡5 mod12时t1=2；p≡7、11时t1=0。p≡1若引用另行已证A1第二image，同样t1=0。

则完整原scaled Schur的s阶determinant满足

v_𝔭 den(det T) ≤ 2s + max_(j1+j7≤s)
 {P1(j1)+P7(j7)−2 max(j1−t1,0)}，                         (1)

各j还限于对应组的剩余方向数；包括j1=j7=0。若还有其它尚未证明第二image的offset组，可一起并入未获额外credit的第二组，证明不变。

## 证明

scaled top是整矩阵减去 Z_left H⁻¹ Z_right，左右weighted cross的各组保持同样整除性质。Smith左右换基分别在每一source内进行，故保留A1/A7的分组和A1行块modp秩≤t1。

任一Cauchy–Binet/Laplace项若选择j1个A1方向、j7个A7方向，则相应共同cross minor中，j1个A1行在modp最多贡献t1维。因此每侧minor的赋值至少max(j1−t1,0)。这个结论对任意A1行子集及其与A7行的合并都成立，不要求A7图像与A1图像直和，也没有把source单独取s次。

内部逆最多贡献P1(j1)+P7(j7)；两侧合计抵扣2max(j1−t1,0)。最大化后再付原整体p^(−2s)，得到(1)。积分source权重只能提高左minor的赋值。全过程没有除scaled top，不需top为单位。

## 易用的合并版本

令M_s是下列列表合并后最大的至多s项之和：

- A1的max(h−4,0)
- A7的max(h−2,0)

则(1)立即给更简洁但稍松的

v_𝔭 den(det T) ≤2s+2t1+M_s。                            (2)

所以p≡5仅为A1有限秩例外多付至多4；p≡7、11无此额外项。A7仍完整按两层计费。式(2)中的M_s跨全部source只取一次顶部s项。

式(1)比(2)精确，也自动包含此前全source两层界；实际使用可与其它已证全prime理想逐素理想取min。它不等于全source四层定理，也不声称剩余Smith质量或总费用已低于C_J。

### 精确而非仅松界的 top_s 写法

A1的h预先降序后，令其第i方向的费用为

c1_i=max(h_i−2−2·1_(i>t1),0)，

A7的费用为c7_i=max(h_i−2,0)。A1未截负前的费用本身仍降序（在i=t1处额外下降2）。因此将两组费用合并只取一次最大s项，恰等于(1)中含j0的最大值。

特别e5的A1只有最大的前2个h保留h−2，其余用h−4；然后与A7的h−2一起全source取top_s。e7/e11全部A1均用h−4。这个写法保留(1)的精度，不必支付(2)统一加4的松弛。
