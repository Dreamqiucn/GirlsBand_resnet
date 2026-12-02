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
val=pd.read_csv("data/manifests/val_csv.csv")
name=dict(zip(val["class_id"],val["label"]))
df=pd.read_csv("output/val_result.csv")
accuracy=df[df["结果"]=="正确"].value_counts().sum()/len(df)
print(accuracy)

macro_precision=0
macro_recall=0
macro_f1=0
val_metrics=[]
# print(name)
for idx,label in name.items():#这样代key与value
    tp=df[(df["人物"]==label)& (df["结果"]=="正确")].value_counts().sum()
    fp=df[(df["人物"] != label) & (df["预测"] == label)].value_counts().sum()
    fn=df[df["人物"]==label].value_counts().sum()-tp
    precision=tp/(tp+fp)
    recall=tp/(tp+fn)
    f1=(2*precision*recall)/(recall+precision)
    macro_precision+=precision
    macro_recall+=recall
    macro_f1+=f1
    # print(label,precision,recall,f1)
    val_metrics.append({"人物":label,"percision":precision,"recall":recall,"f1":f1,})
macro_precision=macro_precision/len(name)
macro_f1=macro_f1/len(name)
macro_recall=macro_recall/len(name)
pd.DataFrame(val_metrics).sort_values(by="f1", ascending=True).to_csv("output/val_metrics.csv", index=False, encoding="utf-8-sig"
)#根据f1从小到大排序

# val_metrics.append[{"人物":"macro","percision":mecro_precision,"recall":macro_recall,"f1":macro_f1,}]

# print(macro_precision,macro_recall,macro_f1)