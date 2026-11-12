# 定义函数
def f(x):
    return x ** 2


# 定义导数（梯度）
def gradient(x):
    return 2 * x


# 初始值
x = 10

# 学习率
learning_rate = 0.1

# 迭代 100 次
for i in range(100):
    # 梯度下降更新 x
    x = x - learning_rate * gradient(x)

    # 打印每次迭代后的 x 和 f(x)
    print(f"第 {i + 1} 次迭代：x = {x:.6f}, f(x) = {f(x):.6f}")