"""
Linear Regressor:线性回归介绍
    线性回归模型假设因变量是自变量的线性组合，用线性公式来描述一个或多个自变量与一个因变量（标签）之间的关系。
    对其进行建模和预测
    线性回归广泛应用于预测、趋势分析和因果关系研究等领域。

    分类：
        一元线性回归
        多元线性回归
    公式：
        一元线性回归：y = wx + b,w:weights,b:bias
        多元线性回归：y = w1*x1 + w2*x2 + ... + wn*xn + b.  --> w^T * x + b

    误差：
        误差 = 预测值 - 实际值（有正有负）

    损失函数：
        Loss Function，也叫 Cost Function,成本函数，代价函数，目标函数
        用来描述每个样本点和预测值之间的差距，衡量模型预测的好坏，让损失函数最小也就是误差和最小是机器学习的目标。

        计算损失函数最小值方法：
            1.正规方程法（不重要）：一步到位计算出“最优”的w and b
            2.梯度下降法: 迭代求解，获取“最优”的w and b



        损失函数分类：
            最小二乘法  ：所有样本点的误差平方和
            MAE(Mean Absolute Error)平均绝对误差：所有样本点的误差绝对值和 / 样本点的个数
            MSE(Mean Square Error)均方误差：MSE = 所有样本点的误差平方和 / 样本点的个数
            RMSE(Root Mean Square Error)均方根误差：RMSE = sqrt(MSE) = sqrt(所有样本点的误差平方和 / 样本点的个数)

            细节：
                1. MAE对异常值不敏感，MSE对异常值敏感
                2. 一般RMSE > MAE
                3. 在实际应用中，选择哪种损失函数取决于具体的应用场景和数据特点。

    机器学习流程：
        1.加载数据
        2.数据预处理
        3.特征工程（特征提取、特征预处理、特征降维、特征选取、特征组合）
        4.模型构建
        5.模型预测
        6.模型评估




"""

# import packages
from sklearn.linear_model import LinearRegression

# 需求：利用Linear Regression Model 实现基于身高预测体重

# 1.准备数据
x_train = [[160], [166], [172], [174], [180]]  # 身高
y_train = [56.3, 60.6, 65.1, 68.5, 75]  # 体重


x_test = [[176]]


# 2.数据预处理


# 3.特征工程（特征提取、特征预处理、特征降维、特征选取、特征组合）


# 4.模型构建
# 4.1 创建线性回归模型对象
estimator = LinearRegression()  # 创建线性回归模型对象


# 4.2 模型训练:具体的训练动作
estimator.fit(x_train, y_train)  # 模型训练


# 4.3 模型的权重和偏置
print("模型的权重：", estimator.coef_)  # 模型的权重
print("模型的偏置：", estimator.intercept_)  # 模型的偏置

# 4.4 模型预测
y_predict = estimator.predict(x_test)  # 模型预测

# 5.模型评估
# 5.1 模型评估指标
# 5.1.1 模型的评分
score = estimator.score(x_train, y_train)  # 模型的评分
print("模型的评分：", score)  # 模型的评分

# 5.1.2 模型的预测值
print("模型的预测值：", y_predict)  # 模型的预测值
