# Day 132 每日记录

日期：2026-12-22。主题：第 19 周第 6 天——实现多人物同框自动识别流水线（`YOLO + ResNet-18`）。

1. **5 人乐队合照全中里程碑**：
   - 用户升级 [scripts/yolo_resnet.py](../../../scripts/yolo_resnet.py)，封装 `predict_crop(crop)`（严格对齐 `configs/model.json`，剥离 batch 维 `[0]` 返回 `(label, score)`）与多人循环识别（防越界、空图保护、低置信度 `< 0.35` 拒识为「未知」），成功在 `data/raw/millsage.webp` 上输出 [output/yolo/resnet.png](../../../output/yolo/resnet.png)；
   - 视觉核验 **5 位 `millsage` 成员全部认对（5/5，零重叠）**：从左到右依次为 **`琴平凪 0.67`**、**`滨崎茉幌 0.74`**、**`汐见萤 0.57`**、**`和泉朋花 0.92`**、**`伊泽枣 0.96`**，正式补齐第一阶段「多人同框无法识别」的核心短板。
2. **知识点与思考题验收**：
   - 准确答出必须从干净原图 `img` 裁剪、往 `canvas` 画框（否则会裁进上一轮已画上的边框和文字）；
   - 厘清 `softmax(...)[0]` 剥离 `B=1` 维与直接取 `(cls_id, probs[cls_id])` 的关系，以及多图/多头像批量送入 `torch.stack(tensors, dim=0)` 的构建方式。

Day 132 已完成，不自动执行 Git 提交或推送；下一项为第 19 周 **Day 133**（第 19 周复盘 / 机动日，随后进入第 20 周 SAM 提示式分割）。
