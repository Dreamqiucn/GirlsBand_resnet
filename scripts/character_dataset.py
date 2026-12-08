from torch import nn
from torch.utils.data import DataLoader
from torchvision import transforms
from PIL import Image
from pathlib import Path
import torch
import csv
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class CharacterDataset(torch.utils.data.Dataset):
    def __init__(self,path,img_size,transform=None,erasing_p=0.0):
        super().__init__()
        with open(path,"r",encoding="utf-8-sig",newline="")as file:
            reader=csv.DictReader(file)
            self.rows=list(reader)
        self.cache=np.empty((len(self.rows),img_size,img_size,3),dtype=np.uint8)
        for idx,row in enumerate(self.rows):
            with Image.open("data/raw/"+row["path"]) as image:
                self.cache[idx]=np.array(image.convert("RGB").resize((img_size,img_size)))
        self.transform=transform
        self.erasing=transforms.RandomErasing(p=erasing_p,scale=(0.02,0.15)) if erasing_p !=0.0 else None
    def __len__(self):
        return len(self.rows)
    def __getitem__(self,num):
        rgb=Image.fromarray(self.cache[num])
        if self.transform is not None:
            rgb=self.transform(rgb)
        pixels=torch.from_numpy(np.array(rgb)).permute(2,0,1)
        pixels=pixels/255.0
        if self.erasing is not None:
            pixels=self.erasing(pixels)#这个是改变tensor，所以最后搞
        return pixels,int(self.rows[num]["class_id"])

###上面是增加反转的
###下面是加速读取的写法，先都一口气缩放完再翻转，这个快多了

# class CharacterDataset(torch.utils.data.Dataset):
#     def __init__(self,path,tran=0,transform=False):
#         super().__init__()
#         with open(path,"r",encoding="utf-8-sig",newline="")as file:
#             reader=csv.DictReader(file)
#             self.rows=list(reader)
#         self.cache=np.empty((len(self.rows),128,128,3),dtype=np.uint8)
#         self.flip=RandomHorizontalFlip(p=tran)
#         for idx,row in enumerate(self.rows):
#             with Image.open("data/raw/"+row["path"]) as image:
#                 self.cache[idx]=np.array(image.convert("RGB").resize((128,128)))
#         self.transform=transform
#     def __len__(self):
#         return len(self.rows)
#     def __getitem__(self,num):
#         t
#         rgb=Image.fromarray(self.cache[num])
#         rgb=self.flip(rgb)
#         pixels=torch.from_numpy(np.array(rgb)).permute(2,0,1)
#         pixels=pixels/255.0
#         return pixels,int(self.rows[num]["class_id"])

###下面是老老写法
# class CharacterDataset(torch.utils.data.Dataset):
#     def __init__(self,p,tran=0):
#         super().__init__()
#         self.p=p
#         self.tran=tran
#         with open(p,"r",encoding="utf-8-sig",newline="")as file:
#             reader=csv.DictReader(file)
#             self.rows=list(reader)
#     def __len__(self):
#         return len(self.rows)
#     def __getitem__(self,num):
#         path="data/raw/"+self.rows[num]["path"]
#         with Image.open(path)as image:
#             rgb=image.convert("RGB")
#             rgb=rgb.resize((128,128))
#             flip=RandomHorizontalFlip(p=self.tran)
#             rgb=flip(rgb)
#             pixels=torch.from_numpy(np.array(rgb)).permute(2,0,1)
#             pixels=pixels/255.0
#             return pixels,int(self.rows[num]["class_id"])
# train_loader=DataLoader(CharacterDataset("data/manifests/train_csv.csv",1),batch_size=8,shuffle=True)
# val_loader=DataLoader(CharacterDataset("data/manifests/val_csv.csv"),batch_size=8,shuffle=False)
# images,labels = next(iter(train_loader))
# print(images.shape, labels.shape)