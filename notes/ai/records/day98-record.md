# Day 98：第十四周休息与收尾记录

日期：2026-12-02。主题：第 14 周正式训练与基线评估收尾（休息与职责梳理）。

第 14 周（Day 92–97）已完成正式 `CharacterDataset`、配置字典、`build_resnet` 抽离、40 轮训练与 checkpoint 续训验证、以及独立脚本 `scripts/eval_baseline.py` 的全量验证评估（最佳模型验证 loss `1.3067`、准确率 `72.35%`，并产出 `output/val_result.csv` 与 `output/baseline_loss_curve.png`）。

当天未安排新编码任务，用户就第 14 周工程结构提出两个问题并完成讨论：
1. 训练每轮 `val_loss` 负责挑出最优轮次并保存 `output/model.pth`，而独立 `eval_baseline.py` 负责在不重训的前提下加载最佳权重做全面指标、错例导出和后续诊断，两者并不重复；
2. `output/baseline_loss_curve.png` 基于训练日志 `output/record.csv` 绘制且已生成，无需强行混入 `eval_baseline.py` 的模型评估入口中。

用户确认结束 Day 98。下一学习日 Day 99 进入第 15 周：学习 `accuracy`、`precision`、`recall`、`F1`，分析总体和各角色表现。
