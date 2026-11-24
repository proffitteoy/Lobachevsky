# 相邻两阶体积逼近的既约分母

2026-11-23，本地推导。令 $v_3,v_8$ 分别为正理想四面体、正理想八面体的体积。对 Turk’s head 锥角的两个 Dirichlet 矩，在相邻两阶消去初等项，得到从下方逼近 $v_8/v_3$ 的有理数 $x_n$。本文给出其既约分母 $q_n$ 的两个因子，并证明两者的乘积也整除 $q_n$。这些因子来自锥角矩的不同坐标。记号、矩的有限递推和单侧逼近的证明见[锥角闭路与实际体积，第 5、6 节](turks-head-cone-periods.md)。

## 1. 四行消元给出的分数

沿用 $J_{k,n}=C_{(k)}+r_{k,n}+\sqrt3\,s_{k,n}+\pi t_{k,n}$，其中 $C_{(2)}=3v_3/2$，$C_{(3)}=2v_3-v_8/3$，三坐标构成有理行向量 $R_{k,n}$。对阶数 $n,n+1$ 定义

$$
a=R_{2,n},\quad b=R_{3,n},\qquad
d=R_{2,n+1}-a,\quad e=R_{3,n+1}-b .
$$

有 $a_r=d_r=0$。写 $[x,y]=x_s y_t-x_t y_s$，并定义

$$
\Delta=[a,d],\qquad H=[d,e],\qquad K=[b,d],\qquad
P=e_r\Delta,\qquad Q=b_r H+e_r K .
$$

原四行的权重依次取 $\lambda_1,\lambda_2,\lambda_3,\lambda_4$，令 $A=\lambda_1+\lambda_3$，$B=\lambda_2+\lambda_4$。消元方程为

$$
A a+B b+\lambda_3d+\lambda_4e=0 .
$$

只要 $P\ne0$，三行 $a,d,e$ 线性无关，因为其行列式就是 $P$。所以四行矩阵秩为三，非零消元向量必有 $B\ne0$。首列给 $e_r\lambda_4=-B b_r$。把消元方程乘 $e_r$ 并代入此式，再对后两列与 $d$ 取行列式，得到 $A P+B Q=0$。从而

$$
x_n=\frac{9A+12B}{2B}=\frac{12P-9Q}{2P}.
$$

下文的整除适用于每个 $P\ne0$ 的阶数。第 3 节从增长率说明充分大的 $n$ 满足这个条件；[素数降阶稿第 4 节](turks-head-prime-descent.md)进一步证明了每个 $n\ge1$ 都有 $P=d_2(n)\ne0$。

## 2. 约分后仍保留的两个因子

将下列四个有理数分别写成既约分数，分母取正。

$$
e_r=\frac{u}{v},\qquad b_r H=\frac{a_0}{b_0},
\qquad K=\frac{c}{d_0},\qquad \Delta=\frac{f}{g}.
$$

设

$$
S=v a_0 d_0+u c b_0,\qquad
C_1=\gcd(|u|,9|a_0|d_0g),\qquad
C_2=\gcd(|f|,9|S|).
$$

**命题。** 若 $P\ne0$，则 $x_n$ 的既约正分母满足

$$
\frac{|u|}{C_1}\,\frac{|f|}{C_2}\ \mid\ q_n .
$$

**证明。** 把 $P,Q$ 同乘 $v b_0 d_0 g$，记得到的整数为 $P_I=u f b_0d_0$、$Q_I=gS$。因 $12P_I$ 是 $2P_I$ 的整数倍，完全约分给

$$
q_n=\frac{2|P_I|}{\gcd(2|P_I|,9|Q_I|)} .
$$

由 $S\equiv va_0d_0\bmod u$ 和 $\gcd(u,v)=1$ 得 $\gcd(|u|,9|Q_I|)=C_1$。又由 $\gcd(f,g)=1$ 得 $\gcd(|f|,9|Q_I|)=C_2$。若 $Q_I=0$，两因子均为 $1$。否则任取素数 $\ell$，设 $i=\nu_\ell(u),j=\nu_\ell(f),m=\nu_\ell(9Q_I)$。写 $x_+=\max(x,0)$，则

