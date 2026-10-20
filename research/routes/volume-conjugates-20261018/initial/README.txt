Milnor 猜想 B：线路⑤研究结果与复算包
日期：2026-10-18
基线提交：c1415b65b05e3f5e670587fd0ad5226419b377ad

证明状态
========
本次没有完成一般 N 的 Milnor 猜想 B。
已证的新结果是二次幂权的精确 2 赋值、同域整数平方根、全正 Z、
统一共轭误差、增长阶真实高度下界、指定范围内截断证书失效定理、
实际差值的相对结果式与模 p 约束、部分方向的完整签名，
以及 N 为二次幂时不限制滤波阶增长的谱高度下界。
所有结果均有精确量词、完整推导和独立复核记录。

尚未证明的是：从每个固定非零 q 的指定体积关系 Xi_1=0，
推出某个合法参数的真实 Norm(Y-1) 或 Norm(Z-1) 的绝对值严格小于 1。
请勿把本包的数值检查或条件性终点登记为主猜想已证。

阅读顺序
========
1. route5-deliverables/route5_full_conjugate_report.pdf
   共 35 页。正文说明结果与实际范数目标，附录 A--D 给逐步证明。
2. route5-audit/ 中三份 REVIEW_ZH.md 是独立证明审查记录。
3. Lobachevsky-route5/ 是使用过的锁定源文件副本，不是完整 git 仓库。
   它保留原有整性、统一非零性、regulator 输入及奇分母有理约化。
4. 各脚本旁的 JSON 是当时保留的原始验证结果。
   all-embeddings-results-v1.json 是数值稳定性修订前的记录；
   在大对数处它可能把极小收缩量舍入为零，后续版已修复。

复算
====
建议 Python 3.12。所有精确算术检查只依赖 Python 标准库。
在解压后的根目录运行：

    python run_checks.py --output route5-recomputed

可选的全部实共轭 100 位浮点诊断需要 mpmath 1.3.0：

    python -m pip install -r requirements.txt
    python run_checks.py --numerical --output route5-recomputed-with-numerics

runner 将代码复制到独立临时目录，并将新结果保存到指定的新目录。
已有证据不会被覆盖。每一项通过后汇总到 run-summary.json。
精确平方根的两个完整最小多项式和整数范数还会与随附记录逐项比较。

具体计算边界
============
- weights.py：精确有理求积权、整化与 2 赋值。全 n 定理在证明中。
- exact_square_root.py：有理圆分商环中的两个完整轨道；计算最小多项式
  和 Norm(Y-1)、Norm(Y+1)，没有浮点。
- verify_crt.py、verify_y_crt.py：精确根阶、相位、CRT、相对单位范数、
  X=1 评价与有关有限域身份；不声称重构了全部参数的有理整数范数。
- verify_signatures.py：纯整数取整公式，九组共 3512 个实嵌入。
- route5-spectral-coefficient-check.py：三组精确整数弦系数与有理投影。
- all_embeddings.py：mpmath 100 位诊断；含独立体积主项、全部实共轭、
  有限处范数对照、平方根正负分流及已精算的两个实际整数范数。
  这些是浮点诊断，不是区间证明；没有一个案例假定实际体积关系为零。

报告重建
========
已经包含完整 .tex 和各附录 .tex，可在 route5-deliverables/ 中运行两次：

    xelatex -interaction=nonstopmode -halt-on-error route5_full_conjugate_report.tex

从数学源笔记重新转换并编译：

    python route5-deliverables/build_report.py

后一方式还需要 pandoc。所用 TeX 包包括 fontspec、amsmath、amssymb、
mathtools、mathrsfs、geometry、booktabs、longtable、hyperref、xurl。
中文字体 Noto Sans CJK SC 随包附带，其 SIL Open Font License 在
route5-deliverables/fonts/LICENSE.txt。等宽字体使用 DejaVu Sans Mono。
数学正文字体来自标准 TeX 发行版。

来源与完整性
============
原仓库：https://github.com/proffitteoy/Lobachevsky
全部源文件定位到上述固定提交，未声称修改或提交了远端仓库。
SHA256SUMS.txt 记录随附文件的 SHA-256 值。
本包不含访问凭据、运行环境或第三方 Python 库源码。
