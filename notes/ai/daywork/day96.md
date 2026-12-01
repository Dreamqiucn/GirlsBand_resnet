# Day 96 保存 checkpoint 并续训

布置日期 2026-12-01。核心练习已完成。

继续在 `scripts/train_resnet.py` 上写。Day 95 的 `model.pth` 留作验证 loss 最低时的权重。今天新增一份按轮更新的 `last_checkpoint.pth`，用于恢复最近完成的一轮。短测的最佳权重和 CSV 一并写入 `output/resume_smoke`，用 `Path.mkdir(parents=True, exist_ok=True)` 创建目录。

1. 每轮训练和验证结束、更新 `best_val` 并追加本轮日志之后，保存字典。包括 `epoch=epoch + 1`、`model_state_dict=resnet.state_dict()`、`optimizer_state_dict=optimizer.state_dict()`、`best_val` 和 `record`。保存的 `epoch` 是已跑完的轮数。
2. 训练开始前，默认 `start_epoch=0`。通过一个开关决定是否续训。续训时先构建模型和优化器，再用 `torch.load(checkpoint_path, map_location=device, weights_only=True)` 读取 checkpoint，分别调用 `load_state_dict()`，并恢复 `start_epoch`、`best_val` 和 `record`。外层循环改为 `range(start_epoch, config["epochs"])`，日志显示的轮次仍然是 `epoch + 1`。
3. 先关闭续训、设置总轮数为 1，完整跑一轮并退出脚本。接着打开续训、把总轮数设为 2，再运行脚本。

验收时第二次运行直接显示第 2 轮。CSV 里依次有第 1、2 轮两行，新 checkpoint 记录完成了 2 轮。恢复时 SGD 的动量和历史最佳验证 loss 都延续下来。

实际 checkpoint 已记录完成 4 轮，CSV 与 checkpoint 的历史一致。用文件副本在临时目录做了单批短测，成功从第 5 轮开始并追加日志。
