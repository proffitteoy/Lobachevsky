# ordinary good-p 与 Katz GL(R)：独立审稿

2026-10-01。审读 PRIMITIVE_ORDINARY_FINITE_FIELD_KATZ_ZH.md 全文，初审源 SHA256 79622d165aebe706d83ce728f52df091826cf71bf50573396e8aeff45b22145a。

**裁决：全参数主链通过。** good-p 不可复合的有限重构证书、primitive/transposition、wreath/Ind、support特化及Katz逐项假设全部成立。建议终修只把第5节Euler负号明确属于底层middle-extension sheaf，perverse[1]的Euler为正e−1；其它数学无需改动。

## 1. polynomial composition 的唯一有限候选

固定 e=ab。若首一 g=h(k)，将 k 常项平移为0并把两者正规化首一。在无穷形式Laurent域中

h(k)^(1/a)=k+h_(a−1)/a+O(k^−1)。

所以其严格正次部分恰为k；h_(a−1)只贡献常项，不会扰动 k 的任何正次系数。binomial展开只需有限个项，系数在固定数域，分母有限。接着按v^(jb)从高到低逐项恢复h_j时，k首一使相应系数为1，每一步唯一。这确是每个可能有序degree分解的唯一候选，不遗漏代数闭包系数的潜在分解。

char0不可复合使每个 residual R_a至少一个系数非零。排构造分母及所选系数范数，再取p>e，形式root恢复仍合法，非零 residual仍非零。因此任何 Fbar_p 分解都不可能。这是固定M上的有限代数证书，绝非有限p实验。

## 2. indecomposable 到 primitive 的函数域步骤

gbar(v)−t在Fbar_p(t)[v]不可约，因为Fbar_p(v)/Fbar_p(gbar(v))本身degree e；其几何作用传递。若有非平凡block，就有非平凡中间函数域。Lüroth写成Fbar_p(k(v))。

原polynomial map在t=∞上只有v=∞一个点，所以每个中间域也只有一个位于t=∞的点Q∞。中间曲线是P¹，可选其生成元k在Q∞只有一个pole；拉回到v线上只有∞有pole，故k是polynomial。再写t=h(k)，h若有finite pole，则其原像会给gbar一个finite pole，矛盾，故h也是polynomial。由此block迫非平凡composition，已被第1节排除。

p>2e确保所涉及覆盖可分，且∞及simple finite ramification均tame。保留g′简单根、D′(c)≠0和D(−c)≠0时，c处恰有一个simple critical point且−c处没有，故tame inertia是单个transposition。

将该transposition的全部共轭当作图的边，连通分支为群不变block system。primitive性迫图连通；连通图的边交换生成S_e。故good-p完整群S_e严格成立，无需假定char0大群跨特征稳定。

## 3. 平方覆盖和真正 Ind 对象

在s线上联合g(v)=s与g(w)=−s时，两投影是S_e。c小圈给(τ,1)，其共轭生成S_e×1；结合第二投影满射再得1×S_e。联合群因此完整S_e×S_e。平方base再有交换两块的C₂商，故完整H覆盖群S_e≀C₂。

rank e的置换表示减常数线后是S_e标准不可约表示L。负拉回在c处不分歧，而L在那里reflection，因此L与其负拉回不同构。有限monodromy完全可约，index2 Mackey于是使Ind L不可约。

完整H置换表示的另外两线恰为平方cover的常数与sign线。故被Katz检验的F_p与原ordinary Mellin来源是同一对象，而非仅rank巧合。

## 4. singular support 的全部有限坏条件

char0每个g critical point位于相邻实simple根之间，critical value非零实数。κ>0，故其平方后support S是有限非空正实集合。zS=S迫z既正又有限阶，故z=1。

不同support点及所有候选乘法置换只涉及有限代数数据。排不同点之差和每个非恒等置换至少一个失败等式的非零范数后，特殊纤维仍无非平凡乘法稳定。critical values原来相同的精确等式保持，相异的值排碰撞；g′根全部继续存在且simple，所以这里是完整support，没有新增漏记的分支值。

因此无非平凡translate同构的Katz假设确在所有good-p纤维成立，证明不在有限域中使用大小关系。

## 5. Euler、纯性与两端 spectra

0处完整square-cover ±1各e次；去掉常数/sign各一次，F_p变为±1各e−1。∞处完整degree2e cycle的全部2e次根，删去±1后各一次。p>2e排全部wild分歧，局部有限monodromy在Qbar_ell上半单。

非零critical squares可能合并，但其各简单ramification作用于互不相交的root对，drop相加。两被删线在非零位置无分歧，因此总drop仍是e−1。Swan全0；底层middle-extension sheaf在G_m的compact Euler为−(e−1)，[1]后的perverse对象Euler为e−1，亦即convolution fiber维数。此维数不同于lisse rank2e−2。

源置换表示有有限算术单值群，标准结构pure weight0；直和因子与middle extension保持纯性。选有限域基数的ℓ-adic平方根给half Tate twist后，F_p(1/2)[1]是Katz要求的pure weight0 perverse对象。其几何不可约且有非零singular support，故不是Kummer。

## 6. Katz Theorem17.1

已独读作者稿 mellin329.pdf 第81–82页Theorem17.1（先前finitefield圈稿亦逐项独审）。取primitive order2e character χ：χ≠±1，0处twist后±χ都不为1；∞原谱包含χ恰一次，twist后恰一个Unip(1)。inversion交换两端后得到规定的一个端点单Unip(1)、另一端无unipotent部分。

几何不可约、pure、非Kummer、无非平凡乘法translate与convolution维数e−1均已分别证明。定理因此确给几何和算术convolution群GL(e−1)，在足够大有限域定义所需character后成立。

Kummer twist因multiplicativity、inversion因群自同构，都是convolution tensor自同构；单位δ₁保持。因此群结论传回原N_p合法。

## 7. 范围

本稿只是good-p finite-field群。它没有自行认同char0 PV群，没有把ℓ-adic trace变成raw p-adic valuation，也没有扩大到circle tensor周期kernel或多角关系。若接已审固定mixed-tensor特化与Mellin Serre商桥，须明确改用此ordinary对象并核其char0简单、finite-cover Q模型及同一Mellin来源；这些前提已在前置Ind稿准备，但该接法应另列为推论，不能悄悄写回本finitefield审定范围。

## 8. 最终状态版读回

最终正文 SHA256 1b8d7f85c4c3b839ff275f2bfbe299527adc9293e5105ed241a84fd197631a21 已精确读回。恢复首段状态及第5节Euler口径后hash恰回初审79622d16…，其余数学逐字未变。底层sheaf负Euler与perverse正Euler现已明确，全文通过并正式冻结。
