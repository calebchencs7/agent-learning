"""
案例:
    演示张量的运算函数.

涉及到的函数如下:
    torch.mean()        均值
    torch.sum()         求和
    min()/max()         最小值/最大值.
    pow()               幂次方
    sqrt()              平方根
    exp()               指数
    log()               对数

细节:
    dim=0 按列计算
    dim=1 按行计算.
"""

# 导包
# import torch
# import numpy as np

import torch, numpy as np


# 1. 定义1个张量.
t1 = torch.tensor([
    [1, 2, 3],
    [4, 5, 6]
], dtype=torch.float)
print(f't1: {t1}')

# 2. 演示张量的运算函数.
# 类似于Numpy 和 Pandas的 axis, 这里的dim=0 按列计算, dim=1 按行计算.
# 求和
print(t1.sum(dim=0))    # tensor([5., 7., 9.])
print(t1.sum(dim=1))    # tensor([ 6., 15.])
print(t1.sum())         # tensor(21.)
print('=️' * 20)

# 求均值
print(t1.mean(dim=0))   # tensor([2.5000, 3.5000, 4.5000])
print(t1.mean(dim=1))   # tensor([2., 5.])
print(t1.mean())        # tensor(3.5000)
print('=️' * 20)

# 求最大值 和 最小值, 此处只演示 max()
print(t1.max(dim=0))  #  tensor([4., 5., 6.])
print(t1.max(dim=1))  # tensor([3., 6.])
print(t1.max())       # tensor(6.)
print('=️' * 20)

# 幂次方, 没有dim参数, 默认求所有元素的幂次方.
print(t1.pow(2))    # tensor([[ 1.,  4.,  9.],[16., 25., 36.]])
print(t1.pow(3))    # tensor([[  1.,   8.,  27.],[ 64., 125., 216.]])
print('=️' * 20)

# 平方根, 没有dim参数, 默认求所有元素的平方根.
print(t1.sqrt())    # tensor([[1.0000, 1.4142, 1.7321],[2.0000, 2.2361, 2.4495]])
print('=️' * 20)

# 指数, 没有dim参数, 默认求所有元素的指数.即: e的n次方, e的值为:  2.7183
print(t1.exp())    # tensor([[ 2.7183,  7.3891, 20.0855],[54.5982,148.4132,403.4288]])
print('=️' * 20)

# 对数, 没有dim参数, 默认求所有元素的对数.
print(t1.log())     # 以e为底求对数. tensor([[0.0000, 0.6931, 1.0986],[1.3863, 1.6094, 1.7918]])
print('=️' * 20)
print(t1.log2())    # 以2为底求对数. tensor([[0.0000, 1.0000, 1.5849],[2.0000, 2.3219, 2.5849]])
print('=️' * 20)
print(t1.log10())   # 以10为底求对数. tensor([[0.0000, 0.3010, 0.4771],[0.6021, 0.6989, 0.7782]])
print('=️' * 20)
