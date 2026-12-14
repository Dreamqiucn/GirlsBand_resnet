# Day 121 每日记录

日期：2026-12-14。主题：第 18 周第 2 天——用 PyTorch 手写极简 Self-Attention 并封装为 `nn.Module`。

1. **代码实现与进阶封装**：
   - 用户亲手在 [scripts/transformer/self_attention.py](../../../scripts/transformer/self_attention.py) 实现缩放点积注意力 $(Q K^T)/\sqrt{d_k}$、上三角因果掩码与 `softmax` 权重计算；
   - 主动完成进阶封装 `SampleSelfAttention(nn.Module)`，包含 `W_q / W_k / W_v / W_o` 四个线性层及残差输出 `self.W_o(out) + x`，实测输入 `(2, 4, 16)` 输出形状回到 `(2, 4, 16)` 且无任何 `nan`。
2. **调试与知识点收获**：
   - 排查出将掩码误填 `+inf` 导致前 3 行 `softmax` 炸成 `nan` 的问题并修正为 `-float('inf')`；
   - 理清 `B` / `T` / `d_model` / `d_k` 四维度含义，以及 `@`（通用/批量矩阵乘法）与 `*`（逐元素乘）的区别；
   - 排查 `__init__` 中隐式引用全局 `T` 及类名与实例名重名覆盖隐患，将 `mask` 移入 `forward` 按 `x.shape[1]` 动态生成并区分类名/实例名。
3. **思考题验收**：
   - 确认 3 维张量用 `K.transpose(-2, -1)` 仅换最后两维，而非 `K.T` 翻转全部轴；
   - 确认掩码填 `-inf` 而非 `0`（因 $e^0 = 1$ 仍占权重，而 $e^{-\infty} = 0$ 才能彻底清零）。

Day 121 已完成，不自动执行 Git 提交或推送；下一项为第 18 周 **Day 122**（OpenCV 安装与图像读写，理解 BGR/RGB 通道差异）。
