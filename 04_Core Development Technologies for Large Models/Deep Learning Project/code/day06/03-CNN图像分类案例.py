"""
案例:
    演示CNN(卷积神经网络案例) -> 图像分类案例.

数据源介绍:
    5W张训练集图片, 1W张测试集图片.   每张图片都是: 32 * 32 * 3, 即: HWC
    一共是 10个分类, 分别用: 0 ~ 9的编号 标记这10个分类.
"""

# import modules
import torch
import torch.nn as nn
from torchvision.datasets import CIFAR10
from torchvision.transforms import ToTensor  # 需要额外安装 pip install torchvision -i https://mirrors.aliyun.com/pypi/simple/
import torch.optim as optim
from torch.utils.data import DataLoader
import time
import matplotlib.pyplot as plt
from torchsummary import summary

BATCH_SIZE = 8 # 每批次样本数


# todo 1. 加载数据集.
def create_dataset():
    # 1. 获取训练集.
    # 参1: 数据集路径.  参2: 是否为训练集.  参3: 是否进行数据预处理 -> 转为张量数据  参4: 目录下不存在指定数据时,是否进行联网下载.
    train_dataset = CIFAR10(root='./data', train=True, transform=ToTensor(), download=True)

    # 2. 获取测试集.
    test_dataset = CIFAR10(root='./data', train=False, transform=ToTensor(), download=True)

    # 3. 返回数据集.
    return train_dataset, test_dataset

# todo 2. 搭建 卷积神经网络分类模型.
class ImageModel(nn.Module):
    # todo 2.1 在__init__()魔法方法中, 初始化父类成员 以及 搭建神经网络.
    def __init__(self):
        # 1. 初始化父类成员.
        super().__init__()
        # 2. 搭建神经网络.
        # 第1个卷积层: 输入3, 输出6, 卷积核:3*3, 步长1, 填充0
        self.conv1 = nn.Conv2d(3, 6, 3, 1, 0)
        # 第1个池化层: 池化核:2*2, 步长2,填充0
        self.pool1 = nn.MaxPool2d(2, 2,padding=0)

        # 第2个卷积层: 输入6, 输出16, 卷积核:3*3, 步长1, 填充0
        self.conv2 = nn.Conv2d(6, 16, 3, 1, 0)
        # 第2个池化层: 池化核:2*2, 步长2,填充0
        self.pool2 = nn.MaxPool2d(2, 2,0)

        # 第1个全连接层: 输入16*6*6, 输出120
        self.linear1 = nn.Linear(576, 120)

        # 第2个全连接层: 输入120, 输出84
        self.linear2 = nn.Linear(120, 84)

        # 第3个全连接层(输出层): 输入84, 输出10
        # 最后一个全连接层负责输出10个分类的概率分布
        self.out = nn.Linear(84, 10)

    # todo 2.2 定义前向传播.
    def forward(self,x):
        # 第一层卷积层 + 激活函数ReLU + 池化层
        x = self.pool1(torch.relu(self.conv1(x)))
        # 第二层卷积层 + 激活函数ReLU + 池化层
        x = self.pool2(torch.relu(self.conv2(x)))

        # 因为全连接层的输入是二维张量, 所以需要将卷积层输出的四维张量 -> 二维张量
        # 即[8,16,6,6] ->[8,576]
        x = x.reshape(x.size(0), -1) # 保留第0维, -1表示将其他维度展平为一维，Pytorch会自动计算剩余维度的大小
        # print(x.shape) # [8,576]

        # 第3层：全连接层 -> 激活层（激活函数）
        x = torch.relu(self.linear1(x))
        # 第4层：全连接层 -> 激活层（激活函数）
        x = torch.relu(self.linear2(x))
        # 第5层：全连接层 -> 输出层（输出层不需要激活函数），直接返回即可
        return self.out(x)

