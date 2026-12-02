# Day 97：用独立入口加载基线模型，查看验证样本预测及训练/验证曲线

布置日期：2026-12-02。状态：已完成。建议运行环境：Mac 本地即可（只做推理和画图，不需要重新训练；核心代码由你自行编写，不操作 Git）。

## 当前起点

结合 `notes/ai/progress_record.md` 与当前工作区文件：
- 已完成 **Day 96**（checkpoint 保存与续训验证）；
- 你的本地 `output/record.csv` 已完整记录 **40 轮**训练与验证日志（训练 loss 最低降至 `0.0215`，最低验证 loss 为第 32 轮的 `1.3067`），`output/model.pth` 已保存最佳验证权重；
- `scripts/train_resnet.py` 目前把 `resnet = nn.Sequential(...)` 直接写在 `if __name__ == "__main__":` 下面，且有本地未提交的 40 轮配置改动。

## 今天的目标

写出一个**不依赖重新训练**的独立评估/查看入口（只看验证集 `data/manifests/val_csv.csv`，**严禁碰 `test_csv.csv`**），完成两件事：

1. **抽离模型构建函数（方便训练和评估共用）**
   - 在 `scripts/train_resnet.py` 顶层抽一个函数（例如 `def build_resnet(num_classes=29):`），把原本 `if __name__ == "__main__":` 里的 `resnet = nn.Sequential(...)` 放进去并返回模型；
   - `train_resnet.py` 自己也改成调用这个函数，保证两边网络结构完全一致。
2. **新建独立脚本（例如 `scripts/eval_baseline.py`）**：
   - **加载最佳模型看验证集表现与具体样例**：
     - 导入 `build_resnet` 和 `CharacterDataset`，加载 `output/model.pth`（`map_location=device, weights_only=True`），切到 `eval()` 并包在 `with torch.no_grad():` 里；
     - 遍历全部 669 张验证图片，打印整套验证集的平均 `val_loss` 和准确率，核对 `val_loss` 是否与 `output/record.csv` 里的最低值（第 32 轮约 `1.3067`）一致；
     - 从验证集中抽取若干张图片（例如前 6~8 张，或每类抽几张），读取清单里的角色名映射（`class_id -> label`），打印每张图的**真实角色名**、**模型预测角色名**（可顺便带上置信度概率或对错标记）。
   - **绘制训练/验证 loss 曲线**：
     - 用 `pandas` 读取 `output/record.csv`，用 `matplotlib` 在同一张图上画出 `train_loss` 和 `val_loss` 两条曲线（加上中文标题、横纵坐标标签和图例），保存为 `output/baseline_loss_curve.png`。

## 验收标准

- Mac 上独立运行该评估脚本通过：
  - `val_loss` 与 `output/record.csv` 最低记录一致，打印出验证集整体准确率；
  - 终端清晰输出若干验证集样例的真实角色名与预测角色名；
  - 成功生成 `output/baseline_loss_curve.png`，两条曲线清晰可读。
- 未读取 `data/manifests/test_csv.csv`。

## 记录约定

验收完成并确认结束当天任务后，再统一写入 `day97-record.md` 与 `progress_record.md`；不代写核心代码，不主动执行 Git 提交或推送。

## 收尾

2026-12-02 已完成。用户在 `scripts/train_resnet.py` 抽离 `build_resnet`，在 `scripts/eval_baseline.py` 加载 `output/model.pth` 遍历全部 669 张验证图，Mac MPS 实测平均 `val_loss = 1.3067176795`、准确率 `72.35%`，并产出 `output/val_result.csv` 与 `output/baseline_loss_curve.png`。见 [Day 97 记录](../records/day97-record.md)。
