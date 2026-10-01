# 正规闭包的实际算术connection：有限Q-gauge、rank6 seed与完整四坐标测试

2026-10-01。已通过独立审查，见 EULER_RESIDUE_NORMAL_CLOSURE_REVIEW_ZH.md。本文不把有理monodromy当作有理Taylor基，也不称已找到新合法word。

## 0. 新接口

对canonical方向，仅用η_c=0，可以在一个明确常数gauge下将原全部torsion/oldform monodromy写成Q矩阵，且保持同一指定向量。两次Euler的full矩阵遂在Q(z)，z=e(β)。

对N_M=normal-closure(B^M)中的每个word g，实际差函数Y_g−Y进入已明确的universal rank6模块，并且其六维坐标可通过本稿给出的Q(z)-矩阵seed、word乘法精确计算。它不是一个随意可逆connection矩阵，也不依赖未指定的Euler period常数。origin可填的完整条件为第2、4、5、6坐标同时为0。

所有这些结论当前须连同NORMAL_CLOSURE_RESIDUE_INTERFACE和UNIVERSAL_RESIDUE_SIX一起独审。它们只作用于该正规闭包；不会将整个原Y的rank写成6。

## 1. 合法的全有限族常数gauge

沿用已审完整原函数E_p及Mellin常数C_p，p=(a,b)。定义

E'_p=E_p−C_p。

原S-cocycle C_pτ−C_(pS)恰被消去：

E'_p|_(−1)S=E'_(pS)。                            (1.1)

而对T^l，

E'_p|_(−1)T^l=E'_(a−lb,b)−D_b(2lτ+l²)−C_p+C_(a−lb,b)，
D_b=(2π²/3)B₃(b)。                               (1.2)

若b=0，两C完全相同（未知η精确抵消）；若b≠0，两C都在π²Q。因此全部T^l-cocycle只含π²有理数。

同样对U_l=(1,0;−l,1)，

E'_p|_(−1)U_l=E'_(a,b+la)+A'_l(p)τ+B'_l(p)，
A'_l=C_(pS)−C_(b+la,−a)−l²D_a，B'_l=2lD_a。       (1.3)

若a≠0，两个C都是π²有理数；若a=0，它们相同且D_a=0。所以(1.3)仍全在π²Q。

用基行

