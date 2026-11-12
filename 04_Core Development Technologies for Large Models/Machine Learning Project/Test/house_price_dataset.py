# 1. 创建房价样本数据集
data = [
    {"area": 80, "bedrooms": 2, "price": 200},
    {"area": 100, "bedrooms": 3, "price": 260},
    {"area": 120, "bedrooms": 3, "price": 300},
    {"area": 150, "bedrooms": 4, "price": 380},
    {"area": 90, "bedrooms": 2, "price": 230}
]

# 2. 前 4 个样本作为训练集
train_data = data[:4]

# 3. 最后 1 个样本作为测试集
test_data = data[4:]

# 4. 提取训练集特征 X_train
train_features = [
    [sample["area"], sample["bedrooms"]]
    for sample in train_data # 列表推导式，提取每个样本的面积和卧室数量作为特征
]

# 5. 提取训练集标签 y_train
train_labels = [
    sample["price"]
    for sample in train_data # 列表推导式，提取每个样本的价格作为标签
]

# 6. 提取测试集特征 X_test
test_features = [
    [sample["area"], sample["bedrooms"]]
    for sample in test_data
]

# 7. 提取测试集标签 y_test
test_labels = [
    sample["price"]
    for sample in test_data
]

# 8. 打印结果
print("训练集特征：", train_features)
print("训练集标签：", train_labels)
print("测试集特征：", test_features)
print("测试集标签：", test_labels)