"""
案例:
    演示 分类算法的评估方式 -> 精确率, 召回率, F1值

混淆矩阵:
    概述:
        用来描述 真实值(样本中)中 正例, 反例 和 预测值的正例, 反例的关系的.
    名称解释:
        真正例(TP, True Positive):  样本值 => 正例, 预测值 => 正例
        伪正例(FP, False Positive): 样本值 => 假例, 预测值 => 正例

        伪反例(FN, False Negative): 样本值 => 正例, 预测值 => 假例
        真反例(TN, True Negative):  样本值 => 假例, 预测值 => 假例
    细节:
        TP + FP + FN + TN = 样本 总数

分类任务(常用的)评估指标介绍:
    方式1: 正确率(准确率, Accuracy)
        计算规则: 预测正确的样本数 / 样本总数, 即: (TP + TN) / (TP + FP + FN + TN)
    方式2: 精确率(Precision, 也叫: 查准率), 预测为正例的样本中, 真正例的占比.
        计算规则: TP / (TP + FP)
    方式3: 召回率(Recall, 也叫: 查全率), 真实值为正例的样本中, 真正例的占比.
        计算规则: TP / (TP + FN)
    方式4: F1-Score, 简称叫: F1值, 如果对精确率和召回率都有要求, 则可以直接计算F1值.
        计算规则: 2 * 精确率 * 召回率 / (精确率 + 召回率)
"""
from cProfile import label

# 导包
import pandas as pd
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score


# 1. 准备数据, 6个恶性肿瘤，4个良性肿瘤，即训练集的标签
y_train = ['恶性', '恶性', '恶性', '恶性', '恶性', '恶性', '良性', '良性', '良性', '良性']
# 2. 准备标签
label = ['恶性', '良性']
dataframe_label = ['恶性(正例)', '良性(反例)']
# 3. 准备预测值
# 模型A模型预测对了3个恶性肿瘤，4个良性肿瘤
y_predict_A = ['恶性', '恶性', '恶性', '良性', '良性', '良性', '良性', '良性', '良性', '良性']
# 模型B模型预测对了6个恶性肿瘤，1个良性肿瘤
y_predict_B = ['恶性', '恶性', '恶性', '恶性', '恶性', '恶性', '良性', '恶性', '恶性', '恶性']

# 4. 构建混淆矩阵
# 参1 样本的真实值, 参2 样本的预测值  参3:模型标签（正例、反例）
confusion_matrix_A= confusion_matrix(y_train, y_predict_A)
print(f'混淆矩阵A: \n{confusion_matrix_A}')

confusion_matrix_B= confusion_matrix(y_train, y_predict_B)
print(f'混淆矩阵B: \n{confusion_matrix_B}')


# 5. 把上述的混淆矩阵, 转成DataFrame对象, 然后打印.
df_A = pd.DataFrame(confusion_matrix_A, index=dataframe_label, columns=dataframe_label)
print(f'DataFrame对象A: \n{df_A}')

# 6. 基于模型B(的结果), 构建: 混淆矩阵
# 参1: 样本的真实值, 参2: 预测值, 参3: 模型标签(正例, 反例)
confusion_matrix_B = confusion_matrix(y_train, y_predict_B, labels=label)
print(f'混淆矩阵B: \n{confusion_matrix_B}')

# 7. 把上述的混淆矩阵, 转成DataFrame对象, 然后打印.
df_B = pd.DataFrame(confusion_matrix_B, index=dataframe_label, columns=dataframe_label)
print(f'DataFrame对象B: \n{df_B}')
print('♥️' * 10)


# 8. 分别计算 模型A 和 模型B的 精确率.
# 参1: 真实值,  参2: 预测值, 参3: 正例标签.
print(f'模型A的精确率: {precision_score(y_train, y_predict_A, pos_label="恶性")}') # pos_label 指定正例为谁
print(f'模型B的精确率: {precision_score(y_train, y_predict_B, pos_label="恶性")}')

# 9. 分别计算 模型A 和 模型B的 召回率.
print(f'模型A的召回率: {recall_score(y_train, y_predict_A, pos_label="恶性")}')
print(f'模型B的召回率: {recall_score(y_train, y_predict_B, pos_label="恶性")}')


# 10. 分别计算 模型A 和 模型B的 F1值.
print(f'模型A的F1值: {f1_score(y_train, y_predict_A, pos_label="恶性")}')
print(f'模型B的F1值: {f1_score(y_train, y_predict_B, pos_label="恶性")}')
