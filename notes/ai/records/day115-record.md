# Day 115 每日记录

日期：2026-12-09 ~ 2026-12-10。主题：整理训练、评估和预测入口，核对配置/权重/类别映射，项目更名与 Web 端增强（含 GitHub Pages 纯前端部署）。

1. **入口与工程一致性整理**：
   - 修复 [.github/workflows/python-app.yml](file:///Users/qiuyaojia/Desktop/image-class/.github/workflows/python-app.yml)（升级至 Python 3.12、`flake8` 排除 `web/`、`pytest --ignore=scripts`）与 [environment.yml](file:///Users/qiuyaojia/Desktop/image-class/environment.yml) 缩进；统一 [scripts/eval_test.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/eval_test.py) 读取 [configs/model.json](file:///Users/qiuyaojia/Desktop/image-class/configs/model.json) 中的 `model_path`（`data/models/final.pth`），并加入 `if __name__ == "__main__":` 保护与输出目录自动创建；更新 [run.py](file:///Users/qiuyaojia/Desktop/image-class/run.py) 兼容 `miniforge3`。
   - 将 Git 远程仓库与本地 Conda 环境从 `image-class` 统一更名并同步为 `GirlsBand_resnet`（同步修复 macOS 下 `torch/lib/libomp.dylib` 软链），并在本地复核 `eval_test.py` 与 `run.py` 链路一致。
2. **Web 前端增强与 GitHub Pages 静态部署**：
   - 新增手动裁剪弹窗 [ImageCropModal.vue](file:///Users/qiuyaojia/Desktop/image-class/web/src/components/ImageCropModal.vue)、3 标签模型档案弹窗 [ModelInfoModal.vue](file:///Users/qiuyaojia/Desktop/image-class/web/src/components/ModelInfoModal.vue)（更新 10 组实验对比图 [plot_experiment.png](file:///Users/qiuyaojia/Desktop/image-class/web/public/charts/plot_experiment.png) 与 [final_confusion.png](file:///Users/qiuyaojia/Desktop/image-class/web/public/charts/final_confusion.png)）、低置信度（`< 35%`）拒识提示（保留 Top-K 概率分布，移除高/中置信度胶囊）、GitHub Star 按钮与简洁顶栏。
   - 新增 [scripts/export_onnx.py](file:///Users/qiuyaojia/Desktop/image-class/scripts/export_onnx.py) 与 [onnxPredictor.js](file:///Users/qiuyaojia/Desktop/image-class/web/src/utils/onnxPredictor.js) 接入浏览器端 `onnxruntime-web` 推理，并通过 [.github/workflows/deploy-pages.yml](file:///Users/qiuyaojia/Desktop/image-class/.github/workflows/deploy-pages.yml) 实现推送 `main` 后自动部署到 `https://dreamqiucn.github.io/GirlsBand_resnet/`。

Day 115 核心任务及前端静态托管扩展已全部完成并验证通过，顺接进入 Day 116。
