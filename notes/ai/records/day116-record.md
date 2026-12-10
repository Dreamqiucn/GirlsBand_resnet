# Day 116 每日记录

日期：2026-12-10。主题：完成依赖与 README 运行说明、FP16 ONNX 瘦身、Release 归档与国内服务器轻量部署。

1. **FP16 ONNX 轻量化与 Release 历史归档**：
   - 将 [scripts/export_onnx.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/export_onnx.py) 升级为 FP16 权重存储 + 运行时 Cast 为 FP32 导出，[final_resnet18.onnx](file:///Users/qiuyaojia/Desktop/image-class/web/public/models/final_resnet18.onnx) 体积减半（`42.68 MiB -> 21.35 MiB`，`22,385,102 bytes`），全量 669 张验证集精度零损失复核为 `580/669 = 86.70%` 并通过真实浏览器端到端验证。
   - 补齐历史实验（`day107aug224`、`day108reg`、`day108reg224`、`transfer`、`final`）缺失的验证指标与混淆矩阵图，并打包生成 [GirlsBand_resnet_models_v1.0.0.zip](file:///Users/qiuyaojia/Desktop/image-class/output/GirlsBand_resnet_models_v1.0.0.zip)（`317.76 MiB`，51 个文件，`testzip()` 校验通过）供 GitHub Release 归档。
2. **编写 `README.md` 与清理临时素材**：
   - 完善项目根文档 [README.md](file:///Users/qiuyaojia/Desktop/image-class/README.md)（包含项目简介、在线体验入口、依赖安装与本地运行方式、实验演进表与测试集指标、项目目录说明、折叠式 29 位角色分组名单与手写 ResNet-18 结构、AI 画风误判成因分析等），清理冗余测试目录 `photos/`，并与前端/部署修改合并提交为 `7b580fa`（`day116 readme完成与服务器轻量部署`）。
3. **国内服务器轻量 ONNX Runtime 全端部署与 1Panel 配置**：
   - 新增零 PyTorch 依赖的轻量服务端 [scripts/api_server_onnx.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/api_server_onnx.py) 及 [deploy/](file:///Users/qiuyaojia/Desktop/image-class/deploy/)（[Dockerfile](file:///Users/qiuyaojia/Desktop/image-class/deploy/Dockerfile)、[docker-compose.yml](file:///Users/qiuyaojia/Desktop/image-class/deploy/docker-compose.yml)、[requirements-onnx.txt](file:///Users/qiuyaojia/Desktop/image-class/deploy/requirements-onnx.txt)、[.dockerignore](file:///Users/qiuyaojia/Desktop/image-class/.dockerignore)）；更新 [App.vue](file:///Users/qiuyaojia/Desktop/image-class/web/src/App.vue) 支持全域名同源 `/api/info` 优先探测（服务端模式免下载模型，GitHub Pages 自动回退浏览器 `ONNX FP16`）。
   - 在国内云服务器 `agent`（`47.101.204.246`，2C / 1.6 GB RAM）部署至 `/home/agent/girlsband-resnet`，配置 `systemd` 开机自启（`/etc/systemd/system/girlsband-resnet.service`，实测内存约 `190.1 MB`、`MemoryMax=450M`）与 1Panel OpenResty HTTPS 反向代理（`/opt/1panel/apps/openresty/openresty/conf/conf.d/band.dreamqiu.cn.conf`，复用 `*.dreamqiu.cn` 泛域名证书、`client_max_body_size 15m`），端到端严格 TLS 实测 `高松灯 95.41%`（服务端推理 `188.30 ms`）；待 DNS 控制台将 `band.dreamqiu.cn` 由 `CNAME dreamqiucn.github.io` 切换为 `A 47.101.204.246` 后公网直连生效。

Day 116 已完成并验收通过；下一项为第 17 周 **Day 117**（撰写个人感悟与项目复盘，随后进入 Day 118 录制演示视频与交付整理）。
