# Physical-degree 因子的 DVR 转移：canonical 共振不破坏第一层 F

2026-10-04。此引理只证明当前小内部整block的第一层共同因子在更换Jacobi参数后仍可支付。它不免费恢复旧canonical坐标，不证明第二层自伴约消，也不删除2、3的整化费用。

## 1. 不需要 ambient 饱和的整格事实

令O为DVR，F为其分式域。raw实际内部列f_1,…,f_s在F[x,y]线性独立且系数属于O。把这些列的自由格记为Lambda=O^s。选一个有限的高physical-degree系数集合，定义整映射

`A:Lambda→O^m`。

其kernel满足

`Lambda/kerA ≅ imA ⊂ O^m`。

右侧无torsion，且是有限生成自由O模。因此kerA是Lambda的直和项，可选择U∈GL_s(O)，使U的前nu列是kernel的O基，其中

`nu=dim_F ker(A⊗F)`。

这个论证不要求raw列在整个多项式格中primitive，也不要求某套预先选定的canonical坐标在O上可逆。即使canonical公式在目标prime出现分母共振，精确高degree kernel仍可在raw列格中用合法unit变换选出。

对于有理系数的raw族，可以在Z_(p)上直接实施；无需构造带高度控制的全局公共基。每个prime可以选不同unit矩阵，因为这里认证的是同一个原始determinant的局部整除。

## 2. 作用于完整实际分子和分母

仍取原完整清整矩阵

`M=[diag(c) B0, diag(c) E^T ; ell E, ell D]`，
`b=Z/(C U0)`，Z=detM，U0=det(ell D)，C=prod c。

在本prime假设v_p(ell)=2，所有E至多single pole，D至多double pole。若上述kernel的每条列与所有内部列配对均没有double pole，则

`D_L,all ∈p^−1 O`。

对内部行列作同一个U和U^T的unit变换后，全部原顶部保持；每条low底行的ell E及ell D均被p整除。因此

`p^nu | Z`，`p^nu | U0`。

这是一条实际full-block共同因子，不是仅有prefix或低低D子块的结论。无需原高D residue为unit，未知detD新分子prime仍留在U0中。

## 3. 新alpha=1/6族为什么满足本引理的前提

固定有理Jacobi参数的raw P及其原边界修正g在p>3系数全整；由g被首一R=1+XY整除，f=g/R也在Z_(p)[X,Y]。任何只含2、3的全局列整化在此prime处都是unit。

在Q上，分离方程的canonical解仍给精确physical degree子空间：

- plus f_h：degree≤4k−2h−2
- minus f_h：degree≤4k−2h−4

在高带 n=floor(p/6)、r=4k−n 中，取plus的h≥r+1和minus的h≥max(0,r−1)。其维数分别为k−r、k−max(0,r−1)。这些是characteristic0的精确线性子空间；无需把canonical高齐次坐标强行减模p。

选中source residue的权在t=XY中次数≤2，所以每个这样的low列与整个同sector的double coefficient都精确为0。不同sector因真实密度的交换对称性严格正交。应用第1节的kernel直和基再应用第2节，原第一层

`nu_p=(k−r)+k−max(0,r−1)`

仍同时整除新族完整Z和U0。

因此native新族在p≡1mod6的G0坐标共振不造成第一层F的缺口。真正的第二层反射因子必须另核实际D_LL、D_LH、E_L和所有lift；本文没有用这个整格kernel引理替代它们。
