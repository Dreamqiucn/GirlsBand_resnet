# Day 95 根据验证集保存最佳模型

布置日期 2026-11-30。状态：核心完成。实际输出为 `output/model.pth` 和 `output/record.csv`。旧 CSV 记录的是 loss 总和，当前代码已改为平均值。见 [Day 95 记录](../records/day95-record.md)。

## 今日任务

继续使用 `scripts/train_resnet.py`。让训练脚本每轮完成训练、验证、写日志，并在验证 loss 刷新最低值时保存模型权重。

1. 每轮开头调用 `resnet.train()`，跑完 `train_loader`，得到按图片平均的 `train_loss`。
2. 同一轮训练结束后，用 `resnet.eval()` 切换 BatchNorm 等层的行为，在 `torch.no_grad()` 中遍历已有的 `val_loader`。图片和标签移到 `device`，只计算预测和 loss。验证集每批的 `loss.item()` 乘实际批大小后累加，最后除以实际验证图片数，得到 `val_loss`。批大小为 8 时，验证集 669 张共有 84 批，最后一批 5 张。
3. 轮循环外初始化 `best_val_loss = float("inf")`。如果本轮 `val_loss < best_val_loss`，更新最佳值，并通过 `torch.save(resnet.state_dict(), ...)` 保存到 `output/resnet_baseline/best_model.pth`。后续轮次验证 loss 更低时才覆盖。模型选择只参考验证集。
4. 将每轮的 `epoch,train_loss,val_loss` 写成 `output/resnet_baseline/history.csv` 的一行。输出目录可先用 `mkdir(parents=True, exist_ok=True)` 创建，CSV 表头每次新跑只写一次。

可以先用 1 轮验证能生成权重和日志，再用 2 轮观察比较逻辑。第 2 轮 loss 比第 1 轮低才更新权重，持平或升高时保留上一轮最佳模型。今天用验证 loss 一个指标就可以验收。

## 预期结果

每轮都有训练和验证 loss，并产生一条日志。运行结束后，`best_model.pth` 对应本次运行中验证 loss 最低的一轮。保留测试集用于最终评估。
