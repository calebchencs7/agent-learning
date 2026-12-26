"""
案例:
    演示二分类任务损失函数, 等价于: 逻辑回归的 损失函数.

二分类交叉熵损失函数:
    公式:
        L = -真实概率 * log(预测概率) - (1 - 真实概率) * log(1 - 预测概率)
"""

# import modules
import torch
import torch.nn as nn


# 1. 定义变量, 记录: 真实值(概率)
y_true = torch.tensor([0,1,0], dtype=torch.float32)

# 2.定义变量，记录： 预测值(概率)
y_pred = torch.tensor([0.6901,0.5459,0.2469], dtype=torch.float32,requires_grad=True)

# 3. 定义损失函数
loss_fn = nn.BCELoss()

# 4. 计算损失函数
# loss = loss_fn(y_pred, y_true) # Tensor对象
loss = loss_fn(y_pred,y_true).detach().numpy() # ndarray对象

# 5. 打印损失值
print(f"loss:{loss},type: {type(loss)}")