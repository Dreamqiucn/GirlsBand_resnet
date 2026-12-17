# Day 128 每日记录

日期：2026-12-17。主题：第 19 周第 2 天——解析 YOLO 输出数据结构（提取 `boxes.xyxy` / `conf` / `cls`）。

1. **数据结构解析实测**：
   - 用户在 [scripts/yolo/YOLO_basic.py](../../../scripts/yolo/YOLO_basic.py) 新增 `day128()`，对 `data/raw/millsage.webp` 执行推理后打印 `boxes.xyxy.shape`（`(5, 4)`）、`boxes.conf`（`[0.8780, 0.7912, 0.7675, 0.7612, 0.2645]`，`cuda:0`）与 `boxes.cls`；
   - 使用 `for box in boxes:` 配合 `map(int, box.xyxy[0].tolist())`、`float(box.conf[0])`、`int(box.cls[0])` 与 `model.names[cls_id]` 逐框提取坐标、宽高与类别，并统计 `person` 且 `conf >= 0.5` 的数量（`4`，直观发现大贝斯遮挡导致蓝发成员置信度仅 `0.2645`，为后续 Day 130 模型选型提供一手依据）。
2. **知识点与思考题验收**：
   - 明确 `boxes.xyxy` 默认为浮点坐标，数组切片与 OpenCV 画框必须转 `int`（理解 `map(int, ...)` 批量转换）；
   - 理解 GPU 张量（`cuda:0`）不能直接 `.numpy()`、必须先 `.cpu()` 搬回 CPU 内存（而 `.tolist()` 自动兼容）；
   - 顺带理清 Python 逻辑与 `and`（支持短路、低优先级）与按位与 `&`（无短路、高优先级、仅适用于 NumPy/Pandas 数组筛选）的区别，以及 Ultralytics 8.4.244 批量列表输入与底层中文路径兼容机制。

Day 128 已完成，不自动执行 Git 提交或推送；下一项为第 19 周 **Day 129**（YOLO + OpenCV 自定义绘制：把解析出的框与标签用自己的工具函数画回原图并练习阈值过滤）。
