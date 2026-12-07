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
val_csv = pd.read_csv("data/manifests/val_csv.csv")
labels = val_csv.sort_values("class_id")["label"].drop_duplicates().tolist()
print(labels)
df = pd.read_csv(out_dir / f"val_result_{exp_name}_{device}.csv")
cm_df = pd.crosstab(df["人物"], df["预测"])
cm_df = cm_df.reindex(index=labels, columns=labels, fill_value=0)
cm = cm_df.to_numpy()  # 转换成numpy才能显示
fig, ax = plt.subplots(figsize=(10, 7))
for i in range(len(labels)):
    for ii in range(len(labels)):
        if cm[i][ii] > 0:
            color = "white" if cm[i][ii] > cm.max() / 2 else "black"#调字体的颜色
            ax.text(ii, i, cm[i, ii], ha="center", va="center", color=color)
ax.imshow(cm, cmap="Blues")
ax.set_xticks(range(len(labels)))
ax.set_yticks(range(len(labels)))
ax.set_xticklabels(labels, rotation=45, ha="right")
ax.set_yticklabels(labels)
fig.tight_layout()
plt.savefig(out_dir / f"val_confusion_{exp_name}_{device}.png")
plt.show()
nums = {}
for i in labels:
    nums[i] = int(df[(df["结果"] == "错误") & (df["人物"] == i)].value_counts().sum())
num_df = pd.Series(nums).sort_values(ascending=False)
top_pairs = (
    df[df["结果"] == "错误"]
    .groupby(["人物", "预测"])#保留人物和预测组
    .size()#计数
    .sort_values(ascending=False)
)
print(top_pairs.head(10))
print(num_df)
