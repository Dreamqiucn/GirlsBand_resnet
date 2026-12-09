# Day 113 每日记录

日期：2026-12-09。主题：对隔离测试集做最终评估，保存指标与混淆矩阵；之后不把测试结果当调参反馈。

1. **编写并运行独立测试集评估脚本**：
   - 用户自行编写 [scripts/eval_test.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/eval_test.py)，直接从 [configs/model.json](file:///Users/qiuyaojia/Desktop/image-class/configs/model.json) 读取 `img_size=224`、`num_classes=29` 与 `classes`（转换 JSON 字符串键为整数键 `int`），使用 `build_resnet(num_classes=29)` 加载已锁定的最终权重 [output/final/final_resnet18.pth](file:///Users/qiuyaojia/Desktop/image-class/output/final/final_resnet18.pth)（`day111_ls`）。
   - 使用标准无增强 `CharacterDataset("data/manifests/test_csv.csv", img_size=224)` 与标准交叉熵 `nn.CrossEntropyLoss()`（`label_smoothing=0.0`）对全部 667 张隔离测试图完成一次性封关评估。
2. **测试集最终成绩与产出归档（未回改模型）**：
   - 总体指标：`test_loss = 0.5209`（`0.5208696789559217`）、`test_acc = 88.01%`（`587/667`）、`Macro-Precision = 0.8828`、`Macro-Recall = 0.8805`、`Macro-F1 = 0.8790`（略高于 669 张验证集 `86.70% / 0.8634`，泛化稳定无过拟合）。
   - 29 类表现：全员 `F1` 均在 `0.70` 以上，最低为 `河原木桃香`（`0.7059`，易与同队 `卢帕`、`海老冢智` 混淆）与 `gpt娘`（`0.7692`），最高为 `deepseek娘`（`1.0000`）、`仲町阿拉蕾`（`0.9778`）、`峰月律`（`0.9545`）。
   - 产物均已保存在 `output/final/`：逐张预测明细 [final_result.csv](file:///Users/qiuyaojia/Desktop/image-class/output/final/final_result.csv)、29 类指标表 [final_metrics.csv](file:///Users/qiuyaojia/Desktop/image-class/output/final/final_metrics.csv) 与 29×29 混淆矩阵图 [final_confusion.png](file:///Users/qiuyaojia/Desktop/image-class/output/final/final_confusion.png)。
   - 用户选择跳过额外打印 Top-10 错误配对（后续可随时直接从 `final_result.csv` 提取），严守封关原则不根据测试结果修改模型或重新调参。

本日核心任务全部完成并已核对，未代写核心代码，未执行 Git 提交或推送。下一项为第 17 周 Day 114（整理单张图片预测入口，展示角色名称与模型输出分数）。
