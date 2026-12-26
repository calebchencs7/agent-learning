"""
案例:
    演示detach()函数的用法.

细节:
    不能将自动微分的张量 直接转换成 Numpy数组, 会报错, 可以通过 detach()方法解决.

    x2 = x1.detach()
    含义是：
    1.创建一个新的 Tensor 对象；
    2.不复制 x1 的数据；
    3.让 x2 使用和 x1 相同的底层数据；
    4.让 x2 脱离自动求导计算图。
    如果希望两个 Tensor 完全互不影响：
    x2 = x1.detach().clone()
    此时会复制数据，二者不再共享底层内存。

"""

# import modules
import torch

# 1. 定义1个张量.
x1 = torch.tensor([10, 20], dtype=torch.float64, requires_grad=True)

# 2. 将上述的x1张量 -> 转成numpy数组.
# print(x1.numpy())       #  将自动微分的张量转换成numpy数组会报错.

# 3. 可以通过detach()方法解决, 即: 产生1个新的张量, 作为叶子节点.
x2 = x1.detach()

# 4. x1和x2共享数据, 但是x2不会自动微分, 可以理解为: x2是x1的叶子节点(副本)
print(f'x1: {x1.requires_grad}')  # True
print(f'x2: {x2.requires_grad}')  # False,所以可以转成numpy数组.

# 5. x1 和 x2张量的值一样, 且共用一份内存空间的数据.
print(x1.data, x2.data)
print(id(x1.data), id(x2.data)) # 4879667584 4879667584 地址相同

# 6. 将x2转成numpy数组.
arr1 = x2.numpy()
print(arr1, type(arr1))
print('=' * 20)


# 下面是实际开发写法.
# 1. 创建张量, 设置requires_grad=True
x1 = torch.tensor([10, 20], dtype=torch.float64, requires_grad=True)
# 2. 把上述的张量 转成 numpy数组.
arr1 = x1.detach().numpy()
print(arr1, type(arr1))


