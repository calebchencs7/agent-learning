"""
案例:
    ReLU激活函数介绍 -> 绘制ReLU函数图像 和 ReLU导数图像.

常用的激活函数介绍:
    Sigmoid激活函数:
        既考虑正样本, 也考虑负样本, Sigmoid函数会把结果映射到[0, 1]之间.
        数据在[-6, 6]有效果, 在[-3, 3]区间效果明显.
        求导后范围在 [0, 0.25]
        不太适用于深层网络, 容易造成梯度消失.
        一般用于 输出层, 且二分类的问题.

    Tanh激活函数(双曲正切函数):
        既考虑正样本, 也考虑负样本, Tanh函数会把结果映射到[-1, 1]之间.
        数据在[-3, 3]有效果, 在[-1, 1]区间效果明显.
        求导后范围在 [0, 1]
        不太适用于深层网络, 容易造成梯度消失.
        一般用于 浅层网络的 隐藏层.

    ReLU激活函数(线性整流函数):
        (默认)只考虑正样本, 公式为: f(x) = max(0, x), 所有可能会导致 神经元死亡(可以缓解过拟合情况)
        导数范围: 负样本 导数为0,  正样本导数为 1
        应用最多, 且大多应用于 隐藏层.
        有变形版: Leaky ReLU, PReLU...

"""

# import modules
import torch
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Heiti TC']
plt.rcParams['axes.unicode_minus'] = (
    False  # 让坐标轴上的负数使用普通减号 -，代替默认的 Unicode 负号 −
)

# 需求1: 绘制ReLU函数图像
# 1. 创建1个 1行2列的画布.
fig, axes = plt.subplots(1, 2)
# 2. 准备x轴的值 -> [-20, 20]等差数列, 1000个元素
x = torch.linspace(-20, 20, 1000)
# 3. 计算ReLU函数的值.
y = torch.relu(x)
# 4. 绘制折线图
axes[0].plot(x, y)
axes[0].grid()
axes[0].set_title('ReLU函数图像')


# 需求2: 绘制ReLU导数图像
# 1. 准备x轴的值 -> [-20, 20]等差数列, 1000个元素, 求导.
x = torch.linspace(-20, 20, 1000, requires_grad=True)
# 2. 计算ReLU函数的导数.
torch.relu(x).sum().backward()
# 3. 绘制折线图
axes[1].plot(x.detach(), x.grad)
axes[1].grid()
axes[1].set_title('ReLU导数图像')
plt.show()
