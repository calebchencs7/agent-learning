"""
案例:
    演示PyTorch框架创建指定类型的张量, 可以满足用户灵活多变的使用需求.

涉及到的函数:
    data.type(torch.DoubleTensor)       例如传入具体的类型即可.
    data.half()/double()/float()/short()/int()/long()

推荐掌握:
    type()
"""

# import modules
import numpy as np
import torch

## 场景1: data.type(torch.DoubleTensor)       例如传入具体的类型即可.
t1 = torch.tensor([1, 2, 3, 4, 5], dtype=torch.float32)
print(f't1的类型: {t1.dtype}')     # torch.float32
print(f't1: {t1}')     # tensor([1., 2., 3., 4., 5.])
print('=️' * 20)

t2 = t1.type(torch.DoubleTensor)
# t2 = t1.type(torch.float64)       # 效果同上.
print(f't2的类型: {t2.dtype}')     # torch.float64
print(f't2: {t2}')     # tensor([1., 2., 3., 4., 5.], dtype=torch.float64)
print('=️' * 20)

t3 = t2.type(torch.IntTensor)
# t3 = t2.type(torch.int32) # 效果同上.
print(f't3的类型: {t3.dtype}')     # torch.int32
print(f't3: {t3}')     # tensor([1, 2, 3, 4, 5], dtype=torch.int32)
print('=️' * 20)

## 场景2: data.half()/double()/float()/short()/int()/long()
t4 = torch.tensor([1, 2, 3, 4, 5], dtype=torch.float32)
print(f't4的类型: {t4.dtype}')                     # torch.float32
print(f'half处理后的类型: {t4.half()}')             # torch.float16
print(f'double处理后的类型: {t4.double()}')         # torch.float64
print(f'float处理后的类型: {t4.float()}')           # torch.float32, 默认的浮点型类型.
print(f'short处理后的类型: {t4.short()}')           # torch.int16
print(f'int处理后的类型: {t4.int()}')               # torch.int32
print(f'long处理后的类型: {t4.long()}')             # torch.int64, 默认的整型类型.
