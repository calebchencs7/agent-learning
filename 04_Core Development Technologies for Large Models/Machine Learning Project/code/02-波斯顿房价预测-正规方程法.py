"""
案例：
    演示正规方程法：线性回归对象完成波士顿房价预测
"""

# from sklearn.datasets import load_boston       # 从sklaern 1.2版本中已经移除了load_boston()函数，使用pandas读取数据集
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler  # 特征预处理--标准化
from sklearn.model_selection import train_test_split  # 数据集划分
from sklearn.linear_model import LinearRegression  # 线性回归模型 --正规方程法
from sklearn.linear_model import SGDRegressor  # 线性回归模型 --梯度下降法
from sklearn.metrics import (
    mean_squared_error,  # 均方误差
    mean_absolute_error,  # 平均绝对误差
    root_mean_squared_error,  # 均方根误差
)  # 模型评估指标

# 1.加载数据

data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\\s+", skiprows=22, header=None)
data = np.hstack(
    [raw_df.values[::2, :], raw_df.values[1::2, :2]]
)  # hstack()函数：水平拼接数组   13个特征列 ｜｜｜｜｜｜｜｜｜｜｜｜｜ 1个标签列｜
target = raw_df.values[1::2, 2]


# 查看波斯顿房价数据集的特征列名
print(
    "波士顿房价数据集的特征列名称：\n", raw_df.columns
)  # 波士顿房价数据集的特征列名： RangeIndex(start=0, stop=14, step=1)

# print("数据集的特征维度：", data.shape)  # 数据集的特征维度(506, 13)
# print(f"数据集的标签: {target.shape}")  # 数据集的标签维度 (506,)
# print(f"数据集的前5行特征：\n{data[:5, :]}")  # 数据集的前5行特征
# print(f"数据集的前5行标签：\n{target[:5]}")  # 数据集的前5行标签


# 2.数据预处理
x_train, x_test, y_train, y_test = train_test_split(
    data, target, test_size=0.2, random_state=22
)  # 数据集划分，训练集占80%，测试集占20% 随机种子22，如果种子相同，每次获得的数据划分结果大都是“固定”随机的

# print(
#     f"训练集特征维度：{x_train.shape}, 测试集特征维度：{x_test.shape}"
# )  # 训练集特征维度：(404, 13), 测试集特征维度：(102, 13)
# print(
#     f"训练集标签维度：{y_train.shape}, 测试集标签维度：{y_test.shape}"
# )  # 训练集标签维度：(404,), 测试集标签维度：(102,)


# 3.特征工程（特征提取、特征预处理、特征降维、特征选取、特征组合）
# 3.1 创建标准化对象
transfer = StandardScaler()  # 创建标准化对象

# 3.2 特征标准化处理(对训练集和测试集的特征数据进行标准化处理)
x_train = transfer.fit_transform(
    # fit_transform()方法：先拟合数据，再进行标准化处理
    x_train
)
x_test = transfer.transform(x_test)

# 4.模型构建
# 4.1 创建线性回归 正规方程 模型对象
estimator = LinearRegression(fit_intercept=True)  # 创建线性回归模型对象
# 4.2 模型训练
estimator.fit(x_train, y_train)  # 模型训练
# 4.3 打印模型参数
print(f"模型的权重参数：{estimator.coef_}")  # 模型的权重参数
print(f"模型的偏置参数：{estimator.intercept_}")  # 模型的偏置参数
# 5.模型预测
y_predict = estimator.predict(x_test)  # 模型预测
print(f"模型预测的结果：{y_predict}")  # 模型预测的前5个结果
# 6.模型评估
print(
    f"MAE平均绝对误差：{mean_absolute_error(y_test, y_predict)}"
)  # MAE平均绝对误差：3.4251818718533658
print(
    f"MSE均方误差：{mean_squared_error(y_test, y_predict)}"
)  # MSE均方误差：20.770684784270053
print(
    f"RMSE均方根误差：{np.sqrt(mean_squared_error(y_test, y_predict))}"
)  # RMSE均方根误差：4.557486674063902
