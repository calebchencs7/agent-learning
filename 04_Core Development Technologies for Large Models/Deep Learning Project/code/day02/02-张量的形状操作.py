"""
案例:
    演示如何改变张量的形状.

涉及到的函数如下:
    reshape()       保证张量数据不变的前提下, 改变张量的维度.
    squeeze()       删除所有形状为1的维度, 即: 降维.                    例如 (1, 3, 1, 5) -> (3, 5)
    unsqueeze()     添加一个维度, 即: 升维. 默认: (添加的是)形状为1的维度. 例如 (3, 5) -> (1, 3, 5)
    transpose()     交换张量的维度, 一次只能交换2个维度.  处理之后, 就是不连续的张量了.
    permute()       交换张量的维度, 一次可以交换多个.  处理之后, 就是不连续的张量了.
    view()          修改张量的形状, 但是只能修改 连续张量的形状.
    contiguous()    把不连续的张量 -> 连续的张量.  理解为: 基于张量的内容修改内存中的存储顺序.
    is_contiguous() 判断张量是否是连续的.

细节:
    1. 所谓的连续张量指的是: 张量在内存中的存储顺序 和 张量显示(在控制台打印)的顺序 一致 -> 连续张量.
    2. 上述的函数, 推荐大家优先掌握: reshape(), squeeze(), transpose(), view()
"""

# import modules
import torch

# todo 0.设置随机种子.
torch.manual_seed(30)

# todo 1. 定义函数, 演示: reshape()函数的用法.
def dm01_reshape():
    print("1. 测试: reshape()函数的用法.")
    # 1. 创建张量对象.
    print("1. 创建张量对象.")
    t1 = torch.tensor([[1, 2, 3], [4, 5, 6]])
    print(f't1: \n{t1}')

    # 2. shape属性, size方法, 均可以获取张量的形状.
    print("2. shape属性, size方法, 均可以获取张量的形状.")
    print(f't1张量的形状: {t1.shape}, {t1.shape[0]}, {t1.shape[1]}')     # 2行3列, 2(行), 3(列)
    print(f't1张量的形状: {t1.size()}, {t1.size()[0]}, {t1.size()[1]}')  # 2行3列, 2(行), 3(列)
    print(f't1张量的形状: {t1.size()}, {t1.size(0)}, {t1.size(1)}')      # 上述写法的语法糖形式(简化版)

    # 3. 使用reshape()函数, 修改张量的形状.
    print("3. 使用reshape()函数, 修改张量的形状.")
    t2 = t1.reshape(3, 2)   # 3行2列
    print(f"3行2列的t2: \n{t2}")
    t2 = t1.reshape(1, 6)   # 1行6列
    print(f"1行6列的t2: \n{t2}")
    t2 = t1.reshape(1, -1)  # 1行, -1表示能转多少列转多少列(自动计算)
    print(f"1行, 自动转换列的t2: \n{t2}")


# todo 2. 测试: squeeze() 和  unsqueeze()函数的用法.
def dm02_squeeze_unsqueeze():
    print("2. 测试: squeeze() 和  unsqueeze()函数的用法.")
    # 1. 创建张量对象.
    print("1. 创建张量对象.")  # torch.Size([5])
    t1 = torch.tensor([1, 2, 3, 4, 5])
    print(f't1: {t1}, 形状: {t1.shape}, 维度: {t1.ndim}')

    # 2. 在0维度上, 扩展维度.
    print("2. 在0维度上, 扩展维度.")
    t2 = t1.unsqueeze(dim=0) # torch.Size([1, 5])
    print(f't2: {t2}, 形状: {t2.shape}, 维度: {t2.ndim}')

    # 3. 在1维上, 扩展维度.
    print("3. 在1维上, 扩展维度.")
    t3 = t1.unsqueeze(dim=1) # torch.Size([5, 1])
    print(f't3: {t3}, 形状: {t3.shape}, 维度: {t3.ndim}')

    # 4. 在-1维度上, 扩展维度.
    print("4. 在-1维度上, 扩展维度.")# dim=-1 表示最后一个维度,在 PyTorch 中，维度下标可以从后往前数：-1：最后一维; -2：倒数第二维 ; 以此类推
    t4 = t1.unsqueeze(dim=-1)# torch.Size([5, 1])
    print(f't4: {t4}, 形状: {t4.shape}, 维度: {t4.ndim}')

    # 5. 压缩维度 -> 会删除所有形状为1的维度.
    print("5. 压缩维度 -> 会删除所有形状为1的维度.")
    t5 = torch.randint(1, 10, (2, 1, 3, 3, 1))
    print(f't5: {t5}, 形状: {t5.shape}, 维度: {t5.ndim}')
    t5 = t5.squeeze()       #  删除所有形状为1的维度, 即: (2, 3, 3)
    print(f'压缩后的t5: {t5}, 形状: {t5.shape}, 维度: {t5.ndim}')


