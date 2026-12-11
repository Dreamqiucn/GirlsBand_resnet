# Web 推理台与服务器部署变更记录

本文档记录 `GirlsBand ResNet-18` Web 展示端、推理接口、GitHub Pages 静态部署与国内服务器轻量部署（`band.dreamqiu.cn`）的演进历史与线上运维速查。

---

## 一、当前运行架构

| 部署形态 | 访问入口 | 推理引擎与加载方式 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **国内服务器（主站点）** | `https://band.dreamqiu.cn` | OpenResty HTTPS 反代 → `127.0.0.1:1030` FastAPI + `ONNX Runtime`（CPU 单进程），访客无需下载模型 | 公网展示、国内高速秒开 |
| **GitHub Pages（备用）** | `https://dreamqiucn.github.io/GirlsBand_resnet/` | 无后端，自动回退浏览器本地 `ONNX Runtime Web`（FP16 ONNX，约 `21.4 MB`，首次缓存） | 纯静态托管兜底 |
| **本地开发 / 联调** | `http://127.0.0.1:2008` | `python run.py` 同时拉起 PyTorch 版 `scripts/api_server.py`（`1030`）与 Vite 前端（`2008`） | 本地开发调试 |

### 国内服务器链路（`agent`，`47.101.204.246`，2 vCPU / 1.6 GB RAM / 0 Swap）

```text
用户浏览器
  │  HTTPS (443, *.dreamqiu.cn 泛域名证书, HTTP 自动 301 跳转)
  ▼
1Panel OpenResty (1Panel-openresty-1j4j, host 网络模式)
  ├── location = /api/predict → 单 IP 限流 (2r/s, burst=6, 超限 JSON 429) → http://127.0.0.1:1030
  └── location /              → 直接反代至 http://127.0.0.1:1030
  ▼
girlsband-resnet.service (systemd 开机自启, MemoryMax=450M, 实测常驻 ~190–236 MB)
  └── scripts/api_server_onnx.py (零 PyTorch 依赖, ORT_THREADS=2, 线程池+互斥锁)
        ├── /          → 静态托管 web/dist
        └── /api/*     → 推理 web/public/models/final_resnet18.onnx (FP16)
```

---

## 二、变更记录（按时间排序）

