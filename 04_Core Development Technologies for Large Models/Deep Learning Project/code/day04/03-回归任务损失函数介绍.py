"""
案例:
    演示回归任务的 损失函数介绍.

回归任务常用的损失函数如下:
    L1 Loss:  就是机器学习中的 MAE(平均绝对误差),  特点如下:
        1. 由于L1 Loss具有稀疏性, 为了惩罚较大的值, 因此常将其作为 正则项 添加到其它Loss中做约束.
        2. L1 Loss最大问题是: 梯度在零点不平滑, 导致会跳过极小值.
        3. 适用于: 回归问题中存在异常值 或者 噪声数据时, 可以减少对离群点的敏感性.
    稀疏性解释：
    稀疏性是指一组数中，大部分元素为零，只有少量元素非零。例如，参数向量 ([0, 0, 2.5, 0, 0, -1]) 只有两个非零值，就具有稀疏性。
    在机器学习中，如果一个模型的大部分特征权重为零，可以理解为模型主要依赖少数几个特征做预测。

    L2 Loss:  就是机器学习中的 MSE(均方误差), 特点如下:
        1. L2 Loss常常作为正则项, 对于离群点敏感, 因为平方项会放大 大误差.
        2. 当预测值 和 目标值相差很大时, 梯度容易爆炸
        3. 适用于大多数标准回归问题, 例如: 房价预测, 温度预测等...

    Smooth L1: 平滑的L1, 掌握这个.  特点如下:
        1. SmoothL1就是 在[-1, 1]区间外是L1，在[-1, 1]区间是L2,
        2. 对离群点更加具有鲁棒性.
            当误差较大的时候, 损失函数会线性增加(而不是像MSE那样平方增加), 因此它对离群点的惩罚更小, 避免了 MSE对离群点过度敏感的问题.
        3. 计算梯度时更加平滑.
            与MAE(L1 Loss)相比, SmoothL1 在小误差是表现的像MSE, 避免了在训练过程中因使用绝对误差而导致的 梯度不连续问题.
        4. 计算规则如下:
            如果x的绝对值 < 1, 则:  Smooth L1(x) = 0.5x²
            否则, Smooth L1(x) = |x| - 0.5
"""

# import modules
import torch
import torch.nn as nn


# todo 1.定义函数, 演示: L1 Loss损失函数.
def dm01_l1_loss():
    # 1.准备数据, 真实值.
    y_true = torch.tensor([2.0, 2.0, 2.0])

    # 2. 准备数据, 预测值.
    y_pred = torch.tensor([1.0, 1.0, 1.9], requires_grad=True)

    # 3. 创建损失函数.
    loss_fn = nn.L1Loss()

    # 4. 计算损失.
    loss = loss_fn(y_pred, y_true).detach().numpy()

    # 4. 打印结果.
    print(f'loss: {loss}')


# todo 2.定义函数, 演示: L2 Loss损失函数.
def dm02_l2_loss():
    # 1.准备数据, 真实值.
    y_true = torch.tensor([2.0, 2.0, 2.0])

    # 2. 准备数据, 预测值.
    y_pred = torch.tensor([1.0, 1.0, 1.9], requires_grad=True)

    # 3. 创建损失函数.
    loss_fn = nn.MSELoss()              # 均方误差损失函数

    # 4. 计算损失.
    loss = loss_fn(y_pred, y_true).detach().numpy() # 用detach()方法将计算图分离, 避免梯度计算，才可以转换为numpy数组.

    # 4. 打印结果.
    print(f'loss: {loss}')


# todo 3.定义函数, 演示: Smooth L1损失函数.
def dm03_Smooth_l1_loss():

    # 1.准备数据, 真实值.
    y_true = torch.tensor([0, 3])

    # 2. 准备数据, 预测值.
    y_pred = torch.tensor([0.6, 0.4], requires_grad=True)

    # 3. 创建损失函数.
    loss_fn = nn.SmoothL1Loss()

    # 4. 计算损失.
    loss = loss_fn(y_pred, y_true).detach().numpy()

    # 4. 打印结果.
    print(f'loss: {loss}')


# todo 4.测试代码
if __name__ == '__main__':
    # 1. 测试: L1 Loss损失函数.
    # dm01_l1_loss()

    # 2. 测试: L2 Loss损失函数.
    # dm02_l2_loss()

    # 3. 测试: Smooth L1损失函数.
    dm03_Smooth_l1_loss()