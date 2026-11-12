"""
案例:
    演示 交叉验证 和 网格搜索.
    交叉验证负责评价，网格搜索负责尝试参数组合.

交叉验证介绍:
    原理:
        把数据分成N份, 例如分成4份 -> 也叫: 4折交叉验证.
    具体的流程:
        第1次: 把第1份数据作为 验证集, 其它作为训练集, 训练模型, 获取: 准确率, 假设 -> 准确率1
        第2次: 把第2份数据作为 验证集, 其它作为训练集, 训练模型, 获取: 准确率, 假设 -> 准确率2
        第3次: 把第3份数据作为 验证集, 其它作为训练集, 训练模型, 获取: 准确率, 假设 -> 准确率3
        第4次: 把第4份数据作为 验证集, 其它作为训练集, 训练模型, 获取: 准确率, 假设 -> 准确率4
        然后计算上述的 4次准确率的 平均值, 作为: 模型最终的 准确率.
    假设: 第k=5的时候, 准确率最高.
        网格搜索对象(GridSearchCV)会用全部的训练集, 针对于K=5再次训练, 作为最终模型.

网格搜索:
    目的/作用:
        寻找最优超参组合.
    原理:
        接收超参可能出现的值, 然后针对于 超参的每个值进行 交叉验证, 获取到 最优超参组合.
    超参数解释:
        需要用户手动录入的数据, 不同的超参(组合), 可能会影响模型的最终评测结果.

大白话解释:
    网格搜索 + 交叉验证, 本质上指的是 GridSearchCV这个API, 他会帮我们寻找最优超参(供参考).
    最优超参仅供参考的原因是：在列出的参考参数中，这一组在当前数据和交叉验证方法下表现最好, 但不代表在其他数据集上也表现最好, 也不代表在其他交叉验证方法下也表现最好.
"""

# 导包
from sklearn.datasets import load_iris      # 加载(鸢尾花)数据集
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, GridSearchCV  # 数据集的分割, 网格搜索对象
from sklearn.neighbors import KNeighborsClassifier      # KNN算法 分类对象
from sklearn.preprocessing import StandardScaler        # 数据标准化
from sklearn.metrics import accuracy_score              # 分类模型评估指标: 准确率

# 1. 数据加载.
iris_data = load_iris()
# 2. 数据预处理 -> 把150条数据, 按照8:2的比例, 分割成训练集和测试集.
# 参1: 特征数据, 参2: 标签数据, 参3: 测试集所占比例, 参4: 随机种子.
x_train, x_test, y_train, y_test = train_test_split(iris_data.data, iris_data.target, test_size=0.2, random_state=30)

# 3. 特征工程 -> 其实不需要做,因为鸢尾花数据集的4个特征列, 差值不大, 为了让整个案例更完善, 我们加入特征工程处理.
# 3.1 创建标准化对象.
transfer = StandardScaler()
# 3.2 对 训练集的特征列 进行标准化处理.
x_train = transfer.fit_transform(x_train)   # 训练 + 转换
# 3.3 对 测试集的特征列 进行标准化处理.
x_test = transfer.transform(x_test)


# 4. 模型训练.
# 4.1 创建KNN分类对象.
estimator = KNeighborsClassifier()
# 4.2 定义字典, 记录: 超参可能出现的情况
param_dict = {'n_neighbors': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]}   # 超参: 邻居个数
# 4.3 创建GridSearchCV对象.
# 参1: 要计算最优超参的模型对象.  参2: 该模型超参可能出现的值, 参3: 交叉验证的次数(折数)
# 交叉验证（Cross validation） 网格搜索（Grid Search）
estimator = GridSearchCV(estimator, param_grid=param_dict, cv=4)
# 4.4 具体的模型训练动作.
estimator.fit(x_train, y_train)
# 4.5 打印最优的参数组合.
print(f'最优评分: {estimator.best_score_}')             # 0.95
print(f'最优参数组合: {estimator.best_params_}')         # {'n_neighbors': 4}
print(f'最优的模型对象: {estimator.best_estimator_}')    # KNeighborsClassifier(n_neighbors=4)


# 5. 模型预测.
# 网格搜索最后返回的estimator对象, 其实就是最优的模型对象, 可以直接使用
y_predict = estimator.predict(x_test)
print(f'预测结果: \n{y_predict}')       # [0 0 0 2 1 1 2 2 1 2 0 2 1 1 0 1 0 0 0 2 1 0 0 0 2 2 2 2 0 1]

# 6. 模型评估.
# 方式1: 直接评分, 基于: 测试集的特征 和 测试集的标签.
print(f'准确率: \n{estimator.score(x_test, y_test)}')      # 0.9666666666666667
# 方式2: 基于 测试集标签(真实值) 和 模型预测结果(预测值) 进行评分.
print(f'准确率: \n{accuracy_score(y_test, y_predict)}')    # 0.9666666666666667
