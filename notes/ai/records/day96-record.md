# Day 96 保存 checkpoint 并续训

2026-12-01。用户在 `scripts/train_resnet.py` 实现按轮保存模型、SGD 状态、已完成轮数、历史最佳验证 loss 和日志。修正了续训时给空模型加载完整参数的问题，并通过 `optimizer.load_state_dict()` 恢复 SGD 动量。

检查工作区的 `output/last_checkpoint.pth` 和 `output/record.csv`，两份文件的历史都包含第 1 至第 4 轮且 loss 一致。当前最低平均验证 loss 为 2.184253，出现在第 4 轮，`output/model.pth` 与这一轮的权重逐项相同。

Mac MPS 上用文件副本进行续训短测，训练和验证各取一批，共用现有脚本的常规入口。脚本从第 5 轮开始，保留此前四条日志并追加第 5 条，新 checkpoint 记录已完成五轮。工作区的训练产物保留用于后续学习。
