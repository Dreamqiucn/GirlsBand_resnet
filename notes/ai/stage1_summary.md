# 第一阶段总结与交接档案：GirlsBand ResNet-18（Day 1–119）

- **周期**：`2026-10-09`（Day 1）→ `2026-12-13`（Day 119，共 17 周）
- **仓库**：`GirlsBand_resnet`
- **线上入口**：主站 [band.dreamqiu.cn](https://band.dreamqiu.cn) ｜ 备用纯前端 [dreamqiucn.github.io/GirlsBand_resnet](https://dreamqiucn.github.io/GirlsBand_resnet/)
- **考核状态**：已获学长验收肯定并下发第二、三阶段考核要求，正式衔接至 [stage2_3_plan.md](stage2_3_plan.md)

---

## 一、17 周学习与演进脉络

| 阶段 | 周期 | 核心内容与关键产出 |
| :--- | :--- | :--- |
| **Python 筑基** | Weeks 1–3（Day 1–21） | 复习 Python 基础语法、路径处理与图片文件扫描小工具 |
| **数据分析三件套** | Weeks 4–7（Day 22–49） | 系统学习 NumPy、Pandas、Matplotlib + 新增第 7 周强化巩固 |
| **PyTorch 入门与训练闭环** | Weeks 8–10（Day 50–70） | 核对 RTX 5070 Ti CUDA 环境、编写 `Dataset`/`DataLoader`、跑通训练循环与首个简单 CNN |
| **正式数据集建库** | Week 11（Day 71–77） | 锁定 6 组共 **29 位角色**，清洗并按 `group_id`（`4,437` 个同源分组）防泄漏划分为 **4,540 张**（`train 3,204 / val 669 / test 667`） |
| **手写 ResNet-18** | Weeks 12–13（Day 78–91） | 手写 `BasicBlock`（同尺寸）与 `BasicBlock2`（`1×1` 投影降采样），从零组装完整 ResNet-18 |
| **训练调优与错误分析** | Weeks 14–16（Day 92–112） | 基线训练（`72.35%`）→ 验证评估/混淆矩阵/错例归因 → 7 组控制变量实验（安全增强、正则化 + 余弦退火、`224×224`、`label_smoothing=0.1`、迁移学习参考），锁定手写最终模型 `day111_ls`（验证 `86.70%`） |
| **封关评估与部署收官** | Week 17（Day 113–119） | 隔离测试集一次性封关评估（`88.01%`）、FastAPI + Vue 推理台上线、FP16 ONNX 轻量化、国内服务器 `agent` 部署与限流加固、`README.md` 与 `v1.0.0` 归档，第 17 周收官并制定二三阶段路线 |

---

## 二、核心技术成果与实测数据

### 1. 模型训练与测试表现
最终锁定手写模型为 **`day111_ls_cuda`**（`224×224 RGB`、`batch_size=16`、`60 epochs`、`SGD (lr=0.01, momentum=0.9, weight_decay=1e-4)` + `CosineAnnealingLR`、`label_smoothing=0.1`）：

- **验证集（669 张）**：`val_acc = 86.70%`（`580 / 669`）、`val_loss (ls=0) = 0.5703`、`Macro-F1 = 0.8634`（对比初期 `128×128` 基线 `72.35%` 提升 `+14.35%`）。
- **隔离测试集（667 张，封关一次性评测）**：`test_acc = 88.01%`（`587 / 667`）、`test_loss = 0.5209`、`Macro-Precision = 0.8828`、`Macro-Recall = 0.8805`、`Macro-F1 = 0.8790`，**29 个角色全部 `F1 > 0.70`**。
- **迁移学习对照组（`transfer_224_cuda`）**：官方预训练 ResNet-18 微调验证集达 `94.60%`，仅作参考对照，交付主模型坚持保留亲手搭建并训练的 ResNet-18。

### 2. 工程性能与线上部署
- **训练吞吐优化**：在 Windows 本地针对读盘慢与多进程虚拟内存膨胀问题，将图像转 RGB 与 `resize` 预加载缓存到 `Dataset.__init__` 内存，训练吞吐从约 `70 img/s` 提升至 `1000–2000 img/s`。
- **FP16 ONNX 轻量化**：[export_onnx.py](../../scripts/export_onnx.py) 将模型以 FP16 权重存储、运行时转 FP32 导出，[final_resnet18.onnx](../../web/public/models/final_resnet18.onnx) 体积从 `42.68 MiB` 减半至 **`21.35 MiB`**，669 张验证集精度零损失保持 **`86.70%`**。
- **双端可用部署**：
  - **国内服务器 `agent`（2 vCPU / 1.6 GiB RAM / 0 Swap）**：零 PyTorch 依赖的 [api_server_onnx.py](../../scripts/api_server_onnx.py) + `run_in_threadpool` + `threading.Lock()`，`systemd` 常驻内存约 `190–236 MB`；前端经 1Panel OpenResty HTTPS 反向代理，`/api/predict` 配有单 IP 限流（`2r/s, burst=6`）。
  - **GitHub Pages 备用节点**：无后端时自动回退浏览器本地 `ONNX Runtime Web` 离线推理。

### 3. 仓库留痕资产
- **代码与配置**：`scripts/` 下核心训练、评估、导出与服务代码（除前端及部分部署辅助外手写率约 95%）；统一唯一事实源配置 [configs/model.json](../../configs/model.json)。
- **文档与记录**：每日手动总结 [notes/progress.md](../progress.md)、周总结 `notes/week 1..16.md`、AI 每日任务与记录 [notes/ai/records/](records/)，以及完整 Web 部署运维手册 [notes/ai/web.md](web.md)。

---

## 三、第一阶段沉淀的 4 条关键经验

1. **原子化节奏最抗中断**：`1 Day = 1 个小步` 配合每日留痕，让跨度 2 个月、穿插日常课业的学习保持了极高连续性与真实开发历史。
2. **严格数据纪律才能得到可信结果**：按 `group_id` 同源分组防泄漏、封存测试集不回流调参、每次实验只改单一主要变量。
3. **排障先找真实瓶颈**：定位磁盘 I/O 与读取瓶颈后再做缓存，比盲目拉大 `num_workers` 有效得多。
4. **面向生产资源做取舍**：在 `1.6 GiB RAM` 无 GPU 服务器上主动放弃 PyTorch、改用 FP16 ONNX Runtime，换来稳健的百毫秒级公网推理。

---

## 四、遗留局限与向第二、三阶段的衔接

第一阶段已明确暴露并记录在 `README.md` 的不足，正好直接对应第二、三阶段的升级主线：

| 第一阶段现状与局限 | 后续升级与补齐方向 |
| :--- | :--- |
| **多人物同框识别未实现**（ResNet-18 整图只能输出 1 个标签） | 二阶段（Day 127–132）：接入 **YOLO + OpenCV** 自动检测多人边界框并逐个裁切送入 ResNet-18 |
| **全身立绘 / 透明抠图 / 复杂背景易误判**（目前仅靠前端手动框选或偏上裁剪兜底） | 二阶段（Day 134–140）：将 YOLO 检测框作为 Box Prompt 喂给 **SAM** 生成像素级人物分割掩膜 |
| **AI 二创厚涂画风易串认至 AI 娘**（训练素材来源分布不均所致） | 二阶段（Day 141–147）：引入 **DeepSeek 视觉大模型（`deepseek-flash`）**，同组复杂输入下与传统方案并排对比优劣 |
| **第一阶段末期部分 Web/Docker/部署代码由 AI 代写，自己未亲手敲过** | 三阶段（寒假 `3.1`–`3.6`）：亲手编写 Gradio、ONNX 组合推理、FastAPI 对比接口、SQLAlchemy 持久化、新版 Dockerfile/Compose 上线及进阶 JWT / 轻量队列，收回工程掌控权 |

---

## 五、交接给第二阶段的当前基线资产

- **锁定模型与配置**：`data/models/final.pth`（本地 PyTorch 训练/推理）、`web/public/models/final_resnet18.onnx`（轻量化 ONNX）、[configs/model.json](../../configs/model.json)（29 类 `0..28` 映射与预处理参数）。
- **第二阶段路线与门禁**：见 [stage2_3_plan.md](stage2_3_plan.md)（`Day 120–147`，自 `2026-12-14` 起执行 `19:00–21:00` 晚自习 AI 强硬门禁）。
- **当前起步任务**：[Day 120 任务单（Transformer 核心概念核对与多模态输入）](daywork/day120.md)。
