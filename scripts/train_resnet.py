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
from character_dataset import CharacterDataset
from time import perf_counter


class BasicBlock(nn.Module):
    def __init__(self, channels):
        super().__init__()
        self.channels = channels
        self.main_path = nn.Sequential(
            nn.Conv2d(self.channels, self.channels, 3, stride=1, padding=1, bias=False),
            nn.BatchNorm2d(self.channels),
            nn.ReLU(),
            nn.Conv2d(self.channels, self.channels, 3, stride=1, padding=1, bias=False),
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


config = {
    "seed": 42,
    "batch_size": 8,
    "epochs": 1,
    "lr": 0.01,
    "momentum": 0.9,
    "num_classes": 29,
    "train_csv": "data/manifests/train_csv.csv",
    "val_csv": "data/manifests/val_csv.csv",
    "train_flip": 0.5,
    "val_flip": 0.0,
}
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    device = "cpu"
print(f"训练设备 {device}")
loss_fn = nn.CrossEntropyLoss()
train_loader = DataLoader(
    CharacterDataset(config["train_csv"], config["train_flip"]),
    batch_size=config["batch_size"],
    shuffle=True,
)
val_loader = DataLoader(
    CharacterDataset(config["val_csv"], config["val_flip"]),
    batch_size=config["batch_size"],
    shuffle=False,
)
if __name__ == "__main__":
    torch.manual_seed(config["seed"])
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
    resnet = resnet.to(device)
    optimizer = torch.optim.SGD(
        resnet.parameters(), lr=config["lr"], momentum=config["momentum"]
    )
    for epoch in range(config["epochs"]):
        loss_ave = 0
        start = perf_counter()
        for batch_idx, (images, labels) in enumerate(train_loader, start=1):
            images = images.to(device)
            labels = labels.to(device)
            logits = resnet(images)
            loss = loss_fn(logits, labels)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            loss_ave += loss.item() * images.size(0)
            print(f"第{batch_idx}/{len(train_loader)}批", loss.item())
        stop = perf_counter()-start
        print(
            f"第{epoch + 1}/{config['epochs']} 平均loss{loss_ave/len(train_loader.dataset)} 耗时{stop}秒 平均{len(train_loader.dataset) / stop}张/秒"
        )
