import torch
from torch import nn
from PIL import Image
from torch.utils.data import DataLoader
from torchvision.transforms import RandomHorizontalFlip
import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path
import random

def day85868788():
    # 这一个是不改变图片宽高的残差块
    class BasicBlock(nn.Module):
        def __init__(self, channels):
            super().__init__()
            self.channels = channels
            self.main_path = nn.Sequential(
                nn.Conv2d(
                    self.channels, self.channels, 3, stride=1, padding=1, bias=False
                ),
                nn.BatchNorm2d(self.channels),
                nn.ReLU(),
                nn.Conv2d(
                    self.channels, self.channels, 3, stride=1, padding=1, bias=False
                ),
                nn.BatchNorm2d(self.channels),
            )

        def forward(self, x):
            self.x = x
            out = torch.relu(self.main_path(self.x) + self.x)
            return out

    # 这一个是改变图片宽高/2的，以及自定义channel残差块
    class BasicBlock2(nn.Module):
        def __init__(self, in_channels, out_channels):
            super().__init__()
            self.in_channels = in_channels
            self.out_channels = out_channels
            self.main_path = nn.Sequential(
                nn.Conv2d(
                    self.in_channels,
                    self.out_channels,
                    3,
                    stride=2,
                    padding=1,
                    bias=False,
                ),
                nn.BatchNorm2d(self.out_channels),
                nn.ReLU(),
                nn.Conv2d(
                    self.out_channels,
                    self.out_channels,
                    3,
                    stride=1,
                    padding=1,
                    bias=False,
                ),
                nn.BatchNorm2d(self.out_channels),
            )
            self.skip_path = nn.Sequential(
                nn.Conv2d(
                    self.in_channels,
                    self.out_channels,
                    1,
                    stride=2,
                    padding=0,
                    bias=False,
                ),
                nn.BatchNorm2d(self.out_channels),
            )

        def forward(self, x):
            self.x = x
            out = torch.relu(self.main_path(self.x) + self.skip_path(self.x))
            return out

    # resnet第一步，入口，conv+bn+relu+maxpool
    stem = nn.Sequential(
        nn.Conv2d(3, 64, kernel_size=7, stride=2, padding=3, bias=False),
        nn.BatchNorm2d(64),
        nn.ReLU(),
        nn.MaxPool2d(kernel_size=3, stride=2, padding=1),
        # 池化宽高减半提取特征
    )
    stage1 = nn.Sequential(BasicBlock(64), BasicBlock(64))
    stage2 = nn.Sequential(BasicBlock2(64, 128), BasicBlock(128))
    stage3 = nn.Sequential(BasicBlock2(128, 256), BasicBlock(256))
    stage4 = nn.Sequential(BasicBlock2(256, 512), BasicBlock(512))
    final = nn.Sequential(
        nn.AdaptiveAvgPool2d((1, 1)),  # 池化到（2,512,1,1）
        nn.Flatten(start_dim=1),  # 铺成一条
        nn.Linear(512, 29),  # 图片分类
    )
    x = torch.randn(2, 3, 224, 224)
    x = stem(x)
    x = stage1(x)
    x = stage2(x)
    x = stage3(x)
    x = stage4(x)
    x = final(x)
    print(x, x.shape)


def day90():
    class BasicBlock(nn.Module):
        def __init__(self, channels):
            super().__init__()
            self.channels = channels
            self.main_path = nn.Sequential(
                nn.Conv2d(
                    self.channels, self.channels, 3, stride=1, padding=1, bias=False
                ),
                nn.BatchNorm2d(self.channels),
                nn.ReLU(),
                nn.Conv2d(
                    self.channels, self.channels, 3, stride=1, padding=1, bias=False
                ),
                nn.BatchNorm2d(self.channels),
            )

        def forward(self, x):
            self.x = x
            out = torch.relu(self.main_path(self.x) + self.x)
            return out

    class BasicBlock2(nn.Module):
        def __init__(self, in_channels, out_channels):
            super().__init__()
            self.in_channels = in_channels
            self.out_channels = out_channels
            self.main_path = nn.Sequential(
                nn.Conv2d(
                    self.in_channels,
                    self.out_channels,
                    3,
                    stride=2,
                    padding=1,
                    bias=False,
                ),
                nn.BatchNorm2d(self.out_channels),
                nn.ReLU(),
                nn.Conv2d(
                    self.out_channels,
                    self.out_channels,
                    3,
                    stride=1,
                    padding=1,
                    bias=False,
                ),
                nn.BatchNorm2d(self.out_channels),
            )
            self.skip_path = nn.Sequential(
                nn.Conv2d(
                    self.in_channels,
                    self.out_channels,
                    1,
                    stride=2,
                    padding=0,
                    bias=False,
                ),
                nn.BatchNorm2d(self.out_channels),
            )

        def forward(self, x):
            self.x = x
            out = torch.relu(self.main_path(self.x) + self.skip_path(self.x))
            return out
    class photo_process(torch.utils.data.Dataset):
        def __init__(self,sample,tran=1):
            super().__init__()
            self.sample=sample
            self.tran=tran
        def __len__(self):
            return len(self.sample)
        def __getitem__(self,num):
            path,label="data/raw/"+self.sample[num][0],self.sample[num][1]
            with Image.open(path) as image:
                rgb=image.convert("RGB")
                rgb=rgb.resize((64,64))
                flip=RandomHorizontalFlip(p=self.tran)
                rgb=flip(rgb)
                pixels=torch.from_numpy(np.array(rgb)).permute(2,0,1)
                pixels=pixels/255.0
                return pixels,int(label)
    with open("data/manifests/train_csv.csv","r",encoding="utf-8-sig",newline="") as file:
        reader=csv.DictReader(file)
        rows=list(reader)
    photo_list=[]
    num=random.randint(0, len(rows) - 1)
    photo_list.append(
        (
            rows[num]["path"],
            rows[num]["class_id"],
        )
    )
    num1=random.randint(0, len(rows) - 1)

    photo_list.append(
        (
            rows[num1]["path"],
            rows[num1]["class_id"],
        )
    )
    train_loader=DataLoader(photo_process(photo_list),batch_size=2,shuffle=True)
    resnet = nn.Sequential(
        nn.Sequential(
            nn.Conv2d(3, 64, kernel_size=7, stride=2, padding=3, bias=False),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=3, stride=2, padding=1),
            # 池化宽高减半提取特征
        ),
        nn.Sequential(BasicBlock(64), BasicBlock(64)),
        nn.Sequential(BasicBlock2(64, 128), BasicBlock(128)),
        nn.Sequential(BasicBlock2(128, 256), BasicBlock(256)),
        nn.Sequential(BasicBlock2(256, 512), BasicBlock(512)),
        nn.Sequential(
            nn.AdaptiveAvgPool2d((1, 1)),  # 池化到（2,512,1,1）
            nn.Flatten(start_dim=1),  # 铺成一条
            nn.Linear(512, 29),  # 图片分类
        ),
    )
    loss_fn=nn.CrossEntropyLoss()
    optimizer=torch.optim.SGD(resnet.parameters(),lr=0.001)
    for epoch in range(30):
        
        for images,labels in train_loader:
            logits=resnet(images)
            loss=loss_fn(logits,labels)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
        #只有五的倍数时才显示
        if ((epoch+1) %5)==0:
            print(loss)
    for images,labels in train_loader:
        logits=resnet(images)
        print(logits.argmax(dim=1))
day90()
