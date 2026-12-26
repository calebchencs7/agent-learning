"""
某电商平台需要计算一批商品的促销折扣，请使用PyTorch张量完成价格计算任务。
要求：
1.创建两个张量：prices存储商品原价（[100, 200, 150, 80, 120]），discounts存储对应折扣率（[0.8, 0.9, 0.7, 0.85, 0.75]）
2.使用张量元素级乘法计算每件商品的折扣后价格
3.使用张量基本运算计算所有商品的折扣后总价和平均价格
采分点：
1.正确导入 torch 2 分；
2.正确创建 prices 张量并设置合理数值类型 4 分；
3.正确创建 discounts 张量并设置合理数值类型 4 分；
4.使用元素级乘法计算每件商品折扣后价格 4 分；
5.使用 sum() 计算折扣后总价 2 分；
6.使用 mean() 计算平均价格 2 分；
7.正确打印或输出折扣后价格、总价、平均价格 1 分；
8.整体逻辑通顺，变量、缩进无问题 1 分。
"""

import torch
prices = torch.tensor([100, 200, 150, 80, 120], dtype=torch.float32)
discounts = torch.tensor([0.8, 0.9, 0.7, 0.85, 0.75], dtype=torch.float32)

discounted_prices = prices * discounts
total_price = discounted_prices.sum()
average_price = discounted_prices.mean()

print(f"折扣后价格: {discounted_prices}")
print(f"折扣后总价: {total_price.item():.2f}")
print(f"折扣后平均价格: {average_price.item():.2f}")
discounts = torch.tensor([0.8, 0.9, 0.7, 0.85, 0.75], dtype=torch.float32)