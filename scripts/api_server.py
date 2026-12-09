from fastapi import FastAPI,UploadFile,File,HTTPException
import uvicorn
import io
import json
from time import perf_counter
from train_resnet import build_resnet
import torch
from PIL import Image
import numpy as np
import pandas as pd

with open("configs/model.json","r", encoding="utf-8-sig") as file:
    config=json.load(file)
id_label={int(class_id):label for class_id, label in config["classes"].items()}
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    device = "cpu"
weights = torch.load(
    config["model_path"], weights_only=True, map_location=device
)
resnet = build_resnet(num_classes=config["num_classes"])
resnet = resnet.to(device)
resnet.load_state_dict(weights)
resnet.eval()

app=FastAPI()
@app.get("/api/info")
def get_info():
    return {
        "exp_name": config["exp_name"],
        "arch": config["arch"],
        "img_size": config["img_size"],
        "num_classes": config["num_classes"],
        "cc": config["test_metrics"]["test_acc"],
        "classes": [id_label[i] for i in range(config["num_classes"])],
    }
@app.post("/api/predict")
async def predict(file:UploadFile=File(...),topk:int=5):
    t0=perf_counter()

    data=await file.read()
    im = Image.open(io.BytesIO(data)).convert("RGBA")
    alpha = np.array(im)[:, :, 3]
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    rgb = Image.alpha_composite(bg, im).convert("RGB")
    if np.mean(alpha < 128) > 0.20:
        ys, xs = np.where(alpha > 20)
        if len(xs) > 0:
            by0, by1, bx0, bx1 = int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())
            bh, bw = by1 - by0, bx1 - bx0
            if bh > bw * 1.2:
                cx = (bx0 + bx1) / 2
                side = max(int(bh * 0.42), int(bw * 0.55))
                side = min(side, rgb.width, rgb.height)
                left = int(max(0, min(rgb.width - side, cx - side / 2)))
                top = int(max(0, min(rgb.height - side, by0 - side * 0.08)))
                rgb = rgb.crop((left, top, left + side, top + side))
    rgb = rgb.resize((config["img_size"], config["img_size"]))
    pixel=torch.from_numpy(np.array(rgb)).permute(2,0,1)/255.0
    x=pixel.unsqueeze(0).to(device)  #补出batch变成dataloader(1, 3, 224, 224)
    with torch.no_grad():
        logits=resnet(x)
        probs=torch.softmax(logits,dim=1)[0]#把最外面一层batch剥掉
        scores,ids=torch.topk(probs,k=min(topk,config["num_classes"]))
    topk_list=[]
    for score,class_id in zip(scores,ids):
        topk_list.append({
            "class_id": class_id.item(),
            "label": id_label[class_id.item()],
            "score": score.item(),
        })
    return {
        "filename":file.filename,
        "top1":topk_list[0],
        "topk":topk_list,
        "inference_time":(perf_counter()-t0)*1000
    }
if __name__ =="__main__":
    uvicorn.run(app,host="127.0.0.1",port=1030)