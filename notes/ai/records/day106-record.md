# Day 106 每日记录

日期：2026-12-06。主题：建立实验对照表与防覆盖输出路径，固定第 16 周对照基准。

用户在 `scripts/train_resnet.py`、`scripts/eval_baseline.py` 和 `notes/experiment.csv` 完成第 16 周对照实验的工程准备：

1. **防覆盖输出改造（`scripts/train_resnet.py`）**：
   - 在 `config` 新增 `"exp_name"` 与 `"out_dir": "output/"`，自动确保输出目录存在；
   - 将最佳模型、checkpoint、每轮日志 CSV 与 `out_plt()` 曲线图路径统一按 `config["exp_name"] + "_" + device` 区分命名（例如 `output/model_<exp>_<device>.pth`、`output/record_<exp>_<device>.csv`、`output/loss_curve_<exp>_<device>.png`）；
   - 将此前基线权重另存保留为 `output/model_week14_mac.pth`（原 `output/record.csv` 亦保留未动），同时在 Mac MPS 跑通 1 轮 `day106` 冒烟测试，独立生成 `output/modelday106_mps.pth`、`output/last_checkpointday106_mps.pth` 和 `output/record_day106_mps.csv`（epoch 1: `train_loss 3.1582`, `val_loss 3.1352`）；
   - 测试后已将 `config` 恢复为对照基准 `batch_size=16`、`epochs=40`、`resume=False`，并修复 `out_plt()` 曲线图路径避免后续继续覆盖 `baseline_loss_curve.png`（首次冒烟测试曾覆盖该 PNG，原 40 轮数据仍在 `output/record.csv`）。
2. **评估入口与实验对照表**：
   - 在 `scripts/eval_baseline.py` 新增 `"model_path"` 配置键（当前保留 `"output/model.pth"` 占位，用户明确表示后续评估具体实验时自行填写；`train_resnet.py` 第 157 行续训占位 `"output/xxx.pth"` 同理保留）；两份脚本均通过 `py_compile` 语法检查；
   - 新建 `notes/experiment.csv`，登记第一条基线对比行 `week14_mac`（`size=128, weight_decay=0, best_val_loss=1.3067, val_acc=72.35%, macro_f1=0.7228`，注：`data_aug` 记为 `none`，实际基线包含 `train_flip=0.5`）。

当日问答涵盖“数据增强”的常用英文写法（`data augmentation` / `aug` / `transforms`）、`weight_decay` 的 L2 正则化含义及确认当前 `torch.optim.SGD` 默认 `weight_decay=0`。

按当前范围核心完成，未代写核心代码，未操作 Git。下一学习日为第 16 周 Day 107（做一项数据增强对比实验，记录配置和验证结果）。