$$
(i-m)_++(j-m)_+\le(i+j-m)_+
\le\bigl(\nu_\ell(2P_I)-m\bigr)_+=\nu_\ell(q_n).
$$

左端正是所示乘积的 $\ell$ 指数，结论成立。特别地，共享素因子时也允许将两因子相乘。

## 3. 对小分母子列的必要条件

令 $\rho=(3+\sqrt5)/2$。前稿第 6 节给出 $t_{k,n}\sim -c_k\rho^{kn}/n^{3/2}$，其中 $c_k>0$，以及 $r_{3,n}=3\pi t_{3,n}+O(\log(2n))$。因 $\rho^3>1$，相邻相减给

$$
|e_r|\asymp \frac{\rho^{3n}}{n^{3/2}}.
$$

对 $k=2$，$a_r=d_r=0$ 使行列式中的 $\pi$ 项精确抵消，故

$$
\sqrt3\,\Delta=(J_{2,n}-C_{(2)})d_t
              -t_{2,n}(J_{2,n+1}-J_{2,n}).
$$

由同节的 $J_{2,n}=\sqrt3/(2n)+O(n^{-2})$，有 $J_{2,n+1}-J_{2,n}=O(n^{-2})$。又由 $t_{2,n+1}/t_{2,n}\to\rho^2$ 得 $d_t/t_{2,n}\to\rho^2-1>0$。上式第一项与 $-C_{(2)}d_t$ 渐近等价，第二项为 $o(|d_t|)$，从而

$$
|\Delta|\asymp \frac{\rho^{2n}}{n^{3/2}} .
$$

故 $P\ne0$ 最终成立。利用 $|u|=v|e_r|$ 和 $|f|=g|\Delta|$，第 2 节给出

$$
q_n\ge \frac{|u f|}{C_1C_2}
\gg \frac{vg\,\rho^{5n}}{n^3 C_1C_2}.
$$

前稿给出的实际整数体积形式满足 $q_nv_8-p_nv_3\sim(\sqrt3/3)(4-v_8/v_3)\,q_n/n$，其中 $p_n/q_n=x_n$，首项系数为正。因此若沿子列用这个体积形式趋零，沿同一子列必须有

$$
\frac{n^4 C_1 C_2}{vg\,\rho^{5n}}\longrightarrow+\infty .
$$

这个必要条件仅涉及相邻两阶的指定矩。当前未得到 $C_1 C_2$ 在所有充分大阶的一致上界，也未证明满足所需约消的子列存在。

## 4. 有限阶精确核对

在 Windows x64、Python 3.12 和 python-flint 0.9.0 环境中，用既有 Laurent 递推生成四行有理坐标，以标准库 Fraction 做消元与约分。对 $1\le n\le450$ 逐阶计算，均有 $P\ne0$，两因子的乘积逐阶整除实际既约分母。$C_1$ 等于 $4$ 共 440 次，等于 $20$ 共三次，等于 $12,44,76,116,124,332,604$ 各一次。下表列出十进位数。[复算脚本](../../experiments/results/2026-11-23-turks-head/adjacent_denominators.py) · [矩的坐标递推](../../experiments/results/2026-11-23-turks-head/wide_window.py)

| $n$ | 两因子乘积位数 | $q_n$ 位数 |
|---:|---:|---:|
| 30 | 120 | 127 |
| 60 | 252 | 263 |
| 120 | 501 | 529 |
| 180 | 759 | 799 |
| 240 | 1009 | 1066 |
| 300 | 1255 | 1336 |
| 450 | 1900 | 2006 |

在可导入 python-flint 的环境中，从仓库根目录运行下列命令。加选项 --full 可显示所选阶的完整整数。有限表中的公因数频率不能推出全阶估计。

~~~powershell
py -3.12 -B experiments/results/2026-11-23-turks-head/adjacent_denominators.py 30 60 120 180 240 300 450 --scan-to 450
~~~
