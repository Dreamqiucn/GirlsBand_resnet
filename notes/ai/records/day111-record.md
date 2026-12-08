# Day 111 每日记录

日期：2026-12-08。主题：根据验证集确定最终模型，锁定权重、预处理、类别映射与配置。

1. **新增 60 轮增强与正则对比实验**：
   - 用户在 Windows CUDA 上补充了两组 60 轮 `224×224` 手写 ResNet-18 实验（均使用 `weight_decay=1e-4`、`CosineAnnealingLR`、`RandomRotation(10)` 与 `RandomErasing(p=0.25, scale=0.02..0.15)`）：
     - `day111ls`（训练 `label_smoothing=0.1`）：训练期带平滑验证 `best_val_loss = 1.0969`（第 56 轮，含 29 类 `ls=0.1` 约 `0.639` 的交叉熵理论下界）；改用标准交叉熵（`ls=0`）公平评估验证集后为 `0.5703`，`val_acc = 86.70%`（`580/669`）、`Macro-F1 = 0.8634`（均为全场手写 ResNet-18 最高）；
     - `day111`（训练 `label_smoothing=0`）：`best_val_loss = 0.5570`（第 47 轮）、`val_acc = 85.65%`（`573/669`）、`Macro-F1 = 0.8541`。
   - 两组成绩均已登记至 `data/experiment.csv`（用户已将 `day111_ls_cuda` 的 `best_val_loss` 更新为 `ls=0` 标准评估值 `0.5703467555199325`，并修正 `day111_cuda` 行 `86.65% -> 85.65%` 的笔误）。
2. **最终模型与 4 件套锁定（改锁 `day111_ls`）**：
   - 用户在核对 `ls=0` 评估口径合理性后，最终选定全场手写成绩最高的 `day111_ls` 作为最终交付模型，将权重替换锁定至 `output/final/final_resnet18.pth`（SHA-256 校验与 `output/day111ls/model_day111ls_cuda.pth` 完全一致）；
   - 用户更新并重新运行 `scripts/final_json.py`，将 `exp_name: "day111_ls"`、模型路径、预处理规格（`RGB`、`[224, 224]`、`CHW`、`divide_by_255`）、训练超参、验证成绩（`best_val_loss: 0.5703467555199325`、`val_acc: 0.866965620328849`、`macro_f1: 0.8633824625843085`）与 29 类 `class_id -> label` 映射统一写入 `configs/model.json`（注：`selection_reason` 当前简写为 `"best"`，`train_params` 未单独列出 `label_smoothing: 0.1`，后续写说明时可顺手补全）。
3. **独立复核与问答**：
   - 聊天问答厘清了“为何验证/评估 `label_smoothing` 模型时应统一使用 `ls=0` 标准交叉熵”：`label_smoothing` 属于训练期正则化，真实考题标签仍是硬标签，统一用 `ls=0` 才能让不同训练策略的 `val_loss` 在同一把尺子上横向对比，且 `val_acc` / `Macro-F1` 不受 `loss_fn` 的 `label_smoothing` 影响。
   - 按最新 `configs/model.json` 独立加载 `output/final/final_resnet18.pth` 与 `build_resnet(29)` 遍历全部 669 张验证集（FP32 推理，未碰 `test_csv.csv`），实测 `val_loss(ls=0) = 0.570342`、`val_loss(ls=0.1) = 1.096408`、`correct = 580/669`、`val_acc = 86.6966%`，与 `configs/model.json` 和 `data/experiment.csv` 精确对齐。

本日核心任务与独立验证全部完成，未代写核心代码，未执行 Git 提交或推送。下一项为第 16 周休息日 Day 112（可按需跳过或复盘），随后进入第 17 周 Day 113（对隔离测试集 `test_csv.csv` 做最终评估）。
