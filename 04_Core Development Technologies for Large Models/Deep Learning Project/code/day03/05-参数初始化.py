"""
案例:
    演示 深度学习中 参数初始化的操作.


参数初始化介绍:
    背景:
        例如Tanh激活函数, 导数最大值为1, 我们可以调整线性公式y = wx + b中的 w,b的值
	    从而使得函数的求导结果接近1, 这样就达到了激活函数的最优效果.
	作用:
	    1.防止梯度消失或者梯度爆炸.
	    2.提高收敛速度.
	    3.保持对称性打破.

	常用的参数初始化介绍:
	    1. 随机初始化 -> 从均值为0, 标准差为1的高斯分布中取样.
	        优点: 能有效打破对称性, 保持数据均衡.
	        缺点: 随机选择范围不当, 可能导致梯度问题.
	        适用场景: 浅层网络 或者 低复杂度模型,  隐藏层1~3层, 总层数不超过5层.
	    2. 全0初始化 -> 将神经网络中所有权重参数初始化为0.
	        优点: 实现简单.
	        缺点: 无法打破对称性, 所有神经元更新方向相同, 无法有效训练.
	        使用场景: 几乎不用, 仅用于 偏置项的初始化, 即: bias设置为0
	    3. 全1初始化 -> 将神经网络中所有权重参数初始化为1.
	        优点: 实现简单.
	        缺点: 无法打破对称性, 所有神经元更新方向相同, 训练效果差.  容易梯度爆炸.
	        使用场景: 测试和调试.
	    4. 固定值初始化 -> 将神经网络中所有权重参数初始化为固定值.
	        优点: 实现简单.
	        缺点:
	            无法打破对称性, 所有神经元更新方向相同, 训练效果差.
	            初始权重过大 或者 过小都可能导致 梯度爆炸或梯度消失.
	        使用场景:
	            测试或者调试.
	    5. kaiming初始化 -> 也叫HE初始化.
	        优点: 适合ReLU, 能保持梯度稳定.
	        缺点: 对非ReLU激活函数效果一般.
	        使用场景: 深层网络(10层及以上), 使用ReLU, Leaky ReLU激活函数.
	    6. xavier初始化 -> 也叫Glorot初始化.
	        优点: 使用Sigmoid, Tanh等激活函数, 解决梯度消失的问题.
	        缺点: 对ReLU等激活函数效果欠佳.
	        使用场景: 深层网络(10层及以上), 使用Sigmoid, Tanh等激活函数.

    如何选择参数初始化:
        思路1: 激活函数的选择.
            如果用Sigmoid/Tanh:    建议使用 xavier 初始化.
            如果是ReLU/Leaky ReLU: 建议使用 kaiming初始化
        思路2: 神经网络模型的深度
            浅层网络: 随机初始化即可.
            深层网络: 需要考虑方差平衡, 用xavier 或者 kaiming初始化.

"""

# import modules
import torch.nn as nn           # neural network, 神经网络


# todo 1.定义函数, 演示: 均匀分布随机初始化.
def dm01():
    """
    均匀分布随机初始化
    """
    print("均匀分布随机初始化")
    # 1.定义一个线性层, 输入特征数为5, 输出特征数为3
    linear = nn.Linear(in_features=5, out_features=3)
    # 2. 对权重进行[0,1]的均匀分布随机初始化
    nn.init.uniform_(linear.weight)
    nn.init.uniform_(linear.bias)

    # 3. 打印参数
    print(linear.weight.data)
    print(linear.bias.data)


# todo 2. 固定初始化.
def dm02():
    # 1. 创建1个线性层, 输入维度是5, 输出维度为3
    linear = nn.Linear(5, 3)
    # 2 将权重初始化为固定值: 5
    nn.init.constant_(linear.weight, 5)

    # 3. 打印参数.
    print(linear.weight.data)
    print(linear.bias.data)

# todo 3.全0初始化.
def dm03():
    # 1. 创建1个线性层, 输入维度是5, 输出维度为3
    linear = nn.Linear(5, 3)
    # 2. 将权重初始化为全0.
    nn.init.zeros_(linear.weight)
    # 3. 打印参数.
    print(linear.weight.data)


# todo 4.全1初始化.
def dm04():
    # 1. 创建1个线性层, 输入维度是5, 输出维度为3
    linear = nn.Linear(5, 3)
    # 2. 将权重初始化为全0.
    nn.init.ones_(linear.weight)
    # 3. 打印参数.
    print(linear.weight.data)


# todo 5. 正态分布随机初始化.
def dm05():
    # 1. 创建1个线性层, 输入维度是5, 输出维度为3
    linear = nn.Linear(5, 3)
    # 2. 对权重进行 [0, 1] 的正态分布随机初始化
    # 均值为0, 标准差为1的正态分布
    nn.init.normal_(linear.weight, mean=0, std=1)
    # nn.init.normal_(linear.bias)

    # 3. 打印参数.
    print(linear.weight.data)
    # print(linear.bias.data)

# todo 6. kaiming初始化.
def dm06():
    # 写法1: kaiming_normal_()  kaiming 正态分布初始化.
    # 1. 创建1个线性层, 输入维度是5, 输出维度为3
    linear = nn.Linear(5, 3)
    # 2. 对权重进行 kaiming初始化.
    nn.init.kaiming_normal_(linear.weight)
    # 3. 打印参数.
    print("kaiming_normal_()  kaiming 正态分布初始化")
    print(linear.weight.data)


    # 写法2: kaiming_uniform_()  kaiming 均匀分布初始化.
    # 1. 创建1个线性层, 输入维度是5, 输出维度为3
    linear2 = nn.Linear(5, 3)
    # 2. 对权重进行 kaiming初始化.
    nn.init.kaiming_uniform_(linear.weight)
    # 3. 打印参数.
    print("kaiming_uniform_()  kaiming 均匀分布初始化")
    print(linear.weight.data)


# todo 7. xavier初始化.
def dm07():
    # 写法1: xavier_normal_()  xavier正态分布初始化.
    # 1. 创建1个线性层, 输入维度是5, 输出维度为3
    linear = nn.Linear(5, 3)
    # 2. 对权重进行 xavier初始化.
    nn.init.xavier_normal_(linear.weight)
    # 3. 打印参数.
    print("xavier_normal_()  xavier正态分布初始化")
    print(linear.weight.data)


    # 写法2: kaiming_uniform_()  kaiming均匀分布初始化.
    # 1. 创建1个线性层, 输入维度是5, 输出维度为3
    linear2 = nn.Linear(5, 3)
    # 2. 对权重进行 xavier初始化.
    nn.init.xavier_uniform_(linear.weight)
    # 3. 打印参数.
    print("xavier_uniform_()  xavier均匀分布初始化")
    print(linear.weight.data)



if __name__ == "__main__":
    # dm01()
    # dm02()
    # dm03()
    # dm04()
    # dm05()
    # dm06()
    dm07()