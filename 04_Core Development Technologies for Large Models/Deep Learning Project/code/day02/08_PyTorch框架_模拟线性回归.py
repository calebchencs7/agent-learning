"""
案例:
    通过PyTorch框架, 模拟线性回归, 给后续课程做铺垫.

后续的ANN(人工神经网络), CNN(卷积神经网络), RNN(循环神经网络)等等, 都会有 神经元 的概念.
    (每个)神经元 = 加权求和 + 激活函数.

总结:
    如果你现在掌握了PyTorch构建线性回归的 模型训练步骤, 说明后续要用的 神经元的 加权求和这部分流程, 你就基本清楚了.
"""

# 导包
import torch                                            # PyTorch框架,封装了张量的各种操作
from torch.utils.data import TensorDataset, dataloader  # 构造数据集对象
from torch.utils.data import DataLoader                 # 数据加载器
from torch import nn                                    # nn模块中有平方损失函数和假设函数
from torch import optim                                 # optim模块中有优化器函数
from sklearn.datasets import make_regression            # 创建线性回归模型数据集
import matplotlib.pyplot as plt                         # 绘图
import matplotlib

# 注意:新版本需要指定 matplotlib 使用 TkAgg 作为图形后端来渲染和显示图表
# matplotlib.use('TkAgg')
# 注意:中文显示需要额外设置字体
plt.rcParams['font.sans-serif'] = ['Heiti TC']
plt.rcParams['axes.unicode_minus'] = (
    False  # 让坐标轴上的负数使用普通减号 -，代替默认的 Unicode 负号 −
)

# todo 1.构建线性回归数据集.
def create_dataset():
    # 1. 创建数据集, 采用: make_regression() 创建线性回归数据.
    # coefficients: 线性回归模型的系数, 也就是权重. 例如: y = w * x + b, 那么w就是系数.
    x, y, coef = make_regression(
        n_samples=100,          # 样本数量
        n_features=1,           # 特征数量
        n_targets=1,            # 目标数量
        bias=14.5,              # (初始)偏置
        noise=10,               # 噪声
        coef=True,              # 是否返回系数
        random_state=30         # 随机种子
    )

    # 2. 把上述的 x(特征), y(标签) 封装成张量.
    # 进化路线: 数据 -> Tensor张量 -> TensorDataSet数据集对象 -> DataLoader数据加载器
    x = torch.tensor(x, dtype=torch.float32)
    y = torch.tensor(y, dtype=torch.float32)

    # 3. 返回结果
    print(f'x: {x.shape}, y: {y.shape}, coef: {coef}')      # x: torch.Size([100, 1]), y: torch.Size([100]), coef: 20.648364149092824
    print(f'x: {x}')
    print(f'y: {y}')
    print(f'coef: {coef}') # coef: 20.648364149092824
    return x, y, coef


# todo 2. 模型训练.
def train(x,y,coef):
    # 1. 基于x, y构建 数据集对象.   流程: 数据 -> Tensor张量 -> TensorDataSet数据集对象 -> DataLoader数据加载器
    dataset = TensorDataset(x, y)
    # 2. 预计上述的张量数据集对象，构建数据加载器
    # 参数1:数据集对象；参数2:每批次的数据条数（共100条样本，如果设置为16，则有6批16个样本，一个批4个样本，共7个批次）；参数3:是否打乱数据（小技巧：训练集打乱，测试集不打乱）
    dataloader = DataLoader(dataset, batch_size=16, shuffle=True)
    # 3. 构建(线性回归)模型对象
    # 参数1:输入的特征数量；参数2:输出的标签数量
    model = nn.Linear(in_features=1, out_features=1)
    # 4.  构建损失函数 -> (MSE 均方误差)
    criterion = nn.MSELoss()
    # 5. 构建优化器 -> (SGD 随机梯度下降)
    # 参1:待优化的模型参数；参2:学习率
    optimizer = optim.SGD(model.parameters(), lr=0.01)
    # 6. 模型训练
    # 6.1 定义变量，记录训练的的总轮数，每轮的平均损失，总损失，训练的样本数
    epochs, loss_list = 100, []
    # 6.2 具体的每轮训练的过程
    for epoch in range(epochs):
        total_loss, train_samples = 0.0, 0
        # ---------------------- 完整的一轮训练从这开始------------------------
        # 6.3 每轮都会针对于100条数据，按16条/批进行训练，这里是具体的每批次的训练过程
        for x_train, y_train in dataloader:

            # 6.4 模型预测（前向传播）
            y_pred = model(x_train)

            # 6.5 计算损失
            # 细节：把真实值转成n行1列的维度，方便和预测值计算
            loss = criterion(y_pred, y_train.reshape(-1,1)) # loss是该批次的平均损失，例如：16条数据的平均损失

            # 6.6 计算总损失
            total_loss += loss.item() * y_train.size(0)

            # 6.7 计算训练的样本数（批次数）
            train_samples += y_train.size(0)

            # 6.8 反向传播,计算梯度,更新参数
            if optimizer is not None:
                optimizer.zero_grad()
                loss.backward()
                optimizer.step() # 等价于：w_new = w_old - 学习率 * 梯度

            # 6.10 输出训练信息
            print(f"轮数: {epoch + 1}, 平均损失: {total_loss / train_samples:.4f}, 训练样本(批次)数: {train_samples}")
            # print(f"训练结束后，模型的权重和偏置: {model.weight.item()}, {model.bias.item()}")
            # ---------------------- 完整的一轮训练从这结束------------------------

        # 6.9 统计本轮的平均损失，并只在每轮结束时添加一次
        loss_list.append(total_loss / train_samples)

    # 6.11 打印最终信息
    print(f"训练结束,模型参数:{model.state_dict()}")
    # 训练结束,模型参数:OrderedDict([('weight', tensor([[21.5793]])), ('bias', tensor([14.6161]))])
    # 真实参数：coef: 20.648364149092824, bias: 14.5

    # 7. 可视化.
    # 7.1 绘制损失变化曲线图.
    plt.plot(range(epochs), loss_list)
    plt.xlabel('训练的轮数')
    plt.ylabel('该轮的平均损失值')
    plt.title('损失变化曲线图')
    plt.grid()  # 网格
    plt.show()

    # 7.2 绘制拟合直线.
    # 7.2.1 绘制数据集(真实样本, 标签) 敏感点图
    plt.scatter(x, y)
    # 7.2.2 生成1000个x值(等差数列), 预测对应的y值.
    x_plot = torch.linspace(x.min(), x.max(), 1000).reshape(-1, 1)

    # 7.2.3 计算预测值.
    with torch.no_grad():
        y_pred = model(x_plot).squeeze(1) # 相当于y_pred = w * x_plot + b
    # 7.2.4 计算真实值.
    y_true = x_plot.squeeze(1) * coef + 14.5

    # 7.2.5 绘制预测值 和 真实值的拟合回归线(直线)
    plt.plot(x_plot, y_pred, label='预测值', color='red')
    plt.plot(x_plot, y_true, label='真实值', color='green')

    # 7.2.6 绘制图例, 网格, 标题.
    plt.legend()
    plt.grid()
    plt.title('(PyTorch)Linear Regression -> Relationship between predicted and true values')
    plt.show()

# 测试代码
if __name__ == '__main__':
    # 1. 构建线性回归数据集.
    x, y, coef = create_dataset()
    # 2. 模型训练.
    train(x, y, coef)