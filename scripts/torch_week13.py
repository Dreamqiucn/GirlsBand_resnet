import torch
from torch import nn
from PIL import Image
from torch.utils.data import DataLoader
from torchvision.transforms import RandomHorizontalFlip
import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path
def day85():
    class BasicBlock(nn.Module):
        def __init__(self,channels):
            super().__init__()
            self.channels=channels
            self.main_path=nn.Sequential(
                nn.Conv2d(self.channels,self.channels,3,stride=1,padding=1,bias=False),
                nn.BatchNorm2d(self.channels),
                nn.ReLU(),
                nn.Conv2d(self.channels,self.channels,3,stride=1,padding=1,bias=False),
                nn.BatchNorm2d(self.channels))
        def forward(self,x):
            self.x=x
            out=torch.relu(self.main_path(self.x)+self.x)
            return out
    class BasicBlock2(nn.Module):
        def __init__(self,in_channels,out_channels):
            super().__init__()
            self.in_channels=in_channels
            self.out_channels=out_channels
            self.main_path=nn.Sequential(
                nn.Conv2d(self.in_channels,self.out_channels,3,stride=2,padding=1,bias=False),
                nn.BatchNorm2d(self.out_channels),
                nn.ReLU(),
                nn.Conv2d(self.out_channels,self.out_channels,3,stride=1,padding=1,bias=False),
                nn.BatchNorm2d(self.out_channels))
            self.skip_path=nn.Sequential(
                nn.Conv2d(self.in_channels,self.out_channels,1,stride=2,padding=0,bias=False),
                nn.BatchNorm2d(self.out_channels)
            )
        def forward(self,x):
            self.x=x
            out=torch.relu(self.main_path(self.x)+self.skip_path(self.x))
            return out
    x=torch.randn(2,64,56,56)
    stage1=nn.Sequential(
        BasicBlock(64),
        BasicBlock(64) 
    )
    stage2=nn.Sequential(
        BasicBlock2(64,128),
        BasicBlock(128)
    )
    x=stage1(x)
    print(x.shape)
    x=stage2(x)
    print(x.shape)
day85()