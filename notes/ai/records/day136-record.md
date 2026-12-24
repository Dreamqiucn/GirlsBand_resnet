# Day 136 每日记录

日期：2026-12-24。主题：第 20 周第 3 天——Box Prompt（框提示）与掩膜数据结构。

1. **Box Prompt 推理与指标提取**：
   - 用户在 [scripts/sam/sam_basic.py](../../../scripts/sam/sam_basic.py) 新增 `day136()`，传入矩形框 `bboxes=[box1]` 分割 `data/raw/millsage.webp` 中央汐见萤，排查修复 `boxes`（旧显示开关）误写为 `bboxes` 的参数名坑；
   - 成功输出 [output/sam/day136.png](../../../output/sam/day136.png) 并打印掩膜核心指标：**`shape=(1050, 1486), dtype=bool, 像素=201548, 占比=12.92%, IoU=0.954`**。
2. **思考题验收与纠偏**：
   - 准确答出 `mask.sum()` 计算布尔矩阵中 `True` 的前景像素总数，补充说明 `mask.mean()` 因 `True=1/False=0` 等价于前景像素占整张图的比例；
   - 纠正双框输出形状顺序为 **`(2, H, W)`**（先高后宽），确认框提示比点提示更规整稳定、更适合后续与 YOLO 对接。

Day 136 已完成（按约定默认自动结算），不自动执行 Git 提交或推送；下一项为第 20 周 **Day 137**（SAM 掩膜可视化与抠图练习：复用 `apply_mask` 叠加半透明轮廓与透明底抠图）。
