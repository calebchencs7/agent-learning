"""
案例:
    演示KMeans聚类算法 完成 客户分群案例.

细节:
    聚类算法只适用于 项目初期(有特征, 无标签), 随着聚类效果的显现,
    后续后慢慢的转成 有监督(的分类)操作.

关于聚类算法的评估指标:
    1. SSE(Sum of Squared Errors, 误差平方和)
        SSE是所有样本点到其所属簇中心的距离平方和, 大白话: 每个簇样本的误差平方和的总和.
        它衡量了簇内的紧凑程度, SSE越小表示数据点越接近簇中心, 聚类效果越好.
        可以结合肘部法寻找最合适的 K值.
    2. CH轮廓系数
        公式:
            簇间分散度 / 簇内紧凑度
        解释:
            簇间越分开越好(不同类别离得远远的),  簇内越紧密越好(同类别里的点挤在一起).
    3. SC轮廓系数(Silhouette Coefficient)
        它考虑了两个方面: 凝聚度, 分离度
            凝聚度: 样本和它同簇内其它样本有多接近(越近越好).
            分离度: 样本和其他簇的样本有多远(越远越好)
        结论: SC轮廓系数越接近1, 表明聚类效果越好.

总结:
    1. 无论是SSE, CH轮廓系数, SC轮廓系数都是从 K值, 簇内距离, 簇间距离角度分析的.
    2. SSE越小越好, CH越大越好, SC越接近1越好.
"""

import os
os.environ["OMP_NUM_THREADS"] = "1"     # 设置1个线程, 避免多线程冲突

# 导包
import matplotlib.pyplot as plt             # 绘图的
from sklearn.cluster import KMeans          # 聚类算法
from sklearn.metrics import calinski_harabasz_score, silhouette_score # 聚类算法评估指标, ch轮廓系数, sc轮廓系数
import pandas as pd
import numpy as np

from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "customers.csv"


# todo 1. 寻找最优的K值, 采用: SSE加肘部法, SC轮廓系数.
def dm01_elbow_method():
    # 1. 读取数据.
    data_df = pd.read_csv(DATA_FILE)
    # data_df.info()

    # 2. 获取特征, 即: 索引为3, 4的列
    x = data_df.iloc[:, [3, 4]]     # 获取特征, 即: 所有行的 索引为3,4的列
    # 获取到了'Annual Income (k$)', 'Spending Score (1-100)'这两个特征

    # print(f'x.values: {x.values}')
    sse = []    # 记录不同K值对应的SSE(指标)
    sc = []     # 记录不同K值对应的SC(指标)

    # 3. 循环计算K值
    for i in range(2, 11):
        # 4. 创建KMeans模型, 参1: K值, 参2: 迭代次数, 参3: 随机种子
        km = KMeans(n_clusters=i, max_iter=100, random_state=22)
        # 5. 模型训练, 预测.
        y_pred = km.fit_predict(x)
        # 6. 计算SSE, SSE越小越好, 并添加到列表中.
        sse.append(km.inertia_)
        # 7. 计算SC, SC越接近1越好, 并添加到列表中.
        sc.append(silhouette_score(x, y_pred))

    # 8. 画图, 显示K值和SSE
    # x轴: k值, y轴: 当前k值对应的SSE指标
    plt.plot(range(2, 11), sse)
    plt.grid()
    plt.title('K value and SSE')
    plt.show()

    # 9.画图, 显示K值和SC
    plt.plot(range(2, 11), sc)
    plt.grid()
    plt.title('K value and SC')
    plt.show()



# todo 2. KMeans算法完成 客户分群案例 完整代码.
def dm02_kmeans_customers():
    # 1. 获取数据.
    data_df = pd.read_csv(DATA_FILE)
    # 2. 获取特征, 即: 索引为3, 4的列
    x = data_df.iloc[:, [3, 4]] # 获取特征, 即: 所有行的 索引为3,4的列
    # print(f'x: {x}')    # 年收入 Annual Income (k$),   消费指数 Spending Score (1-100)
    # print(f'x.type: {type(x)}')

    # 3. 模型训练, 预测.
    km = KMeans(n_clusters=5,random_state=22)       # 簇心数=5, 是我们通过 SSE＋肘部法, 找到的.的.
    y_pred = km.fit_predict(x)
    print(f'预测值为: {y_pred}')
    # print(f'预测值类型: {type(y_pred)} ')

    # 4. 可视化.
    # 把 KMeans 分出来的 5 个客户群，用不同的散点画出来。
    print(x.values, type(x.values))       # ndarray对象.
    # 4.1 具体的绘制 5个簇 的数据点
    # x.values[y_pred == 0, 0]表示用 y_pred == 0 这个布尔数组筛选出第 0 类客户的行，再从这些行中取第 0 列。即横坐标
    # x.values[y_pred == 0, 1]表示用 y_pred == 0 这个布尔数组筛选出第 0 类客户的行，再从这些行中取第 1 列。即纵坐标
    plt.scatter(x.values[y_pred == 0, 0], x.values[y_pred == 0, 1], c='pink', label='Youth')
    plt.scatter(x.values[y_pred == 1, 0], x.values[y_pred == 1, 1], c='red', label='Normal')
    plt.scatter(x.values[y_pred == 2, 0], x.values[y_pred == 2, 1], c='blue', label='Standard')
    plt.scatter(x.values[y_pred == 3, 0], x.values[y_pred == 3, 1], c='green', label='Traditional')
    plt.scatter(x.values[y_pred == 4, 0], x.values[y_pred == 4, 1], c='orange', label='Low-Value')

    # 4.2 绘制每个簇的簇心(质心)
    print(f"簇心为: {km.cluster_centers_}")      # KMeasn模型训练完成后, 每个簇的质心坐标.
    # 参1: x轴值, 参2: y轴值, 参3: 散点的颜色. 参4: 散点的大小, 参5: 透明度.
    plt.scatter(km.cluster_centers_[:, 0], km.cluster_centers_[:, 1], c='blue', s=200, alpha=0.5)

    # 4.3 设置图例, 标题, 坐标轴标签, 并绘图.
    plt.legend()
    plt.title('Clusters of customers')
    plt.xlabel('Annual Income (k$)')
    plt.ylabel('Spending Score (1-100)')
    plt.show()

    # 5. 扩展: 解释 x.values[y_pred == 0, 0] 这个代码的意思.
    # 5.1 定义列表, 记录数据.
    list1 = [[15, 39], [15, 81], [16, 6], [16, 77], [17, 40]]
    # 5.2 把上述列表的数据 -> 转成 ndarray对象.
    arr1 = np.array(list1)
    print(arr1, type(arr1))     # 这里的arr1就等价于: x.values

    # print(arr1[[True, False, True, True, False]])
    # 5.3 获取指定的数据的 第1列, 模拟: 获取x轴值.

    print(arr1[[True, False, True, True, False], 0])
    # 5.4 获取指定的数据的 第2列, 模拟: 获取y轴值.
    print(arr1[[True, False, True, True, False], 1])


# todo 3.测试代码.
if __name__ == '__main__':
    # 1. 寻找最优的K值.
    dm01_elbow_method() # 结果显示K值为5时, SSE指标较小, SC指标较大, 所以K值=5是最优的.

    # 2. KMeans算法完成 客户分群案例 完整代码.
    dm02_kmeans_customers()