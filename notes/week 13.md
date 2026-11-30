昨天一天完成了day83-90，一整个week13
这个week13就是把resnet串了一遍
我梳理一下
stem入口 conv2d-batchnorm2d-relu-maxpool2d
stage1234 1不变大小，234都是压缩宽高，扩大通道
final 压缩宽高到1x1，flatten，linear输出logits
还可以，速度很快
但是这每day的任务太水了，实际上一个day就能串完