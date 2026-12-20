# Day 131 每日记录

日期：2026-12-20。主题：第 19 周第 5 天——打通「单框裁剪 → ResNet-18 识别」。

1. **跨阶段全链路首次跑通**：
   - 用户亲手编写并运行 [scripts/yolo_resnet.py](../../../scripts/yolo_resnet.py)，串起 `anime_head_n.pt`（检测 `1 head`）→ OpenCV `img[y1:y2, x1:x2]` 切片裁头 → 严格对齐 `configs/model.json` 预处理（`BGR2RGB` + `resize(224, 224)` + `permute(2, 0, 1)` + `/255.0` + `unsqueeze(0)`）→ 第一阶段手写 `ResNet-18`（`data/models/final.pth`），在全身立绘 `data/raw/汐见萤/millsage_hotaru_001.webp` 上成功输出 **`预测: 汐见萤`**。
2. **调试与知识点梳理**：
   - 排查修复 `yolo_model(img)` 漏取 `[0]`、`configs["classes"]` 字符串键转整数键、以及不能直接用概率张量 `probs` 当字典键的问题；
   - 打通第一阶段 `DataLoader` 与推理输入的关系：明确 `labels` 只在训练/评估算 loss 时使用，模型本身只接收 `(B, C, H, W)` 图像 batch；
   - 复核预处理形状变化：`permute(2, 0, 1)` 将 `(224, 224, 3)` 变为 `(3, 224, 224)`，`unsqueeze(0)` 再变为 `(1, 3, 224, 224)`（即 `(B=1, C=3, H=224, W=224)`）。

Day 131 已完成，不自动执行 Git 提交或推送；下一项为第 19 周 **Day 132**（实现多人物同框自动识别流水线）。
