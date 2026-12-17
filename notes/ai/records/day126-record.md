# Day 126 每日记录

日期：2026-12-17。主题：第 18 周第 7 天——第 18 周轻量复盘（Transformer + OpenCV 基础收官）。

1. **本周产出回顾（Day 120–125）**：
   - Transformer：打通端到端矩阵流、位置编码演进与 ViT 多模态输入，并在 [scripts/transformer/self_attention.py](../../../scripts/transformer/self_attention.py) 亲手封装 `SampleSelfAttention(nn.Module)`；
   - OpenCV：在 [scripts/opencv/cv.py](../../../scripts/opencv/cv.py) 完整跑通中文路径读图、BGR/RGB 转换、缩放、ROI 裁剪、检测框绘制、PIL 中文标签及 `addWeighted` 半透明掩膜叠加与工具函数封装。
2. **聊天快问快答复核（3 题）**：
   - 第 1 题重点纠偏并再次巩固「NumPy 形状与切片先高后宽 `(y, x)`，OpenCV 函数传参先宽后高 `(x, y)`」；
   - 第 2 题准确答出 OpenCV 原生读写保存保持 BGR 无需转色、转交 PIL / Matplotlib / PyTorch 时必须做 `BGR2RGB`；
   - 第 3 题准确答出 Self-Attention 因果掩码填 `-inf` 而非 `0` 的原因（`softmax` 中 $e^0 \neq 0$，仍会泄漏未来权重）。

Day 126 已完成，第 18 周全部收官，不自动执行 Git 提交或推送；下一项为第 19 周 **Day 127**（YOLO 环境安装与首次目标检测推理）。
