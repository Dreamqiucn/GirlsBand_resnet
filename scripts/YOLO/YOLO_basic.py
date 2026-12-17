from ultralytics import YOLO
import numpy as np
import cv2
import os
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
day128()