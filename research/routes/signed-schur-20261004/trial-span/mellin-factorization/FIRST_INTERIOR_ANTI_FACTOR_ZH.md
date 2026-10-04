# 最高jet配对的首个中间anti条目：精确失效机制与额外一层因子

2026-10-04。接同目录高prime共同因子稿；保持同一新辅助数。这里只增强某些prime的公共因子一层，不估计这些prime的任意高Smith，也不以少数实例替代全阶结论。

## 1. 必须保留同weight修正

N=2k。以顶普通齐次系数a_h=v^(2h)t^(N−2h)归一化的eigen-polynomial，其最高physical-weight部分为

`Phi_h=t^(N−2h) Σ_(l=0)^h
 (2h)!/[(2h−2l)! l! (2N)_(fall l)] ·v^(2h−2l)t^l`。

这是PDE中−t∂vv的逐层递推，不能只保v^(2h)t^(N−2h)。写

`Phi_h=t^(N−2h)Y^(2h) R_h(X/Y)`，

则R_h回文、常数项1，其系数c_u满足

`c_(u+1)/c_u=−(2h−u)(2N−2h+u+1)/[(u+1)(2N−u)]`。   (1)

所有分母在当前p>18k+6处单位。

令p=6n+e，e1或5，r=4k−n；原高prime段中0≤r≤k−1。plus residue高jet矩阵的h,h′条目在h+h′>r时严格为0。在anti h+h′=r上，唯一可能的最高weight贡献是

`w_- [z^r]R_h(z)R_(r−h)(z)`。                    (2)

整个jetform维数至多r+1。顶系数a_h坐标在这些prime处完整合法：Duffy最高普通齐次三角系数只含2及≤4k的factorial因子。

## 2. h1 anti的全阶闭式

设r≥2，a=e/6。因为2N=4k≡r−a modp，

`R_1(z)=1+(−2+2/(r−a))z+z²`。

记C为R_(r−1)的中央系数。由(1)或其factorial表达，C为p-unit，且相邻系数与C之比是

`−(r−1)(2−a)/[r(1−a)]`。

回文性于是给出

`[z^r]R_1R_(r−1)
 =C · [−2 Q_a(r)/(r(1−a)(r−a))]`，               (3)

`Q_a(r)=(3−2a)r²−(3+a−2a²)r+a(2−a)`。

除了Q_a，其余因子都在指定prime带为单位。具体地

`36Q_(1/6)(r)=96r²−112r+11`，
`36Q_(5/6)(r)=48r²−88r+35`。                     (4)

因此满足p|(4)的素数使该anti条目真为零。r+1阶jetform为anti-triangular，所以det0、rank至多r。这只保证比原rank upper额外少一维，不能因对称位置也为0便声明少两维。

## 3. 同一完整Z与U得到额外一层p

原高prime稿已经证明bottom E清整后modp全0。因此上面的新增plus rank缺陷同时使完整Z和实际U=det(ell D)各多含至少一个p，所有embeddings都成立。没有删除顶部或其它prime。

这里使用 `PRIMITIVE_INDEX_SUBQUADRATIC_THEOREM_ZH.md` 已证明的实际plus rank d_+=k+1（当前r≥2故k≥3）。因此从rank≤r+1到rank≤r，确实比原F指数再多一层。若处理任意另选的低维subspace，新增指数只能写成max(d_+−r,0)−max(d_+−r−1,0)，不能自动称一层。

对固定k，用r≡4k+e/6 modp，条件(4)分别等价于

`p | D_1(k)=1536k²−320k−5`，
`p | D_5(k)=768k²−32k−5`。                       (5)

令G_k只对当前高带、r≥2且满足对应(5)的prime各取**一层**。则可在原F_k之外再同时约去G_k，且

`log G_k≤log|D_1(k)D_5(k)|=O(log(k+1))`。

这个O(logk)只计新证明的每prime一层因子及其支持，不是这些prime全部高Smith费用的upper，也不能推广到h随k增长的全部anti条目。

## 4. 一个由整除结构直接构造的反例

取e1并令p=96r²−112r+11本身。要求p+6r−1被24整除给r≡1 mod12。首个r≥2选择r13，得到

`p=14779`，`k=(p+6r−1)/24=619`。

直接整数试除2至floor(sqrt14779)=121证明14779是prime。它在18k+6<p≤24k+5内；(3)的anti条目严格为0。因此在这个明确参数，plus residue rank≤13，而旧一般upper只给≤14。

这里没有计算任何k619大矩阵，也没有搜索prime序列；参数先由全阶二次整除及同余条件构造，只验证了一个整数的素性。它排除“整个高prime带内裸最高binomial总给满anti秩”的说法，同时提供同一真实辅助数的一层额外公共因子。它不提供新的二次主项改善。
