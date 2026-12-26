"""
案例:
    演示 学习率衰减优化方式 -> 即: 可以理解为 我们在手动调整 学习率.

背景:
    之前学的AdaGrad, RMSProp, Adam这些梯度下降优化方式, 都可以修改 学习率, 但是底层无法人为精准控制。
    例如: 多少轮更新一次, 制定轮更新一次等...
    针对于这种情况, PyTorch中加入了 学习率衰减优化方式, 可以人为的控制学习率的变化.

方式:
    1.等间隔学习率优化.
        间隔指定的轮数, 优化(更新)学习率.
        lr新 = lr旧 * gamma

    2. 指定间隔学习率优化.
        设置指定的轮数, 当达到指定的轮数后, 即可 自动优化 学习率
        lr新 = lr旧 * gamma

    3.指数学习率优化.
        lr新 = lr旧 * gamma^epoch

总结：
    1. 等间隔学习率衰减.
        固定步长衰减, 简单易实现.
        适用于: 大型数据集, 较为简单的任务.
        优点: 直观, 易于调试.
        缺点: 学习率变化较大, 可能跳过最优点.

    2. 指定间隔学习率衰减.
        灵活控制学习率变化, 可以根据具体情况进行调整.
        适用于: 需要精细控制学习率的场景.
        优点: 灵活性高, 可以根据需要调整.
        缺点: 需要手动设置衰减节点, 增加了复杂性.


    3. 指数间隔学习率衰减.
        平滑指数衰减, 历史平均考虑.  需要额外历史计算, 较复杂.
        适用于: 高精度训练, 避免过快收敛.
        优点: 平滑且考虑历史更新, 收敛稳定性较强.
        缺点: 超参数调节较为复杂, 可能需要更多的计算资源.


"""

# import modules
import torch
import torch.optim as optim
import matplotlib.pyplot as plt


# todo 1.定义函数, 演示: 等间隔学习率优化
def dm01():
    # 1. 定义变量，记录训练的总轮数，初始学习率，每轮的迭代器个数(即: 每轮训练多少批)
    epochs, lr, iteration = 200, 0.1, 10

    # 2. 定义变量，记录真实值
    y_true = torch.tensor([0], dtype=torch.float32)

    # 3. 定义变量，记录权重和特征
    x = torch.tensor([1.0], dtype=torch.float32)
    w = torch.tensor([1.0], dtype=torch.float32, requires_grad=True)

    # 4. 创建优化器对象，采用动量法
    optimizer = optim.SGD([w], lr=lr, momentum=0.9)

    # 5. 创建学习率衰减优化器对象
    # 思路1：等间隔学习率衰减优化对象。设置间隔50轮，更新学习率。
    # 参1: 优化器对象；参2:衰减的的轮数间隔；参3:衰减系数，即 lr_new = lr_old * gamma
    scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=50, gamma=0.5)

    # 6. 定义列表，分别记录训练的轮数和该轮的学习率
    epoch_list,lr_list = [],[]

    # 7. 具体的每轮训练过程
    # 7.1 逐轮训练
    for epoch in range(epochs):
        # 7.2 添加轮数以及本轮的学习率
        epoch_list.append(epoch)                # [0, 1, 2, ...50, 51...100, 101, ..150, 151,..199]
        lr_list.append(scheduler.get_last_lr()) # [0.1,0.1.....0.05.....0.025.......0.0125....]

        # 7.3 每轮的训练过程，即：每轮有10个迭代器，每个迭代器进行一次训练
        for i in range(iteration):
           # 7.3.1 计算预测值
            y_pred = w * x

            # 7.3.2 计算损失值
            loss = (y_pred - y_true) ** 2

            # 7.3.3 梯度清零
            optimizer.zero_grad()

            # 7.3.4 反向传播
            loss.backward()

            # 7.3.5 更新权重
            optimizer.step()

        # 7.4 每轮训练结束后，更新学习率
        scheduler.step()

    # 8. 打印下每轮的学习率
    print(f'epoch_list: {epoch_list}')
    print(f'lr_list: {lr_list}')

    # 9. 绘图 -> 绘制：训练的轮数以及每轮的学习率
    plt.plot(epoch_list, lr_list)
    plt.xlabel('Epoch')
    plt.ylabel('Learning Rate')
    plt.title('Learning Rate Decay')
    plt.legend(['Learning Rate'])
    plt.show()

