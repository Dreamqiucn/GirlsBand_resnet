# Day 92 搭建正式训练集与验证集的 Dataset

布置日期 2026-11-30。核心练习已完成。实测从项目根目录运行，正式训练和验证数据均可完整遍历。

在 `scripts/character_dataset.py` 编写一个可复用的 Dataset，沿用 Day 90 的图片读取和张量转换。构造参数接收 CSV 和图片根目录，图片尺寸暂定为 `128×128`。实例化两次，分别读取 `data/manifests/train_csv.csv` 和 `data/manifests/val_csv.csv`，共用 `data/raw` 和同一套基础预处理。

1. 在 `__init__` 中用 `csv.DictReader` 读取清单，编码使用 `utf-8-sig`。`__len__` 返回样本数。
2. 在 `__getitem__` 中把清单的 `path` 拼到图片根目录后。读图转 RGB、缩放，将张量改为 CHW 并除以 255.0，返回 `(pixels, int(row["class_id"]))`。训练和验证复用清单中的类别编号。
3. 创建两个 DataLoader，暂用 `batch_size=8`、训练 `shuffle=True`、验证 `shuffle=False`。各读一批做检查。

预期训练集 3,204 张、验证集 669 张。两份清单均包含 29 类，`class_id` 和角色名的映射一致，图片路径均已核对存在。

验收时两批 `images` 应为 `(8, 3, 128, 128)` 的浮点张量，`labels` 为 `(8,)` 的 `torch.int64` 张量，类别编号在 0 至 28。Day 93 再集中配置正式训练参数。
