# Day 134 每日记录

日期：2026-12-23。主题：第 20 周第 1 天——SAM 环境准备与最小像素分割推理。

1. **零额外安装跑通 SAM 2.1**：
   - 直接复用 `ultralytics 8.4.244` 内置 `SAM` 接口，自动下载轻量权重 `data/models/sam2.1_t.pt`（`78,105,722` 字节 ≈ `74.5 MB`）；
   - 用户亲手编写并运行 [scripts/sam/sam_basic.py](../../../scripts/sam/sam_basic.py)，以中心前景点提示 `points=[[w//2, h//2]], labels=[1]` 对全身立绘 `data/raw/汐见萤/millsage_hotaru_001.webp` 完成首次像素级分割，输出 [output/sam/day134.png](../../../output/sam/day134.png)（得分 `0.84`，贴合发丝、纱裙、飘带与靴子轮廓）。
2. **数据维度、显存与调试**：
   - 打印掩膜信息：`res.masks.data.shape = torch.Size([1, 1461, 696])`、`dtype = torch.bool`；
   - 峰值显存仅 **`481.8 MB`**（RTX 5070 Ti 12 GB 轻松胜任）；
   - 排查修复 `cv2.imwrite` 路径拼写 `ouput` 静默返回 `False` 的小坑，厘清 `points` 双层列表/`labels=[1]`/`[0]` 语义，并纠正 `res.masks.data.shape` 第 1 维 `N` 为「当前图内的掩膜/目标个数」而非图片张数。
3. **协作约定更新**：用户明确后续只要任务验收通过即**默认自动结算并更新记录**。

Day 134 已完成，不自动执行 Git 提交或推送；下一项为第 20 周 **Day 135**（Point Prompt 多点前景/背景提示练习）。
