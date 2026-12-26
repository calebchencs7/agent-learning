"""
案例:
    演示 指数移动加权平均.

背景: 使用梯度下降优化方法时, 可能遇到的问题:
    公式:
        W新 = W旧 - 学习率 * 梯度
        W新 = W旧 - lr * grad
    可能遇到的问题:
        1. 数据比较平缓, 梯度值较小, 迭代慢.
        2. 遇到鞍点, 导为0, 可能会认为"最优值"
        3. 可能存在 局部最小值.

解决思路:
    采用 指数移动加权平均来解决, 即: 不是只考虑本次的结果了, 而是把历史结果也参考进来, 离预测值越远, 权重就越小.
    具体的解决方案: 动量法(Momentum), AdaGrad, RMSProp, Adam.
    这四种方案都要用到: 指数移动加权平均.

指数移动加权平均解释:
    大白话:
        预测明天的天气, 和今天的天气关系比较大, 和上月的天气关系比较小, 越往前, 权重越低.
    专业版:
        基于所有的历史梯度, 计算: 加权平均值, 原则: 越往前, 权重越小.
    公式:
        St = β * St-1 + (1 - β) * Yt
    参数解释:
        St:   本次的 移动加权平均值.
        St-1: 上次的 移动加权平均值.
        β: 权重调节系数, 值越大, 看到的图(梯度)的效果就越平缓. 一般默认是: 0.9 或者 0.99
        Yt: 本次的梯度, 也可以写成: Gt
"""

import torch
import matplotlib.pyplot as plt

ELEMENT_NUMBER = 30


# 1. 实际平均温度
def method01():
    # 固定随机数种子
    torch.manual_seed(0)
    # 产生30天的随机温度
    temperature = torch.randn(size=[ELEMENT_NUMBER, ]) * 10
    print(temperature)
    # 绘制平均温度
    days = torch.arange(1, ELEMENT_NUMBER + 1, 1)
    plt.plot(days, temperature, color='r')
    plt.scatter(days, temperature)
    plt.show()


# 2. 指数加权平均温度
def method02(beta=0.9):  
    # 固定随机数种子
    torch.manual_seed(0)
    # 产生30天的随机温度
    temperature = torch.randn(size=[ELEMENT_NUMBER, ]) * 10
    print(temperature)

    exp_weight_avg = []
    # idx从1开始
    for idx, temp in enumerate(temperature, 1):
        # 第一个元素的 EWA 值等于自身
        if idx == 1:
            exp_weight_avg.append(temp)
            continue
        # 第二个元素的 EWA 值等于上一个 EWA 乘以 β + 当前气温乘以 (1-β)
        # idx-2：2-2=0，exp_weight_avg列表中第一个值的下标值
        new_temp = exp_weight_avg[idx - 2] * beta + (1 - beta) * temp
        exp_weight_avg.append(new_temp)

    days = torch.arange(1, ELEMENT_NUMBER + 1, 1)
    plt.plot(days, exp_weight_avg, color='r')
    plt.scatter(days, temperature)
    plt.show()


if __name__ == '__main__':
    method01()
    method02(0.5)
    method02(0.9)