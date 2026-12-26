"""
案例:
    演示张量 和 numpy之间相互转换.

涉及到的函数:
    tensor张量 -> numpy数组
        tensor对象.numpy()        可以把Tensor张量转成numpy数组, 默认: 共享内存, 可以使用 copy()函数解决.

    numpy数组 -> tensor张量
        格式1: torch.from_numpy(numpy对象)      默认: 共享内存.
        格式2: torch.tensor(numpy对象)          默认: 不共享内存.
"""

# import modules
import numpy as np
import torch

# 场景1: 张量 -> numpy数组.  torch.Tensor.numpy()  默认: 共享内存.
# 1. 定义张量.
t1 = torch.tensor([1,2,3])
print(f"t1:{t1}")
# 2. 将张量 转成 numpy数组.
n1 = t1.numpy()         # 共享内存
n2 = t1.numpy().copy()  # 不共享内存
print(f"n1:{n1}, type：{type(n1)}")
print(f"n2:{n2}, type:{type(n2)}")

# 3. 修改 tensor张量的值.
t1[0] = 100

# 4. 打印上述3个变量的值.
print(f"t1:{t1}") # t1:tensor([100,   2,   3])
print("将张量 转成 numpy数组默认会共享内存,所以n1的值也被修改了.")
print(f"n1:{n1}") # n1:[100   2   3]  # 共享内存, 所以n1的值也被修改了.
print("可以使用 copy()函数解决,不共享内存, 所以n2的值没有被修改")
print(f"n2:{n2}") # n2:[1   2   3]  # 不共享内存, 所以n2的值没有被修改.
print('=' * 20)

# 场景2: numpy数组 -> 张量.
# 方式1: torch.from_numpy(numpy数组) 方式
# 1. 定义 numpy数组.
n1 = np.array([1,2,3])
print(f"n1:{n1}, type：{type(n1)}") # n1:[1 2 3], type：<class 'numpy.ndarray'>

# 2. 把上述的numpy数组 转成 tensor张量.
t1 = torch.from_numpy(n1)  # 共享内存
print(f"t1:{t1}, type：{type(t1)}") # t1:tensor([1, 2, 3]), type：<class 'torch.Tensor'
t2 = torch.from_numpy(n1.copy())  # 不共享内存
print(f"t2:{t2}, type：{type(t2)}") # t2:tensor([1, 2, 3]), type：<class 'torch.Tensor'

# 3. 修改ndarray数组的值.
n1[0] = 100

# 4. 打印上述3个变量的值.
print(f"n1:{n1}") # n1:[100  2  3]
print(f"t1:{t1}") # t1:tensor([100,   2,   3])  # 共享内存, 所以t1的值也被修改了.
print(f"t2:{t2}") # t2:tensor([1, 2, 3])  # 不共享内存, 所以t2的值没有被修改.
print('=' * 20)

# 方式2: torch.tensor(array)方式. 这种方式创建出来的张量不会和numpy数组共享内存.
# 1. 创建 numpy数组.
n1 = np.array([1,2,3])


# 2. 把上述的numpy数组 转成 tensor张量.
t1 = torch.tensor(n1)  # 不共享内存
t2 = torch.tensor(n1.copy())  # 不共享内存

# 4. 修改ndarray数组的值.
n1[0] = 100

# 3. 打印上述3个变量的值.
print(f"n1:{n1}, type：{type(n1)}") # n1:[1 2 3], type：<class 'numpy.ndarray'>
print(f"t1:{t1}, type：{type(t1)}") # t1:tensor([1, 2, 3]), type：<class 'torch.Tensor'>
print(f"t2:{t2}, type：{type(t2)}") # t2:tensor([1, 2, 3]), type：<class 'torch.Tensor'>

