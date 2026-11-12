"""
案例：
    代码演示：欠拟合，正好拟合，过拟合，L1正则化，L2正则化 效果图

回顾：
    欠拟合：模型在训练集和测试集上都表现不佳，说明模型过于简单，无法捕捉数据的复杂模式。
    正好拟合：模型在训练集上表现良好，在测试集上也表现良好，说明模型能够很好地捕捉数据的模式，同时具有良好的泛化能力。
    过拟合：模型在训练集上表现非常好，但在测试集上表现不佳，说明模型过于复杂，捕捉了训练数据中的噪声，导致泛化能力差。
    L1正则化：通过在损失函数中加入权重的绝对值和作为惩罚项，促使模型的权重稀疏化，从而减少过拟合的风险。
    L2正则化：通过在损失函数中加入权重的平方和作为惩罚项，促使模型的权重较小，从而减少过拟合的风险。

过拟合和欠拟合原因及解决方案：
    产生原因：
            欠拟合：模型简单，无法捕捉数据的复杂模式。
            过拟合：模型复杂，捕捉了训练数据中的噪声，导致泛化能力差。
    解决方案：
            欠拟合：增加特征从而增加模型的复杂度
            过拟合：减少模型的复杂度，手动筛选特征，L1 和 L2 正则化

L1和L2正则化介绍：
    目的/思路：
        基于惩罚系数来修改（特征列的）权重，惩罚系数越大，修改力度就越大，对应的权重就越小
    区别：
        L1正则化，可以让部分特征的权重变为0，从而实现特征选择，适用于高维稀疏数据。
        L2正则化，可以让特征的权重变小，无限趋于0但不会变为0，适用于大多数情况，尤其是当特征之间存在多重共线性
"""

# import packages
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression  # 正规方程回归模型
from sklearn.linear_model import (
    Lasso,
    Ridge,
)  # L1正则化对象（Lasso回归），L2正则化对象（岭回归）
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    root_mean_squared_error,
)  # 模型评估指标


# Todo 1.定义函数，模拟欠拟合
def dm01_unnder_fitting():
    # 1.准备数据
    # 1.1 random seed
    np.random.seed(30)

    # 1.2 随机生成x轴的100个数据，模拟特征
    x = np.random.uniform(
        -3, 3, size=100
    )  # parmeter: low, high, size，从-3到3之间的均匀分布内生成100个随机数

    # 1.3 根据x轴数据生成y轴数据，模拟标签
    # 假设函数为 y = 0.5 * x^2 + x + 2 + noise，其中noise为均值为0，标准差为1的正态分布噪声，生成100个噪声数据
    y = 0.5 * x**2 + x + 2 + np.random.normal(0, 1, size=100)

    # 1.4 查看x轴数据和y轴数据
    print(f"特征（x）:{x[:5]}")  # 查看 x 前 5 个随机数
    print(f"标签（y）:{y[:5]}")  # 查看 y 前 5 个随机数

    # 2. 数据预处理 把x轴特征 转为多行一列的形式
    X = x.reshape(
        -1, 1
    )  # reshape(-1, 1) 1：指定每行有1个特征，-1：表示行数根据数据的总量自动计算总行数

    # 3. 特征工程： 这里不用

    # 4. 模型训练
    # 4.1 创建线性回归模型对象
    estimator = LinearRegression()
    # 4.2 模型训练
    estimator.fit(X, y)  # param1: 处理后的特征数据X, param2: 标签数据y

    # 5. 模型预测
    y_predict = estimator.predict(X)  # param1: 处理后的特征数据X

    # 6. 模型评估
    print(f"MSE(均方误差): {mean_squared_error(y, y_predict)}")  # 均方误差
    print(f"MAE(平均绝对误差): {mean_absolute_error(y, y_predict)}")  # 平均绝对误差
    print(f"RMSE(均方根误差): {root_mean_squared_error(y, y_predict)}")  # 均方根误差

    # 7. 可视化
    # 7.1 绘制散点图，展示原始数据点
    plt.scatter(x, y, color="blue", label="Original Data Points")
    # 7.2 绘制拟合曲线，展示模型预测结果
    plt.plot(x, y_predict, color="red", label="Fitted Curve (Linear Regression)")
    # 7.3 添加图例
    plt.legend()
    # 7.4 添加标题和坐标轴标签
    plt.title("Underfitting Example: Linear Regression on Quadratic Data")
    plt.xlabel("Feature(x)")
    plt.ylabel("Label(y)")
    # 7.5 显示图形
    plt.show()


