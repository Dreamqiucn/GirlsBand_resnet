import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
img=cv2.imread("data/raw/millsage_hotaru_002.webp")
img_2=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
os.makedirs("output/opencv",exist_ok=True)
cv2.imwrite("output/opencv/day122.png",img_2)
img_np=np.fromfile("data/raw/汐见萤/millsage_hotaru_001.webp", dtype=np.uint8)
img_np2=cv2.imdecode(img_np,cv2.IMREAD_COLOR)
print(type(img),img.shape,img.dtype,img[0,0],img_np2.shape)
fig,axes=plt.subplots(1,3)
axes[0].imshow(img)
axes[1].imshow(img_2)
axes[2].imshow(img_np2)
plt.savefig("output/opencv/day122_vs.png")
plt.show()
