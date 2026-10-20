# 自然周期矩阵的一般非零性

本包对应 Lobachevsky 的线路④。REPORT_ZH.md 给出任意 N≥3、任意固定非零有理 q 的原自然矩阵充分大阶非零性证明；Milnor 猜想 B 的完整整数范数反证仍未完成。

阅读顺序：REPORT_ZH.md → identity_checks.json → signed_probe_results.json。

check_new_identities.py 检查精确有限身份，包括奇数模数、奇异 Schur 首块和整数轨道留数。check_signed_determinants.py 用 Arb 重算真实有符号行列式。它默认重算 n=20,60,120,240；240 阶可能需要数分钟。

运行环境：Python 3.12，依赖版本见 requirements.txt。先安装依赖，再在当前目录运行：

    python check_new_identities.py --output /tmp/route4-new-identities.json
    python check_signed_determinants.py --output /tmp/route4-new-signed.json

输出路径必须不存在。不要用新运行覆盖冻结 JSON。检查依赖 Python 断言，不使用 -O 或 PYTHONOPTIMIZE。全部有限计算都不替代正文的一般证明，也不证明相位衰减的渐近率。

SOURCES.json 记录核对的原仓库版本、文件路径和 Git blob；CHECKSUMS.json 记录本包各文件的 SHA-256。

原仓库建议接入位置：
research/routes/natural-global-nonvanishing-20261018/

本包没有把未完成的范数收尾标为已完成。