# Todo 2.定义函数，模拟正好拟合
def dm02_just_fitting():
    # 1.准备数据
    # 1.1 random seed
    np.random.seed(30)

    # 1.2 随机生成x轴的100个数据，模拟特征
    x = np.random.uniform(
        -3, 3, size=100
    )  # parmeter: low, high, size，从-3到3之间的均匀分布内生成100个随机数

    # 1.3 根据x轴数据生成y轴数据，模拟标签
    # 假设函数为 y = 0.5 * x^2 + x + 2 + noise，其中noise为均值为0，标准差为1的正态分布噪声，生成100个噪声数据
    y = 0.5 * x**2 + x + 2 + np.random.normal(0, 1, size=100)

    # 1.4 查看x轴数据和y轴数据
    print(f"特征（x）:{x[:5]}")  # 查看 x 前 5 个随机数
    print(f"标签（y）:{y[:5]}")  # 查看 y 前 5 个随机数

    # 2. 数据预处理
    # 2.1  把x轴特征 转为多行一列的形式
    X = x.reshape(
        -1, 1
    )  # reshape(-1, 1) 1：指定每行有1个特征，-1：表示行数根据数据的总量自动计算总行数

    # 2.2 对特征进行多项式扩展，增加模型复杂度
    X2 = np.hstack((X, X**2))  # hstack()：按水平方向堆叠数组，增加一列特征X^2

    # 3. 特征工程： 这里不用

    # 4. 模型训练
    # 4.1 创建线性回归模型对象
    estimator = LinearRegression()
    # 4.2 模型训练
    estimator.fit(X2, y)  # param1: 处理后的特征数据X, param2: 标签数据y

    # 5. 模型预测
    y_predict = estimator.predict(X2)  # param1: 处理后的特征数据X

    # 6. 模型评估
    print(f"MSE(均方误差): {mean_squared_error(y, y_predict)}")  # 均方误差
    print(f"MAE(平均绝对误差): {mean_absolute_error(y, y_predict)}")  # 平均绝对误差
    print(f"RMSE(均方根误差): {root_mean_squared_error(y, y_predict)}")  # 均方根误差

    # 7. 可视化
    # 7.1 绘制散点图，展示原始数据点
    # np.sort(x) 对x轴数据进行排序，返回排序后的索引
    # np.argsort(x) 对x轴数据进行排序，返回排序后的索引
    #   例如：排序前 x = [3, 1, 2] 对应index = [0,1,2]
    #        排序后 x = [1, 2, 3] 对应index = [1,2,0]

    plt.scatter(x, y, color="blue", label="Original Data Points")
    # 7.2 绘制拟合曲线，展示模型预测结果
    plt.plot(
        np.sort(x),
        y_predict[np.argsort(x)],
        color="red",
        label="Fitted Curve (Linear Regression)",
    )
    # 7.3 添加图例
    plt.legend()
    # 7.4 添加标题和坐标轴标签
    plt.title("Underfitting Example: Linear Regression on Quadratic Data")
    plt.xlabel("Feature(x)")
    plt.ylabel("Label(y)")
    # 7.5 显示图形
    plt.show()


