# Day 125 每日记录

日期：2026-12-16。主题：第 18 周第 6 天——OpenCV 进阶可视化与工具函数封装（中文标签与半透明掩膜叠加）。

1. **工具函数封装与联动测试**：
   - 用户在 [scripts/opencv/cv.py](../../../scripts/opencv/cv.py) 中完成三个可复用可视化工具函数的封装与联动测试：
     - `read_image(path)`：封装 `np.fromfile(str(path), dtype=np.uint8)` + `cv2.imdecode` 支持中文路径读图；
     - `draw_box_cn(img, box, label, color, font_size)`：结合 OpenCV 画边框与 PIL（`msyh.ttc` + `draw.textbbox` + 实心底色条 + 顶部防越界）绘制清晰的中文角色标签（`"汐见萤 0.96"`）并返回 BGR 图；
     - `apply_mask(img, mask, color, alpha)`：构造布尔矩阵 `mask` 并用 `cv2.addWeighted(canvas, 1-alpha, overlay, alpha, 0)` 实现半透明掩膜叠加，串联输出 `output/opencv/day125_bbox.png`。
2. **调试与知识点梳理**：
   - 理清 OpenCV（`ndarray` / BGR）与 PIL（`PIL.Image` / RGB）之间「`cv2.cvtColor` 管通道顺序、`Image.fromarray` / `np.array` 管对象类型」的两步互转原则；
   - 排查并修正先转回 `canvas` 后写字导致文字丢失、`draw` 误传给 `cvtColor` 以及 `apply_mask` 误传原图 `img` 覆盖前序画框的问题。
3. **思考题验收**：
   - 两题全对：`addWeighted` 提高 `overlay` 权重至 `0.8` 掩膜更浓；`OpenCV -> PIL -> OpenCV` 漏掉一次颜色转换会导致存图红蓝通道反转偏色。

Day 125 已完成，不自动执行 Git 提交或推送；下一项为第 18 周 **Day 126**（第 18 周复盘 / 机动日，整理 week 18 总结或休息）。