### 2026-12-09 · v0.1 初版 Web 推理工作台（Day 114，`2376a20`）
- **FastAPI PyTorch 后端**（[scripts/api_server.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/api_server.py)）：
  - 监听 `127.0.0.1:1030`，启动时只读 [configs/model.json](file:///Users/qiuyaojia/Desktop/image-class/configs/model.json) 与锁定权重，不依赖数据集 CSV。
  - 提供 `GET /api/info` 与 `POST /api/predict?topk=5`；修复 RGBA 透明抠图直转 `RGB` 变黑底导致的误判，接入「白底合成 + 瘦高透明立绘偏上聚焦裁剪」。
- **Vue 3 + Vite 前端与一键启动**（[web/](file:///Users/qiuyaojia/Desktop/image-class/web/)、[run.py](file:///Users/qiuyaojia/Desktop/image-class/run.py)）：
  - 监听 `127.0.0.1:2008` 并代理 `/api` 至 `1030`，支持点击上传、拖拽、剪贴板粘贴（`Ctrl/Cmd+V`）、Top-5 / Top-3 / 全部 29 位切换、最近 6 张历史切换与耗时显示。
  - 制作并居中裁切 29 位角色卡片头像（`web/public/avatars/0.webp`..`28.webp`），支持按 6 部作品筛选并高亮识别命中角色。
  - 新增根目录跨平台启动脚本 [run.py](file:///Users/qiuyaojia/Desktop/image-class/run.py)。

### 2026-12-09 · v0.1.1 跨平台路径兼容与更名同步（Day 115，`98839b2`）
- 更新 `run.py` 查找 Python 环境的逻辑以兼容 Windows `miniforge3`。
- 配合项目从 `image-class` 更名为 `GirlsBand_resnet`，同步更新 GitHub 链接与环境命名。

### 2026-12-10 · v0.2 前端交互增强与 GitHub Pages 纯前端部署（`74f3db0`）
- **框选裁剪与模型档案弹窗**：
  - 新增 [ImageCropModal.vue](file:///Users/qiuyaojia/Desktop/image-class/web/src/components/ImageCropModal.vue)，支持对全身立绘或多人同框图片手动画框截取角色区域后识别。
  - 新增 [ModelInfoModal.vue](file:///Users/qiuyaojia/Desktop/image-class/web/src/components/ModelInfoModal.vue) 三标签模型档案，内置最新实验对比图（`plot_experiment.png`）与 29×29 混淆矩阵（`final_confusion.png`）。
- **UI 细节调整**：
  - 新增 Top-1 `< 35%` 低置信度拒识提示（「低置信度 · 可能不在收录角色内」），保留 Top-K 分布展示并去掉高/中置信度胶囊。
  - 顶栏精简并在右上角加入 GitHub Star 实时按钮，左上角徽标调整为 `GirlsBand` / `ResNet-18` 两行显示。
- **浏览器端 ONNX 推理与 Pages 自动部署**：
  - 新增 [scripts/export_onnx.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/export_onnx.py) 与 [onnxPredictor.js](file:///Users/qiuyaojia/Desktop/image-class/web/src/utils/onnxPredictor.js)，引入 `onnxruntime-web` WASM 在浏览器本地完成与 PyTorch 一致的前处理及推理。
  - 新增 [.github/workflows/deploy-pages.yml](file:///Users/qiuyaojia/Desktop/image-class/.github/workflows/deploy-pages.yml)，推送 `main` 后自动构建发布到 GitHub Pages。

### 2026-12-10 · v0.3 FP16 模型瘦身与国内服务器轻量部署（Day 116，`7b580fa`）
- **FP16 ONNX 轻量化**：
  - 升级 `scripts/export_onnx.py` 为 FP16 权重存储 + 运行时转 FP32 导出，[final_resnet18.onnx](file:///Users/qiuyaojia/Desktop/image-class/web/public/models/final_resnet18.onnx) 体积从 `42.68 MiB` 减半至 **`21.35 MiB`**（`22,385,102 bytes`），669 张验证集精度零损失保持 **`86.70%`**（`580/669`）。
- **零 PyTorch 轻量全端服务与双端自适应**：
  - 新增 [scripts/api_server_onnx.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/api_server_onnx.py)（仅依赖 `fastapi`、`uvicorn`、`onnxruntime`、`pillow`、`numpy`、`python-multipart`），单进程提供 `/api/health`、`/api/info`、`/api/predict`（限制 15 MB）并自动挂载 `web/dist` 静态资源。
  - 新增 [deploy/](file:///Users/qiuyaojia/Desktop/image-class/deploy/) 目录（`Dockerfile`、`docker-compose.yml`、`requirements-onnx.txt`）与 [.dockerignore](file:///Users/qiuyaojia/Desktop/image-class/.dockerignore) 供容器化复现。
  - 修改 [App.vue](file:///Users/qiuyaojia/Desktop/image-class/web/src/App.vue)：移除仅本地探测限制，所有域名打开时先以 2s 超时探测 `/api/info`（校检 JSON 格式与 `classes` 数组）——命中服务端则走 `服务端 · ONNX`（零模型下载），404 时（如 GitHub Pages）自动回退浏览器 `ONNX FP16`。
- **国内服务器 `agent` 落地与 1Panel HTTPS 配置**：
  - 部署至 `agent:/home/agent/girlsband-resnet`，利用 `virtualenv` 创建独立 `.venv` 并以软链接复用 `web/dist/models/final_resnet18.onnx`。
  - 配置 `/etc/systemd/system/girlsband-resnet.service` 开机自启（`MemoryMax=450M`、`ORT_THREADS=2`）。
  - 在 1Panel OpenResty 新增 `/opt/1panel/apps/openresty/openresty/conf/conf.d/band.dreamqiu.cn.conf`，复用 `*.dreamqiu.cn` 泛域名 HTTPS 证书，开启 HTTP→HTTPS 301 与 `client_max_body_size 15m`。

### 2026-12-11 · v0.3.1 并发加固、防刷限流、图表与备案号更新（`7d9996e` 及待提交改动）
- **并发与事件循环优化**（[scripts/api_server_onnx.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/api_server_onnx.py)，`7d9996e`）：
  - 将图像预处理与 `session.run(...)` 抽离为 `run_inference()` 并通过 `run_in_threadpool` 执行，避免 CPU 推理阻塞 `/api/health`、`/api/info` 和静态页面响应；在 `session.run(...)` 外加 `threading.Lock()` 防止多请求在 2 核 CPU 上抢占线程抖动。
- **OpenResty 单 IP 接口防刷限流**（`agent` 线上配置 `band.dreamqiu.cn.conf`）：
  - 针对 `location = /api/predict` 新增 `limit_req_zone`（`rate=2r/s`、`burst=6 nodelay`），超出突发频率返回 JSON 格式 `429`（`{"detail":"请求过于频繁，请稍后再试"}`）；静态资源与 `/api/info` 不限流。
- **前端图表与 ICP 备案号上线**（[App.vue](file:///Users/qiuyaojia/Desktop/image-class/web/src/App.vue)、[plot_experiment.png](file:///Users/qiuyaojia/Desktop/image-class/web/public/charts/plot_experiment.png)）：
  - 同步最新版实验对比图 `plot_experiment.png` 到 `web/dist/charts/` 及 `agent` 线上目录（SHA-256 校验一致）。
  - 在 `App.vue` 底部新增 `鲁ICP备2026040204号-1`（链接至 `http://beian.miit.gov.cn/`），通过 `showBeian` 仅在 `dreamqiu.cn` / `*.dreamqiu.cn` 域名下显示，GitHub Pages 不显示；已重新 `npm run build` 并同步至 `agent` 验证生效。

---

## 三、线上运维与更新速查（`agent`）

- **应用目录**：`/home/agent/girlsband-resnet`
- **Systemd 服务**：`/etc/systemd/system/girlsband-resnet.service`
- **Nginx 站点配置**：`/opt/1panel/apps/openresty/openresty/conf/conf.d/band.dreamqiu.cn.conf`

```bash
# 查看/重启后端服务与日志
ssh agent "sudo systemctl status girlsband-resnet"
ssh agent "sudo systemctl restart girlsband-resnet"
ssh agent "sudo journalctl -u girlsband-resnet -n 50"

# 本地修改前端后同步到服务器
cd web && npm run build
ssh agent "rm -f ~/girlsband-resnet/web/dist/assets/index-*.js ~/girlsband-resnet/web/dist/assets/index-*.css"
scp web/dist/index.html agent:~/girlsband-resnet/web/dist/index.html
scp web/dist/assets/index-*.js web/dist/assets/index-*.css agent:~/girlsband-resnet/web/dist/assets/

# 本地修改后端脚本后同步并重启
scp scripts/api_server_onnx.py agent:~/girlsband-resnet/scripts/api_server_onnx.py
ssh agent "sudo systemctl restart girlsband-resnet"

# 修改 OpenResty 配置后校验并热加载
ssh agent "sudo docker exec 1Panel-openresty-1j4j nginx -t && sudo docker exec 1Panel-openresty-1j4j nginx -s reload"
```
