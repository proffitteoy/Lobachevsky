# Rodrigues 线路一：合并交付（2026-10-18）

本包包含上一阶段的完整数学推导、交叉审查、精确数论验证脚本与结果，以及继续推进阶段的首活跃带扫描脚本、阶段扫描日志和小规模独立精确对拍。

**数学状态：尚未证明 Milnor 猜想 B；完整分母净量的无界获胜子列仍未建立。**

`previous/` 保存上一轮冻结文档及核验材料。
`continuation/` 保存新阶段扫描脚本与已有结果。
`continuation/first_band_t1_full_scan.log` 是扫描运行到某阶的进度日志，不是完整扫描结果。
`continuation/first_band_t1_small_scan.json` 是有限范围真实数据。

重现小规模核验：进入 `continuation/` 执行 `python verify_t1_scan.py`。
执行扩展扫描：`python scan_first_band_t1.py --max-M 100 --max-m 600 --output full_scan.json`。
有限计算无法排除无限稀疏获胜子列。
