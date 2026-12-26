"""
手写数字识别
手写数字识别是一个经典的机器学习问题，通常使用MNIST数据集进行训练和测试。该数据集每个样本都是28x28的灰度图像。
目标是使用CNN模型对手写数字图像进行分类，准确率越高越好。请按照如下要求构建对应的神经网络
要求:

两层卷积神经网络，
第一层输入1个channel，输出10个channel，kernel size为5；
第二层输出为20个channel，kernel size为5，
采用最大池化，kernel size为2
卷积层采用relu作为激活函数，并采用Dropout方法防止过拟合
后续采用两个线性层进行分类
采分点：
正确定义继承 nn.Module 的 CNN 类 2 分；
正确设置第一层卷积 1 输入通道、10 输出通道、卷积核大小 5； 2 分
正确设置第二层卷积 10 输入通道、20 输出通道、卷积核大小 5； 2 分
正确使用 kernel_size=2 的最大池化 2 分；
卷积层后正确使用 ReLU 激活 2 分；
合理使用 Dropout 防止过拟合 1 分；正确设置两个线性层并保证展平维度匹配 2 分；整体逻辑通顺，变量、缩进无问题 1 分。
"""

# import modules
import torch
import torch.nn as nn

class CNN(nn.Module):
    def __init__(self):
        super(CNN,self).__init__()
        # 第一层卷积
        self.conv1 = nn.Conv2d(in_channels=1, out_channels=10, kernel_size=5)
        # 第二层卷积
        self.conv2 = nn.Conv2d(in_channels=10, out_channels=20, kernel_size=5)
        self.pool = nn.MaxPool2d(kernel_size=2)
        # Activation function
        self.relu = nn.ReLU()
        # Dropout
        self.dropout2d = nn.Dropout2d(p=0.5)# 用于卷积层输出，随机把整个通道置为 0。例如有 20 张 10×10 的特征图，每张特征图都有 50% 的概率被整张置零。
        self.dropout = nn.Dropout(p=0.5)# 用于全连接层输出，随机把单个元素置为 0。例如 fc1 输出 50 个数，每个数都有 50% 的概率被置零。

        # 全连接层
        self.fc1 = nn.Linear(20 * 4 * 4, 50)
        self.fc2 = nn.Linear(50, 10)

    def forward(self, x):
        # 第一层卷积、激活、池化
        x = self.pool(self.relu(self.conv1(x)))
        # 特征图维度
        # 卷积：
        # 28*28 ->[(28-5)/1 + 1] = 24*24
        # 池化：
        # 24*24 ->[(24-2)/2 + 1] = 12*12

        # 第二层卷积、激活、Dropout、池化
        x = self.relu(self.conv2(x))
        x = self.dropout2d(x)
        x = self.pool(x)
        # 特征图维度
        # 卷积：
        # 12*12 ->[(12-5)/1 + 1] = 8*8
        # 池化：
        # 8*8 ->[(8-2)/2 + 1] = 4*4

        # (N, 20, 4, 4) → (N, 320)
        x = torch.flatten(x, start_dim=1)

        # 两个全连接层
        x = self.relu(self.fc1(x))
        x = self.dropout(x)
        x = self.fc2(x)

        return x

if __name__ == '__main__':
    # 测试模型
    model = CNN()
    print(model)
    # 测试输入
    input_tensor = torch.randn(1, 1, 28, 28)  # Batch size of 1, 1 channel, 28x28 image
    output_tensor = model(input_tensor)
    print(f'output_tensor: {output_tensor}')
    print(output_tensor.shape)  # Should be (1, 10) for 10 classes