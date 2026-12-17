# Day 127 每日记录

日期：2026-12-17。主题：第 19 周第 1 天——YOLO 环境安装与首次目标检测推理。

1. **环境安装与 CUDA 核验**：
   - 在 `GirlsBand_resnet` 环境成功安装 `ultralytics 8.4.244`，核验原有 `torch 2.14.1+cu130` 与 `cuda: True` 完好无损。
2. **首次多人动漫图检测实测**：
   - 用户亲手编写并运行 [scripts/yolo/YOLO_basic.py](../../../scripts/yolo/YOLO_basic.py)，加载官方轻量权重 `data/models/yolo11n.pt` 对 5 人乐队合照 `data/raw/millsage.webp` 执行 `model(img, conf=0.25)` 推理，并将 `result.plot()` 默认画框结果保存至 `output/yolo/day127_result.png`。
   - 实测 5 位动漫角色均被成功框出为 `person`（同时在贝斯与人物遮挡处观察到一个置信度 `0.26` 的多余重叠框，为后续 Day 128–129 置信度阈值过滤与选型做好直观铺垫）。
3. **思考题验收**：
   - 准确答出 `results` 为列表（支持批量输入）故单图取 `results[0]`，以及官方 COCO 权重只能输出通用 `person` 类别、无法区分具体 29 位角色（需要后续串接第一阶段的 ResNet-18）。

Day 127 已完成，不自动执行 Git 提交或推送；下一项为第 19 周 **Day 128**（解析 YOLO 输出数据结构：提取 `boxes.xyxy` / `conf` / `cls`）。
