"""
案例：
    演示张量的创建

涉及到的函数：
    torch.tensor()：根据指定数据创建张量
    torch.Tensor()：根据形状创建张量，也可以根据指定数据创建张量
    torch.IntTensor(), FloatTensor(), DoubleTensor()      创建指定类型的张量

张量解释:
    在PyTorch框架中, 所有的数据(标量, 矢量, 向量)都会被封装成 张量(Tensor)
    PyTorch是深度学习框架, 属于第三方包, 用之前需要 安装一下.
        pip install torch

细节:
    PyTorch中的张量必须是: 数值型.

(建议)掌握:
    torch.tensor()
"""

# import modules
import torch
import numpy as np


# 方式1:torch.tensor()        根据指定数据创建张量.
print("方式1:torch.tensor(),根据指定数据创建张量.")
# 场景1: 数值
print("场景1:数值")
print(torch.tensor(3))     # tensor(3)

# 场景2: 列表 -> 只能是数值
print("场景2: 列表 -> 只能是数值")
data = [[1, 2, 3], [4, 5, 6]]
print(torch.tensor(data)) # tensor([[1, 2, 3],[4, 5, 6]])
# data2 = torch.tensor([[1, 2, 3], [4, 5, '夯']])        # 报错,invalid data type 'str', 矩阵中只能是数值.

# 场景3: 矩阵(ndarray对象) -> 只能是数值
print("场景3: 矩阵(ndarray对象) -> 只能是数值")
data = np.random.randint(1, 10, (2, 3))     # 2行3列, 数值范围:1 ~ 10
print(torch.tensor(data))
# 分割线
print("-"* 20)

# 方式2:torch.Tensor()        根据形状创建张量, 也可以用来创建指定数据的张量.
print("方式2:torch.Tensor(),根据形状创建张量, 也可以用来创建指定数据的张量.")
# 场景1: 数值
print("场景1:数值")
print(torch.Tensor([3]))     # tensor([3.])
# print(torch.Tensor(3))     # tensor([0., 0., 0.])
# 场景2: 列表 -> 只能是数值
print("场景2: 列表 -> 只能是数值")
data = [[1, 2, 3], [4, 5, 6]]
print(torch.Tensor(data)) # tensor([[1, 2, 3],[4, 5, 6]])
# data2 = torch.tensor([[1, 2, 3], [4, 5, '夯']])        # 报错,invalid data type 'str', 矩阵中只能是数值.

# 场景3: 矩阵(ndarray对象) -> 只能是数值
print("场景3: 矩阵(ndarray对象) -> 只能是数值")
data = np.random.randint(1, 10, (2, 3))     # 2行3列, 数值范围:1 ~ 10
print(torch.Tensor(data))

# 场景4: 形状
print("场景4:形状")
print(torch.Tensor(3))      # 创建3个包含1个元素的 1维张量
print(torch.Tensor(2, 3))   # 创建1个2行3列的 2维张量
# 分割线
print("-"* 20)

# 方式3:torch.IntTensor(), FloatTensor(), DoubleTensor()      创建指定数据类型的张量
print("方式3:torch.IntTensor(), FloatTensor(), DoubleTensor(),创建指定类型的张量")
print(torch.IntTensor([21])) # tensor([21], dtype=torch.int32)
print(torch.IntTensor([[1, 2, 3], [4, 5, 6]]))          # 2行3列 tensor([[1, 2, 3],[4, 5, 6]], dtype=torch.int32)
print(torch.IntTensor(np.random.randint(1, 10, (2, 3))))    # 2行3列, 数字区间(1, 10), 整数
print(torch.FloatTensor(np.random.randint(1, 10, (2, 3))))  # 2行3列, 数字区间(1, 10), 小数, 如果元素类型不是指定类型, 会自动转换.
print(torch.DoubleTensor(np.random.randint(1, 10, (2, 3))))  # 2行3列, 数字区间(1, 10), 双精度浮点数, 如果元素类型不是指定类型, 会自动转换.
# 分割线
print("-"* 20)


