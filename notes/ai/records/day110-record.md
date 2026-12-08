# Day 110 每日记录

日期：2026-12-08。主题：用 Pandas 汇总实验，用 Matplotlib 绘图，比较效果与代价。

用户在 `scripts/plot_experiment.py` 读取已整理至 `data/experiment.csv` 的 7 组完整实验记录（5 组手写 ResNet + 2 组预训练微调参考），完成数据清洗与双子图对比绘制：

1. **Pandas 清洗与汇总**：用 `str.rstrip("%").astype(float)` 将百分比字符串转成 `acc_num`，用 `pd.to_numeric(..., errors="coerce")` 将 `"没测"` 转成 `NaN`，计算并打印各组相对基线 `week14_mac` 的准确率提升 `delta_acc`（依次为 `0.00, +7.62, +13.55, +7.75, +12.25, +18.38, +22.25`）。
2. **Matplotlib 双子图对比（`output/plot_experiment.png`）**：
   - 过程中排查并修复了三处绘图问题：传字符串列 `val_acc` 导致柱高乱排（改回 `acc_num`）；下子图 `iloc[6:]` 只画 6 根柱子配合 `set_xticklabels(7个名字)` 导致最后一根 `0.19` 被错标成 `transfer_mps`（改为 `iloc[5:]` 并改用 `tick_params(rotation=20)`）；以及 `set_ylim(50, 120)` / `(0, 1.6)` 顶部留白与 `bar_label` 柱顶数值显示；
   - 独立查看 `output/plot_experiment.png`：7 组柱子完整、蓝色（`resnet`）与橙色（`预训练`）图例清晰不遮挡、中文标签正常显示。
3. **效果与代价分析**：
   - 用户准确概括出提升最大的两步是**安全数据增强 `aug`**（打破死记硬背）与 **`224×224` 分辨率**（提高细节清晰度，代价为计算量与内存开销成倍增加）；明确预训练模型（`94.60%`）虽高但不能替代自己手写 ResNet 交卷；并表示倾向选择 `day108reg224` 作为冠军候选（待 Day 111 与 `day107aug224` 综合复核后最终锁定）。

当日问答还涵盖 Git 进阶操作梳理（`branch`、`fetch/pull`、`stash`、`tag`、`restore/reset/revert` 及 `submodule`）以及 Matplotlib `fmt="%.2f%%"` 格式化与 `iloc` 0 下标规律。

已完成当前任务并实测通过，未代写核心学习代码，未操作 Git。下一学习日为第 16 周 Day 111（根据验证集确定最终模型，锁定权重、预处理、类别映射与配置）。
