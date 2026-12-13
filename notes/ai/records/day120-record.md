# Day 120 每日记录

日期：2026-12-13。主题：第 18 周第 1 天——Transformer 核心概念核对、端到端矩阵流梳理与多模态输入原理。

1. **5 题基线核对与纠偏**：
   - 完成 Token / Embedding（避免标量编号引入虚假大小顺序）、位置编码、Self-Attention、Encoder vs Decoder 掩码以及 ViT 多模态图像输入的基础核对。
2. **端到端 5 幕矩阵流串联**：
   - 以 3 token 示例追踪 `(3, 512)` 向量矩阵穿过 Embedding、Self-Attention、残差流 + `LayerNorm`、FFN（与 `BatchNorm` / `BasicBlock` 对照）及 `Linear(512, V) + Softmax` 预测下一词的全流程。
3. **重点追问深挖**：
   - **因果掩码的双层原因**：训练并行防向右偷看答案，以及推理阶段锁定历史 $K, V$ 实现 KV Cache 复用的工程加速原因；
   - **为什么是 $Q K^T$**：`(3×64) · (64×3) = (3×3)` 形状对齐，一次矩阵乘法批量算完所有词对的内积相似度；
   - **维度设计与严格方差推导**：理解 $W_Q, W_K, W_V$ 按 $d_k = d_{\text{model}} / h$ 均分设计、Token 与整数 ID 严格一一对应；推导 $\text{Var}(Z/\sqrt{d_k}) = d_k / (\sqrt{d_k})^2 = 1$（区分除以 $\sqrt{64}=8$ 与直接除以 `64`）；
   - **分词器 vs Embedding 表**：区分 BPE 静态双向词表（无梯度）与可训练的 `nn.Embedding` 矩阵 $E \in \mathbb{R}^{V \times d}$（等价于 One-Hot 左乘的按行索引）；
   - **位置编码三代演进**：Learned PE、正弦余弦 PE（和角公式对应二维旋转），以及现代大模型标配 **RoPE**（利用正交旋转矩阵性质使 $q^T k$ 天然只依赖相对距离 $n - m$）。

Day 120 已完成，不自动执行 Git 提交或推送；下一项为第 18 周 **Day 121**（手写极简 Self-Attention / 迷你 Transformer Block 并打印张量形状）。
