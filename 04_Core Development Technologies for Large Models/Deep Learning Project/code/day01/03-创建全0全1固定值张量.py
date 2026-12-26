"""
案例:
    演示PyTorch创建 全0, 全1, 固定值张量.

涉及到的函数:
    torch.zeros(), zeros_like()     创建全0张量, 基于指定的形状创建全0张量.
    torch.ones(), ones_like()       创建全1张量, 基于指定的形状创建全1张量.
    torch.full(), full_like()       创建固定值张量, 基于指定的形状创建固定值张量.

掌握:
    zeros(), ones(), full()
"""

# import modules
import torch
import numpy as np



# 场景1: torch.zeros(), zeros_like()     创建全0张量, 基于指定的形状创建全0张量.
print(torch.zeros(2, 3))                            # 2行3列, 全0张量
# zeros_like里面接收的参数是一个张量, 其形状决定了创建的全0张量的形状.
print(torch.zeros_like(torch.tensor([1, 2, 3])))    # 1行3列, 全0张量 tensor([0, 0, 0])
print(torch.zeros_like(torch.tensor([[1, 1], [2, 3], [5, 6]])))    # 3行2列, 全0张量
print('=' * 20)



# 场景2: torch.ones(), ones_like()       创建全1张量, 基于指定的形状创建全1张量.
print(torch.ones(2, 3))                            # 2行3列, 全1张量
print(torch.ones_like(torch.tensor([1, 2, 3])))    # 1行3列, 全1张量 tensor([1, 1, 1])
print(torch.ones_like(torch.tensor([[1, 1], [2, 3], [5, 6]])))    # 3行2列, 全1张量
print('=' * 20)

# 场景3: torch.full(), full_like()       创建固定值张量, 基于指定的形状创建固定值张量.
print(torch.full((2, 3), 30))                                  # 2行3列, 全30张量
print(torch.full_like(torch.tensor([1, 2, 3]), 30))                 # 1行3列, 全30张量
print(torch.full_like(torch.tensor([[1, 1], [2, 3], [5, 6]]), 30))  # 3行2列, 全30张量
print('=' * 20)

