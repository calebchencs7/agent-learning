"""
案例:
    演示SSE 和 肘部法方式, 帮助我们寻找最优的 质心个数.

SSE总结:
    公式:
        每个簇内 样本误差平方和 的总和.
    结论:
        SSE越小, 说明聚类效果越好.
        一般SSE 可以结合 肘部法(下降陡然变缓的地方) 选取最优的 质心数.
"""

import os
os.environ["OMP_NUM_THREADS"] = "4"     # 允许OpenMP使用最多4个线程进行并行预算.

# 导包
from sklearn.datasets import make_blobs     # 生成数据的
import matplotlib.pyplot as plt             # 绘图的
from sklearn.cluster import KMeans          # 聚类算法
from sklearn.metrics import calinski_harabasz_score # 聚类算法评估指标, ch轮廓系数.


# 1. 定义sse列表, 记录: 聚类效果评估的指标: SSE(Sum Of Squared Errors)
sse_list = []

# 2. 生成数据集.
x, y = make_blobs(n_samples=1000, n_features=2, centers=[[-1, -1], [0, 0], [1, 1], [2, 2]],cluster_std=[0.4, 0.2, 0.2, 0.2], random_state=23)

# 3. 遍历不同聚类质心数量, 获取SSE值.
for clu_num in range(1, 100):
    # 3.1 创建KMeans模型.
    # 参1: 聚类质心数量.       参2: 最大迭代次数.   参3: 随机种子.
    my_kmeans = KMeans(n_clusters=clu_num, max_iter=100, random_state=23)
    # 3.2 训练模型
    my_kmeans.fit(x)
    # 3.3 获取SSE值, 添加到列表中
    sse_list.append(my_kmeans.inertia_)     # [2678.359076051349, 646.7015962486571, 378.5538346239699...]

# 4. 绘制图像.
# 4.1 创建图像, 参1: 固定像素, 参2: dpi
plt.figure(figsize=(18, 8), dpi=100)
# 4.2 设置x轴的刻度, x轴标签, y轴标签.
plt.xticks(range(0, 100, 3))
plt.xlabel('n_clusters')
plt.ylabel('SSE Value')
# 4.3 设置图像的网格线.
plt.grid()
# 4.4 设置标题.
plt.title('SSE')
# 4.5 绘制图像, 参1: x轴的值, 参2: y轴的值.  参3: 折线图类型.
plt.plot(range(1, 100), sse_list, '-.')
plt.show()