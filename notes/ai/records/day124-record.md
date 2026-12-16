# Day 124 每日记录

日期：2026-12-16。主题：第 18 周第 5 天——OpenCV 绘制边框与英文标签。

1. **代码实现与输出验证**：
   - 用户在 [scripts/opencv/cv.py](../../../scripts/opencv/cv.py) 新增 `day124()`，使用 `canvas = img.copy()` 防止原地改图污染原图；
   - 结合按比例模拟的检测框 `(x1, y1, x2, y2)` 完成绿色边框 `cv2.rectangle(canvas, (x1, y1), (x2, y2), (0, 255, 0), 2)`、`cv2.getTextSize` 测量文字宽高与基线偏移、实心标签背景条 `cv2.rectangle(..., -1)` 以及抗锯齿白色英文标签 `cv2.putText(..., cv2.LINE_AA)`，并以 BGR 格式直接保存至 `output/opencv/day124_bbox.png`。
2. **调试与知识点收获**：
   - 排查并修正误加 `BGR2RGB` 后再 `cv2.imwrite` 导致的色彩异常及 `(x1, x2), (y1, y2)` 坐标写串问题，强化「OpenCV 内部读写与画图全程保持 BGR，仅输出给 Matplotlib / PIL / PyTorch 前才转 RGB」的规则；
   - 厘清图像坐标系左上角为 `(0, 0)`、`cv2.rectangle` 传入 `(左上角, 右下角)`、`cv2.putText` 传入文字基线 `左下角`，以及 `(text_w, text_h), baseline` 用于精准贴合绘制文字底色条的用途。
3. **思考题验收**：
   - 两题全对：纯红实心矩形为 `(0, 0, 255)` 与 `thickness=-1`；`img.copy()` 用于避免改坏原图、`putText` 坐标指向左下角。

Day 124 已完成，不自动执行 Git 提交或推送；下一项为第 18 周 **Day 125**（OpenCV 进阶可视化与视频帧读取：中文标签绘制、半透明掩膜叠加与工具函数封装）。
