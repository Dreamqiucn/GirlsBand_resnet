# Day 122 每日记录

日期：2026-12-15。主题：第 18 周第 3 天——OpenCV 安装与图像读写（BGR/RGB 通道差异与中文路径读图）。

1. **环境安装与读写实践**：
   - 在 `GirlsBand_resnet` 环境成功安装 `opencv-python`（`cv2.__version__ == 5.1.0`）；
   - 用户亲手编写并运行 [scripts/opencv/cv_read_write.py](../../../scripts/opencv/cv_read_write.py)，使用 `cv2.imread` 读图、`cv2.cvtColor(..., cv2.COLOR_BGR2RGB)` 转换通道、`cv2.imwrite` 保存图片，并用 `np.fromfile` + `cv2.imdecode(..., cv2.IMREAD_COLOR)` 成功读取中文角色目录图片 `data/raw/汐见萤/millsage_hotaru_001.webp`，生成 `output/opencv/day122.png` 与 3 图对比图 `output/opencv/day122_vs.png`。
2. **核心坑点与思考题验收**：
   - 明确 `PIL.Image.open(...).size` 返回 `(W, H)`（先宽后高），而 `cv2.imread(...).shape` 返回 `(H, W, C)`（先高后宽）；
   - 确认 OpenCV 读图送入第一阶段 ResNet-18 或 Matplotlib 显示前必须做 BGR→RGB 转换，同时体会了 `cv2.imwrite` 默认按 BGR 写回的特性。

Day 122 已完成，不自动执行 Git 提交或推送；下一项为第 18 周 **Day 123**（OpenCV 缩放与 ROI 裁剪）。
