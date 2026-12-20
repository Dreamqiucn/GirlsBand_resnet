from ultralytics import YOLO
from pathlib import Path
from train_resnet import CharacterDataset,build_resnet
import json
import csv
import torch
from torch.utils.data import DataLoader
from torch import nn
from opencv.cv import read_image,draw_box_cn
import cv2
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    device = "cpu"
with open("configs/model.json","r", encoding="utf-8-sig") as file:
    configs=json.load(file)
    id_to_label = {int(k): v for k, v in configs["classes"].items()}
def draw_yolo(img,results,conf_th=0.25):
        canvas=img.copy()
        colors=[(0, 200, 0), (255, 140, 0), (180, 0, 255), (0, 165, 255), (255, 0, 120)]
        for idx,box in enumerate(results.boxes):
            conf=float(box.conf[0])
            cls_id=int(box.cls[0])
            cls_name = results.names[cls_id]
            x1,y1,x2,y2=map(int,box.xyxy[0].tolist())
            crop=img[y1:y2,x1:x2]
        return crop
resnet=build_resnet().to(device)
weights =torch.load("data/models/final.pth",weights_only=True,map_location=device)
resnet.load_state_dict(weights)    
resnet.eval()
yolo_model=YOLO("data/models/anime_head_n.pt")
img=read_image("data/raw/汐见萤/millsage_hotaru_001.webp")
crop=draw_yolo(img,yolo_model(img)[0])
crop_224=cv2.resize(cv2.cvtColor(crop,cv2.COLOR_BGR2RGB),(configs["img_size"],configs["img_size"]))
pixels=torch.from_numpy(crop_224).permute(2,0,1).float()/255.0
loader=pixels.unsqueeze(0).to(device)
with torch.no_grad():
    logits=resnet(loader)
    probs=torch.softmax(logits,dim=1)
    print("预测:",id_to_label[probs.argmax().item()])
