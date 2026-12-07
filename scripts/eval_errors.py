from torch import nn
from torch.utils.data import DataLoader
from torchvision.transforms import RandomHorizontalFlip
from PIL import Image
from pathlib import Path
import torch
import csv
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from train_resnet import config

if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    device = "cpu"
exp_name = config["exp_name"]
out_dir = Path("output") / exp_name
out_dir.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.sans-serif"] = [
    "Hiragino Sans GB",
    "Microsoft YaHei",
    "SimHei",
    "Songti SC",
]
plt.rcParams["axes.unicode_minus"] = False
result = pd.read_csv(out_dir / f"val_result_{exp_name}_{device}.csv")
# result=result.rename(columns={"人物":"label"})
val_csv = pd.read_csv("data/manifests/val_csv.csv")
val_csv = val_csv.drop(columns=["exclude_reason"])
works = val_csv.sort_values("class_id")["work"].drop_duplicates().tolist()
labels = val_csv.sort_values("class_id")["label"].drop_duplicates().tolist()
val_all = pd.concat([val_csv, result[["预测", "结果"]]], axis=1)  # 行合并用axis=1
inwork = 0
label_to_work = dict(zip(val_all["label"], val_all["work"]))
err_val = val_all[val_all["结果"] == "错误"]
err_val.to_csv(out_dir / f"val_errors_{exp_name}_{device}.csv", index=False, encoding="utf-8-sig")

# for path in err_val["path"]:
#     if (
#         val_all[val_all["path"] == path]["work"].item()
#         == label_to_work[val_all[val_all["path"] == path]["预测"].item()]
#     ):
#         inwork += 1
# print("作品内认错", inwork, "作品外认错", len(err_val) - inwork)
# sample_rows = err_val.sample(8, random_state=42)
# fig, axes = plt.subplots(2, 4, figsize=(12, 6))
# axes = axes.flatten()
# for i in range(8):
#     row = sample_rows.iloc[i]
#     with Image.open("data/raw/"+ row["path"]) as image:
#         rgb = image.convert("RGB")
#     axes[i].imshow(rgb)
#     axes[i].set_title(f"真:{row['label']} 猜:{row['预测']}")
#     axes[i].set_xticks([])
#     axes[i].set_yticks([])
# plt.savefig(out_dir / f"val_errors_grid_{exp_name}_{device}.png")
# plt.show()

shiomi = val_all[val_all["label"] == "汐见萤"]
# print(shiomi)
shiomi_right = shiomi[shiomi["结果"] == "正确"].sample(3, random_state=42)
shiomi_gpt = shiomi[shiomi["预测"] == "gpt娘"].sample(3, random_state=42)
print(shiomi_right)
print(shiomi_gpt)
fig,axes=plt.subplots(2,3)
#上面三个显示被认对的，下面显示被认错的
for i in range(6):
    if i <3:
        path=shiomi_right.iloc[i,0]
        print(path)
        with Image.open("data/raw/"+path) as image:
            image=image.resize((128,128))
        axes[0][i].imshow(image)
    else:
        path = shiomi_gpt["path"].iloc[i-3]
        with Image.open("data/raw/"+path) as image:
            image=image.resize((128,128))
        axes[1][i-3].imshow(image)    
plt.show()