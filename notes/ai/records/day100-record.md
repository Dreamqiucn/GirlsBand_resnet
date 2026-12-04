# Day 100 每日记录

日期：2026-12-03。主题：在验证集统计并绘制真实混淆矩阵，找最易混淆的角色。

用户在 `scripts/eval_confusion.py` 读取 `data/manifests/val_csv.csv`（按 `class_id` 排序提取 29 个角色名 `labels`）与 `output/val_result.csv`，使用 `pd.crosstab` 并结合 `reindex(index=labels, columns=labels, fill_value=0)` 构造 29×29 混淆矩阵，随后转换为 NumPy 数组并用 Matplotlib 绘制热力图保存至 `output/val_confusion.png`（对角线及非零格子标出数字并按背景深浅切换黑白字色，横轴倾斜 45°）。

期间排查并修复了两处关键问题：`labels` 初版使用 `sorted()` 按字符编码重排导致作品分组打散，改为按 `class_id` 升序；错误统计列表初版放入单元素小字典导致无法排序，改为使用字典及 `groupby(["人物", "预测"]).size().sort_values(ascending=False)` 直接输出 Top 10 错认配对。

**Mac Conda Python 实测与图谱检查结果**：
- 独立查看 `output/val_confusion.png`，29 个中文标签完整无重叠，非零数字清晰可读（暂未加图表总标题与坐标轴名，不影响读取分析）；
- **Top 易混淆配对**：`汐见萤 -> gpt娘`（6 张）、`高松灯 -> 祐天寺若麦`（6 张）、`卢帕 -> 海老冢智`（4 张）、`若叶睦 -> 要乐奈`（4 张）、`三角初华 -> 和泉朋花`（4 张）、`立希 -> 井芹仁菜`（3 张）、`卢帕 -> 河原木桃香`（3 张）、`立希 -> 高松灯`（3 张）；
- **按真实角色错题数前三**：`若叶睦`（14）、`三角初华`（13）、`卢帕`（12）与 `河原木桃香`（12）。

当日问答涵盖：`reindex(index=labels, columns=labels, fill_value=0)` 保持作品顺序与补全方阵的作用、`ax.text(j, i, ...)` 先横后纵与 `cm[i, j]` 先纵后横的下标方向、`groupby.size()` 计数、以及 `val`（验证集数据）与 `eval`（评估动作/推理模式）的区分。用户结合热力图指出 `汐见萤` 与 `gpt娘` 配色相近、GBC 内部混认与统一画风相关。

已完成当前任务并实测通过，未代写核心学习代码，未操作 Git。下一学习日为第 15 周 Day 101（整理预测错误样例，分析人物大小、服装、画风或背景等可能原因）。
