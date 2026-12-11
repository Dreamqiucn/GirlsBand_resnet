# Day 118 每日记录

日期：2026-12-11。主题：完善仓库、优化国内服务器并整理交付材料。

1. **国内服务器并发加固与防刷限流**：
   - 将 [scripts/api_server_onnx.py](../../../scripts/api_server_onnx.py) 中的图像解码、预处理与 `session.run(...)` 抽入 `run_in_threadpool` 执行并加 `threading.Lock()` 防并发抖动，避免 CPU 推理阻塞事件循环。
   - 在 `agent` 的 1Panel OpenResty 配置 `band.dreamqiu.cn.conf` 中针对 `location = /api/predict` 启用单 IP 限流（`rate=2r/s`、`burst=6 nodelay`，超限返回 JSON `429`），实测正常推理 `高松灯 95.41%`、10 并发突发触发 `429` 且 `/api/info` 与静态页面不受影响。
2. **线上前端与站点细节同步**：
   - 更新 [scripts/plot_experiment.py](../../../scripts/plot_experiment.py) 与 [plot_experiment.png](../../../web/public/charts/plot_experiment.png) 并同步至 `agent` 线上目录（SHA-256 校验一致）。
   - 在 [web/src/App.vue](../../../web/src/App.vue) 页面底部新增仅在 `dreamqiu.cn` / `*.dreamqiu.cn` 显示的 ICP 备案号 `鲁ICP备2026040204号-1` 并重新构建同步上线；新增 [notes/ai/web.md](../web.md) 沉淀网站与部署全量变更记录及运维速查。
3. **仓库文档与依赖最终收尾**：
   - 补齐 [README.md](../../../README.md) 顶部 `shields.io` 徽章、修正排版与细节文字，并将两张原图展示截图 [docs/web_demo.png](../../../docs/web_demo.png)（`605,342` 字节）与 [docs/web_roster.jpg](../../../docs/web_roster.jpg)（`620,341` 字节）纳入仓库并嵌入 `README.md`；补全 [requirements.txt](../../../requirements.txt) 与 [environment.yml](../../../environment.yml) 依赖清单，规划 GitHub Release `v1.0.0` 发布与后续视频补录。

Day 118 已完成，不自动执行 Git 提交或推送；下一项为第 17 周 **Day 119**（休息或最终考核材料核对与提交，如演示视频与 Release 核验）。
