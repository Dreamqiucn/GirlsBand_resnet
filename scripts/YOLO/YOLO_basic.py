from ultralytics import YOLO
import numpy as np
import cv2
import os
import sys
from pathlib import Path
import requests
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from scripts.opencv.cv import read_image,draw_box_cn 
def day127():
    os.makedirs("output/YOLO", exist_ok=True)
    model=YOLO("data/models/yolo11n.pt")
    # print(list(model.names.items()))看个类别
    data=np.fromfile("data/raw/millsage.webp", dtype=np.uint8)
    img=cv2.imdecode(data,cv2.IMREAD_COLOR)
    results=model(img,conf=0.25)
    result=results[0]
    plotted=result.plot()#yolo自带的框框
    cv2.imwrite("output/YOLO/day127_result.png",plotted)
    print("检测到人物数:", len(result.boxes))
def day128():
    model=YOLO("data/models/yolo11n.pt")
    data=np.fromfile("data/raw/millsage.webp", dtype=np.uint8)
    img=cv2.imdecode(data,cv2.IMREAD_COLOR)
    results=model(img,conf=0.25)
    boxes=results[0].boxes
    print(boxes.xyxy.shape,boxes.conf,boxes.cls)
        #N,4，置信度，类别编号
    count=0
    for box in boxes:
        x1,y1,x2,y2=map(int,box.xyxy[0].tolist())
        conf=float(box.conf[0])
        cls_id=int(box.cls[0])
        cls_name=model.names[cls_id]
        w=x2-x1
        h=y2-y1
        if (cls_name=="person")and(conf>=0.5):
            count +=1
    print(count)
def day129():
    img=read_image("data/raw/millsage.webp")
    model=YOLO("data/models/yolo11n.pt")
    results=model(img,conf=0.25)
    results=model(img,conf=0.25)
    def draw_yolo(img,results,conf_th=0.25):
        canvas=img.copy()
        colors=[(0, 200, 0), (255, 140, 0), (180, 0, 255), (0, 165, 255), (255, 0, 120)]
        for idx,box in enumerate(results[0].boxes):
            conf=float(box.conf[0])
            cls_id=int(box.cls[0])
            cls_name = model.names[cls_id]
            x1,y1,x2,y2=map(int,box.xyxy[0].tolist())
            if conf>=conf_th and cls_name=="person":
                label=f"人物{conf:.2f}"
                color=colors[idx%len(colors)]
                canvas=draw_box_cn(canvas,(x1,y1,x2,y2),label,color)
        return canvas
    output=draw_yolo(img,results)
    cv2.imwrite("output/yolo/day129.png",output)
def draw_yolo(img,results,conf_th=0.25):
        canvas=img.copy()
        colors=[(0, 200, 0), (255, 140, 0), (180, 0, 255), (0, 165, 255), (255, 0, 120)]
        for idx,box in enumerate(results.boxes):
            conf=float(box.conf[0])
            cls_id=int(box.cls[0])
            cls_name = results.names[cls_id]
            x1,y1,x2,y2=map(int,box.xyxy[0].tolist())
            if conf>=conf_th and cls_name in ("person", "head"):
                label=f"人物{conf:.2f}"
                color=colors[idx%len(colors)]
                canvas=draw_box_cn(canvas,(x1,y1,x2,y2),label,color)
        return canvas
def day130():
    imgs=[]
    paths=["data/raw/millsage.webp","data/raw/汐见萤/millsage_hotaru_001.webp","data/raw/汐见萤/millsage_hotaru_003.webp"]
    for path in paths:
        imgs.append(read_image(path))
    urls = {
    "data/models/anime_person_n.pt": "https://huggingface.co/deepghs/anime_person_detection/resolve/main/person_detect_v1.1_n/model.pt",
    "data/models/anime_head_n.pt": "https://huggingface.co/deepghs/anime_head_detection/resolve/main/head_detect_v2.0_n_yv11/model.pt",
    }
    for save_path,url in urls.items():
        if not Path(save_path).exists():
            r= requests.get(url,timeout=60)
            r.raise_for_status()
            Path(save_path).write_bytes(r.content)
            print("已下载：",save_path,len(r.content))
    models = {
        "coco_person": YOLO("data/models/yolo11n.pt"),
        "anime_person": YOLO("data/models/anime_person_n.pt"),
        "anime_head": YOLO("data/models/anime_head_n.pt"),
    }
    for m_name,model in models.items():
        reses=model(imgs,conf=0.25)
        count=0
        for count,(img,res) in enumerate(zip(imgs,reses)):
            confs=[round(float(b.conf[0]),2) for b in res.boxes]
            print("模型",m_name,"框数",len(confs),"置信率",confs)
            output=draw_yolo(img,res)
            cv2.imwrite(f"output/yolo/day130{m_name}_{count}.png",output)
day130()