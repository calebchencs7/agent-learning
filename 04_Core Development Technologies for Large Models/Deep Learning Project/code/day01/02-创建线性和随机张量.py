"""
案例:
    演示PyTorch中如何创建 线性 和 随机张量.
涉及到的函数:
    torch.arange(), linspace()                      创建线性张量
    torch.random.initial_seed, manual_seed          随机种子设置
    torch.rand(), randn()                           创建随机浮点类型张量
    torch.randint(low, high, size=())               创建随机整数类型张量.

掌握:
    arange(), manual_seed(), randn(), randint()
"""

# import modules
import torch
import numpy as np

# 场景1
print("场景1. torch.arange(), linspace()创建线性张量")
print(torch.arange(0,10,2))       #从[0, 10)中以步长2取值，得到tensor([0, 2, 4, 6, 8])
# 参数1: 开始值 ；参数2：结束值 ；参数3：元素个数
print(torch.linspace(0,10,2)) # 等差数列，左闭右闭
print(torch.linspace(2,10,3)) # [2,6,10] tensor([ 2.,  6., 10.])
print("-"* 20)

# 场景2
print("场景2. torch.random.initial_seed, manual_seed随机种子设置")
print(torch.random.initial_seed()) # 随机生成一个随机种子
print("-"* 20)

# 场景3
print("场景3.  torch.rand(), randn()创建随机浮点类型张量")
print(torch.rand((2,3), dtype=torch.float16)) # 创建指定形状的，0 ≤ x < 1 的均匀分布的随机张量
print(torch.randn((2,3))) # 创建指定形状的随机正态分布张量 tensor([[-0.0753,  1.7874,  0.3362],[ 0.2477, -0.2665,  1.2888]])
print("-"* 20)

# 场景4
print("场景4. torch.randint(low, high, size=())创建随机整数类型张量")
print(torch.randint(0,2,(2,3))) # 包左不包右 ，例如tensor([[1, 1, 1],[1, 0, 1]])
print("-"* 20)



# 1. 创建随机张量
data = torch.randint(1,10,(3,3)) # tensor([[7, 7, 5],[8, 8, 8],[6, 9, 4]])
print(data)
