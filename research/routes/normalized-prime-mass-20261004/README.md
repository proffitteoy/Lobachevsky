# 原 Mellin 商：正规化 prime-mass 二择

阅读 NORMALIZED_PRIME_MASS_ALTERNATIVE_ZH.md。主结论是全阶必要估计，已通过独立数学审读（前置输入及边界见主稿），不是 Milnor 猜想的证明或分母上界。

对 N12 的任意可能关系，若原商存在二次完整分母子列，则同一子列的 canonical Cauchy 正规化后小素数正 Smith 总量，加 cutoff 外实际共同理想抵扣，至少为 18n³+o(n³)。不能删除小素数项而声称新素数自身有三次下界。

执行 python check_exact_mass_partition.py 可复查三个原对象的精确乘积公式、cutoff 分拆、真正共同理想而非有理范数 gcd。有限结果只检验这些恒等式。检查器从本包 published/ 的固定字节副本读取；全部来源及输入 SHA-256 记在 INPUT_PROVENANCE.json。
