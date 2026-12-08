from torchvision.models import resnet18, ResNet18_Weights
from torch import nn
import torch
from character_dataset import CharacterDataset
from torch.utils.data import DataLoader
from torchvision import transforms
from train_resnet import config
from pathlib import Path

if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    device = "cpu"
print(f"设备 {device}")
Path("output/transfer").mkdir(parents=True, exist_ok=True)
model = resnet18(weights=ResNet18_Weights.DEFAULT)
model.fc = nn.Linear(model.fc.in_features, 29)
model.to(device)
optimizer = torch.optim.SGD(
    model.parameters(), lr=0.002, momentum=0.9, weight_decay=5e-4
)
schedualer = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=15)
train_transform = transforms.Compose(
    [
        transforms.RandomHorizontalFlip(p=0.5),
        transforms.RandomResizedCrop(config["img_size"], scale=(0.75, 1.0)),
        transforms.ColorJitter(brightness=0.2, contrast=0.2),
    ]
)
train_loader = DataLoader(
    CharacterDataset(config["train_csv"], config["img_size"], train_transform),
    batch_size=config["batch_size"],
    shuffle=True,
)
val_loader = DataLoader(
    CharacterDataset(config["val_csv"], config["img_size"]),
    batch_size=config["batch_size"],
    shuffle=False,
)
loss_fn = nn.CrossEntropyLoss()
best_val_loss = float("inf")
for epoch in range(15):
    correct=0
    print("训练")
    model.train()
    train_loss = 0
    for images, labels in train_loader:
        images = images.to(device)
        labels = labels.to(device)
        with torch.amp.autocast(
            device_type=device,
            dtype=torch.bfloat16,
            enabled=(device in ("cuda", "mps")),
        ):
            logits = model(images)
            loss = loss_fn(logits, labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        train_loss += loss.item() *images.size(0)

    print("验证")
    model.eval()
    val_loss = 0
    with torch.no_grad():
        for images, labels in val_loader:
            images = images.to(device)
            labels = labels.to(device)
            with torch.amp.autocast(
                device_type=device,
                dtype=torch.bfloat16,
                enabled=(device in ("cuda", "mps")),
            ):
                logits = model(images)
                loss = loss_fn(logits, labels)
            val_loss += loss.item() * images.size(0)
            correct+=(logits.argmax(dim=1)==labels).sum().item()
    
    print(
        f"第{epoch + 1}/15轮，平均train_loss:{train_loss / len(train_loader.dataset)} 平均val_loss:{val_loss / len(val_loader.dataset)}"
    )
    print("准确率：",correct/len(val_loader.dataset))
    if (val_loss / len(val_loader.dataset)) < best_val_loss:
        best_val_loss = val_loss / len(val_loader.dataset)
        print("保存最好模型 best_val_loss:", best_val_loss)
        best_model_path = f"output/transfer/model_resnet18_{device}.pth"
        torch.save(model.state_dict(), best_model_path)
    schedualer.step()
