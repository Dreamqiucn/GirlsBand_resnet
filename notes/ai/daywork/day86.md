# Day 86 搭建 ResNet18 的入口

布置日期 2026-11-29。核心练习已完成。用随机 RGB 批次搭建并检查网络入口，然后接上 Day 85 的第一个残差阶段。

在 `scripts/torch_week13.py` 新增 `day86()`。创建 `torch.randn(2, 3, 224, 224)` 模拟两张 RGB 图片，用 `nn.Sequential` 组装以下四层。这里的 `224×224` 用于验证标准结构的形状。

| 层 | 配置 | 预期输出形状 |
| --- | --- | --- |
| `nn.Conv2d` | 输入 3 通道、输出 64 通道，`kernel_size=7, stride=2, padding=3, bias=False` | `(2, 64, 112, 112)` |
| `nn.BatchNorm2d` | 64 通道 | `(2, 64, 112, 112)` |
| `nn.ReLU` | 默认配置 | `(2, 64, 112, 112)` |
| `nn.MaxPool2d` | `kernel_size=3, stride=2, padding=1` | `(2, 64, 56, 56)` |

用 `for layer in stem` 按顺序执行四层并打印形状。循环结束后，把得到的张量直接传给 Day 85 的 `stage1`。若从 `day85()` 复制练习代码，保留 `BasicBlock` 和 `stage1` 的定义即可。第一个残差阶段输出应保持为 `(2, 64, 56, 56)`。

把脚本末尾改为调用 `day86()`。四层输出形状符合预期，入口输出能直接传给第一个残差阶段，即通过验收。

入口配置参照 [Torchvision 的 ResNet 实现](https://github.com/pytorch/vision/blob/main/torchvision/models/resnet.py#L2449-L2462)。
