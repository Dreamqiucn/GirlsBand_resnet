import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# 中文字体按顺序回退：Mac 用冬青黑体，Windows 用微软雅黑
plt.rcParams["font.sans-serif"] = [
    "Hiragino Sans GB",
    "Microsoft YaHei",
    "SimHei",
    "Songti SC",
]

# 让坐标轴上的负号正常显示
plt.rcParams["axes.unicode_minus"] = False
df = pd.read_csv("data/experiment.csv")
df["acc_num"] = df["val_acc"].str.rstrip("%").astype(float)
df["f1_num"] = pd.to_numeric(
    df["macro_f1"], errors="coerce"
)  # coerce是为了防止 没测 强转成NAN会报错
delta_acc = df["acc_num"] - df["acc_num"].iloc[0]
print(delta_acc)
fig, axes = plt.subplots(2,figsize=(10,7))
bar0 = axes[0].bar(df["name"].head(-2), df["acc_num"].head(-2), label="resnet")
bar1 = axes[0].bar(df["name"].iloc[8:], df["acc_num"].iloc[8:],label="预训练")
axes[0].bar_label(bar0, fmt="%.2f%%", padding=3)
axes[0].bar_label(bar1, fmt="%.2f%%", padding=3)
bar2 = axes[1].bar(df["name"].head(-2), df["best_val_loss"].head(-2),label="resnet")
bar3 = axes[1].bar(df["name"].iloc[8:], df["best_val_loss"].iloc[8:],label="预训练")
axes[1].bar_label(bar2, fmt="%.2f", padding=3)
axes[1].bar_label(bar3, fmt="%.2f", padding=3)
axes[0].tick_params(axis="x", rotation=30)
axes[1].tick_params(axis="x", rotation=30)
axes[0].set_ylim(50, 120)
axes[1].set_ylim(0, 1.6)
axes[0].set_ylabel("准确率")
axes[1].set_ylabel("best_val_loss")
axes[0].legend()
axes[1].legend()
fig.tight_layout()
fig.savefig("output/plot_experiment.png")
plt.show()
