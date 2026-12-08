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
from train_resnet import build_resnet, config as train_config

config = {
    "resume": False,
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
    "exp_name": train_config["exp_name"],
    "model_path": "",  # 留空则自动读取 output/<exp_name>/model_<exp_name>_<device>.pth，也可手动指定路径
}
if __name__ == "__main__":
    if torch.cuda.is_available():
        device = "cuda"
    elif torch.backends.mps.is_available():
        device = "mps"
    else:
        device = "cpu"
    print(f"设备 {device}")
    exp_name = config["exp_name"]
    out_dir = Path("output") / exp_name
    out_dir.mkdir(parents=True, exist_ok=True)
    model_path = Path(config["model_path"]) if config["model_path"] else out_dir / f"model_{exp_name}_{device}.pth"
    print(f"加载模型 {model_path}")
    df=pd.read_csv(config["val_csv"])
    name=dict(zip(df["class_id"],df["label"]))
    val_loader = DataLoader(
        CharacterDataset(config["val_csv"],img_size=train_config["img_size"]), shuffle=False, batch_size=8
    )
    loss_fn = nn.CrossEntropyLoss(label_smoothing=0.1)
    resnet = build_resnet().to(device)
    model = torch.load(model_path, map_location=device, weights_only=True)
    resnet.load_state_dict(model)
    start_all = perf_counter()  # 计时器
    resnet.eval()
    val_loss = 0
    success = 0
    val_result=[]
    with torch.no_grad():
        for batch_idx, (images, labels) in enumerate(val_loader, start=1):
            images = images.to(device)
            labels = labels.to(device)
            logits = resnet(images)
            loss = loss_fn(logits, labels)
            success += (logits.argmax(dim=1) == labels).sum().item()
            val_loss += loss.item() * images.size(0)
            print(f"第{batch_idx}轮 loss {loss}")
            pred = logits.argmax(dim=1)
            for idx,i in enumerate(pred):
                # print(f"人物 {name[labels[idx].item()]} 预测 {name[i.item()]}","正确" if (labels[idx].item()==i.item()) else "错误")
                val_result.append(
                    {
                        "人物": name[labels[idx].item()],
                        "预测": name[i.item()],
                        "结果": "正确" if (labels[idx].item() == i.item()) else "错误",
                    }
                )
        print(
            f"平均loss {val_loss / len(val_loader.dataset)} 准确率 {success / len(val_loader.dataset)}"
        )
        result_path = out_dir / f"val_result_{exp_name}_{device}.csv"
        pd.DataFrame(val_result).to_csv(result_path, encoding="utf-8-sig")
        print(f"已保存验证结果至 {result_path}")