# todo 2.定义函数, 演示: 指定间隔学习率优化.
def dm02():
    # 1. 定义变量，记录训练的总轮数，初始学习率，每轮的迭代器个数(即: 每轮训练多少批)
    epochs, lr, iteration = 200, 0.1, 10

    # 2. 定义变量，记录真实值
    y_true = torch.tensor([0], dtype=torch.float32)

    # 3. 定义变量，记录权重和特征
    x = torch.tensor([1.0], dtype=torch.float32)
    w = torch.tensor([1.0], dtype=torch.float32, requires_grad=True)

    # 4. 创建优化器对象，采用动量法
    optimizer = optim.SGD([w], lr=lr, momentum=0.9)

    # 5. 创建学习率衰减优化器对象
    # 思路2：指定间隔学习率衰减优化对象。设置第50、125、160轮，更新学习率。
    # 参1: 优化器对象；参2: 衰减的轮数节点；参3:衰减系数，即 lr_new = lr_old * gamma
    milestones = [50, 125, 160]
    scheduler = optim.lr_scheduler.MultiStepLR(optimizer, milestones=milestones, gamma=0.5)

    # 6. 定义列表，分别记录训练的轮数和该轮的学习率
    epoch_list,lr_list = [],[]

    # 7. 具体的每轮训练过程
    # 7.1 逐轮训练
    for epoch in range(epochs):
        # 7.2 添加轮数以及本轮的学习率
        epoch_list.append(epoch)                # [0, 1, 2, ...50, 51...100, 101, ..150, 151,..199]
        lr_list.append(scheduler.get_last_lr()) # [0.1,0.1.....0.05.....0.025.......0.0125....]

        # 7.3 每轮的训练过程，即：每轮有10个迭代器，每个迭代器进行一次训练
        for i in range(iteration):
           # 7.3.1 计算预测值
            y_pred = w * x

            # 7.3.2 计算损失值
            loss = (y_pred - y_true) ** 2

            # 7.3.3 梯度清零
            optimizer.zero_grad()

            # 7.3.4 反向传播
            loss.backward()

            # 7.3.5 更新权重
            optimizer.step()

        # 7.4 每轮训练结束后，更新学习率
        scheduler.step()

    # 8. 打印下每轮的学习率
    print(f'epoch_list: {epoch_list}')
    print(f'lr_list: {lr_list}')

    # 9. 绘图 -> 绘制：训练的轮数以及每轮的学习率
    plt.plot(epoch_list, lr_list)
    plt.xlabel('Epoch')
    plt.ylabel('Learning Rate')
    plt.title('Learning Rate Decay')
    plt.legend(['Learning Rate'])
    plt.show()

# todo 3.定义函数, 演示: 指数间隔学习率优化.
def dm03():
    # 1. 定义变量，记录训练的总轮数，初始学习率，每轮的迭代器个数(即: 每轮训练多少批)
    epochs, lr, iteration = 200, 0.1, 10

    # 2. 定义变量，记录真实值
    y_true = torch.tensor([0], dtype=torch.float32)

    # 3. 定义变量，记录权重和特征
    x = torch.tensor([1.0], dtype=torch.float32)
    w = torch.tensor([1.0], dtype=torch.float32, requires_grad=True)

    # 4. 创建优化器对象，采用动量法
    optimizer = optim.SGD([w], lr=lr, momentum=0.9)

    # 5. 创建学习率衰减优化器对象
    # 思路3：指数间隔学习率衰减优化对象。设置第50、125、160轮，更新学习率。
    # 参1: 优化器对象；参2: 衰减的轮数节点；参3:衰减系数，即 lr_new = lr_old * gamma^epoch
    scheduler = optim.lr_scheduler.ExponentialLR(optimizer, gamma=0.95)


    # 6. 定义列表，分别记录训练的轮数和该轮的学习率
    epoch_list,lr_list = [],[]

    # 7. 具体的每轮训练过程
    # 7.1 逐轮训练
    for epoch in range(epochs):
        # 7.2 添加轮数以及本轮的学习率
        epoch_list.append(epoch)                # [0, 1, 2, ...50, 51...100, 101, ..150, 151,..199]
        lr_list.append(scheduler.get_last_lr()) # [0.1,0.1.....0.05.....0.025.......0.0125....]

        # 7.3 每轮的训练过程，即：每轮有10个迭代器，每个迭代器进行一次训练
        for i in range(iteration):
           # 7.3.1 计算预测值
            y_pred = w * x

            # 7.3.2 计算损失值
            loss = (y_pred - y_true) ** 2

            # 7.3.3 梯度清零
            optimizer.zero_grad()

            # 7.3.4 反向传播
            loss.backward()

            # 7.3.5 更新权重
            optimizer.step()

        # 7.4 每轮训练结束后，更新学习率
        scheduler.step()

    # 8. 打印下每轮的学习率
    print(f'epoch_list: {epoch_list}')
    print(f'lr_list: {lr_list}')

    # 9. 绘图 -> 绘制：训练的轮数以及每轮的学习率
    plt.plot(epoch_list, lr_list)
    plt.xlabel('Epoch')
    plt.ylabel('Learning Rate')
    plt.title('Learning Rate Decay')
    plt.legend(['Learning Rate'])
    plt.show()




# todo 4. 测试代码
if __name__ == '__main__':
    # 1. 演示: 等间隔学习率衰减.
    # dm01()

    # 2. 演示: 指定间隔学习率衰减.
    # dm02()

    # 3. 演示: 指数间隔学习率衰减.
    dm03()