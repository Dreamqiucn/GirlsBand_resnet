"""将已锁定的手写 ResNet-18 权重导出为单文件 ONNX，并校验 PyTorch 与 ONNX 数值一致性。"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import onnxruntime as ort
import torch
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from train_resnet import build_resnet  # noqa: E402


def verify_sample(pt_model: torch.nn.Module, session: ort.InferenceSession, x_np: np.ndarray, name: str) -> float:
    with torch.no_grad():
        pt_logits = pt_model(torch.from_numpy(x_np)).numpy()
    ort_logits = session.run(["logits"], {"input": x_np})[0]
    max_diff = float(np.max(np.abs(pt_logits - ort_logits)))
    pt_top1 = int(np.argmax(pt_logits, axis=1)[0])
    ort_top1 = int(np.argmax(ort_logits, axis=1)[0])
    print(f"[校验:{name}] max_abs_diff={max_diff:.2e} | PyTorch top1={pt_top1} | ONNX top1={ort_top1}")
    assert pt_top1 == ort_top1, f"Top-1 mismatch on {name}: {pt_top1} vs {ort_top1}"
    assert max_diff < 1e-4, f"max_abs_diff too large on {name}: {max_diff}"
    return max_diff


def main() -> int:
    cfg_path = ROOT / "configs" / "model.json"
    with open(cfg_path, "r", encoding="utf-8-sig") as f:
        cfg = json.load(f)

    img_size = int(cfg["img_size"])
    num_classes = int(cfg["num_classes"])
    weight_path = ROOT / cfg["model_path"]
    out_path = ROOT / "web" / "public" / "models" / "final_resnet18.onnx"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # 清理可能残留的同名外部数据文件
    ext_data = Path(f"{out_path}.data")
    if ext_data.exists():
        ext_data.unlink()

    model = build_resnet(num_classes=num_classes)
    state = torch.load(weight_path, map_location="cpu", weights_only=True)
    model.load_state_dict(state)
    model.eval()

    dummy = torch.randn(1, 3, img_size, img_size, dtype=torch.float32)
    torch.onnx.export(
        model,
        (dummy,),
        str(out_path),
        input_names=["input"],
        output_names=["logits"],
        opset_version=17,
        dynamo=False,
        do_constant_folding=True,
        dynamic_axes={"input": {0: "batch"}, "logits": {0: "batch"}},
    )

    if ext_data.exists():
        raise RuntimeError(f"检测到外部权重数据文件 {ext_data}，未能生成单文件 ONNX")

    size_mib = out_path.stat().st_size / (1024 * 1024)
    print(f"[导出成功] {out_path.relative_to(ROOT)} ({size_mib:.2f} MiB)")

    session = ort.InferenceSession(str(out_path), providers=["CPUExecutionProvider"])
    verify_sample(model, session, dummy.numpy(), "随机张量")

    real_img = ROOT / "data" / "raw" / "高松灯" / "0001.png"
    if real_img.exists():
        with Image.open(real_img) as im:
            im_rgba = im.convert("RGBA")
            bg = Image.new("RGBA", im_rgba.size, (255, 255, 255, 255))
            rgb = Image.alpha_composite(bg, im_rgba).convert("RGB").resize((img_size, img_size))
            x_real = (np.array(rgb, dtype=np.float32).transpose(2, 0, 1) / 255.0)[None, ...]
        verify_sample(model, session, x_real, "高松灯/0001.png")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
