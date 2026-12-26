"""
案例：
    ANN(人工神经网络案例) -> 手机价格分类案例.

背景：
    数据一共有2000条，其中1600条作为训练集，400条数据作为测试集，我们使用Sklearn的数据集划分工作来完成。
    并使用PyTorch的 TensorDataset来将数据构建为DataSet对象，方便我们构建 数据集加载器对象。
    流程：数据 -> Tensor -> TensorDataSet -> DataLoader
    需求：小明基于20列手机的特征 -> 预测(二手)手机的价格，划分到[0, 1, 2, 3]四个价格区间。

"""
# import modules
import torch                                            # PyTorch计算框架
from torch.utils.data import TensorDataset              # 张量数据集对象
from torch.utils.data import DataLoader                 # 数据加载器对象
import torch.nn as nn                                   # 构建神经网络
import torch.optim as optim                             # 优化器模块
from sklearn.datasets import make_regression            # 生成回归数据集
from sklearn.model_selection import train_test_split    # 数据集划分
import matplotlib.pyplot as plt                         # 绘图模块
import numpy as np                                      # 数组计算(模块)
import pandas as pd                                     # 数据处理模块
import time                                             # 时间模块
from torchsummary import summary                        # 模型结构可视化(计算模型参数的)

# todo 1. 定义函数，构建：数据集
def create_dataset():
    # 1. 加载csv文件数据集
    data = pd.read_csv('./data/手机价格预测.csv')
    print(f'data.head: {data.head()}')
    print(f'data.shape: {data.shape}')      # (2000, 21)

    # 2. 获取x特征数据 和 y标签数据集
    x,y = data.iloc[:,:-1], data.iloc[:,-1]

    # 3. 将x特征数据集转为浮点型
    x = x.astype(np.float32)
    # print(f'x.head: {x.head()}')
    # print(f'y.head: {y.head()}')

    # 4. 划分训练集和测试集
    # 划分完之后是dataframe对象

    x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)
    print(type(x_train))# <class 'pandas.core.frame.DataFrame'>
    print(type(x_train.values)) # <class 'numpy.ndarray'>

    # 5. 将上述数据封装成Tensor张量，即df对象 -> numpy数组 -> Tensor张量。后续是Tensor张量->TensorDataset对象->DataLoader对象
    # 参1:训练集的的特征数据->numpy数组->Tensor张量(x_train->x_train.values->torch.tensor(x_train.values))
    # 参2:训练集的标签数据->numpy数组->Tensor张量
    train_dataset = TensorDataset(torch.tensor(x_train.values), torch.tensor(y_train.values))
    test_dataset = TensorDataset(torch.tensor(x_test.values), torch.tensor(y_test.values))
    print(train_dataset)

    # 6. 返回训练集，测试集，特征数(20)，类别数(4)
    return train_dataset,test_dataset,x_train.shape[1],len(y_train.unique())

# todo 2. 定义函数，构建：神经网络模型
class PhonePriceModel(nn.Module):
    # 2.1 初始化方法：初始化父类成员，搭建神经网络
    def __init__(self,input_dim,output_dim):
        # 1. 初始化父类成员
        super().__init__()
        # 2. 搭建神经网络
        # 2.1 定义输入层 -> 隐藏层1
        self.fc1 = nn.Linear(input_dim, 128) # 输入层 -> 隐藏层1
        # 2.2 定义隐藏层1 -> 隐藏层
        self.fc2 = nn.Linear(128, 256)        # 隐藏层1 -> 隐藏层2
        # 2.3 定义隐藏层2 -> 输出层
        self.output = nn.Linear(256, output_dim) # 隐藏层2 -> 输出层

    # todo 2.2 定义前向传播方法
    def forward(self, x):
        # 1. 输入层 -> 隐藏层1(加权求和 + 激活函数)
        x = torch.relu(self.fc1(x)) # 加权求和+激活函数

        # 2. 隐藏层1 -> 隐藏层2(加权求和 + 激活函数)
        x = torch.relu(self.fc2(x))  # 加权求和+激活函数

        # 3. 隐藏层2 -> 输出层（加权求和+激活函数）
        # x = torch.softmax(self.output(x),dim=1) # 正常应该是这样写
        x = self.output(x) # 一会训练的时候会用CrossEntropyLoss()，它包含softmax()动作，所以这里省略不写

        # 4. 返回输出层的结果
        return x

