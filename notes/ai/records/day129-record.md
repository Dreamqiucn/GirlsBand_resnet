# Day 129 每日记录

日期：2026-12-19。主题：第 19 周第 3 天——YOLO + OpenCV 自定义绘制与置信度阈值过滤。

1. **跨模块复用与自定义绘制**：
   - 用户在 [scripts/yolo/YOLO_basic.py](../../../scripts/yolo/YOLO_basic.py) 中通过 `sys.path.insert(0, str(Path(__file__).resolve().parents[2]))` 跨目录复用第 18 周封装的 `scripts.opencv.cv.read_image` 与 `draw_box_cn`；
   - 新增 `day129()` 与内嵌函数 `draw_yolo(img, results, conf_th=0.25)`，实现多配色轮换（`colors[idx % len(colors)]`）、f-string 标签格式化（`f"人物{conf:.2f}"`）与循环累加画框，成功输出 `output/yolo/day129.png`（5 位乐队成员分别以蓝/紫/绿/橙/粉框与清晰中文白字标注 `人物0.79`、`人物0.26`、`人物0.88`、`人物0.76`、`人物0.77`）。
2. **调试与知识点验收**：
   - 排查并修复 `cls_id == "person"`（整数 `0` 与字符串比较恒为 `False` 导致空框）的 bug，改为 `cls_name = model.names[cls_id]` 后再判断；
   - 理解推理确定性（同一图同权重多次推理 `conf` 不会变化）及「低阈值单次推理 + Python 端按需过滤」的性能意义；准确答出阈值过高会漏检、过低会误检/杂框增多的权衡。

Day 129 已完成，不自动执行 Git 提交或推送；下一项为第 19 周 **Day 130**（动漫人物 / 头部检测模型选型验证）。
