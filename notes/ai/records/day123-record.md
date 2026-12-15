# Day 123 每日记录

日期：2026-12-15。主题：第 18 周第 4 天——OpenCV 缩放与 ROI 裁剪。

1. **代码整合与缩放裁剪实践**：
   - 用户将 OpenCV 每日练习统一整合至 [scripts/opencv/cv.py](../../../scripts/opencv/cv.py)（含 `day122()` 与 `day123()`）；
   - 在 `day123()` 中通过 `np.fromfile` + `cv2.imdecode` 读取 `data/raw/汐见萤/millsage_hotaru_003.webp`，提取 `h, w = img.shape[:2]`，完成固定尺寸缩放 `cv2.resize(img, (224, 224))`、按比例缩半 `cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)` 及比例坐标 ROI 切片 `img[y1:y2, x1:x2]`，并用 1×4 子图对比输出。
2. **思考题验收与纠偏**：
   - 准确写出 OpenCV ROI 切片 `roi = img[y1:y2, x1:x2]`；
   - 重点纠正 `img.shape`（`(H, W, C)` 先高后宽）与 `cv2.resize(img, (W, H))`（先宽后高）顺序相反的常见坑，确立「NumPy 形状与切片先 y 后 x、OpenCV 函数传参先 x 后 y」口诀，并提醒 Matplotlib 显示前需做 BGR→RGB 转换。

Day 123 已完成，不自动执行 Git 提交或推送；下一项为第 18 周 **Day 124**（OpenCV 绘制边框与英文标签）。
