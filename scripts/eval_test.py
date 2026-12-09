import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import transforms
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from PIL import Image
import csv
import json
from character_dataset import CharacterDataset
from train_resnet import build_resnet
from pathlib import Path
plt.rcParams["font.sans-serif"] = [
    "Hiragino Sans GB",
    "Microsoft YaHei",
    "SimHei",
    "Songti SC",
]
plt.rcParams["axes.unicode_minus"] = False
if __name__ =="__main__":
    Path("output/final").mkdir(parents=True, exist_ok=True)
    with open("configs/model.json", "r", encoding="utf-8-sig") as file:
        config = json.load(file)
    classes = {int(class_id): label for class_id, label in config["classes"].items()}
    # json里面的键名必须是字符串，导出字典要变成整数
    test_loader = DataLoader(
        CharacterDataset("data/manifests/test_csv.csv", img_size=config["img_size"]),
        batch_size=16,
        shuffle=False,
    )
    if torch.cuda.is_available():
        device = "cuda"
    elif torch.backends.mps.is_available():
        device = "mps"
    else:
        device = "cpu"
    weights = torch.load(
        config["model_path"], weights_only=True, map_location=device
    )
    resnet = build_resnet(num_classes=config["num_classes"])
    resnet = resnet.to(device)
    resnet.load_state_dict(weights)
    loss_fn = nn.CrossEntropyLoss()
    test_loss = 0
    correct = 0
    resnet.eval()
    preds = []
    with torch.no_grad():
        for images, labels in test_loader:
            images = images.to(device)
            labels = labels.to(device)
            logits = resnet(images)
            loss = loss_fn(logits, labels)
            correct += (logits.argmax(dim=1) == labels).sum().item()
            test_loss += loss.item() * images.size(0)
            pred = logits.argmax(dim=1)
            for idx, i in enumerate(pred):
                preds.append(
                    {
                        "人物": classes[labels[idx].item()],
                        "预测": classes[i.item()],
                        "结果": "正确" if (labels[idx].item() == i.item()) else "错误",
                    }
                )
    print("test_loss ", test_loss / len(test_loader.dataset))
    print("准确率", correct / len(test_loader.dataset))
    result = pd.DataFrame(preds)
    result.to_csv("output/final/final_result.csv", encoding="utf-8-sig")
    macro_precision = 0
    macro_recall = 0
    macro_f1 = 0
    val_metrics = []
    for idx, label in classes.items():  # 这样代key与value
        tp = result[(result["人物"] == label) & (result["结果"] == "正确")].value_counts().sum()
        fp = result[(result["人物"] != label) & (result["预测"] == label)].value_counts().sum()
        fn = result[result["人物"] == label].value_counts().sum() - tp
        precision = tp / (tp + fp)
        recall = tp / (tp + fn)
        f1 = (2 * precision * recall) / (recall + precision)
        macro_precision += precision
        macro_recall += recall
        macro_f1 += f1
        val_metrics.append(
            {
                "人物": label,
                "precision": precision,
                "recall": recall,
                "f1": f1,
            }
        )
    macro_precision = macro_precision / len(classes)
    macro_f1 = macro_f1 / len(classes)
    macro_recall = macro_recall / len(classes)
    pd.DataFrame(val_metrics).sort_values(by="f1", ascending=True).to_csv(
        "output/final/final_metrics.csv", index=False, encoding="utf-8-sig"
    )  # 根据f1从小到大排序
    print("macro_precision ",macro_precision,"macro_recall", macro_recall,"macro_f1", macro_f1)
    val_csv = pd.read_csv("data/manifests/test_csv.csv")
    labels = val_csv.sort_values("class_id")["label"].drop_duplicates().tolist()
    cm_df=pd.crosstab(result["人物"],result["预测"])
    cm_df=cm_df.reindex(index=labels,columns=labels,fill_value=0)
    cm=cm_df.to_numpy()
    fig,ax=plt.subplots(figsize=(10,7))
    for i in range(len(labels)):
        for ii in range(len(labels)):
            color="white" if cm[i][ii]/cm.max()>0.5 else "black"  
            ax.text(ii, i, cm[i][ii], ha="center", va="center", color=color)
    ax.imshow(cm,cmap="Blues")
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=45, ha="right")
    ax.set_yticklabels(labels)
    fig.tight_layout()
    fig.savefig("output/final/final_confusion.png")
    plt.show()