# Day 107 训练速度优化记录

日期 2026-12-07。先记录 Windows 上的性能排查和缓存方案。

## Windows 短测

使用 RTX 5070 Ti Laptop GPU、当前 ResNet、`batch_size=16`。各方案使用同一批 720 张真实训练图，跳过前 5 批预热，统计训练稳定后的速度。表中不包含首次加载缓存、验证和保存 checkpoint 的时间，因此不能直接当作 40 轮的总耗时。

| 方案 | 训练速度（张/秒） | 每批等待数据（毫秒） | 系统已提交内存峰值（GiB） |
| --- | ---: | ---: | ---: |
| 原图，1 个 worker | 89.3 | 168.0 | 27.3 |
| 原图，2 个 worker | 171.4 | 81.8 | 32.2 |
| 原图，4 个 worker | 344.8 | 34.3 | 41.9 |
| 缩放到内存，0 个 worker，FP32 | 1452.5 | 2.0 | 22.3 |

原方案每批传输约 1.5 毫秒，前向、反向和更新约 9.6 毫秒。主要瓶颈是反复打开、解码和缩放原图。缓存方案用约 7.85 秒准备 720 张图。关闭随机翻转后，抽查的 12 张缓存图片与原流程生成的输入 Tensor 完全一致。缓存后的 BF16 短测约 1364 张/秒，峰值显存从约 320 MiB 降到 259 MiB，本次未测到速度收益。

## 缓存做法和问答

- 在 `CharacterDataset.__init__()` 里一次性打开原图、转 RGB 并缩放到 `128×128`，以 `uint8` 将像素存进 NumPy 数组。训练集和验证集合计 3,873 张，数组约占 182 MiB。缓存随进程退出释放，下次启动时重新构建。
- 在 `__getitem__()` 中取缓存图片，再做随机翻转和 Tensor 转换。把 `RandomHorizontalFlip(p=tran)` 放在 `__init__` 里可以复用变换对象，每次取图时仍按设定概率重新决定是否翻转。验证集继续用 `tran=0`。
- `num_workers=0` 由主进程备图，`num_workers=1` 由一个额外的子进程预取。缓存后建议先用 `0` 并移除 `persistent_workers=True`。Windows 启动 worker 时，普通 NumPy 缓存通常随 Dataset 复制给子进程，进程通常不会重新打开原图构建缓存。

## 正式改造与安全数据增强实验（`day107aug`）

1. **代码实现与缓存收尾**：
   - 用户在 `scripts/character_dataset.py` 中修复缓存路径拼接（`"data/raw/" + row["path"]`）与 `resize((128, 128))`，并将接口调整为 `CharacterDataset(path, transform=None)`：在 `__init__` 中一次性将图片转为 RGB 并缩放到 `128×128` 写入 `uint8` NumPy 缓存数组，在 `__getitem__` 中按需对 PIL Image 执行 `self.transform(rgb)`，默认不增强以兼容验证集和 `eval_baseline.py`。
   - 用户在 `scripts/train_resnet.py` 中用 `torchvision.transforms.Compose` 组合安全数据增强：`RandomHorizontalFlip(p=0.5)`、`RandomResizedCrop(128, scale=(0.75, 1.0))`、`ColorJitter(brightness=0.2, contrast=0.2)`（不改色相与饱和度），仅传入 `train_loader`；注释 `num_workers=1` 与 `persistent_workers=True`（改为默认单进程加载）；清理 `BasicBlock` / `BasicBlock2` 中多余的 `self.x = x` 属性引用；设 `exp_name = "day107aug"`。
   - 应用户要求，助手协助将 `scripts/train_resnet.py` 及 4 个评估脚本（`eval_baseline.py`、`eval_metrics.py`、`eval_confusion.py`、`eval_errors.py`）的输出统一整理到 `output/<exp_name>/` 目录并按 `_<exp_name>_<device>` 命名，同时将已产出的 `day107aug` 训练产物移入 `output/day107aug/`，相关脚本均通过 `py -3.12 -m py_compile` 语法检查。
2. **40 轮对照实验实测结果（Windows RTX 5070 Ti CUDA）**：
   - 控制变量与 `week14_mac` 基线一致：`128×128`、`batch_size=16`、`epochs=40`、`SGD(lr=0.01, momentum=0.9, weight_decay=0)`、`seed=42`、相同 `train_csv.csv`（3,204 张）与 `val_csv.csv`（669 张），严格未碰 `test_csv.csv`。
   - **交叉验算成绩**：
     - `best_val_loss`：**`0.865525`**（第 34 轮；基线 `1.3067`，下降 `0.4412`）；
     - `last_train_loss`：`0.2361`（第 40 轮，第 38 轮最低 `0.1790`；基线压至 `~0.02`，过拟合显著缓解），`last_val_loss = 0.9668`；
     - `val_acc`：**`79.97%`**（`535 / 669`；基线 `72.35%`，提升 `+7.62%`）；
     - 29 类宏平均：`Macro-Precision = 0.8106`、`Macro-Recall = 0.7974`、`Macro-F1 = 0.7973`（基线 `0.7228`，提升 `+0.0745`）；
     - 基线最弱角色均显著改善：`汐见萤` F1 `0.400 -> 0.667`（误认成 `gpt娘` 仅剩 1 张）、`gpt娘` F1 `0.541 -> 0.643`、`三角初华` F1 `0.577 -> 0.836`。
   - 产物齐全存放于 `output/day107aug/`，真实成绩已由用户登记到 `notes/experiment.csv`（`day107_aug_cuda` 行）。
3. **问答与排错记录**：
   - **教学问答**：讲解了 `transforms.Compose([...])` 组合流水线、`transform=None` 默认值兼容验证集及仅传给 `train_loader` 的写法。
   - **报错解释（按用户要求未代修）**：用户将 `scripts/eval_errors.py` 中 `shiomi_gpt` 抽样改为 `1` 条后（因该误认仅剩 1 张），运行到下方写死的 `for i in range(6):` 循环在 `i = 4` 访问 `shiomi_gpt["path"].iloc[1]` 时触发 `IndexError`；已说明越界原因，且错例 CSV 在此前已成功保存。
   - **理解核对（均准确回答）**：
     - 解释 `train_loss` 升高而验证指标变好：训练时每轮输入变化变大，模型更难过拟合/死记训练集，泛化（普适性）能力更强；
     - 解释为什么增强写在 `__getitem__` 而不是 `__init__`：若写在 `__init__`，随机变换在首次构建缓存/DataLoader 时就固定死了，后续 `for` 遍历每轮不会重新随机生成变体。

本日核心任务、实跑验收与理解核对全部完成，未执行 Git 提交或推送。下一学习日为第 16 周 Day 108（做一项学习率调度、正则化或其他主要因素的对比实验，分析结果而不只报告最高数值）。
