"""
案例:
    演示如何从 标量张量 中获取其数值.

涉及到的函数:
    item()      只针对于只有1个元素的张量有效.
"""

# import modules
import torch
import numpy as np


# 1. 定义变量, 记录: 标量张量.
t1 = torch.tensor([30])
# 2. 从上述的标量张量中, 获取其数值.
"""
item() -> number
Returns the value of this tensor as a standard Python number. This only works
for tensors with one element. For other cases, see :meth:`Tensor.tolist`.
"""
print(f'结果: {t1.item()}, 类型: {type(t1.item())}')        # 30, <class 'int'>
print(f't1的形状: {t1.shape}')         # 零维张量,  torch.Size([])
print('=️' * 20)



# 3.继续定义张量, 从中获取其数值, 并观察.
t2 = torch.tensor([30, ])
# t2 = torch.tensor([30, 31])     # 报错, 以为张量中包含多个元素.
print(f'结果: {t2.item()}, 类型: {type(t2.item())}')        # 30, 类型: <class 'int'>
print(f't2的形状: {t2.shape}')         # 1维张量, torch.Size([1])