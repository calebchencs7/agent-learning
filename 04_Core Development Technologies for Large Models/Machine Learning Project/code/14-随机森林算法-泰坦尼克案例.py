"""
案例：
    演示集成学习：Bagging思想 随机森林代码

集成学习：
    概述：
        把多个弱学习器组成一个强学习器的过程-->集成学习

    分类：
        Bagging思想：
            1. 有放回的随机采样
            2. 平权投票
            3. 并行执行
            代表算法：随机森林

        Boosting思想：
            1. 每次训练都会使用全部样本->全集训练
            2. 加权投票-> 预测正确（权重降低），预测错误（权重增加）
            3. 串行执行
            代表：AdaBoost、GBDT

随机森林算法：
    1. 每个弱学习器都是CART树（必须是二叉树）
    2. 有放回的随机抽样，平权投票，并行执行
"""

# 导包
import pandas as pd  # 数据处理
from sklearn.model_selection import (
    GridSearchCV,
    train_test_split,
)  # 划分数据集, 网格搜索 + 交叉验证
from sklearn.preprocessing import StandardScaler  # 标准化
from sklearn.tree import DecisionTreeClassifier  # CART决策树分类器
from sklearn.ensemble import RandomForestClassifier  # 随机森林分类器
from sklearn.metrics import accuracy_score  # 准确率评估

# 1. 数据加载
data = pd.read_csv('../data/train.csv')
# 2. 数据预处理
# 2.1 抽取特征和标签
x = data[['Pclass', 'Sex', 'Age']].copy()  # 船舱等级、性别、年龄
y = data['Survived']
# 2.2 空值处理，用Age列的均值，填充Age列的空值
x['Age'] = x['Age'].fillna(x['Age'].mean())
# 2.3 对x进行独热编码，将 x 中的类别型数据转换成数值列
"""
例如，原来的数据中有 Sex（性别）列：
Age	Sex
20	male
30	female
25	male


转换后会变成：
Age	Sex_female	Sex_male
20	False	True
30	True	False
25	False	True
其中 True 表示属于该类别，False 表示不属于。已有的数值列，例如 Age，会保留。不同 pandas 版本中，新列也可能显示为 0 和 1。
最后，x = ... 把转换后的数据重新赋值给 x，后续模型使用的就是转换后的 x。
"""
x = pd.get_dummies(x)

# 2.4查看数据结果
# print(x.head())
# print(y.head())
"""
结果为：
   Pclass   Age  Sex_female  Sex_male
0       3  22.0       False      True
1       1  38.0        True     False
2       3  26.0        True     False
3       1  35.0        True     False
4       3  35.0       False      True
0    0
1    1
2    1
3    1
4    0
"""
# 2.5 划分数据集
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.25, random_state=1
)

# 3. 特征工程,此处不需要
# transfer = StandardScaler()  # 标准化
# x_train = transfer.fit_transform(x_train)
# x_test = transfer.transform(x_test)

# 4. 模型训练
# 场景1. 单一决策树
# 4.1 创建决策树对象，演示单一决策树效果
estimator1 = DecisionTreeClassifier()  # 创建决策树对象
# 4.2 模型训练
estimator1.fit(x_train, y_train)

# 4.3 模型预测
y_pred1 = estimator1.predict(x_test)
print('单一决策树预测结果：', y_pred1)

# 4.4 模型评估
print(
    '单一决策树准确率：', accuracy_score(y_test, y_pred1)
)  # 参数1 真实值， 参数2 预测值
# print('单一决策树准确率：', estimator1.score(x_test, y_test))
print('❤️' * 20)

# 场景2. 随机森林算法 -> 采用默认参数
# 4.1 创建随机森林对象，演示多个决策树（Bagging思想）效果
estimator2 = RandomForestClassifier()  # 创建随机森林对象
# 4.2 模型训练
estimator2.fit(x_train, y_train)

# 4.3 模型预测
y_pred2 = estimator2.predict(x_test)
print('随机森林预测结果：', y_pred2)

# 4.4 模型评估
print(
    '随机森林准确率：', accuracy_score(y_test, y_pred2)
)  # 参数1 真实值， 参数2 预测值
print('❤️' * 20)


# 场景3. 随机森林算法 -> 调参（网格搜索 + 交叉验证）
# 4.1 创建随机森林对象，演示多个决策树（Bagging思想）效果
estimator3 = RandomForestClassifier()  # 创建随机森林对象

# 4.2 参数准备
params = {
    'n_estimators': [30, 50, 90, 110, 130],  # 随机森林中决策树的数量
    'max_depth': [2, 3, 5, 7, 8],  # 决策树的最大深度
    'random_state': [3, 9, 1],
}

# 4.3 创建网格搜索对象 + 交叉验证，寻找最优超参数
gs = GridSearchCV(estimator3, param_grid=params, cv=2)  # cv=2表示2折交叉验证
"""
cv=2 表示使用 2 折交叉验证来评估一组模型参数。

它会把训练数据分成两份，然后进行两次训练和验证：
次数	用于训练	用于验证
第 1 次	第 1 份	第 2 份
第 2 次	第 2 份	第 1 份


最后，将两次验证的得分取平均，作为这组参数的评估结果。

结合你前面的网格搜索，n_estimators 和 max_depth 一共有 25 种组合。每种组合都要进行 2 次训练和验证，所以交叉验证阶段总共训练 25 × 2 = 50 次。
"""

# 4.3 模型训练
estimator3.fit(x_train, y_train)

# 4.3 模型预测
y_pred3 = estimator3.predict(x_test)
print('随机森林预测结果：', y_pred3)

# 4.4 模型评估
print(
    '随机森林准确率：', accuracy_score(y_test, y_pred3)
)  # 参数1 真实值， 参数2 预测值
print('❤️' * 20)


