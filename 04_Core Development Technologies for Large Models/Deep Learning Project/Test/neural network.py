"""
使用PyTorch构建一个包含一个隐藏层的简单神经网络，该隐藏层使用ReLU激活函数。请为该网络的隐藏层和输出层分别选择合适的参数初始化方法，并初始化权重。
要求：

网络结构：输入层5个神经元，隐藏层3个神经元，输出层2个神经元。
隐藏层使用ReLU激活函数。
为隐藏层的权重使用Kaiming正态分布初始化。
为输出层的权重使用Xavier均匀分布初始化。
将两个线性层的偏置项初始化为0。
采分点：

正确导入 torch 和 torch.nn 2 分；
定义继承 nn.Module 的网络类 3 分；
正确调用父类初始化方法 2 分；
正确定义隐藏层 nn.Linear(5, 3) 3 分；
正确定义输出层 nn.Linear(3, 2) 3 分；
在前向传播中对隐藏层输出使用 ReLU 激活 2 分；
对隐藏层权重使用 Kaiming 正态初始化 2 分；
对输出层权重使用 Xavier 均匀初始化 2 分；
将两个线性层偏置初始化为 0。 1 分；

"""


import torch
import torch.nn as nn

class SimpleNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.hidden = nn.Linear(5, 3)
        self.output = nn.Linear(3, 2)

        nn.init.kaiming_normal_(self.hidden.weight, nonlinearity="relu")
        nn.init.xavier_uniform_(self.output.weight)
        nn.init.zeros_(self.hidden.bias)
        nn.init.zeros_(self.output.bias)

    def forward(self, x):
        x = torch.relu(self.hidden(x))
        return self.output(x)

if __name__ == "__main__":
    model = SimpleNet()
    print(model)