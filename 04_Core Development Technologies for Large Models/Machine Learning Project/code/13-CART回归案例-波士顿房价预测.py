"""
案例:
    演示用 CART回归树 完成 波士顿房价预测案例.
"""

# 导包
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler        # 特征预处理 -> 标准化
from sklearn.model_selection import train_test_split    # 训练集和测试集的切分.
from sklearn.metrics import mean_squared_error, root_mean_squared_error, mean_absolute_error  # 评估指标: MSE,RMSE,MAE
from sklearn.tree import DecisionTreeRegressor   # 回归决策树对象

# 1.加载数据 -> 波士顿房价预测.
data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\\s+", skiprows=22, header=None)
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])  # hstack()函数: 水平拼接数组.
target = raw_df.values[1::2, 2]

# 2. 数据预处理.
x_train, x_test, y_train, y_test = train_test_split(data, target, test_size=0.2, random_state=30)

# 3. 特征工程.
transfer = StandardScaler()     # 标准化对象.
x_train = transfer.fit_transform(x_train)   # 训练集进行标准化处理.
x_test = transfer.transform(x_test)

# 4. 模型训练.
estimator = DecisionTreeRegressor()
estimator.fit(x_train, y_train)

# 5. 模型预测.
y_predict = estimator.predict(x_test)
print("预测值: \n", y_predict)

# 6. 模型评估.
print(f'MSE: {mean_squared_error(y_test, y_predict)}')          # MSE: 12.144803921568627
print(f'RMSE: {root_mean_squared_error(y_test, y_predict)}')    # RMSE: 3.484939586501985
print(f'MAE: {mean_absolute_error(y_test, y_predict)}')         # MAE: 2.7205882352941173