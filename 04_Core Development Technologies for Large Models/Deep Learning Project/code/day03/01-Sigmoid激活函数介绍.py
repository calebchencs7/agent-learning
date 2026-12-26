"""
案例:
    Sigmoid激活函数介绍
    绘制 Sigmoid 激活函数图像 和 Sigmoid 激活函数的导数图像

回顾: ANN介绍
    概述:
        人工神经网络(也叫全连接神经网络), 英文单词为: Artificial Neural Network, 通过多个 神经元 搭建神经网络, 模仿生物学的神经元, 模拟世间万事万物.
    组成:
        输入层         神经元个数 = 输入的特征数量
        隐藏层
        输出层
    细节:
        1.同层的多个神经元之间相互不连接(隔离)
        2.本层的每个神经元 会和 上层的所有神经元建立连接, 也叫: 全连接层.
        3.搭建神经网络的时候, 只需要搭建 隐藏层 和 输出层.
        4.激活函数: 给神经元添加 非线性因素, 则: 神经元就可以处理 分类任务.

激活函数 之Sigmoid函数:
    数据在[-6, 6]有效果, 在[-3, 3]区间效果明显.
    求导后范围在 [0, 0.25]
    不太适用于深层网络, 容易造成梯度消失.
    一般用于 输出层, 且二分类的问题.

"""

# import modules
import torch
import matplotlib.pyplot as plt


plt.rcParams['font.sans-serif'] = ['Heiti TC']
plt.rcParams['axes.unicode_minus'] = (
    False  # 让坐标轴上的负数使用普通减号 -，代替默认的 Unicode 负号 −
)


# 需求1 绘制Sigmoid激活函数图像

# 1. 创建一个1行2列的画布
fig, axes = plt.subplots(1, 2)

# 2. 准备x轴的值 -> [-20,20]等差数列，1000个元素
x = torch.linspace(-20, 20, 1000)
print(x)

# 3. 计算Sigmoid激活函数的值
y = torch.sigmoid(x)

# 4. 绘制Sigmoid激活函数图像
axes[0].plot(x, y)
axes[0].grid()
axes[0].set_title('Sigmoid 激活函数图像')


# 需求2 绘制Sigmoid激活函数的导数图像

# 1. 准备x轴的值 -> [-20,20]等差数列，1000个元素
x = torch.linspace(-20, 20, 1000,requires_grad=True)

# 2. 计算Sigmoid激活函数的导数值
y = torch.sigmoid(x).sum().backward() # sum函数的作用是将y中的所有元素相加，得到一个标量值。因为在PyTorch中，只有标量才能调用backward()函数计算梯度，所以需要使用sum()函数将y中的所有元素相加，得到一个标量值，然后再调用backward()函数计算梯度。

# 3. 绘制Sigmoid激活函数的导数图像
axes[1].plot(x.detach().numpy(), x.grad)
axes[1].grid()
axes[1].set_title('Sigmoid 激活函数的导数图像')


plt.show()

