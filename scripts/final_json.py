import json
import pandas as pd

df = pd.read_csv("data/manifests/val_csv.csv")
classes = dict(zip(df["class_id"], df["label"]))

json1 = {
    "exp_name": "day111_ls",
    "arch": "handwritten_resnet18",
    "num_classes": 29,
    "img_size": 224,
    "model_path": "data/models/final.pth",
    "preprocess": {
        "color_mode": "RGB",
        "resize": [224, 224],
        "tensor_order": "CHW",
        "scale": "divide_by_255",
    },
    "train_params": {
        "epochs": 60,
        "batch_size": 16,
        "lr": 0.01,
        "momentum": 0.9,
        "weight_decay": 0.0001,
        "label_smoothing": 0.1,
        "scheduler": "CosineAnnealingLR",
        "aug": "RandomHorizontalFlip(0.5)+RandomResizedCrop(224,0.75..1.0)+RandomRotation(10)+ColorJitter(0.2,0.2)+RandomErasing(p=0.25,scale=0.02..0.15)",
    },
    "val_metrics": {
        "best_val_loss": 0.5703467555199325,
        "val_acc": 0.866965620328849,
        "macro_f1": 0.8633824625843085,
    },
    "test_metrics": {
        "test_loss": 0.5208696789559217,
        "test_acc": 0.8800599700149925,
        "macro_f1": 0.8790143588034252,
    },
    "selection_reason": "buff max:aug+reg+224+ls",
    "classes": classes,
}
# print(json1)
with open("configs/model.json","w",encoding="utf-8-sig",newline="")as file:
    json.dump(json1,file,ensure_ascii=False,indent=2)
    print("输出至configs/model.json")