# Todo 3.定义函数，模拟过拟合
def dm03_over_fitting():
    # 1.准备数据
    # 1.1 random seed
    np.random.seed(666)

    # 1.2 随机生成x轴的100个数据，模拟特征
    x = np.random.uniform(
        -3, 3, size=100
    )  # parmeter: low, high, size，从-3到3之间的均匀分布内生成100个随机数

    # 1.3 根据x轴数据生成y轴数据，模拟标签
    # 假设函数为 y = 0.5 * x^2 + x + 2 + noise，其中noise为均值为0，标准差为1的正态分布噪声，生成100个噪声数据
    y = 0.5 * x**2 + x + 2 + np.random.normal(0, 1, size=100)

    # 1.4 查看x轴数据和y轴数据
    print(f"特征（x）:{x[:5]}")  # 查看 x 前 5 个随机数
    print(f"标签（y）:{y[:5]}")  # 查看 y 前 5 个随机数

    # 2. 数据预处理
    # 2.1  把x轴特征 转为多行一列的形式
    X = x.reshape(
        -1, 1
    )  # reshape(-1, 1) 1：指定每行有1个特征，-1：表示行数根据数据的总量自动计算总行数

    # 2.2 对特征进行多项式扩展，增加模型复杂度
    X3 = np.hstack(
        (X, X**2, X**3, X**4, X**5, X**6, X**7, X**8, X**9, X**10)
    )  # hstack()：按水平方向堆叠数组，增加多列特征去模拟过拟合

    # 3. 特征工程： 这里不用

    # 4. 模型训练
    # 4.1 创建线性回归模型对象
    estimator = LinearRegression()
    # 4.2 模型训练
    estimator.fit(X3, y)  # param1: 处理后的特征数据X, param2: 标签数据y

    # 5. 模型预测
    y_predict = estimator.predict(X3)  # param1: 处理后的特征数据X

    # 6. 模型评估
    print(f"MSE(均方误差): {mean_squared_error(y, y_predict)}")  # 均方误差
    print(f"MAE(平均绝对误差): {mean_absolute_error(y, y_predict)}")  # 平均绝对误差
    print(f"RMSE(均方根误差): {root_mean_squared_error(y, y_predict)}")  # 均方根误差

    # 7. 可视化
    # 7.1 绘制散点图，展示原始数据点
    # np.sort(x) 对x轴数据进行排序，返回排序后的索引
    # np.argsort(x) 对x轴数据进行排序，返回排序后的索引
    #   例如：排序前 x = [3, 1, 2] 对应index = [0,1,2]
    #        排序后 x = [1, 2, 3] 对应index = [1,2,0]

    plt.scatter(x, y, color="blue", label="Original Data Points")
    # 7.2 绘制拟合曲线，展示模型预测结果
    plt.plot(
        np.sort(x),
        y_predict[np.argsort(x)],
        color="red",
        label="Fitted Curve (Linear Regression)",
    )
    # 7.3 添加图例
    plt.legend()
    # 7.4 添加标题和坐标轴标签
    plt.title("Underfitting Example: Linear Regression on Quadratic Data")
    plt.xlabel("Feature(x)")
    plt.ylabel("Label(y)")
    # 7.5 显示图形
    plt.show()


# Todo 4.定义函数，模拟L1正则化
def dm04_l1_regularization():
    # 1.准备数据
    # 1.1 random seed
    np.random.seed(666)

    # 1.2 随机生成x轴的100个数据，模拟特征
    x = np.random.uniform(
        -3, 3, size=100
    )  # parmeter: low, high, size，从-3到3之间的均匀分布内生成100个随机数

    # 1.3 根据x轴数据生成y轴数据，模拟标签
    # 假设函数为 y = 0.5 * x^2 + x + 2 + noise，其中noise为均值为0，标准差为1的正态分布噪声，生成100个噪声数据
    y = 0.5 * x ** 2 + x + 2 + np.random.normal(0, 1, size=100)

    # 1.4 查看x轴数据和y轴数据
    print(f"特征（x）:{x[:5]}")  # 查看 x 前 5 个随机数
    print(f"标签（y）:{y[:5]}")  # 查看 y 前 5 个随机数

    # 2. 数据预处理
    # 2.1  把x轴特征 转为多行一列的形式
    X = x.reshape(
        -1, 1
    )  # reshape(-1, 1) 1：指定每行有1个特征，-1：表示行数根据数据的总量自动计算总行数

    # 2.2 对特征进行多项式扩展，增加模型复杂度
    X3 = np.hstack(
        (X, X ** 2, X ** 3, X ** 4, X ** 5, X ** 6, X ** 7, X ** 8, X ** 9, X ** 10)
    )  # hstack()：按水平方向堆叠数组，增加多列特征去模拟过拟合

    # 3. 特征工程： 这里不用

    # 4. 模型训练
    # 4.1 创建L1正则化模型对象
    estimator = Lasso(alpha=0.1)  # alpha: 正则化强度参数，越大正则化越强，模型越简单，容易欠拟合；越小正则化越弱，模型越复杂，容易过拟合

    # 4.2 模型训练
    estimator.fit(X3, y)  # param1: 处理后的特征数据X, param2: 标签数据y

    # 5. 模型预测
    y_predict = estimator.predict(X3)  # param1: 处理后的特征数据X

    # 6. 模型评估
    print(f"MSE(均方误差): {mean_squared_error(y, y_predict)}")  # 均方误差
    print(f"MAE(平均绝对误差): {mean_absolute_error(y, y_predict)}")  # 平均绝对误差
    print(f"RMSE(均方根误差): {root_mean_squared_error(y, y_predict)}")  # 均方根误差

    # 7. 可视化
    # 7.1 绘制散点图，展示原始数据点
    # np.sort(x) 对x轴数据进行排序，返回排序后的索引
    # np.argsort(x) 对x轴数据进行排序，返回排序后的索引
    #   例如：排序前 x = [3, 1, 2] 对应index = [0,1,2]
    #        排序后 x = [1, 2, 3] 对应index = [1,2,0]

    plt.scatter(x, y, color="blue", label="Original Data Points")
    # 7.2 绘制拟合曲线，展示模型预测结果
    plt.plot(
        np.sort(x),
        y_predict[np.argsort(x)],
        color="red",
        label="Fitted Curve (Linear Regression)",
    )
    # 7.3 添加图例
    plt.legend()
    # 7.4 添加标题和坐标轴标签
    plt.title("Underfitting Example: Linear Regression on Quadratic Data")
    plt.xlabel("Feature(x)")
    plt.ylabel("Label(y)")
    # 7.5 显示图形
    plt.show()