# todo 3. 模型训练
def train(train_dataset):
    # 1. 创建数据加载器.
    train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)
    # 2. 创建模型对象
    model = ImageModel()
    # 3. 创建损失函数.
    criterion = nn.CrossEntropyLoss()
    # 4. 创建优化器.
    optimizer = optim.Adam(model.parameters(), lr=1e-3)
    # 5. 具体的(所有轮)训练过程.
    # 5.1 定义变量, 记录: 训练的总轮数.
    epoch = 10
    # 5.2 循环开始 每轮的 训练.
    for epoch_idx in range(epoch):  # epoch_idx的范围: 0 ~ 9
        # 5.3 定义变量记录: (本轮的)总损失, (本轮的)预测正确样本个数, (本轮的)总样本个数, (本轮的)开始时间.
        total_loss, total_correct, total_samples, start = 0.0, 0, 0, time.time()
        # 5.4 具体的 每轮 训练动作, 即: 分轮分批次训练.
        for x, y in train_loader:
            # 5.4.1 切换训练模式.
            model.train()
            # 5.4.2 模型预测
            output = model(x)
            # print(f'output: {output} \n\n')
            # 5.4.3 计算损失.
            loss = criterion(output, y)
            # 5.4.4 反向传播.
            optimizer.zero_grad()
            loss.backward()  # 这个loss是: 该批次所有样本的 平均损失, 例如: 8条/批, loss就是: 这8条数据的 平均损失.
            optimizer.step()

            # 5.4.5 统计预测正确的样本数.
            # output的数据格式是: [[第1条样本属于 分类0的概率分, 第1条样本属于 分类1的概率分, 第1条样本属于 分类2的概率分, ..., 第1条样本属于 分类9的概率分], [...], ...]
            total_correct += (torch.argmax(output, dim=-1) == y).sum()  # dim=-1 表示最后1维, 这里是: 行
            # 5.4.6 统计当前批次的总损失.
            total_loss += loss.item() * len(y)
            # 5.4.7 统计当前批次的总样本数.
            total_samples += len(y)


        # 5.5 走到这里, 说明: 一轮训练完毕, 打印信息即可.
        print(f'epoch: {epoch_idx + 1}, loss: {total_loss / total_samples:.4f}, acc: {total_correct / total_samples:.4f}, time: {time.time() - start:.2f}s')


    # 6. 走到这里, 说明: 训练完毕, 保存即可.
    torch.save(model.state_dict(), './model/image_model.pth')
    print('模型保存完毕...')


# todo 4. 模型测试
def evaluate(test_dataset):
    # 1. 创建(测试)数据加载器.
    test_loader = DataLoader(test_dataset, batch_size=BATCH_SIZE, shuffle=False)
    # 2. 创建模型对象.
    model = ImageModel()
    # 加载训练好的模型参数.
    model.load_state_dict(torch.load('./model/image_model.pth'))
    # 3. 定义变量, 分别记录: 预测正确样本个数, 样本总数.
    total_correct, total_samples = 0, 0
    # 4. 从数据加载器中, 逐批次获取数据, 然后预测即可.
    for x, y, in test_loader:
        # 4.1 切换测试模式.
        model.eval()
        # 4.2 模型预测.
        output = model(x)  # 回顾: 我们在搭建网络模型时, 输出层没有调用softmax()
        # 4.3 将预测分转成类别索引.
        y_pred = torch.argmax(output, dim=-1)
        print(f'预测结果: {y_pred}')
        print(f'正确结果: {y}\n\n\n')
        # 4.4 统计预测正确的样本个数.
        total_correct += (y_pred == y).sum()
        # 4.5 统计总样本数.
        total_samples += len(y)

    # 5. 走到这里, 说明: 测试完毕, 输出结果即可.
    print(f'测试集准确率: {total_correct / total_samples:.4f}')


# todo 5. 测试代码
if __name__ == '__main__':
    # 1. 加载数据集
    train_dataset, test_dataset = create_dataset()
    print(f'训练集: {train_dataset.data.shape}')
    print(f'测试集:{test_dataset.data.shape}')

    # {'airplane': 0, 'automobile': 1, 'bird': 2, 'cat': 3, 'deer': 4, 'dog': 5, 'frog': 6, 'horse': 7, 'ship': 8, 'truck': 9}
    print('Dataset class to index mapping:')
    print(train_dataset.class_to_idx)

    # 图像显示
    plt.imshow(train_dataset.data[29])
    # 显示图像的标题
    plt.title(f'Label: {train_dataset.targets[29]}')
    # 显示图像
    plt.show()

    # 2. 创建模型对象
    # model = ImageModel()

    # 3. 模型训练
    # train(train_dataset)

    # 4. 模型测试
    evaluate(test_dataset)

