# todo 3. 定义函数，表示：模型训练
def train_model(train_dataset,input_dim,output_dim):
    """
    具体的模型训练动作, 且: 分轮分批次做训练.
    :param train_dataset: 训练集的数据集对象.
    :param input_dim: 输入维度(即: 每条样本都有20列特征)
    :param output_dim: 输出维度(即: 4个类别)
    :return:
    """
    # 1. 创建数据加载器对象, 可以分批次获取数据.
    # 参1: 数据集对象, 参2: 批次大小, 参3: 是否打乱数据(训练集打乱, 测试集不打乱).
    train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True)

    # 2. 创建模型对象
    model = PhonePriceModel(input_dim, output_dim)

    # 3. 定义损失函数对象
    criterion = nn.CrossEntropyLoss() # 多分类交叉熵损失函数

    # 4. 定义优化器对象
    optimizer = optim.Adam(model.parameters(), lr=0.001) # Adam优化器

    # 5.定义变量，记录训练的总轮数
    epochs = 200 # 总轮数

    # 6. 具体的训练过程.
    for epoch in range(epochs):
        # 6.1 如下是 每轮 具体的训练过程. 定义变量, 记录: 本轮的总损失(各批次平均损失和), 本轮的批次数, 本轮开始训练的时间.
        total_loss, batch_num, start = 0.0, 0, time.time()

        # 6.2 本轮, 各批次训练过程, 即: 从数据加载器对象中, 逐批获取数据, 然后 一批次一批次训练.
        for x, y in train_loader:           # 我们设置的是: 16条/批
            # 6.2.1 切换模式为: 训练模式.
            model.train()
            # 6.2.2 模型预测.
            y_pred = model(x)
            # 6.2.3 计算损失.
            loss = criterion(y_pred, y.long())      # loss = 本批次的 平均损失.
            # 6.2.4 梯度清零 + 反向传播 + 优化器更新参数.
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            # 6.2.5 记录: 本批次的损失 和 批次数.
            total_loss += loss.item()               # total_loss = 本轮第1批的平均损失 + 本轮第2批的平均损失 + ... + 本轮第n批的平均损失.
            batch_num += 1                          # batch_num =   1               +      1          + ... + 1

        # 6.3 走到这里, 说明本轮训练结束, 打印训练结果.
        print(f'epoch: {epoch + 1}, 本轮的平均损失: {total_loss / batch_num:.4f}, 训练时间: {time.time() - start:.2f}s')

    # 7. 模型保存.
    print(model.state_dict())
    # 参1: 模型对象(的参数),  参2: 模型的保存路径.
    torch.save(model.state_dict(), './model/手机价格预测.pth')
    print(f'模型训练并保存成功!')


# todo 4. 定义函数，表示：模型评测
def evaluate_model(test_dataset,input_dim,output_dim):
    """
    具体的模型预测动作.
    :param test_dataset: 测试集的数据集对象.
    :param input_dim: 输入维度(即: 每条样本都有20列特征)
    :param output_dim: 输出维度(即: 4个类别)
    :return:
    """
    # 1. 创建数据加载器对象, 可以分批次获取数据.
    # 参1: 数据集对象, 参2: 批次大小, 参3: 是否打乱数据(训练集打乱, 测试集不打乱).
    test_loader = DataLoader(test_dataset, batch_size=8, shuffle=False)
    # 2. 创建模型对象
    model = PhonePriceModel(input_dim, output_dim)
    # 3. 加载模型参数
    model.load_state_dict(torch.load('./model/手机价格预测.pth'))
    # 4. 定义变量，记录: 预测的样本数
    correct = 0
    # 5. 具体的每批次预测过程.
    for x,y in test_loader:
        # 5.1 切换模式为: 测试模式.
        model.eval()
        # 5.2 模型预测->预测的不是直接分类的结果，而是：该样本属于每个分类的概率
        output = model(x)
        print(output) # 模型预测每个类别的分数

        # dim表示沿哪个维度计算 softmax，该维度上每组结果的和为 1
        y_pred = torch.softmax(output, dim=1) # 预测的不是直接分类的结果，而是：该样本属于每个分类的概率
        # print(y_pred)

        # 5.3 从预测的概率(分值)中，获取：最大概率对应的分类
        y_pred = torch.argmax(y_pred, dim=1) # 逐行获取最大概率对应的分类
        print(f'y_pred: {y_pred}')

        # 5.4 查看样本是否预测正确, 并记录: 正确的样本数.
        print(f'正确样本: {y}')             # 假设: tensor([1, 3, 2, 1, 1, 1, 0, 2])
        print(f'预测样本: {y_pred}')        # 假设: tensor([1, 3, 2, 1, 2, 2, 0, 1])
        print(f'预测结果: {y_pred == y}')   # tensor([ True,  True,  True,  True, False, False,  True, False])
        print(f'预测正确的样本数: {(y_pred == y).sum()}')       # 预测正确的样本数: 5
        correct += (y_pred == y).sum()                       # 累加预测正确的样本数

    # 6. 打印最终的预测准确率
    print(f"预测正确的样本数: {correct}, 模型在测试集上的准确率: {correct / len(test_dataset):.4f}")

# todo 5. 测试代码
if __name__ == '__main__':
    print('This is the test block')
    # 1. 构建数据集
    train_dataset,test_dataset,input_dim,num_classes = create_dataset()
    print(f'input_num:{input_dim}') # 20个特征
    print(f'num_class:{num_classes}') # 4个类别

    # 2. 创建模型对象
    model = PhonePriceModel(input_dim,num_classes)
    # 计算模型参数
    # param1:模型对象
    # param2:输入数据(16条/批，20个特征)
    # summary(model, input_size=(16,input_dim))

    # 3. 模型训练
    # train_model(train_dataset,input_dim,num_classes)

    # 4. 模型评估
    evaluate_model(test_dataset,input_dim,num_classes)
