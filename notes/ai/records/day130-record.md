# Day 130 每日记录

日期：2026-12-19。主题：第 19 周第 4 天——动漫人物 / 头部检测模型选型验证。

1. **权重下载与 3×3 横向对比实测**：
   - 下载两份 DeepGHS MIT 轻量动漫检测权重至 `data/models/`：`anime_person_n.pt`（`person_detect_v1.1_n`，`6,229,496` 字节）与 `anime_head_n.pt`（`head_detect_v2.0_n_yv11`，`5,517,334` 字节）；
   - 用户在 [scripts/yolo/YOLO_basic.py](../../../scripts/yolo/YOLO_basic.py) 新增 `day130()`，统一以 `conf=0.25` 在 3 张代表图（5 人合照 `millsage.webp`、全身立绘 `hotaru_001.webp`、单人图 `hotaru_003.webp`）上完成对比并保存可视化图至 `output/yolo/day130*.png`：
     - `coco_person` (`yolo11n.pt`)：合照 **4 框（漏掉贝斯手）** `[0.9, 0.76, 0.75, 0.73]`；立绘 `[0.89]`；单人 `[0.68]`；
     - `anime_person` (`v1.1_n`)：合照 **5 框** `[0.89, 0.86, 0.84, 0.83, 0.8]`（框间重叠较大）；立绘 `[0.9]`；单人 `[0.87]`；
     - `anime_head` (`v2.0_n_yv11`)：合照 **5 框零重叠且最稳** `[0.9, 0.89, 0.89, 0.89, 0.88]`；立绘 `[0.91]`；单人 `[0.93]`。
2. **调试与选型结论**：
   - 排查并修复 `imgs` 列表误传 `draw_yolo`（改用 `zip(imgs, reses)` 配对）、单图 `Results` 误写 `results[0].boxes`（改为 `results.boxes`）及 `results.names[cls_id]` 按 `("person", "head")` 过滤；同时理清 `box.cls[0]` 取值含义；
   - **正式锁定 `anime_head_n.pt`（`head_detect_v2.0_n_yv11`）** 作为后续 ResNet-18 角色识别的检测前端：用户准确总结「全身框能看服装但换装/邻近人物易干扰，头部框干净抗遮挡但不见头部可能漏检」。
   - 顺带记录周末门禁修正：周日至周四 `19:00–21:00` 晚自习触发门禁，周五、周六无晚自习（已更新 [stage2_3_plan.md](../stage2_3_plan.md)）。

Day 130 已完成，不自动执行 Git 提交或推送；下一项为第 19 周 **Day 131**（打通「单框裁剪 → ResNet-18 识别」）。
