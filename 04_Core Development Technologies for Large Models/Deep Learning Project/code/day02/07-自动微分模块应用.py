"""
案例:
    演示自动微分模块的应用 -> 理解即可, 主要是看看做了那些事儿, 后续到ANN(人工神经网络)中, 代码可能会做微调.
"""

# import modules
import torch

# 1. 定义输入张量x, 可以理解为: 神经网络某一层的输入数据.
x = torch.ones(2, 5)
print(f"神经网络初始输入数据x: \n{x}")
# 2. 定义目标值张量y, 目标值代表了我们期望模型输出的结果.
y = torch.zeros(2, 3)

# 3. 初始化可学习的权重 w 和 偏置 b
w = torch.randn(5, 3, requires_grad=True)
b = torch.randn(3, requires_grad=True)
print(f'初始的权重矩阵(w): \n{w}')
print(f'初始的偏置矩阵(b): \n{b}')

# 4. 计算神经网络输入值 z
z = torch.matmul(x, w) + b

# 5. 定义算是函数并计算损失.
# 5.1 定义损失函数.
loss_fn = torch.nn.MSELoss()
# 5.2 具体的计算损失(值).
loss = loss_fn(z, y)

# 6. 进行自动微分, 根据链式法则计算上述 w和b的梯度.
loss.backward()

# 7. 打印w 和 b的梯度, 用于后续更新: w 和 b
print(f'w(weight,权重)的梯度: \n{w.grad}')
print(f'b(bias,偏置)的梯度: \n{b.grad}')

