"""
案例:
    演示 多分类任务的损失函数 -> 多分类交叉熵损失函数.

损失函数介绍:
    概述/作用:
        就是用来衡量模型效果好坏的, 即: 衡量预测值 和 真实值之间的关系.
    分类:
        分类问题: 准确率, 精确率, 召回率, F1值...
        回归问题: MSE, RMSE, MAE...
        聚类问题: SSE, SC, CH

    深度学习中, 衡量 多分类问题 用到的损失函数是: 多分类交叉熵损失函数.
        目的:
            最小化 正确类别所对应的预测概率 的对数 的负值.
        公式:
            L = -Σ(真实概率 * log(softmax(加权求和结果)))
"""

# import modules
import torch
import torch.nn as nn


# 1.定义张量, 记录: 真实值(0或1)
y_true = torch.tensor([[0, 1, 0], [0, 0, 1]], dtype=torch.float32)

# 细节: 上述的输入张量, 还可以改为: 热编码处理后的值, 即: 结果.
# 参1: 真实值的结果, 参2: 数据类型(必须是int64)
# y_true = torch.tensor([1, 2], dtype=torch.int64)

# 2. 定义张量, 记录: 模型预测值（预测概率）
y_pred = torch.tensor([[0.1, 0.7, 0.2], [0.3, 0.1, 0.6]], dtype=torch.float32, requires_grad=True)

# 3.定义损失函数.
loss_fn = nn.CrossEntropyLoss()

# 4. 计算具体的损失.
# loss = loss_fn(y_pred, y_true).detach().numpy()      # ndarray对象
loss = loss_fn(y_pred, y_true)                         # tensor对象

print(f'loss: {loss}, type: {type(loss)}')     # 0.8106180429458618