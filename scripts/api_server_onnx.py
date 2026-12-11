"""Lightweight ONNX Runtime FastAPI server for GirlsBand ResNet-18 inference."""

import io
import json
import os
import threading
from pathlib import Path
from time import perf_counter

import numpy as np
import onnxruntime as ort
import uvicorn
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles
from PIL import Image, ImageOps
from starlette.concurrency import run_in_threadpool

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = Path(os.getenv("CONFIG_PATH", PROJECT_ROOT / "configs" / "model.json"))
MODEL_ONNX_PATH = Path(
    os.getenv(
        "MODEL_ONNX_PATH",
        PROJECT_ROOT / "web" / "public" / "models" / "final_resnet18.onnx",
    )
)
STATIC_DIR = Path(os.getenv("STATIC_DIR", PROJECT_ROOT / "web" / "dist"))
ORT_THREADS = int(os.getenv("ORT_THREADS", "2"))
MAX_UPLOAD_BYTES = int(os.getenv("MAX_UPLOAD_BYTES", str(15 * 1024 * 1024)))
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "1030"))

with CONFIG_PATH.open("r", encoding="utf-8-sig") as f:
    config = json.load(f)

num_classes = int(config["num_classes"])
img_size = int(config["img_size"])
id_label = {int(class_id): label for class_id, label in config["classes"].items()}
ordered_classes = [id_label[i] for i in range(num_classes)]

sess_opts = ort.SessionOptions()
sess_opts.intra_op_num_threads = ORT_THREADS
sess_opts.inter_op_num_threads = 1
sess_opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL

session = ort.InferenceSession(
    str(MODEL_ONNX_PATH),
    sess_options=sess_opts,
    providers=["CPUExecutionProvider"],
)
input_name = session.get_inputs()[0].name
output_name = session.get_outputs()[0].name
infer_lock = threading.Lock()

app = FastAPI(title="GirlsBand ResNet-18 ONNX API")


def preprocess_image(data: bytes, target_size: int) -> np.ndarray:
    """Decode image bytes, handle RGBA cutout cropping, and return (1, 3, H, W) float32 tensor."""
    try:
        with Image.open(io.BytesIO(data)) as raw_im:
            im = ImageOps.exif_transpose(raw_im).convert("RGBA")
    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail="无法解析图片文件，请上传 JPG / PNG / WEBP 格式",
        ) from exc

    alpha = np.array(im)[:, :, 3]
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    rgb = Image.alpha_composite(bg, im).convert("RGB")

    # Match scripts/api_server.py: auto-focus upper body for tall transparent cutouts
    if np.mean(alpha < 128) > 0.20:
        ys, xs = np.where(alpha > 20)
        if len(xs) > 0:
            by0, by1 = int(ys.min()), int(ys.max())
            bx0, bx1 = int(xs.min()), int(xs.max())
            bh, bw = by1 - by0, bx1 - bx0
            if bh > bw * 1.2:
                cx = (bx0 + bx1) / 2
                side = max(int(bh * 0.42), int(bw * 0.55))
                side = min(side, rgb.width, rgb.height)
                left = int(max(0, min(rgb.width - side, cx - side / 2)))
                top = int(max(0, min(rgb.height - side, by0 - side * 0.08)))
                rgb = rgb.crop((left, top, left + side, top + side))

    rgb = rgb.resize((target_size, target_size))
    arr = np.asarray(rgb, dtype=np.float32) / 255.0
    return np.ascontiguousarray(np.transpose(arr, (2, 0, 1))[None, ...], dtype=np.float32)


@app.get("/api/health")
def health_check():
    """Return service liveness and inference engine."""
    return {"status": "ok", "engine": "onnxruntime"}


@app.get("/api/info")
def get_info():
    """Return model metadata and character class roster."""
    val_acc = config.get("val_metrics", {}).get("val_acc")
    test_acc = config.get("test_metrics", {}).get("test_acc")
    return {
        "exp_name": config["exp_name"],
        "arch": config["arch"],
        "img_size": img_size,
        "num_classes": num_classes,
        "val_acc": val_acc,
        "test_acc": test_acc,
        "cc": test_acc,
        "engine": "onnxruntime",
        "classes": ordered_classes,
    }


def run_inference(data: bytes, topk: int) -> tuple[list[dict], float]:
    """Decode, preprocess, run ONNX inference under lock, and return top-k + latency."""
    t0 = perf_counter()
    x = preprocess_image(data, img_size)
    with infer_lock:
        logits = session.run([output_name], {input_name: x})[0][0].astype(np.float64)

    shifted = logits - np.max(logits)
    exps = np.exp(shifted)
    probs = exps / np.sum(exps)

    k = max(1, min(topk, num_classes))
    top_ids = np.argsort(-probs)[:k]

    topk_list = [
        {
            "class_id": int(cid),
            "label": id_label[int(cid)],
            "score": float(probs[cid]),
        }
        for cid in top_ids
    ]

    elapsed_ms = (perf_counter() - t0) * 1000.0
    return topk_list, elapsed_ms


@app.post("/api/predict")
async def predict(file: UploadFile = File(...), topk: int = 5):
    """Run CPU ONNX Runtime inference off the event loop and return top-k predictions."""
    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="上传文件为空")
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="图片体积超过 15 MB 限制")

    topk_list, elapsed_ms = await run_in_threadpool(run_inference, data, topk)
    return {
        "filename": file.filename,
        "top1": topk_list[0],
        "topk": topk_list,
        "inference_ms": elapsed_ms,
        "inference_time": elapsed_ms,
    }


if STATIC_DIR.is_dir() and (STATIC_DIR / "index.html").is_file():
    app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="static")

if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT)
