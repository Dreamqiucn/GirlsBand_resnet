from ultralytics import SAM
import cv2
import numpy as np
import os
import torch

os.makedirs("output/sam", exist_ok=True)
model=SAM("data/models/sam2.1_t.pt")
data=np.fromfile("data/raw/汐见萤/millsage_hotaru_001.webp", dtype=np.uint8)
img=cv2.imdecode(data,cv2.IMREAD_COLOR)
h,w=img.shape[:2]
res=model(img,points=[[w//2,h//2]],labels=[1])[0]
                                    #label=[1]是扣这部分，[0]是别扣这里,results依旧列表
print("masks shape:", res.masks.data.shape, "dtype:", res.masks.data.dtype)
cv2.imwrite("output/sam/day134.png",res.plot())
print(f"峰值显存: {torch.cuda.max_memory_allocated() / 1024**2:.1f} MB")