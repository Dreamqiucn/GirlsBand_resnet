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


class CharacterDataset(torch.utils.data.Dataset):
    def __init__(self,p,tran=0):
        super().__init__()
        self.p=p
        self.tran=tran
        with open(p,"r",encoding="utf-8-sig",newline="")as file:
            reader=csv.DictReader(file)
            self.rows=list(reader)
    def __len__(self):
        return len(self.rows)
    def __getitem__(self,num):
        path="data/raw/"+self.rows[num]["path"]
        with Image.open(path)as image:
            rgb=image.convert("RGB")
            rgb=rgb.resize((128,128))
            flip=RandomHorizontalFlip(p=self.tran)
            rgb=flip(rgb)
            pixels=torch.from_numpy(np.array(rgb)).permute(2,0,1)
            pixels=pixels/255.0
            return pixels,int(self.rows[num]["class_id"])
# train_loader=DataLoader(CharacterDataset("data/manifests/train_csv.csv",1),batch_size=8,shuffle=True)
# val_loader=DataLoader(CharacterDataset("data/manifests/val_csv.csv"),batch_size=8,shuffle=False)
# images,labels = next(iter(train_loader))
# print(images.shape, labels.shape)