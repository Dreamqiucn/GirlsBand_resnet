# Day 97 每日记录

日期：2026-12-02。主题：用独立入口加载基线模型，查看验证样本预测及训练/验证曲线。

用户在 `scripts/train_resnet.py` 顶层抽离出 `build_resnet(num_classes=config["num_classes"])`（由训练和评估脚本共同复用），并新建独立评估脚本 `scripts/eval_baseline.py`，只读取 `data/manifests/val_csv.csv`（共 669 张图，未触碰 `test_csv.csv`）：

1. **加载最佳权重并验证整体指标**：加载 `output/model.pth`（`weights_only=True`），切至 `resnet.eval()` 并配合 `torch.no_grad()`。过程中排查并修复了三处问题：补齐 `model.pth` 加载、修复 `tensor.to(device)` 未重新赋值导致的设备不一致报错，以及将 `val_loss` 累加与除数从批均值改为按 `images.size(0)` 加权再除以 `len(val_loader.dataset)`。
2. **Mac MPS 实测结果**：在 Conda Python（`mps` 设备）跑通全量 669 张验证图片，输出 `平均loss 1.3067176795059254`（与 40 轮训练日志 `output/record.csv` 第 32 轮最低记录 `1.3067176798177584` 精确一致）、验证准确率 `0.7234678624813154`（72.35%，约 484/669）。
3. **验证样例预测与训练曲线产出**：
   - 使用 `pd.read_csv` 与 `dict(zip(df["class_id"], df["label"]))` 建立编号到角色名映射，遍历全部 669 张验证样本保存至 `output/val_result.csv`（列为 `人物`、`预测`、`结果`）；
   - 生成 `output/baseline_loss_curve.png`（40 轮 `train_loss` 与 `val_loss` 曲线，独立查看图像排版与图例清晰正常；画图逻辑在脚本外运行产出，未并入 `eval_baseline.py`）。

当日问答涵盖：`import` 模块名与 `from ... import ...` 作用域及 `if __name__ == "__main__":` 机制、`num_classes` 参数复用与默认值的意义、独立评估只需跑 1 遍验证与训练每轮验证的区别、Pandas 构建角色编号映射字典、`unsqueeze(0)` 与 `torch.cat` 拼接、以及 `print` 中的三元条件表达式写法。

已完成当前任务并实测通过，未代写核心学习代码，未操作 Git。下一学习日为 Day 98（第 13 周休息或可选补漏）。
