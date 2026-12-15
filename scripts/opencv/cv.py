import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

os.makedirs("output/opencv",exist_ok=True)
def day122():
    img=cv2.imread("data/raw/millsage_hotaru_002.webp")
    img_2=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    img_np=np.fromfile("data/raw/汐见萤/millsage_hotaru_001.webp", dtype=np.uint8)
    #注意编码uint8，从numpy得到的顺序是WHC，而cv2直接得到的是HWC
    img_np2=cv2.imdecode(img_np,cv2.IMREAD_COLOR)
    cv2.imwrite("output/opencv/day122.png",img_2)
    print(type(img),img.shape,img.dtype,img[0,0],img_np2.shape)
    fig,axes=plt.subplots(1,3)
    axes[0].imshow(img)
    axes[1].imshow(img_2)
    axes[2].imshow(img_np2)
    plt.savefig("output/opencv/day122_vs.png")
    plt.show()
def day123():
    data=np.fromfile("data/raw/汐见萤/millsage_hotaru_003.webp", dtype=np.uint8)
    img=cv2.imdecode(data,cv2.IMREAD_COLOR)
    h,w=img.shape[:2]
    print(h,w)
    img_224=cv2.resize(img,(224,224))
    img_half=cv2.resize(img,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA)
    y1 = int(h * 0.1)
    y2 = int(h * 0.7)
    x1 = int(w * 0.2)
    x2 = int(w * 0.8)
    roi=img[y1:y2,x1:x2]
    fig,axes=plt.subplots(1,4)
    axes[0].imshow(img)
    axes[1].imshow(img_224)
    axes[2].imshow(img_half)
    axes[3].imshow(roi)
    plt.savefig("output/opencv/day123_resize.png")
    plt.show()
day123()