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
        out = torch.relu(self.main_path(x) + x)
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
        out = torch.relu(self.main_path(x) + self.skip_path(x))
        return out


config = {
    "resume":False,
    "seed": 42,
    "batch_size": 16,
    "epochs": 60,
    "lr": 0.01,
    "momentum": 0.9,
    "num_classes": 29,
    "train_csv": "data/manifests/train_csv.csv",
    "val_csv": "data/manifests/val_csv.csv",
    # "train_flip": 0.5,
    # "val_flip": 0.0,
    "exp_name":"day111ls",
    "out_dir":"output/",
    "img_size":224,
    "weight_decay":1e-4,
    "label_smoothing":0.1
}
Path(config["out_dir"]).mkdir(parents=True, exist_ok=True)
def build_resnet(num_classes=config["num_classes"]):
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
            nn.Linear(512, num_classes),  # 图片分类
        ),
    )
    return resnet
train_transform=transforms.Compose([
    transforms.RandomHorizontalFlip(p=0.5),
    transforms.RandomResizedCrop(config["img_size"],scale=(0.75,1.0)),
    transforms.RandomRotation(10),
    transforms.ColorJitter(brightness=0.2,contrast=0.2),
])
def out_plt():
    fig, ax = plt.subplots()
    ax.plot(epoch_list, train_loss_list, marker="o", label="train_loss")
    ax.plot(epoch_list, val_loss_list, marker="o", label="val_loss")
    ax.legend()
    ax.set_title("Training and validation loss")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Loss")
    fig.savefig(out_dir / f"loss_curve_{config['exp_name']}_{device}.png")
    plt.show()
if __name__ == "__main__":
    if torch.cuda.is_available():
        device = "cuda"
    elif torch.backends.mps.is_available():
        device = "mps"
    else:
        device = "cpu"
    print(f"设备 {device}")
    out_dir = Path(config["out_dir"]) / config["exp_name"]
    out_dir.mkdir(parents=True, exist_ok=True)
    loss_fn = nn.CrossEntropyLoss(label_smoothing=config["label_smoothing"])#不让模型绝对自信
    train_loader = DataLoader(
        CharacterDataset(config["train_csv"],config["img_size"],train_transform,0.25),
        batch_size=config["batch_size"],
        shuffle=True,
        # num_workers=1,
        # persistent_workers=True
        #多个子进程加载图片
        #一个epoch后接着使用这个worker
    )
    val_loader = DataLoader(
        CharacterDataset(config["val_csv"],config["img_size"]),
        batch_size=config["batch_size"],
        shuffle=False,
        # num_workers=1,
        # persistent_workers=True
    )
    torch.manual_seed(config["seed"])
    resnet=nn.Sequential()
    start_epoch=0
    resnet = build_resnet().to(device)
    optimizer = torch.optim.SGD(resnet.parameters(), lr=config["lr"], momentum=config["momentum"],weight_decay=config["weight_decay"])
    schedualer=torch.optim.lr_scheduler.CosineAnnealingLR(optimizer,T_max=config["epochs"])
    best_val=float("inf")#正无穷
    record=[]
    if config["resume"]:
        checkpoint = torch.load(
            # out_dir / f"last_checkpoint_{config['exp_name']}_{device}.pth",
            "output/xxx.pth",
            map_location=device,
            weights_only=True,
        )
        start_epoch=checkpoint["epoch"]
        resnet.load_state_dict(checkpoint["model_state_dict"])
        optimizer.load_state_dict(checkpoint["optimizer"])
        record=checkpoint["record"]
        resnet=resnet.to(device)
        best_val=checkpoint["best_val"]
        print("续训练","轮次",start_epoch,"/",config["epochs"])
    start_all=perf_counter()#计时器
    for epoch in range(start_epoch,config["epochs"]):
        resnet.train()
        print("训练")
        train_loss= 0
        start_train = perf_counter()
        for batch_idx, (images, labels) in enumerate(train_loader, start=1):
            images = images.to(device)
            labels = labels.to(device)
            #启用bfloat16混合精度提速
            with torch.amp.autocast(device_type=device, dtype=torch.bfloat16, enabled=(device in ("cuda", "mps"))):
                logits = resnet(images)
                loss = loss_fn(logits, labels)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            train_loss += loss.item() * images.size(0)
            # print(f"第{batch_idx}/{len(train_loader)}批", loss.item())
        stop_train = perf_counter()-start_train
        resnet.eval()
        print("验证")
        with torch.no_grad():
            val_loss=0
            start_val=perf_counter()
            for batch_idx, (images, labels) in enumerate(val_loader, start=1):
                images = images.to(device)
                labels = labels.to(device)
                with torch.amp.autocast(device_type=device, dtype=torch.bfloat16, enabled=(device in ("cuda", "mps"))):
                    logits = resnet(images)
                    loss = loss_fn(logits, labels)
                val_loss += loss.item() * images.size(0)
                # print(f"第{batch_idx}/{len(val_loader)}批", loss.item())
            stop_val = perf_counter()-start_val
            print(f"第{epoch + 1}/{config['epochs']} train_loss{train_loss/len(train_loader.dataset)} val_loss{val_loss/len(val_loader.dataset)} 训练耗时{stop_train}秒 验证耗时{stop_val}秒")
        if val_loss/len(val_loader.dataset)<best_val:#保存最好模型
            best_model_path = out_dir / f"model_{config['exp_name']}_{device}.pth"
            torch.save(resnet.state_dict(), best_model_path)
            best_val=val_loss/len(val_loader.dataset)
            print(f"已保存最佳模型至 {best_model_path} best_val_loss:", best_val)
        
        record.append({"epoch":epoch+1,"train_loss":train_loss/len(train_loader.dataset),"val_loss":val_loss/len(val_loader.dataset)})
        checkpoint = {
            "epoch": epoch + 1,
            "model_state_dict":resnet.state_dict(),
            "optimizer":optimizer.state_dict(),
            "best_val":best_val,
            "record":record
        }
        ckpt_path = out_dir / f"last_checkpoint_{config['exp_name']}_{device}.pth"
        torch.save(checkpoint, ckpt_path)
        print(f"已保存checkpoint模型至 {ckpt_path} best_val_loss:", best_val)
        record_path = out_dir / f"record_{config['exp_name']}_{device}.csv"
        pd.DataFrame(record).to_csv(
            record_path,
            index=False,
            encoding="utf-8-sig",
        )
        print("最佳模型 best_val_loss:",best_val)
        schedualer.step()
    epoch_list = pd.DataFrame(record)["epoch"]
    train_loss_list = pd.DataFrame(record)["train_loss"]
    val_loss_list = pd.DataFrame(record)["val_loss"]
    print("一共用时：",perf_counter()-start_all)
    out_plt()