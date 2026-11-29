# Day 89 用真实图片跑通前向和反向传播

布置日期 2026-11-29。核心练习已完成，与 Day 90 一起验收。实际输入缩放为 `64×64`，通过 `Dataset` 和 `DataLoader` 组成批次。

继续用 `scripts/torch_week13.py` 中 `day85868788()` 的 ResNet18。取一个真实训练批次完成前向传播、交叉熵损失和反向传播。

1. 用 `csv.DictReader` 读取 `data/manifests/train_csv.csv`，编码用 `utf-8-sig`。挑两张不同类别的图，`path` 拼到 `data/raw` 下，标签取整数 `class_id`。可用已核对的 `高松灯/0001.png` 和 `长崎素世/0001.png`，类别编号分别为 `0` 和 `1`。
2. 沿用 Pillow 和 NumPy 的预处理。转 RGB、缩放为 `224×224`，用 `permute(2, 0, 1)` 转为通道在前，除以 `255.0`，再用 `torch.stack` 将两张图片组成 `(2, 3, 224, 224)` 的浮点张量。将两个标签组成 `torch.long` 张量，形状为 `(2,)`。图片和标签的顺序要一致。
3. 用 `nn.Sequential(stem, stage1, stage2, stage3, stage4, final)` 把已有模块串成模型。调用 `model(images)` 得到 `(2, 29)` 的 logits，直接交给 `nn.CrossEntropyLoss()`，得到标量损失。
4. 调用一次 `loss.backward()`。打印 logits 的形状、`loss.item()`，以及入口卷积 `stem[0].weight.grad` 和分类层 `final[-1].weight.grad` 的绝对值均值。验收为输出形状正确，损失有限，两处都收到有效梯度。