# Todo 5.定义函数，模拟L2正则化
def dm05_l2_regularization():
    # 1.准备数据
    # 1.1 random seed
    np.random.seed(666)

    # 1.2 随机生成x轴的100个数据，模拟特征
    x = np.random.uniform(
        -3, 3, size=100
    )  # parmeter: low, high, size，从-3到3之间的均匀分布内生成100个随机数

    # 1.3 根据x轴数据生成y轴数据，模拟标签
    # 假设函数为 y = 0.5 * x^2 + x + 2 + noise，其中noise为均值为0，标准差为1的正态分布噪声，生成100个噪声数据
    y = 0.5 * x ** 2 + x + 2 + np.random.normal(0, 1, size=100)

    # 1.4 查看x轴数据和y轴数据
    print(f"特征（x）:{x[:5]}")  # 查看 x 前 5 个随机数
    print(f"标签（y）:{y[:5]}")  # 查看 y 前 5 个随机数

    # 2. 数据预处理
    # 2.1  把x轴特征 转为多行一列的形式
    X = x.reshape(
        -1, 1
    )  # reshape(-1, 1) 1：指定每行有1个特征，-1：表示行数根据数据的总量自动计算总行数

    # 2.2 对特征进行多项式扩展，增加模型复杂度
    X3 = np.hstack(
        (X, X ** 2, X ** 3, X ** 4, X ** 5, X ** 6, X ** 7, X ** 8, X ** 9, X ** 10)
    )  # hstack()：按水平方向堆叠数组，增加多列特征去模拟过拟合

    # 3. 特征工程： 这里不用

    # 4. 模型训练
    # 4.1 创建L2正则化模型对象
    estimator = Ridge(alpha=10)  # alpha: 正则化强度参数，越大正则化越强，模型越简单，容易欠拟合；越小正则化越弱，模型越复杂，容易过拟合

    # 4.2 模型训练
    estimator.fit(X3, y)  # param1: 处理后的特征数据X, param2: 标签数据y

    # 5. 模型预测
    y_predict = estimator.predict(X3)  # param1: 处理后的特征数据X

    # 6. 模型评估
    print(f"MSE(均方误差): {mean_squared_error(y, y_predict)}")  # 均方误差
    print(f"MAE(平均绝对误差): {mean_absolute_error(y, y_predict)}")  # 平均绝对误差
    print(f"RMSE(均方根误差): {root_mean_squared_error(y, y_predict)}")  # 均方根误差

    # 7. 可视化
    # 7.1 绘制散点图，展示原始数据点
    # np.sort(x) 对x轴数据进行排序，返回排序后的索引
    # np.argsort(x) 对x轴数据进行排序，返回排序后的索引
    #   例如：排序前 x = [3, 1, 2] 对应index = [0,1,2]
    #        排序后 x = [1, 2, 3] 对应index = [1,2,0]

    plt.scatter(x, y, color="blue", label="Original Data Points")
    # 7.2 绘制拟合曲线，展示模型预测结果
    plt.plot(
        np.sort(x),
        y_predict[np.argsort(x)],
        color="red",
        label="Fitted Curve (Linear Regression)",
    )
    # 7.3 添加图例
    plt.legend()
    # 7.4 添加标题和坐标轴标签
    plt.title("Underfitting Example: Linear Regression on Quadratic Data")
    plt.xlabel("Feature(x)")
    plt.ylabel("Label(y)")
    # 7.5 显示图形
    plt.show()


if __name__ == "__main__":
    # 1.调用函数，模拟欠拟合
    dm01_unnder_fitting()

    # 2.调用函数，模拟正好拟合
    dm02_just_fitting()

    # 3.调用函数，模拟过拟合
    dm03_over_fitting()

    # 4.调用函数，模拟L1正则化
    dm04_l1_regularization()

    # 5.调用函数，模拟L2正则化
    dm05_l2_regularization()


