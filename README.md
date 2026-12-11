# 少女乐队人物识别——GirlsBand ResNet18
<p align="right">——2027灵境第一阶段考核 后端AI方向 项目介绍与个人感悟</p>

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-ResNet--18%20From%20Scratch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
[![Online Demo](https://img.shields.io/badge/Online%20Demo-band.dreamqiu.cn-ff69b4?style=flat-square&logo=googlechrome&logoColor=white)](https://band.dreamqiu.cn)

## 整体项目介绍
这个项目包含了我学习Python、Numpy、Pandas、Matplotlib、Torch的MLP、CNN、ResNet的全部记录。

此项目全程由AI指导我完成-即让它教我/布置任务/验收，但不让它写代码(除了web前端)，也把自动补全关了，scripts文件夹的手工代码率约95%（gemini算的）。每次的任务以AI给我布置的day推进，7个day算1个week，从10月9日建仓库开始day1，到今天12月10日写的day116，一天有时候完成好几个day。

基本上是一day一提交，一day一总结（在notes/progress.md文件里记录），也是为了保留真实学习开发记录，我认为这个项目的完整过程是很值得纪念的。

在开始学numpy时选择了“少女乐队人物识别”这个方向，但其中也包括deepseek娘、claude、gpt娘。这都是我比较喜欢的，所以我也很高兴做这个项目。

训练集有3204张图片，验证集669张，测试集667张，这个数据还是挺少的。代码中使用的动漫角色立绘/图片版权归原作品版权方所有，本项目仅用于个人学习与非商业技术交流。

<details>
<summary>点击展开角色名单</summary>

| 作品分组 | 数量 | 角色（括号内为 `class_id`） |
| :--- | :---: | :--- |
| **迷途之子** | 5 | 高松灯（`0`）、长崎素世（`1`）、千早爱音（`2`）、立希（`3`）、要乐奈（`4`） |
| **颂乐人偶** | 6 | 三角初华（`5`）、丰川祥子（`6`）、若叶睦（`7`）、八幡海玲（`8`）、祐天寺若麦（`9`）、纯田真奈（`20`） |
| **梦限大** | 5 | 仲町阿拉蕾（`10`）、宫永野乃花（`11`）、峰月律（`12`）、藤都子（`13`）、千石由乃（`14`） |
| **millsage** | 5 | 汐见萤（`15`）、伊泽枣（`16`）、琴平凪（`17`）、滨崎茉幌（`18`）、和泉朋花（`19`） |
| **有刺无刺** | 5 | 卢帕（`21`）、海老冢智（`22`）、安和昴（`23`）、河原木桃香（`24`）、井芹仁菜（`25`） |
| **AI同人** | 3 | deepseek娘（`26`）、claude娘（`27`）、gpt娘（`28`） |

</details>


今天正好是项目推进2个月整，刚刚完工。
### 项目目录结构

```text
GirlsBand_resnet/
├── configs/                # 存放最终模型的model.json与之前任务的一个scanner.json
├── data/
│   ├── fixtures/           # 之前任务的数据分析和简单torch训练需要的图片
│   ├── manifests/          # 各种训练需要的csv，sample.csv是从source.csv剥去链接的总图片集；train/val/test_csv.csv即为训练/验证/测试图片集
│   ├── models/             # 模型存放处，final.pth被git忽略了
│   ├── raw/                # 图片存放
│   └── experiment.csv      # 所有模型的数据记录
├── notes/
│   ├── ai/                 # ai为我布置的任务与各种ai记录
│   ├── knowledge/          # 学数据分析时知识点太多了记了一下，结尾是_ai的ai写的
│   ├── progress.md         # 我对每一day的总结
│   └── week n.md           # 我对每一week的总结
├── scripts/                # 核心代码与各阶段学习源码（详细见下方折叠）
├── web/                    # gemini写的vue+vite前端网站
└── run.py                  # 启动单图片推理网站
```

<details>
<summary>展开查看 <code>scripts/</code> 详细说明（根目录的 py 文件按时间顺序介绍）</summary>

```text
scripts/
├── 【正式模型搭建与推理】
│   ├── split_dataset.py     # 把samples.csv分成train/val/test_csv.csv
│   ├── analyze_dataset.py   # 数据分析各个集图片的数目
│   ├── character_dataset.py # 通用的读取csv创建dataset的类
│   ├── train_resnet.py      # 完整的正式的resnet训练文件
│   ├── eval_baseline.py     # 用验证集测试模型的val_loss和准确率
│   ├── eval_metrics.py      # 模型的precision/recall/f1指标计算
│   ├── eval_confusion.py    # 混淆矩阵的生成
│   ├── eval_errors.py       # 一个对比认错和认对图片的小脚本，我觉得没啥用
│   ├── transfer_resnet.py   # 迁移学习/使用预训练模型来微调训练
│   ├── plot_experiment.py   # 使用data/experiment.csv来对比各个模型的loss和准确率
│   ├── final_json.py         # 导出模型全部信息至configs/model.json的脚本
│   ├── eval_test.py         # 最终的测试集考试
│   ├── api_server.py        # 单一图片测试的网站后端
│   ├── export_onnx.py       # 导出onnx作为在线测试的模型。gemini写的
|   └── api_server_onnx.py   # 部署在服务器上的onnxruntime轻量推理脚本
│
└── 【前置阶段学习源码】
    ├── python/              # 学习python写的源代码，主要是扫描文件图片的一些小工具
    ├── numpy/               # 学习numpy写的源代码。数据分析这一块都是一day学一个知识点
    ├── pandas/              # 学习pandas写的源代码
    ├── matplotlib/          # 学习matplotlib写的源代码与数据分析这一块的一个小测试
    ├── np_pd_plt_strong/    # 数据分析这一块的增强训练，补一些之前没学到的知识点
    └── torch/               # 学习torch，mlp，cnn，resnet的源代码
```

</details>

实际上上面的目录介绍已经把这个项目的大部分给介绍了，release里面放了所有训练的模型，final.pth是最终模型

## 使用方法

### 1. 在线体验

无需安装 Python、Conda 或 Node.js，打开页面即可上传识别：

- **国内节点**：[GirlsBand ResNet-18 在线推理台（band.dreamqiu.cn）](https://band.dreamqiu.cn)
  - 服务端通过 `ONNX Runtime` 完成推理，**无需在浏览器下载模型文件**，页面秒开即用；
- **GitHub Pages 备用节点**：[GirlsBand ResNet-18 纯前端版](https://dreamqiucn.github.io/GirlsBand_resnet/)
  - 模型已导出为 **FP16 ONNX**（约 `21.4 MB`），通过 `ONNX Runtime Web` 在浏览器本地离线推理（首次访问下载并自动缓存）；

**交互特性**：
- 支持点击上传、拖拽以及 `Ctrl+V` / `Cmd+V` 剪贴板粘贴图片；
- 针对全身立绘或多人同框图片，可使用页面内置的 **「框选裁剪」** 功能截取人物头部区域后再识别。

![Web 在线推理台演示](docs/web_demo.png)

![支持识别的 29 位角色面板](docs/web_roster.jpg)

---

### 2. 本地运行推理工作台（FastAPI + Vue）

#### 环境要求
- Python `3.12`（支持 Conda 或 `venv`）
- Node.js `>= 18`（仅用于运行前端开发服务器）

#### 运行步骤

1. **克隆仓库**
   ```bash
   git clone https://github.com/Dreamqiucn/GirlsBand_resnet.git
   cd GirlsBand_resnet
   ```

2. **安装 Python 依赖**（以下两种方式任选其一）
   - 使用 Conda（推荐）：
     ```bash
     conda env create -f environment.yml
     conda activate GirlsBand_resnet
     ```
   - 使用 `venv` + `pip`：
     ```bash
     python -m venv .venv
     # macOS / Linux
     source .venv/bin/activate
     # Windows
     .venv\Scripts\activate

     pip install -r requirements.txt
     ```

3. **获取模型权重**
   - 前往 [Releases](https://github.com/Dreamqiucn/GirlsBand_resnet/releases) 下载 `final.pth`，放置于 `data/models/final.pth`。

4. **一键启动前后端**
   ```bash
   python run.py
   ```
   启动后将自动拉起 FastAPI 推理服务（`http://127.0.0.1:1030`）与 Vue 前端界面（`http://127.0.0.1:2008`）并打开浏览器（若缺少 `web/node_modules` 会自动安装）

> [!TIP]
> 如仅需在本地启动纯浏览器 ONNX 前端，无需配置 Python 环境，直接进入 `web/` 目录执行 `npm install && npm run dev` 即可。

---

### 3. 本地训练与评估复现

按 `data/raw/<角色名>/` 组织好数据集后，在仓库根目录运行对应脚本

```bash
# 训练手写 ResNet-18 模型
python scripts/train_resnet.py

# 验证集评估、逐类指标与混淆矩阵
python scripts/eval_baseline.py
python scripts/eval_metrics.py
python scripts/eval_confusion.py

# 隔离测试集封关评估（读取 configs/model.json 与 data/models/final.pth）
python scripts/eval_test.py

# 导出浏览器端 FP16 ONNX 模型
python scripts/export_onnx.py
```
## ResNet18结构
**残差基础块**：
  - `BasicBlock`：两层 `3×3` 卷积 + `BatchNorm2d` + `ReLU`，配合恒等跳跃连接（`out = relu(main_path(x) + x)`），缓解深层网络梯度消失；
  - `BasicBlock2`：主分支首层采用 `stride=2` 降采样，跳跃分支采用 `1×1` 卷积（`stride=2`）+ `BatchNorm2d` 做通道与空间对齐。

**整体网络结构**：
```mermaid
flowchart LR
  In["输入 RGB\n3×224×224"] --> Stem["Stem\n7×7 Conv(s=2) + BN + ReLU\n3×3 MaxPool(s=2)"]
  Stem --> S1["Stage 1\nBasicBlock(64) × 2"]
  S1 --> S2["Stage 2\nBasicBlock2(64→128)\n+ BasicBlock(128)"]
  S2 --> S3["Stage 3\nBasicBlock2(128→256)\n+ BasicBlock(256)"]
  S3 --> S4["Stage 4\nBasicBlock2(256→512)\n+ BasicBlock(512)"]
  S4 --> Head["分类头\nAdaptiveAvgPool2d(1×1)\nFlatten + Linear(512→29)"]
```

- **最终锁定训练配置（`day111_ls`）**：`224×224 RGB` 输入、`batch_size=16`、`60 epochs`、`SGD (lr=0.01, momentum=0.9, weight_decay=1e-4)` + `CosineAnnealingLR`、`CrossEntropyLoss(label_smoothing=0.1)`，训练集随机水平翻转、缩放裁剪、旋转（`±10°`）、亮度对比度与随机擦除（`p=0.25`）。
## 实验演进与最终成绩

### 1. 各种模型对比

| 模型名 | 输入尺寸 | 核心改动 | `val_loss` | 验证准确率 | `Macro-F1` | 说明 |
| :--- | :---: | :--- | ---: | ---: | ---: | :--- |
| `week14_mac` | 128×128 | 基础ResNet-18 40轮 | 1.3067 | 72.35% | 0.7228 | 基本模型，过拟合严重 |
| `day107_aug_cuda` | 128×128 | 基础+ 随机水平翻转 / 裁剪 / 亮度对比度 | 0.8655 | 79.97% | 0.7973 | 数据增强缓解过拟合（`+7.62%`） |
| `day107_aug224_cuda` | 224×224 | 分辨率提升至 `224×224` + 安全增强 | 0.5649 | 85.95% | 0.8557 | 224大幅提分 |
| `day108_reg_mps` | 128×128 | + `weight_decay=5e-4` + cos退火 | 0.7888 | 80.12% | 0.7966 | 消除训练后期震荡 |
| `day108_reg224_cuda` | 224×224 | `224×224` + `weight_decay=5e-4` | 0.5448 | 84.60% | 0.8429 | 验证 Loss 最低，正则略偏重 |
| `day111_cuda` | 224×224 | 60 轮 + `wd=1e-4` + 旋转(`10°`) + 随机擦除(`0.25`) | 0.5570 | 85.65% | 0.8541 | `ls=0` 对照组 |
| **`day111_ls_cuda`（final）** | **224×224** | **同上 + `label_smoothing=0.1`（`ls=0` 复测口径）** | **0.5703** | **86.70%** | **0.8634** | **buff叠满，手写组最高准确率，锁定为 `final.pth`** |
| `transfer_mps` *(预训练)* | 128×128 | 官方预训练 ResNet-18 微调（15 轮） | 0.3245 | 90.73% | — | 预训练牛！ |
| `transfer_224_cuda` *(预训练)* | 224×224 | 官方预训练 ResNet-18 微调（`224×224`） | 0.1891 | 94.60% | — | 224+预训练牛！ |

---

### 2. 最终测试集成绩（667张测试集）

锁定 `day111_ls_cuda`（`data/models/final.pth` + `configs/model.json`）后，对完全隔离的 667 张测试集做一次性最终考试：

- **测试准确率（`test_acc`）**：**`88.01%`**（`587 / 667`）
- **测试交叉熵（`test_loss`）**：`0.5209`
- **宏平均指标**：`Macro-Precision = 0.8828`、`Macro-Recall = 0.8805`、**`Macro-F1 = 0.8790`**
- **逐类表现**：29 个角色全部 `F1 > 0.70`（最高 `deepseek娘 1.0000`、`仲町阿拉蕾 0.9778`，最低 `河原木桃香 0.7059`）

---

### 3. 实验对比与混淆矩阵展示

![实验对比图](web/public/charts/plot_experiment.png)

![测试集混淆矩阵](web/public/charts/final_confusion.png)

## 不足之处
1.多人物同时识别还未做...

2.面对AI二创的人物图片，总容易被认成那几个AI娘。这个原因挺有意思的，因为AI生成的图片总有厚涂风格，而AI娘的训练素材全是AI生成的，所以就出现了一张暖色调的长崎素世AI图被认成了claude娘的情况（因为两张图片都厚涂偏橙色风格），因此还是要补充不同画风的训练图片。

3.透明图、窄图片容易被认错人，比如没见过的全身立绘图，人物头部占的部分很小，于是模型很容易认错。但前端加了个如果图片过窄那么截取上半部分的处理，以及RGBA图透明区域转成白底。

4.训练集图片问题，一共就3200多张图片训练，数目少。此外图片样式少：mygo，mujica，有刺无刺，梦限大的大部分图片是原剧截的，于是对二创识别率低；millsage，ai娘的都是乱七八糟的二创图，原剧没多少。

......

# 个人感悟
## 引子
期待写这个好久啦！当时看到考核要求有这一点要求我就觉得灵境很不错，因为它真的想让你从中学到东西与自己总结。我认为我是一个喜欢总结的人，而这个 个人感悟 刚好和这一点挂钩了，所以我挺享受写这个的过程的，当然写出来的可能是流水账。

## 个人经历
我一直比较喜欢编程，初中时喜欢写点html和python；高中到现在在开发小米手环的小程序，这个的语法类似于vuejs也是前端；然后在开始灵境前对深度学习这一块也是一点没学过，python也忘的差不多了。我是数院的，本身就不怎么学编程，再加上vibe coding盛行-古法编程已死的时代，要不是灵境我大概根本不会主动学这些。这小米手环的小程序代码基本上全流程ai开发了，但这次的考核的代码除了前端以外其他95%都是我手写的，也是主动变成原始人了。实际上我也是真想学学关于ai开发的东西，于是接着这个机会，把python复习了一遍，数据分析和深度学习也学了。对于git和conda，之前懂一些，于是这次没专门去学。在数院大一上是有晚自习的，我经常把电脑带到晚自习室写代码，这感觉很好。

## 那么按时间顺序讲讲学习和开发历程吧
### 开始阶段

我认为视频教程比较低效，并且不能做到每个我想问的问题都能解决，所以最开始时就选择了ai辅导我，先用的deepseek，后来换成gpt再就是gemini。为了开发留痕，我一开始就建了仓库并在notes文件夹的progress.md记录了我每day的过程，然后也让ai在notes文件夹的ai文件夹记录我每天的进展。写progress.md的原因也是让最后总结时知道自己到底干了什么，也非常有成就感。

### Python阶段

主要是串了python的基础，写了一些图片文件扫描器，用了21day，没什么好说的。

### Numpy Pandas Matplotlib阶段

从这里开始上难度了，当时数学还没学明白线性代数，不懂维度，这个numpy给我干晕了。pandas的语法好多好杂，这两个当时为了理解在notes/knowledge里面专门写知识点整理。实际上最后来来回回用的几个语法也没当时学的那么多。matplotlib就是画图的嘛，这个还好。这三个当时是分别1week，3week过去了我感觉学的东西还是浅啊，之后补了1week增强训练。

### torch阶段

week8 时期在学零零散散的语法，还没上难度。

week9 先是莫名其妙让我建dataset类（当时还不懂是干嘛的），之后来到整个项目理解难度最高峰了，理解mlp是如何得到最终loss的，是真难懂啊。这时候开始真正串起来训练了。

我现在梳理一遍算loss的逻辑：batch经过模型后得到logits得到长度=batch里图片数的tensor——loss_fn算logits的softmax处理过的正确图片的概率——分数越高概率越高，概率越高loss越低。因为是-ln(概率)，所以loss越低越能预测正确图片。

week10 是开始学习卷积了，这时候训练思路都了解了，实际上卷积并没有什么好说的。

week11是去找图片素材去了，我让gpt和gemini全网找与截图，mygo，avemujica，有刺无刺在huggingface上有现成的素材集，但梦限大和millsage和ai娘的那几个没有。于是gemini去截图的梦限大剧照，之后爬的millsage和ai娘的各种二创图，画风乱七八糟。实际上这个素材集的质量不高，我也没怎么人力审核，基本上都让ai搞的。最后做了个训练集测试集验证集图片分类与统计。

week12 是开始学习resnet，这个就是算残差嘛，处理之后的x+原本的x=想要的结果，也就是 想要的-fx=x。fx会进行卷积-batchnorm-relu-卷积-batchnorm处理，一种是宽高通道不变的block1，另一种是宽高减半但通道增加的block2，fx出来的时候已经面目全非，这时候x也要进行一样的宽高减半加通道，但没fx处理的狠。

week13 串联起resnet的整个操作，捋一遍resnet：

stem先来个卷积3到64通道-batchnorm-relu-maxpool池化提取特征；

再开始stage，stage1是用block1两遍强化，stag234都是通道翻倍宽高减半，先来个block2再来个block1，最后达到512通道；

final阶段是池化成（b，512,1,1），之后flatten，再进行linear(512,29)人物分类。

week14 开始正式训练了！第一波炼了个泔水，过拟合太严重，准确率72%；捋一遍完整的最终的训练逻辑：

先是检测device——之后创建dataloader，对图片进行处理,包括转rgb，resize224，反转，裁剪，旋转，亮度对比度，涂黑，/255.0，返回pixels和labels——读取config的各种配置——建resnet模型，可以选择续训练或者是重头开始训练，to(device)——建优化器——建cos器——for epoch——训练resnet.train for images,labels in train_loader——图片标签todevice——算logits，loss，zero_grad,backward,优化器step——验证eval with no_grad——logits，loss——每个epoch结束后的cos step——之后有个保留最佳模型和checkpoint

week15 进行baseline,metrics,confusion,errors文件的编写，对week14的模型结果进行各种数据分析，这块写的时候好煎熬啊，数据分析头疼

week16 开始进行准确率提高，包括aug数据增强：裁剪、旋转、亮度、对比度、涂黑；reg正则：weight_decay,cos(实际上不应该包括这个的，但这两个都是让训练变平稳的)；224（之前都是128宽高）；ls：不让模型绝对正确与错误，在buff叠满的day111_ls模型，test得到了手写resnet里最好的成绩88%准确率。在这个week也进行了transfer迁移训练，预训练模型轻轻松松就低loss高acc了，唉!

讲一讲训练的事，因为mac轻而机械革命重，所有上晚自习时我都是带mac写，于是一些模型是M4 mps训练的。在5070ti上最开始有速度很慢的情况，num_worker是0时才一秒钟70张照片速度和mac差不多，于是我就加大num_workers来提速，这也是导致虚拟内存达到68G直接爆了，并且效果也是一半，实际上是图片处理读盘慢导致的。后来优化图片处理逻辑，先在init里面统一转rgb，resize进缓存，之后在getitem时再进行反转等操作。这样一开始把所有图片都加载了速度就达到1000-2000张图片一秒钟了，爽了！

week17 前端+善后+总结+视频。现在整个项目就差视频没完成了！

从7点开始写readme到现在（22:30）（不过中间停了半个小时从晚自习室回宿舍），好累啊

## 最终展示

本来光想着放到github pages上挂静态呢，可是太卡了还要下载40MB的资源，所以还是部署到我服务器上了个轻量化的band.dreamqiu.cn，以及我要发一个哔哩哔哩展示小视频，再优化优化github仓库，希望能破5个star哈哈哈！

# 感谢阅读！无论是否成功加入灵境，学习与开发这个项目的过程都很值得纪念！

这个readme上面的项目介绍是我和gemini写的，下面的个人感悟是完全自己写的，写完了很舒服！
<p align="right">——Dreamqiu写于2026.12.10-12.11</p>