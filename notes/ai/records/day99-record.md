# Day 99 每日记录

日期：2026-12-02。主题：`accuracy`、`precision`、`recall`、`F1`，理解总体和各角色表现。

用户在 `scripts/eval_metrics.py` 读取 `data/manifests/val_csv.csv`（29 类 `class_id -> label` 映射）与 `output/val_result.csv`（669 条验证集预测结果），用 Pandas 计算总准确率、逐类 `TP`/`FP`/`FN`、`precision`、`recall`、`f1` 及 29 类 `Macro` 平均，按 `f1` 升序保存为 `output/val_metrics.csv`。

过程中排查并修复 Pandas 布尔筛选括号错位（`df["人物"==label]` -> `df["人物"]==label`、`KeyError: False`）以及 Macro 平均累加后需除以 `len(name)` 的问题；并讨论了 `precision` 与 `recall` 分母差异（及为何仅在 `Micro` 求和平均时三者相等）、`dict.values()` 遍历与 `sort_values` 用法。

**Mac Conda Python 实测与独立交叉验算结果**（29 类全部一致）：
- **总体准确率**：`0.7235`（72.35%）
- **29 类 Macro 平均**：`Macro-Precision = 0.7335`、`Macro-Recall = 0.7285`、`Macro-F1 = 0.7228`
- **最佳前 3 名**：`deepseek娘`（`F1=0.970`）、`仲町阿拉蕾`（`F1=0.933`）、`千石由乃`（`F1=0.895`）
- **最差前 3 名**：`汐见萤`（`P=0.667, R=0.286, F1=0.400`）、`gpt娘`（`P=0.435, R=0.714, F1=0.541`）、`三角初华`（`P=0.625, R=0.536, F1=0.577`）

**当前范围与问答补充**：
- 输出文件名为 `output/val_metrics.csv`，列名含 `"percision"` 拼写，且脚本末尾已计算 Macro 变量但注释了打印行；
- 读表讨论时用户准确指出 `汐见萤` 是漏认严重，对 `gpt娘` 误判成“容易被认成别人”，助手已纠正为 `Precision=0.435` 代表“其他角色容易被误认成 `gpt娘`”。

按当前范围核心完成，未代写核心学习代码，未操作 Git。下一学习日为第 15 周 Day 100（在验证集统计并绘制真实混淆矩阵，找最易混淆的角色）。
