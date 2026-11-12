"""
案例:
    通过 KNN算法实现 鸢尾花的 分类操作.

回顾: 机器学习研发流程.
    1. 数据加载.
    2. 数据预处理.
    3. 特征工程.
    4. 模型训练.
    5. 模型评估.
    6. 模型预测.
"""

# 导包
from sklearn.datasets import load_iris      # 加载(鸢尾花)数据集
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split    # 数据集的分割
from sklearn.neighbors import KNeighborsClassifier      # KNN算法 分类对象
from sklearn.preprocessing import StandardScaler        # 数据标准化
from sklearn.metrics import accuracy_score, precision_score,recall_score,f1_score   # 分类模型评估指标: 准确率,精确率,召回率,f1值


# todo 1.定义函数, 加载鸢尾花数据集, 并查看数据集.
def dm01_load_iris():
    # 1. 加载鸢尾花数据集.
    iris_data = load_iris()

    # 2. 查看数据集.
    # print(f'数据集: {iris_data}')
    # print(f'数据集的类型: {type(iris_data)}')         # <class 'sklearn.utils._bunch.Bunch'>, 类似于: 字典
    # print(f'数据集中所有的键: {iris_data.keys()}')    # dict_keys(['data', 'target', 'frame', 'target_names', 'DESCR', 'feature_names', 'filename', 'data_module'])

    # 3. 查看数据集中具体的数据 -> 即: 我们做案例所需的数据.
    print(f'具体的特征: \n{iris_data.data[:5]}')       # 一共150条, 我们只看前5条
    print(f'具体的标签: \n{iris_data.target[:5]}')     # 一共150条, 我们只看前5条
    print(f'标签对应的名称: \n{iris_data.target_names}')   # 0 -> setosa(山鸢尾), 1 -> versicolor(变色鸢尾), 2 -> virginica(维吉尼亚鸢尾)
    print(f'特征对应的名称: \n{iris_data.feature_names}')  # ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']


# todo 2. 定义函数, 绘制数据集的散点图.
def dm02_show_iris():
    # 1. 加载数据集.
    iris_data = load_iris()
    # 2. 把鸢尾花数据集封装成DataFrame对象.
    iris_df = pd.DataFrame(iris_data.data, columns=iris_data.feature_names)
    # 3. 给df对象新增1列 -> 标签列.
    iris_df['label'] = iris_data.target
    # print(iris_df[:5])

    # 4. 通过 Seaborn 绘制散点图.
    # 参1: 数据集(鸢尾花的DataFrame对象),  参2: x轴(这里是花萼的长), 参3: y轴(这里是花萼的宽), 参4: 分组字段, 参5: 是否显示回归线(默认是True 显示)
    sns.lmplot(data=iris_df, x='sepal length (cm)', y='sepal width (cm)', hue='label', fit_reg=False)
    # 5. 设置标题, 并显示.
    plt.title('iris data')
    plt.tight_layout()      # 自动调整子图参数, 以使整个图像的边界与子图匹配.
    plt.show()


# todo 3. 定义函数, 实现鸢尾花: 完整的案例流程 -> 数据加载, 数据预处理, 特征工程, 模型训练, 模型评估, 模型预测.
def dm03_iris_evaluate_test():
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
    estimator = KNeighborsClassifier(n_neighbors=6)     # 最近的6个样本.
    # 4.2 模型训练.
    estimator.fit(x_train, y_train)

    # 5. 模型预测.
    # 场景1: 对刚才切分的 测试集(30条) 进行测试.
    y_predict = estimator.predict(x_test)
    print(f'预测结果: \n{y_predict}')       # [0 0 0 2 1 1 2 2 1 2 0 2 1 1 0 1 0 0 0 2 1 0 0 0 2 2 2 2 0 1]

    # 场景2: 对新的数据集(原数据集150条 之外的数据) 进行测试 -> 理解为: 验证集.
    # 5.1 自定义测试数据集.
    my_data = [[7.8, 2.1, 3.9, 1.6]]
    # 5.2 对新的数据集进行标准化处理.
    my_data = transfer.transform(my_data)
    # 5.3 模型预测.
    y_pre_new = estimator.predict(my_data)
    print(f'预测结果: \n{y_pre_new}')       # [1]

    # 5.4 扩展, 查看上述数据集, 每个分类的预测概率.
    y_pre_proba = estimator.predict_proba(my_data)
    print(f'(各分类的)预测概率: \n{y_pre_proba}')   # [[0, 0.66666667, 0.33333333]]

    # 6. 模型评估.
    # 方式1: 直接评分, 基于: 测试集的特征 和 测试集的标签.
    print(f'准确率: \n{estimator.score(x_test, y_test)}')      # 0.9666666666666667

    # 方式2: 基于 测试集标签(真实值) 和 模型预测结果(预测值) 进行评分.
    print(f'准确率: \n{accuracy_score(y_test, y_predict)}')    # 0.9666666666666667

    # 测试模型评估指标: 精确率,召回率,f1值
    # 参1: 真实值, 参2: 预测值, 参3: average表示 计算方式, 默认是macro(意思是 宏平均, 就是把所有分类都计算出来, 然后求平均).
    # binary：用于只有两个类别的情况，例如 0 和 1。默认把 1 当作正类，计算预测为 1 的样本中有多少确实是 1
    # macro：分别计算每个类别的精确率，然后对各类别的精确率取简单平均
    print(f'精确率: \n{precision_score(y_test, y_predict, average="macro")}')  # 0.9666666666666667
    print(f'召回率: \n{recall_score(y_test, y_predict, average="macro")}')     # 0.9629629629629629
    print(f'f1值: \n{f1_score(y_test, y_predict, average="macro")}')          # 0.9628482972136222

# todo 4. 测试代码
if __name__ == '__main__':
    # 1. 加载并查看数据集.
    # dm01_load_iris()

    # 2. 绘制数据集的散点图.
    # dm02_show_iris()

    # 3. 完整案例流程 -> 数据加载, 数据预处理, 特征工程, 模型训练, 模型评估, 模型预测.
    dm03_iris_evaluate_test()