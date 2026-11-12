"""
案例:
    演示KMeans算法的 入门API使用.

需求:
    随机生成数据集(1000个点, x和y坐标), 通过KMeans算法分成指定个数的簇, 并绘制图形观察效果.
"""

import os
# OpenMP 是一个用于共享内存并行编程的API, 多用于: 科学计算和机器学习库.
os.environ['OMP_NUM_THREADS'] = '4'         # 必须写到导包前, 这样代码意思: 允许OpenMP使用最多4个线程进行并行计算.

# 导包
from sklearn.datasets import make_blobs                 # 生成数据集的
import matplotlib.pyplot as plt                         # 绘图
from sklearn.cluster import KMeans                      # KMeans算法, 聚类算法
from sklearn.metrics import calinski_harabasz_score     # CH轮廓系数


# 1. 准备数据集.
x, y = make_blobs(
    n_samples=1000,     # 样本数量, 默认是100
    n_features=2,       # 特征数量, 默认是2
    centers=[[-1, -1], [0, 0], [1, 1], [2, 2]], # 样本聚类中心(数量 或者是 坐标)
    cluster_std=[0.4, 0.2, 0.2, 0.2],           # 样本分布的密度(标准差)
    random_state=30                             # 随机数种子
)

# 扩展, 查看下数据分布.
# print(type(x), type(y))     # <class 'numpy.ndarray'> <class 'numpy.ndarray'>
# print(x.shape, y.shape)     # (1000, 2) (1000,)
# print(x[:5])
# print(y[:5])

# 2. 绘制散点图
plt.scatter(x[:, 0], x[:, 1])
plt.show()

# 3. 创建模型对象.
# 参1: 聚类数量(每次中心点都是随机的)
# 参2: 随机数种子, 种子一致, 聚类效果(中心点位置)一样.
estimator = KMeans(n_clusters=4, random_state=23)

# 4. 模型的训练和预测.
y_pred = estimator.fit_predict(x)

# 5. 可视化.
plt.scatter(x[:, 0], x[:, 1], c=y_pred)
plt.show()

# 6. 聚类效果评估.
# calinski_harabasz_score()函数意思是: 计算聚类效果, 值越大, 表明聚类效果越好.
# 公式介绍: 簇间分散度 / 簇内紧凑度
# 公式解释: 簇间越分开越好(不同类别离得远远的),簇内越紧密越好(同类别里的点挤在一起).
print(calinski_harabasz_score(x, y_pred))