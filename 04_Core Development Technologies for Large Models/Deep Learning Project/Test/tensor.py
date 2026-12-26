import torch

"""
请写出使用 torch.tensor()创建一个包含元素[[1., 2., 3.], [4., 5., 6.]] 的 2×3 张量的代码，并说明在默认设置下该张量的数据类型。
"""

tensor = torch.tensor([[1., 2., 3.], [4., 5., 6.]])
print(tensor)
print(tensor.dtype)


"""
假设你想创建一个 3 行 4 列，且元素值全部为 0 的张量，应该使用哪个函数？
如果这个张量已经存在，你想创建一个和它形状相同的全 0 张量，又该怎么做？
"""

tensor = torch.zeros((3, 4))
print(tensor)


tensor2 = torch.zeros_like(tensor)
print(tensor2)



"""
如何创建一个张量，使得其元素值全部为指定的某个数值，例如全部为 10？
请写出代码，并说明如何将该张量的数据类型转换为 float64。
"""


tensor = torch.full((2, 3), 10)
print(tensor)
print(tensor.dtype)

tensor = tensor.type(torch.float64)
print(tensor)
print(tensor.dtype)


"""
创建一个形状为(3, 4)的随机整数张量，使用reshape将其修改为(2, 6)，然后使用view方法将其修改为(6, 2)，最后打印出修改后的张量形状。
要求：

使用torch.randint创建随机整数张量，数值范围0-9
分别使用reshape和view方法进行形状变换
每次变换后打印张量的形状
"""

tensor = torch.randint(0, 10, (3, 4))
print(tensor)
tensor = tensor.reshape(2, 6)
print(tensor.shape)

tensor = tensor.view(6, 2)
print(tensor.shape)



"""
创建一个形状为(4, 6)的随机整数张量，取值范围在0到20之间。请按照以下要求进行索引操作：
要求：

使用torch.randint创建张量，设置随机种子为42
取出第2行和第4行的数据
取出第1列和第3列的数据
取出第1行、第3行与第2列、第4列交叉位置的4个元素
取出第3列中所有大于10的元素所在的行数据

"""
torch.manual_seed(42)
tensor = torch.randint(0, 20, (4, 6))
print(tensor)


# 取出第2行和第4行的数据
data1 = tensor[[1, 3], :]
print(data1)

# 取出第1行、第3行与第2列、第4列交叉位置的4个元素
data2 = tensor[[[0],[2]], [[1,3]]]
print(data2)

# 取出第3列中所有大于10的元素所在的行数据
data3 = tensor[tensor[:, 2] > 10]
print(data3)


"""
现有两个形状相同的张量t1和t2，每个张量的形状为(2, 3)。要求分别使用cat和stack对这两个张量进行拼接操作，
并观察两种方法在结果维度上的区别。
要求：

创建两个形状为(2, 3)的随机张量
使用cat在dim=0和dim=1方向分别拼接，打印结果形状
使用stack在dim=0和dim=1方向分别堆叠，打印结果形状
对比两种方法的区别
"""
print("===================================================")
t1 = torch.randint(0, 10, (2, 3))
t2 = torch.randint(0, 10, (2, 3))
print(t1)
print(t2)

# 使用cat在dim=0和dim=1方向分别拼接，打印结果形状
cat_dim0 = torch.cat((t1, t2), dim=0)
print(cat_dim0.shape)
print(cat_dim0)

cat_dim1 = torch.cat((t1, t2), dim=1)
print(cat_dim1.shape)
print(cat_dim1)

# 使用stack在dim=0和dim=1方向分别堆叠，打印结果形状
stack_dim0 = torch.stack((t1, t2), dim=0)
print(stack_dim0.shape)
print(stack_dim0)

stack_dim1 = torch.stack((t1, t2), dim=1)
print(stack_dim1.shape)
print(stack_dim1)






