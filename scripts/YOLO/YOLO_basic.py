from ultralytics import YOLO
import numpy as np
import cv2
import os
os.makedirs("output/yolo", exist_ok=True)
model=YOLO("data/models/yolo11n.pt")
# print(list(model.names.items()))看个类别
data=np.fromfile("data/raw/millsage.webp", dtype=np.uint8)
img=cv2.imdecode(data,cv2.IMREAD_COLOR)
results=model(img,conf=0.25)
result=results[0]
plotted=result.plot()#yolo自带的框框
cv2.imwrite("output/YOLO/day127_result.png",plotted)
print("检测到人物数:", len(result.boxes))
