# Day 108 每日记录

日期：2026-12-07。主题：正则化与学习率调度对比实验（`day108reg`），统一 `img_size` 参数并分析结果。

当天先将 Mac 本地分支快进合并至 `origin/main`（`88341ae day107`），保留本地 `notes/progress.md` 未动；随后用户在 `scripts/character_dataset.py`、`scripts/train_resnet.py` 和 `scripts/eval_baseline.py` 完成工程与实验改造：

1. **统一 `img_size` 参数与 Mac 提速**：
   - 将 `CharacterDataset(path, img_size, transform=None)` 改为支持动态输入尺寸，修复了无默认参数不能置于默认参数之后导致的 `SyntaxError`；
   - 在 `scripts/train_resnet.py` 接入 `"img_size": 128`、`"weight_decay": 5e-4`、`CosineAnnealingLR(optimizer, T_max=40)`（每轮末尾 `schedualer.step()`）、`torch.amp.autocast(device_type=device, dtype=torch.bfloat16)` 混合精度并注释每批刷屏打印，`eval_baseline.py` 同步传入 `train_config["img_size"]`。
2. **`day108reg` 40 轮实测与交叉验算（Mac MPS，约 11 分钟）**：
   - 保持 `img_size=128`、40 轮、`batch_size=16`、相同 `train_csv.csv`（3,204 张）/`val_csv.csv`（669 张，未碰 `test_csv.csv`）及与 `day107aug` 相同的安全数据增强，仅新增 `weight_decay=5e-4` 与 `CosineAnnealingLR`；
   - 训练日志 `output/day108reg/record_day108reg_mps.csv`：第 27–40 轮验证 loss 稳定维持在 `0.79..0.84`，第 40 轮 `train_loss = 0.0718`、`val_loss = 0.7897`（不再出现 `day107aug` 第 34 轮后反弹至 `0.9668` 的后期震荡）；`output/day108reg/loss_curve_day108reg_mps.png` 视觉查看正常；
   - `eval_baseline.py` / `eval_metrics.py` 全量 669 张 `float32` 评估与交叉验算：`val_loss = 0.7888`（较 `day107aug` `0.8655` 下降 `0.0767`）、`val_acc = 80.12%`（`536/669`，较 `day107aug` `79.97%` 微升）、`Macro-Precision = 0.8036`、`Macro-Recall = 0.8002`、`Macro-F1 = 0.7966`；成绩已登记至 `notes/experiment.csv`（`day108_reg_mps` 行；注：表中 `data_aug` 简记为 `"加上weight_decay"`，实际同时保留了 107 增强与余弦退火）。
   - 另记：用户提到此前在 Windows 上试跑 `224×224` 时曾见 `val_loss` 降至约 `0.7`，待后续在 Windows 补全同口径评估与表格记录。

当日问答涵盖：Python 函数默认参数排序语法、`reg`（regularization）与 L2 `weight_decay` 限制权重膨胀的原理、Mac MPS 下 `bfloat16` `autocast` 提速手段、以及为何测试集 `test_csv.csv` 哪怕不参与梯度更新也必须在 Day 111 锁模后再一次性使用（防模型选择偏差）。用户准确总结：`weight_decay` 起作用且学习率后期降低使曲线后半段稳住、loss 进一步降低。

已完成当前任务并实测通过，未代写核心学习代码，未操作 Git。下一学习日为第 16 周 Day 109（理解预训练与迁移学习，可做小规模参考对比；最终仍保留自己搭建并训练的 ResNet）。
