"""
案例:
    代码演示 神经网络搭建 及 参数计算.

神经网络优缺点:
    优点:
        1. 精度高.
        2. 可以近似任意的非线性函数.
        3. 有大量的框架和库可以调用.
    缺点:
        1. 黑箱.
        2. 训练时间长, 需要大量的算力.
        3. 网络结构复杂, 需要调整超参.
        4. 小数据集上表现不佳, 容易发生过拟合.
"""

# import modules
import torch
import torch.nn as nn                 # 线性模型, 初始化方法都在这里.
from torchsummary import summary      # 模型可视化(统计模型参数的), 你要额外安装, 即: pip install torchsummary


# todo 1. 创建1个类, 继承 nn.Module

class ModelDemo(nn.Module):
    # todo 1.1 定义 __init__()方法，构建神经网络
    def __init__(self):
        # 1. 初始化父类成员
        super().__init__()

        # 2. 创建隐藏层 和 输出层
        # 2.1 搭建: 隐藏层1,  in_features: 输入的特征数, 即: 上一层神经元个数.   out_features: 输出的特征数, 即: 当前层神经元个数.
        self.linear1 = nn.Linear(in_features=3, out_features=3)
        # 2.2 搭建: 隐藏层2.   隐藏层一般用 linear 或者 fc(fully connected, 全连接层)表示.
        self.linear2 = nn.Linear(in_features=3, out_features=2)
        # 2.3 搭建: 输出层
        self.output = nn.Linear(in_features=2, out_features=2)

        # 3. 对隐藏层进行参数初始化  -> 后续我们再写代码时, 就不写了, 因为: 默认参数初始化方法已经写好了.
        # 3.1 隐藏层1: 标准的xavier初始化, 激活函数用 Sigmoid
        nn.init.xavier_normal_(tensor=self.linear1.weight)
        nn.init.zeros_(tensor=self.linear1.bias)        # 不考虑偏置项.


    # todo 1.2 定义前向传播方法 forward(), 得到预测值. -> 注意: 方法名固定, 不能改.
    def forward(self,x):       # x表示输入样本的 特征值.
        # 1. 第1层(隐藏层1), 加权求和 和 激活函数计算.
        #      激活函数             线性加权求和
        x = torch.sigmoid(input=self.linear1(x))

        # 2. 第2层(隐藏层2), 加权求和 和 激活函数计算.
        x = torch.relu(input=self.linear2(x))

        # 3. 输出层计算, 假设 多分类问题.
        # dim=-1解释: 按行计算, 一个样本一个样本计算.
        x = torch.softmax(input=self.output(x), dim=-1)

        # 4. 返回预测值
        return x

# todo 2. 创建模型训练对象
def train():
    # 1. 创建 神经网络模型 对象
    my_model  = ModelDemo()
    print(f"my_model -> {my_model}")    # 打印模型结构

    # 2. 构建数据集样本，随机生成
    data = torch.randn(size=(5,3))
    print(f"data -> {data}")    # 打印数据集样本
    print(f"data.shape -> {data.shape}")    # 打印数据集样本的形状
    print(f"data.requires_grad -> {data.requires_grad}")    # 打印数据集样本的梯度属性

    # 3. 调用神经网络模型对象，进行模型训练
    output = my_model(data)
    print(f"output -> {output}")    # 打印模型输出
    print(f"output.shape -> {output.shape}")    # 打印模型输出的形状
    print("❤️"*20)

    # 4. 计算和查看模型参数量
    # model：自定义的神经网络对象
    # input_size：输入数据的特征数(即：样本的特征数)
    # summary(model=my_model, input_size=(5,3))
    summary(model=my_model, input_size=(3,),batch_size=5,device='cpu')    # 这里的输入形状是: (3,) -> 3个特征值.

    # 5. 查看模型参数
    for name, param in my_model.named_parameters():
        print(f"name -> {name}, param -> {param}")    # 打印模型参数名 和 参数值
        print(f"param:{param}\n")
        print("❤️"*20)

if __name__ == "__main__":
    train()