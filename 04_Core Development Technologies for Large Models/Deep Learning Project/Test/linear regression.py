"""
现使用PyTorch训练一个简单的线性模型 y = 2x + 1，并使用梯度下降法更新模型参数 w 和 b。
要求：

定义输入数据 x 和真实标签 y（可手动构造几个点，例如 x = [1, 2, 3, 4]，y = [3, 5, 7, 9]）
初始化参数 w 和 b，并设置 requires_grad=True
定义损失函数为均方误差（手动计算或使用PyTorch函数）
进行至少100轮梯度下降迭代，学习率设置为 0.01
每轮迭代中：进行前向传播计算预测值 -> 计算损失 -> 反向传播计算梯度 -> 更新参数 w 和 b
打印每10轮迭代后的损失、w 和 b 的值

"""

import torch                                            # PyTorch框架,封装了张量的各种操作
from torch import nn                                    # nn模块中有平方损失函数和假设函数
from torch import optim                                 # optim模块中有优化器函数
import matplotlib                                       # 绘图
import matplotlib.pyplot as plt                         # 绘图
# 定义输入数据 x 和真实标签 y
x_train = torch.tensor([1., 2., 3., 4.])
y_train = torch.tensor([3., 5., 7., 9.])

# 初始化参数 w 和 b，并设置 requires_grad=True
w = torch.tensor(0.0, requires_grad=True)
b = torch.tensor(0.0, requires_grad=True)

# 定义损失函数为均方误差（手动计算或使用PyTorch函数)
loss_fn = nn.MSELoss()

# 定义优化器
optimizer = optim.SGD([w, b], lr=0.01)

# 进行至少100轮梯度下降迭代
for epoch in range(100):
    # 前向传播计算预测值
    y_pred = w * x_train + b

    # 计算损失
    loss = loss_fn(y_pred, y_train)

    # 反向传播计算梯度
    if optimizer is not None:
        optimizer.zero_grad()
        loss.backward()
        # 更新参数 w 和 b
        optimizer.step()  # 等价于：w_new = w_old - 学习率 * 梯度

    # 打印每10轮迭代后的损失、w 和 b 的值
    if (epoch + 1) % 10 == 0:
        print(f'Epoch [{epoch + 1}/100], Loss: {loss.item():.4f}, w: {w.item():.4f}, b: {b.item():.4f}')



# 绘制训练结果
plt.plot(x_train.detach().numpy(), y_train.detach().numpy(), 'ro', label='Original data')
plt.plot(x_train.detach().numpy(), y_pred.detach().numpy(), label='Fitted line')
plt.legend()
plt.show()