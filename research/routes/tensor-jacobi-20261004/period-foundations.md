# N12 的原 period 与本包实际辅助数

令 K=Q(√3)，Q_1(t)=1−√3t+t²、Q_5(t)=1+√3t+t²，R(t)=1+t^6。两 Q 都整除 R。定义

ξ_i=∫_0^1∫_0^1 dxdy/Q_i(xy)。

若 Λ(θ)=−∫_0^θ log|2sin u|du，则正弦级数给 ξ_i=4Λ(iπ/12)，i=1,5。本包研究假设 ξ_q=q_1ξ_1+q_5ξ_5=0 下的辅助数；不证明该关系不可能。

给固定非零整数 q，w_i=|q_i|，正号取 a_i=0、负号取 a_i=6，零项略去。置

ρ_q(t)=Σ_i w_i t^(a_i)/Q_i(t)。

ρ_q 在两个实嵌入、开方形上均正。若 W=Σw_i，则 W(xy)^6/4≤ρ_q≤4W。由 t^6/Q_i=R/Q_i−1/Q_i，其 period 系数分别为±ξ_i，没有增加其它未知 period。

取 B=(1,x^12,…,x^(12k),y^12,…,y^(12k))。其 Gram 是 B_q^0+ξ_q J，其中 B_q^0∈Mat(K)，J=1⊕[[0,I_k],[I_k,0]]。这里 J 不是秩一矩阵。

有限部分可直接构造。令 z=±√3，α_n=U_(n−1)(z/2)，H_l(m)=Σ_(n=1)^m α_n/n^l，H_l(0)=0。α_(n+12)=α_n、α_(n+6)=−α_n。对 shift a=0或6、ε=1或−1，r,s均为12倍数时，单源有限部分是

B^0(r,r)=−ε H_2(r+a)，
B^0(r,s)=ε[H_1(s+a)−H_1(r+a)]/(s−r)，r≠s。

这些式子包括a6的固定有限部分H_2(6)。它们由 1/Q 的周期幂级数和部分分式直接推得。

本包取 u=x^12、v=y^12，整数 shifted-Legendre tensor P；B(P) 是 uv=1 的 Laurent 余式，g=B(P)−P。因为 uv−1=(xy)^12−1 是 R 的倍数，g被每个 Q_i 整除。因此

D_ij=∫∫g_i g_jρ_q，E_ib=∫∫g_i B_bρ_q

全在K，且D在两个实嵌入严格正定。实际辅助数为

b_q=det(B_q^0−E^T D^−1E)∈K。

若指定嵌入 ξ_q=0，该数是原正 Gram 的严格正 Schur determinant，所以非零。其它实嵌入的去-period矩阵通过真实正 Schur 与 ξ_(q,σ)J 比较得到 exp(O_q(k log k)) 上界。

任意整 row clearers c_b、ell_i 使完整矩阵

diag(c_b,ell_i)[B_q^0,E^T;E,D]

整化后，严格有 b_q=Z/[C det(diag(ell_i)D)]，Z∈O_K、C=∏c_b。本包的所有有限处分母结论都基于这一完整恒等式，保留 detD 的全部新分子素数。
