# Day 109 每日记录

日期：2026-12-07。主题：理解预训练与迁移学习（小规模参考对比，保留手写 ResNet 主线）。

用户在独立脚本 `scripts/transfer_test.py` 中加载官方 `torchvision.models.resnet18(weights=ResNet18_Weights.DEFAULT)`，将分类头替换为 `nn.Linear(model.fc.in_features, 29)`，复用 `CharacterDataset`（`img_size=128`）和与 `day108reg` 一致的安全数据增强（`RandomHorizontalFlip(0.5)` + `RandomResizedCrop(128, scale=(0.75, 1.0))` + `ColorJitter(brightness=0.2, contrast=0.2)`），使用 `SGD(lr=0.002, momentum=0.9, weight_decay=5e-4)`、`CosineAnnealingLR(T_max=15)` 和 `bfloat16` `autocast` 在 Mac MPS 上微调 15 轮（未改动 `scripts/train_resnet.py` 主线手写模型）。

过程中排查并修复了若干编写细节：`SGD` 需传 `model.parameters()`、微调学习率调回 `0.002`、`DataLoader` 补齐 `batch_size=16` 与 `shuffle=True`、`best_val_loss` 初始化为 `float("inf")`、`RandomCrop` 改回 `RandomResizedCrop`、`correct = 0` 初始化与 `schedualer.step()`、`tensor.to(device)` 赋值及变量拼写修正。

**Mac MPS 实测与独立复核结果**：
- 运行 15 轮保存最佳权重至 `output/transfer/model_resnet18_mps.pth`；
- 独立加载该权重在 `float32` 下遍历全部 669 张验证集（未碰 `test_csv.csv`）：`val_loss = 0.324537`，猜对 `607 / 669` 张，验证准确率 **`90.73%`**（同分辨率下较 `day108reg` 40 轮的 `80.12%` 高出 `+10.61%`，已登记至 `notes/experiment.csv` 的 `transfer_mps` 行作为外部参考对比）。

当日问答涵盖：为何对现有对照而言 `img_size=128` 仍可运行且更公平对比底座差异；预训练模型与微调（Fine-tuning）的概念区分；为何外部百万数据预训练仅作对比参考、最终考核仍保留自己手写并从零训练的 ResNet；以及关于当前成绩用于考核交付与 B 站演示视频的客观评估。

已完成当前任务并实测通过，未代写核心代码，未操作 Git。下一学习日为第 16 周 Day 110（用 Pandas 汇总实验，用 Matplotlib 绘图，比较效果与代价；并结合后续 Windows `224×224` 实验完成全组汇总）。
