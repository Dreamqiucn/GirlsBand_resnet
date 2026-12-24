from ultralytics import SAM
import cv2
import numpy as np
import os
import torch

os.makedirs("output/sam", exist_ok=True)
def day134():
    model=SAM("data/models/sam2.1_t.pt")
    data=np.fromfile("data/raw/汐见萤/millsage_hotaru_001.webp", dtype=np.uint8)
    img=cv2.imdecode(data,cv2.IMREAD_COLOR)
    h,w=img.shape[:2]
    res=model(img,points=[[w//2,h//2]],labels=[1])[0]
                                        #label=[1]是扣这部分，[0]是别扣这里,results依旧列表
    print("masks shape:", res.masks.data.shape, "dtype:", res.masks.data.dtype)
    cv2.imwrite("output/sam/day134.png",res.plot())
    print(f"峰值显存: {torch.cuda.max_memory_allocated() / 1024**2:.1f} MB")
def day135_A():
    model=SAM("data/models/sam2.1_t.pt")
    data=np.fromfile("data/raw/millsage.webp", dtype=np.uint8)
    img=cv2.imdecode(data,cv2.IMREAD_COLOR)
    h,w=img.shape[:2]
    res=model(img,points=[[w//2,h//2]],labels=[1])[0]
                                        #label=[1]是扣这部分，[0]是别扣这里,results依旧列表
    print("masks shape:", res.masks.data.shape, "dtype:", res.masks.data.dtype)
    cv2.imwrite("output/sam/day135_A.png",res.plot())
    print(f"峰值显存: {torch.cuda.max_memory_allocated() / 1024**2:.1f} MB")
def day135_B():
    model=SAM("data/models/sam2.1_t.pt")
    data=np.fromfile("data/raw/millsage.webp", dtype=np.uint8)
    img=cv2.imdecode(data,cv2.IMREAD_COLOR)
    h,w=img.shape[:2]
    pts=[[int(w * 0.50), int(h * 0.30)], [int(w * 0.50), int(h * 0.65)]]
    lbls=[1,1]
    res=model(img,points=[pts],labels=[[1,1]])[0]
                                        #label=[1]是扣这部分，[0]是别扣这里,results依旧列表
    print("masks shape:", res.masks.data.shape, "dtype:", res.masks.data.dtype)
    vis=res.plot()
    for (px,py) ,lb in zip(pts,lbls):
        color=(0,255,0) if lb == 1 else (0,0,255)
        cv2.circle(vis,(px,py),radius=10,color=color,thickness=-1)
    cv2.imwrite("output/sam/day135_B.png",vis)
    print(f"峰值显存: {torch.cuda.max_memory_allocated() / 1024**2:.1f} MB")
def day135_C():
    model=SAM("data/models/sam2.1_t.pt")
    data=np.fromfile("data/raw/millsage.webp", dtype=np.uint8)
    img=cv2.imdecode(data,cv2.IMREAD_COLOR)
    h,w=img.shape[:2]
    pts = [[int(w * 0.50), int(h * 0.30)], [int(w * 0.50), int(h * 0.65)], [int(w * 0.30), int(h * 0.40)]]
    lbls = [1, 1, 0]
    res=model(img,points=[pts],labels=[lbls])[0]
                                        #label=[1]是扣这部分，[0]是别扣这里,results依旧列表
    print("masks shape:", res.masks.data.shape, "dtype:", res.masks.data.dtype)
    vis=res.plot()
    for (px,py) ,lb in zip(pts,lbls):
        color=(0,255,0) if lb == 1 else (0,0,255)
        cv2.circle(vis,(px,py),radius=10,color=color,thickness=-1)
    cv2.imwrite("output/sam/day135_C.png",vis)
    print(f"峰值显存: {torch.cuda.max_memory_allocated() / 1024**2:.1f} MB")
def day136():
    model=SAM("data/models/sam2.1_t.pt")
    data=np.fromfile("data/raw/millsage.webp", dtype=np.uint8)
    img=cv2.imdecode(data,cv2.IMREAD_COLOR)
    h,w=img.shape[:2]
    box1 = [int(w * 0.38), int(h * 0.12), int(w * 0.62), int(h * 0.99)]
    res=model(img,bboxes=[box1])[0]
    mask = res.masks.data[0].cpu().numpy()   #依旧cpu
    fg_pixels = int(mask.sum())              # 前景 True 的像素总数
    fg_ratio = mask.mean() * 100             #扣出来的占比
    iou_score = float(res.boxes.conf[0])     # SAM 预测的掩膜质量（IoU）分数
    print(f"shape={mask.shape}, dtype={mask.dtype}, 像素={fg_pixels}, 占比={fg_ratio:.2f}%, IoU={iou_score:.3f}")
    vis=res.plot()
    cv2.imwrite("output/sam/day136.png",vis)
day136()
