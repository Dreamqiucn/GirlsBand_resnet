# Day 133 每日记录

日期：2026-12-22。主题：第 19 周第 7 天——第 19 周轻量复盘（YOLO 检测 + 多人物识别收官）。

1. **本周产出回顾（Day 127–132）**：
   - 安装 `ultralytics 8.4.244`（保持 `torch 2.14.1+cu130` CUDA 完好），完成 `boxes.xyxy / conf / cls` 解析与 OpenCV 自定义中文绘制（[scripts/yolo/YOLO_basic.py](../../../scripts/yolo/YOLO_basic.py)）；
   - 横向对比 `coco_person` / `anime_person` / `anime_head` 并锁定 `anime_head_n.pt`（5 人合照 `5/5` 零重叠、`0.88–0.90`）；
   - 在 [scripts/yolo_resnet.py](../../../scripts/yolo_resnet.py) 串通第一阶段手写 `ResNet-18`，在 5 人合照 `data/raw/millsage.webp` 上达成 **5/5 全中**（[output/yolo/resnet.png](../../../output/yolo/resnet.png)）。
2. **聊天快问快答复核（3 题）**：
   - 第 1 题准确说明锁定 `anime_head_n.pt` 的核心原因（专检动漫头部、抗遮挡/换装干扰）；
   - 第 2 题准确答出 NumPy 只认 CPU 内存，CUDA 张量需先 `.cpu().numpy()`；
   - 第 3 题准确答出必须从 `img` 裁剪、往 `canvas` 画框（避免裁进上一轮画出的边框与文字），并补充了 `max(0, ...)` / `min(w/h, ...)` 防越界的工程作用（防止贴边或外扩框产生负下标导致切出空图崩溃）。

Day 133 已完成，第 19 周正式收官，不自动执行 Git 提交或推送；下一项为第 20 周 **Day 134**（SAM 环境准备与最小像素分割推理）。
