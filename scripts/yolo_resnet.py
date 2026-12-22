from ultralytics import YOLO
from pathlib import Path
from train_resnet import CharacterDataset,build_resnet
import json
import csv
import torch
from torch.utils.data import DataLoader
from torch import nn
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import cv2
import os
os.makedirs("output/yolo", exist_ok=True)
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    device = "cpu"
with open("configs/model.json","r", encoding="utf-8-sig") as file:
    configs=json.load(file)
    id_to_label = {int(k): v for k, v in configs["classes"].items()}
resnet=build_resnet().to(device)
weights =torch.load("data/models/final.pth",weights_only=True,map_location=device)
resnet.load_state_dict(weights)    
resnet.eval()
yolo_model=YOLO("data/models/anime_head_n.pt")
def read_image(path):
    data = np.fromfile(str(path), dtype=np.uint8)
    return cv2.imdecode(data, cv2.IMREAD_COLOR)
def draw_yolo(img,results,conf_th=0.4):
    canvas=img.copy()
    for idx,box in enumerate(results.boxes):
        conf=float(box.conf[0])
        cls_id=int(box.cls[0])
        cls_name = results.names[cls_id]
        x1,y1,x2,y2=map(int,box.xyxy[0].tolist())
        crop=img[y1:y2,x1:x2]
    return crop
def predict_crop(crop):
    crop_224=cv2.resize(cv2.cvtColor(crop,cv2.COLOR_BGR2RGB),(configs["img_size"],configs["img_size"]))
    pixels=torch.from_numpy(crop_224).permute(2,0,1).float()/255.0
    loader=pixels.unsqueeze(0).to(device)
    with torch.no_grad():
        logits=resnet(loader)
        probs=torch.softmax(logits,dim=1)[0]
    cls_id=probs.argmax().item()
    return id_to_label[cls_id],probs[cls_id].item()
    
def draw_box_cn(img, box, label, color=(0, 255, 0), font_size=28):
    canvas = img.copy()
    x1, y1, x2, y2 = map(int, box)
    cv2.rectangle(canvas, (x1, y1), (x2, y2), color, 2)
    pil_img = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_img)
    font = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", size=font_size)
    left, top, right, bottom = draw.textbbox((0, 0), label, font=font)
    text_w, text_h = right - left, bottom - top
    pad_x, pad_y = 6, 4
    bg_y1 = max(0, y1 - text_h - pad_y * 2)
    bg_y2 = bg_y1 + text_h + pad_y * 2
    bg_x2 = x1 + text_w + pad_x * 2
    rgb_color = (color[2], color[1], color[0])
    draw.rectangle([x1, bg_y1, bg_x2, bg_y2], fill=rgb_color)
    draw.text((x1 + pad_x - left, bg_y1 + pad_y - top), label, font=font, fill=(0, 0, 0))
    return cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
img=read_image("data/raw/millsage.webp")
results=yolo_model(img)[0]
h, w = img.shape[:2]
canvas=img.copy()
for idx,box in enumerate(results.boxes):
    if float(box.conf[0]<0.4):
        continue
    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(w, x2), min(h, y2)
    crop = img[y1:y2, x1:x2]
    if crop.size==0:
        continue
    label,score=predict_crop(crop)
    text=f"{label} {score:.2f}" if score >=0.35 else f"未知 {score:2f}"
    canvas=draw_box_cn(canvas,(x1,y1,x2,y2),text)
cv2.imwrite("output/yolo/resnet.png",canvas)