F'=(π²H,π²τH,{H E'_p(τ)},{H E'_p(2τ)})，

原点A₀=T²、target A₁=U₂的完整矩阵均在Q。old块仍按T⁴与U₁及参数2τ处理。这里C_p本身可含其它η，但只作已知实际常数的基变换；没有将其它η设零。

对原y=0方向，C_(a/M,0)=−η_a，所以

f=HΣc_a[E'_(a/M,0)(τ)−2E'_(a/M,0)(2τ)]+η_c H。

仅η_c=0便给f=F'v，v仍是普通c_a、old −2c_a的同一有理向量。这个等式是精确constant cancellation，不是未知period关系的Galois共轭。

重要范围：F'各列的Taylor常数可能含η，因此这不是一个新的Q[[t]]/整数Taylor辅助基；所得算术对象目前是monodromy及下述特定connection。

## 2. 完整period-row的target首log行可局部计算

令δ=1−x，t₀=2πi，L₁₆=log16。F'的δ⁰非finite部分写为

F'=a(logδ)²+b logδ+有限Puiseux。

两行明确为：a在π²H、π²τH列为0；普通p=(u,v)列为i(2/3)B₃(u)，old列为i(1/3)B₃(u)。并有

b=−2L₁₆ a+ℓ，ℓ仅π²H列为−π。                  (2.1)

这由(1.1)、H|₁S=−iH及q_S=δ/16+…直接得到；所有η只进入finite部分，不进入这两行。

定义

C=(zA₀−I)/(z−1)，E=(B₀−zI)/(1−z)，
R_a=(−aC,a)，R_ℓ=(−ℓC,ℓ)，R_e=(0,−2t₀a/(z−1))。

其中B₀是第一次full origin矩阵。置

U₂=(R_a E,0)，
U₁=((R_ℓ+R_e)E,2t₀R_a/(1−z))。                 (2.2)

完整双Euler period-row Q的δlog²δ、δlogδ两行分别是

Q₂=g U₂，Q₁=g U₁−2(1+L₁₆)g U₂，g=sin(πβ)/π。  (2.3)

### 为什么(2.3)没有漏global analytic period

归一化第一次period-row严格可写为

P_β=(T_βF' C, z/(z−1)·Δ₁T_βF')。

第一块来自收缩origin Pochhammer；第二块由full B₁的monodromy恒等式推出。先在zA₀−I可逆时推导，再利用β参数的解析性延至共振值；0<β<1确保open Euler积分对F'的origin非负Puiseux/log可积。

第二次同理。局部Euler对δ^λ的singular multiplier是

Γ(β−λ−1)/[Γ(β)Γ(−λ)]。

在λ=0求两次参数导数，并在互补第二次的整数共振处取有限部，得到：双Euler将a log²δ+b logδ的leading nonfinite部分精确变为

δ[−g a log²δ+g(2a−b)logδ]。

第一次target绕圈对δ^(1−β)(A logδ+B)作λ=z⁻¹乘法，另加λt₀A；代入第二次便给(2.2)–(2.3)。input的global analytic remainder不产生target log；非整数Puiseux仍是有限M相位，B^M差中消失。故这些行足够确定整个target^M jump在其二维vanishing-image内的坐标。

## 3. rank6基的两个真实vanishing functions

使用UNIVERSAL_RESIDUE_SIX的忠实基Φ₆及矩阵M₀,M₁。记J₅=Φ₆e₅、J₆=Φ₆e₆。其target首项精确为

J₅=2ig/(1−z)·δ+O(δ²)，
J₆=g/[π(1−z)]·δ(logδ−1−L₁₆)+O(δ²logδ)。        (3.1)

核法：M₁e₁=e₁+(1−z)e₅，且H_β的log首项为(g/π)δlogδ，得到J₅。原universal第三输入已选Δ₁f_*=H，因此其log²/log¹首项由这一精确等式确定。双Euler上述local multiplier给K(f_*)的两个log项，再由M₁e₃=e₃+(1−z)e₆得J₆。这里没有以任意normalization选择代替实际积分。

J₅和J₆的这两个首系数是三角非退化的，故target jump的δlogδ与δ系数唯一确定其两维坐标。

## 4. 真正Q(z) seed，π、log16、g全部抵消

把universal基统一乘π²，记Ψ₆=π²Φ₆（monodromy矩阵不变）。对L∈MZ，定义6×4N矩阵E_L，只有第5、第6行非零：

(E_L)_5=(1−z)[2iL² U₂+L U₁/π]，
(E_L)_6=4iL(1−z)U₂。                            (4.1)

则是实际函数恒等式

Q(D₁^L−I)=Ψ₆ E_L。                              (4.2)

因为左侧的δlog与δ首项是2Lt₀Q₂和L²t₀²Q₂+Lt₀Q₁，把它们代入(3.1)解坐标即得(4.1)。log16、g及π²归一化逐项抵消。

由a∈iQ^N、ℓ/π∈Q^N及A₀,A₁∈Q，得iU₂∈Q(z)、U₁/π∈Q(z)，所以E_L全在Q(z)。这是真实jump map，不是对整个period空间武断加一个整投影。

自洽检验：E_(L+L')=E_L+M₁^L E_(L')，因为M₁e₆=e₆+e₅，恰产生L·L'的交叉项。

## 5. 正规闭包word的实际算法与可填条件

正规闭包N_M由γ B^L γ⁻¹（L∈MZ）生成。对一个这样的generator，精确差坐标是

c(γ B^L γ⁻¹)=M_γ E_L D_γ⁻¹ v，               (5.1)

其中v为full指定列(v_input,0,0,0)。所有矩阵均已经明确，且在Q(z)。对N_M内部乘法，

c(gh)=c(g)+M_g c(h)。                            (5.2)

它来自实际差函数的继续，故不依赖word分解的选择。用自由积Z*(Z/MZ)的normal form可验证一个word是否属于N_M，并取得conjugate-generator分解；不需要有限word搜索来定义算法。

在η_c=0下，Y在origin全纯，所以对g∈N_M，

Y_g在origin可填 ⇔ c(g)_2=c(g)_4=c(g)_5=c(g)_6=0。 (5.3)

这四项是忠实6维模块的完整origin正则平面条件，低log也已包含。它不只是最高log³或log⁴的必要条件。

清除原c的有理分母后，有限generator矩阵、inverse和seed都在固定环O_(Q(z))[1/(6Mb)]中，β的既约分母为b；1/(z−1)所需prime均被b包含。故(5.1)–(5.3)是固定数域、固定S的真实算术connection测试。此处没有断言它给原Taylor行的整数格，也没有忽略β本身的有限处成本。

## 6. 剩余任务

本稿尚未给出满足(5.3)且确产生新填点的非旧群word；也没有证明所有这样的word都属于旧群。新进展是该正规闭包范围内的完整测试已下降成有限代数矩阵等式，而不再需要额外未知η或Euler-FP关系。需独审上述actual seed和rank6嵌入后，才能据此推进精确group-kernel问题。
