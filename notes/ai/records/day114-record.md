# Day 114 每日记录

日期：2026-12-09。主题：整理单张图片预测入口，展示角色名称与模型输出分数（含 Web 展示扩展）。

1. **FastAPI 单图推理后台（`scripts/api_server.py`）**：
   - 用户自行编写 [scripts/api_server.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/api_server.py)（基于 FastAPI + Uvicorn 监听 `127.0.0.1:1030`），在服务启动时一次性读取 [configs/model.json](file:///Users/qiuyaojia/Desktop/image-class/configs/model.json)、将 `classes` 字符串键转为 `int` 并加载 [output/final/final_resnet18.pth](file:///Users/qiuyaojia/Desktop/image-class/output/final/final_resnet18.pth)（`build_resnet(29)` + `eval()`），全程不依赖训练/验证/测试 CSV。
   - 提供 `GET /api/info` 与 `POST /api/predict`（默认 `topk=5`，支持切换到全部 29 位），使用 `torch.softmax(logits, dim=1)[0]` 与 `torch.topk` 返回角色名称、编号、概率分数及单张耗时（ms）。
   - 联调中排查并修复了透明抠图直转 `RGB` 变死黑背景导致误判（如 `纯田真奈` 立绘误判为 `安和昴`）的问题：按用户确认方案加入“透明底铺白底 + 透明瘦高全身立绘偏上聚焦裁剪”，并保持单视角推理（去掉翻转 TTA），修复后纯田真奈全身立绘接口实测 `top1 = 纯田真奈 (0.8300)`。
2. **Vue 3 + Vite 前端展示界面与一键启动（`web/`、`run.py`）**：
   - 搭建 [web/](file:///Users/qiuyaojia/Desktop/image-class/web/) 前端界面（运行在 `127.0.0.1:2008`，代理 `/api` 到 `127.0.0.1:1030`），支持点击上传、拖拽与 `Cmd/Ctrl+V` 剪贴板粘贴识图，默认展示 Top-5 概率条（支持切换 Top-3 / 全部 29 位）、最近 6 张历史切换、耗时显示与按作品筛选的 29 位角色面板；为底部 29 位角色卡片生成并精修了 [web/public/avatars/](file:///Users/qiuyaojia/Desktop/image-class/web/public/avatars/)（`0.webp`..`28.webp`），`npm run build` 验证通过。
   - 新增根目录跨平台一键启动脚本 [run.py](file:///Users/qiuyaojia/Desktop/image-class/run.py)，支持同时拉起后台与前端并自动打开浏览器、按 `Ctrl+C` 同步关闭两进程；同步整理 `.gitignore`、`environment.yml` 与 `requirements.txt` 依赖清单。

本日核心任务及前后端展示扩展已全部完成并通过实测，未执行 Git 提交或推送。下一项为第 17 周 Day 115（整理训练、评估和预测入口，核对配置、权重、类别映射的对应关系）。
