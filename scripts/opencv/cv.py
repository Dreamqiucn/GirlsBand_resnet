import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
from PIL import Image, ImageDraw, ImageFont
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
def day124():
    data=np.fromfile("data/raw/汐见萤/millsage_hotaru_001.webp", dtype=np.uint8)
    img=cv2.imdecode(data,cv2.IMREAD_COLOR)
    # img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB) 因为最后存图也是BGR，所以颜色就正常了，如果转一下的话反而会不正常
    canvas=img.copy()
    h,w=img.shape[:2]
    y1 = int(h * 0.1)
    y2 = int(h * 0.7)
    x1 = int(w * 0.2)
    x2 = int(w * 0.8)
    label="shiomi"          #左上角，右下角
    cv2.rectangle(canvas, (x1, y1), (x2, y2), (0, 255, 0), 2)
    (text_w,text_h),baseline=cv2.getTextSize(label,cv2.FONT_HERSHEY_SIMPLEX,1,2)#字号和粗细
    cv2.rectangle(canvas,(x1, y1 - text_h - baseline - 6), (x1 + text_w + 6, y1),(0,255,0),-1)
    cv2.putText(canvas, label, (x1 + 3, y1 - baseline - 3), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)
                                #左下角
    cv2.imwrite("output/opencv/day124_bbox.png", canvas)
def read_image(path):
    data = np.fromfile(str(path), dtype=np.uint8)
    return cv2.imdecode(data, cv2.IMREAD_COLOR)

def draw_box_cn(img, box, label, color=(0, 255, 0), font_size=28):
    canvas = img.copy()
    x1, y1, x2, y2 = map(int, box)

    # 1. 先用 OpenCV 画人物检测框（不改动原图）
    cv2.rectangle(canvas, (x1, y1), (x2, y2), color, 2)

    # 2. 转成 PIL 一次性画“实心底色条 + 中文标签”（注意 PIL 用 RGB）
    pil_img = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_img)
    font = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", size=font_size)

    left, top, right, bottom = draw.textbbox((0, 0), label, font=font)
    text_w, text_h = right - left, bottom - top
    #量字的宽高
    pad_x, pad_y = 6, 4

    # 防止框太靠顶时标签超出画布
    bg_y1 = max(0, y1 - text_h - pad_y * 2)
    bg_y2 = bg_y1 + text_h + pad_y * 2
    bg_x2 = x1 + text_w + pad_x * 2

    rgb_color = (color[2], color[1], color[0])
    draw.rectangle([x1, bg_y1, bg_x2, bg_y2], fill=rgb_color)
    draw.text((x1 + pad_x - left, bg_y1 + pad_y - top), label, font=font, fill=(255, 255, 255))

    # 3. 写完字之后再转回 OpenCV BGR 返回
    return cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
def apply_mask(img,mask,color=(255,180,0),alpha=0.4):
    canvas = img.copy()
    overlay = img.copy()
    overlay[mask] = (255, 180, 0)
    return cv2.addWeighted(canvas,1-alpha,overlay,alpha,0)
                                #原版占比 遮盖占比
if __name__ == "__main__":
    img = read_image("data/raw/汐见萤/millsage_hotaru_001.webp")
    h, w = img.shape[:2]
    mask = np.zeros((h, w), dtype=bool)
    box = (int(w * 0.15), int(h * 0.06), int(w * 0.85), int(h * 0.65))
    mask[box[1]:box[3], box[0]:box[2]] = True
    result=apply_mask(image,mask)
    result = draw_box_cn(result, box, "汐见萤 0.96", color=(0, 200, 0), font_size=28)
    cv2.imwrite("output/opencv/day125_bbox.png", result)