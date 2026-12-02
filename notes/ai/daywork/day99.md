# Day 99（第 15 周）：accuracy、precision、recall、F1，理解总体和各角色表现

布置日期：2026-12-02。状态：按当前范围核心完成。建议运行环境：Mac 本地 CPU 即可（直接读取 `output/val_result.csv` 分析，几百毫秒出结果，无需重跑模型；不触碰测试集）。核心代码由你自行编写，不自动提交或推送。

## 今天的目标

昨天我们拿 `output/model.pth` 算出了整体准确率 `72.35%`，并把 669 张验证集的预测结果存进了 `output/val_result.csv`。今天用它把 **4 个核心分类指标**彻底算清楚，并找出是哪些角色在拖后腿、哪些角色认得最稳：

1. **总体 `accuracy`（准确率）**
2. **每个角色各自的 `precision`（精确率）、`recall`（召回率）和 `F1`**
3. **29 个角色的平均 `Macro-Precision / Macro-Recall / Macro-F1`（宏平均）**

## 先把 4 个概念一次抓准

站在**某一个角色（比如 `千早爱音`）**的视角看 669 条结果：
- **TP（True Positive，抓对她）**：真实是`千早爱音`，模型也预测成`千早爱音`。
- **FP（False Positive，误报她）**：真实是**别人**，模型却错叫成`千早爱音`。
- **FN（False Negative，漏掉她）**：真实是`千早爱音`，模型却错叫成**别人**。

由此得到三个单类指标（计算时记得处理分母为 `0` 的情况，为 `0` 时计 `0.0`）：
- **精确率 `Precision` = `TP / (TP + FP)`** → “凡是模型喊作她的时候，有多准？”
- **召回率 `Recall` = `TP / (TP + FN)`** → “所有真正是她的图片里，模型抓住了几成？”（单类 Recall 也就是这个角色自己的分类正确率）
- **调和平均 `F1` = `2 * P * R / (P + R)`** → 只有误报少、漏报也少，F1 才会高。

而 **Macro 平均（宏平均）** 就是把 29 个角色各自的 `Precision` / `Recall` / `F1` 直接求普通平均数——无论某角色在验证集有 30 张还是 12 张，**29 个人权重一样大**，不会让大类掩盖少数类的短板。

## 自己动手实现

新建一个轻量分析脚本（例如 `scripts/eval_metrics.py`），**直接用 Pandas 读取 `output/val_result.csv`**（列名：`人物`、`预测`、`结果`），完成以下任务：

1. **算出总体准确率 `accuracy`**，确认与昨天的 `0.7235` 一致；
2. **遍历全部 29 个角色，手算每个角色的**：
   - `support`（该角色在验证集共有多少张真实样本，即 `TP + FN`）、`pred_count`（模型一共猜成她多少次，即 `TP + FP`）；
   - `TP`、`FP`、`FN`；
   - `precision`、`recall`、`f1`；
3. **算出 29 个角色的平均 `macro_precision`、`macro_recall`、`macro_f1`** 并打印；
4. **按 `f1`（或 `recall`）从低到高排序打印表格**，并保存为 `output/val_metrics_by_class.csv`。

（提示：也可以对比一下自己写的公式和手算示例对不对；写循环用布尔条件 `(df["人物"] == c) & (df["预测"] == c)` 就能几行算完，清晰又不容易错。）

## 验收标准

- 脚本在 Mac 上独立运行通过，打印出整体 `accuracy`、29 类 `Macro` 平均指标，并生成 `output/val_metrics_by_class.csv`；
- 能直接看着输出表格告诉我：**当前 `72.35%` 的基线模型里，表现最差的前 3 个角色和最好的前 3 个角色分别是谁**，以及其中某个低分角色主要是 `precision` 低（老被当成别人塞进来）还是 `recall` 低（自己的图老被认成别人）。

## 记录约定

验收完成并确认结束当天任务后，再统一写入 `day99-record.md` 与 `progress_record.md`；不代写核心代码，不主动执行 Git 提交或推送。

## 收尾

2026-12-02 按当前范围核心完成。用户编写 `scripts/eval_metrics.py` 算出总体 `accuracy = 0.7235`、29 类逐类 `precision`/`recall`/`F1` 及 `Macro` 平均，排序保存至 `output/val_metrics.csv`。见 [Day 99 记录](../records/day99-record.md)。
