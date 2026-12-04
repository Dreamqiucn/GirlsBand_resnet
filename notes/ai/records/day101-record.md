# Day 101 每日记录

日期：2026-12-04。主题：整理预测错误样例，分析人物大小、服装、画风或背景等可能原因。

用户在 `scripts/eval_errors.py` 中用 `pd.concat([val_csv, result[["预测", "结果"]]], axis=1)` 将 `data/manifests/val_csv.csv` 与 `output/val_result.csv` 横向拼接，筛选错例 `err_val = val_all[val_all["结果"] == "错误"]` 导出为 `output/val_errors.csv`（共 185 条错例，含表头共 186 行），并统计作品内/作品外错误分布；随后随机抽取 8 张错例（`random_state=42`）用 Pillow 与 Matplotlib 绘制 `2×4` 网格图 `output/val_errors_grid.png`。

过程中先后排查并解决了四处 Pandas/Matplotlib 问题：`pd.concat` 漏传 `axis=1` 导致 1,338 行错位 `NaN`；`exclude_reason` 全为空值导致 `DataFrame.value_counts()` 自动丢弃全部行输出 `0`；循环初版未过滤 `err_val` 及 `.item()` 转字符串；以及第 36 行 `"data/raws/"` 路径拼写与 `err_val.to_csv` 导出顺序修正。

**Mac Conda Python 实测与看图分析结果**：
- **作品内 vs 作品外错认**：作品内认错 `56` 张，作品外认错 `129` 张（跨作品认错占约 69.7%）；
- **查看 `output/val_errors_grid.png` 的 8 张真实错图**：
  - 全身竖图压缩变形/人物占画面偏小（如 `三角初华 -> 和泉朋花`、`长崎素世 -> 海老冢智`）；
  - 纯背影、虚影或遮挡看不到正脸（如戴打工绿帽背影 `海老冢智 -> 卢帕`、暗光侧影 `安和昴 -> 井芹仁菜`）；
  - 强舞台光变色或特殊发型服装反差（如强蓝光 `千早爱音 -> 宫永野乃花`、扎马尾白衣 `若叶睦 -> 峰月律`、顶光泛灰 `立希 -> 高松灯`）；
  - 跨作品相似发色与服装撞车（如白发蓝瞳黑白裙 `汐见萤 -> gpt娘`）。
- 用户归因总结：主要是人物外观长得像及全身图人物占画面偏小所致。

已完成当前任务并实测通过，未代写核心学习代码，未操作 Git。下一学习日为第 15 周 Day 102（深入分析最主要的一类错误，不强行新增标注工作）。