# todo 3. 测试: transpose() 和 permute()函数的用法.
def dm03_transpose_permute():
    print("3. 测试: transpose() 和 permute()函数的用法.")
    # 1. 创建张量对象.
    print("1. 创建张量对象.")
    t1 = torch.randint(1, 10, (2, 3, 4))        # 2个3行4列的矩阵
    print(f't1: {t1}, 形状: {t1.shape}, 维度: {t1.ndim}')
    print(f'判断t1张量是否是连续的: {t1.is_contiguous()}')    # True

    # 2. 演示 transpose()函数, 一次只能交换2个维度.
    print("2. 演示 transpose()函数, 一次只能交换2个维度.")
    t2 = t1.transpose(1, 2)         # 从(2,3,4) -> (2,4,3)
    print(f't2: {t2}, 形状: {t2.shape}, 维度: {t2.ndim}')
    print(f'判断t2张量是否是连续的: {t2.is_contiguous()}')    # False

    # 3. 演示 permute()函数, 一次可以交换多个维度.
    print("3. 演示 permute()函数, 一次可以交换多个维度.")
    t3 = t1.permute(1, 2, 0)        # 从(2,3,4) -> (3, 4, 2)
    print(f't3: {t3}, 形状: {t3.shape}, 维度: {t3.ndim}')
    print(f'判断t3张量是否是连续的: {t3.is_contiguous()}')    # False


# todo 4. 测试: view()函数的用法.
def dm04_view():
    print("4. 测试: view()函数的用法.")
    # 1. 创建张量对象.
    print("1. 创建张量对象.")
    t1 = torch.tensor([[10, 20, 30], [40, 50, 60]])     # 2行3列的张量
    print(f't1: \n{t1}')
    print(f't1是否连续: {t1.is_contiguous()}')  # True

    # 2. 使用transpose()交换变量的维度.
    print("2. 使用transpose()交换变量的维度.")
    t2 = t1.transpose(0, 1)
    print(f't2: \n{t2}')                       # 形状: 3行2列
    print(f't2是否连续: {t2.is_contiguous()}')  # False

    # 3. 使用reshape()改变张量的维度, 结果还是连续的.
    print("3. 使用reshape()改变张量的维度")
    t3 = t1.reshape(3, 2)
    print(f't3: \n{t3}')
    print(f't3是否连续: {t3.is_contiguous()}')  # True


    # 4. 演示view()函数 -> 修改张量的形状, 但是只能修改 连续张量的形状.
    print("4. 演示view()函数 -> 修改张量的形状, 但是只能修改 连续张量的形状.")
    t4 = t1.view(3, 2)
    print(f't4: \n{t4}')
    print(f't4是否连续: {t4.is_contiguous()}')  # True


    # 5. 演示view()函数 -> 处理不连续的张量.
    # print("5. 演示view()函数 -> 处理不连续的张量.")
    # t5 = t2.view(2, 3)          # 报错, view不能处理不连续的张量.
    # print(f't5: \n{t5}')
    # print(f't5是否连续: {t5.is_contiguous()}')

    # 解决思路: 先通过 contiguous()把不连续的张量 -> 连续的张量. 然后就能用view了.
    t5 = t2.contiguous().view(2, 3)
    print(f't5: \n{t5}')
    print(f't5是否连续: {t5.is_contiguous()}')  # True



# todo n. 测试代码.
if __name__ == '__main__':
    # 1. 测试: reshape()函数的用法.
    # dm01_reshape()

    # 2. 测试: squeeze() 和  unsqueeze()函数的用法.
    # dm02_squeeze_unsqueeze()

    # 3. 测试: transpose() 和 permute()函数的用法.
    # dm03_transpose_permute()

    # 4. 测试: view()函数的用法.
    dm04_view()