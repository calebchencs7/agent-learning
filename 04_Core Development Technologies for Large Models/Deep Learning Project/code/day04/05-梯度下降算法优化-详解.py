"""
案例:
    演示 梯度下降算法优化 详解.

回顾: 以前的梯度下降公式(参数更新公式):
    W新 = W旧 - 学习率 * 梯度              # 这里的梯度指的是: 本次梯度
    W新 = W旧 - lr * Gt

结合 指数移动加权平均 和 参数更新公式, 有了4种解决方案:
    动量法(Momentum):      只从 梯度的方向优化, 给1个动量因子(就是β).
        公式:
            St = β * St-1 + (1 - β) * Gt        本次的加权历史平均梯度 = β * 上次的加权历史平均梯度 + (1 - β) * 本次的梯度
            W新 = W旧 - lr * St                  就是把之前的 Gt(本次梯度) 换成 St(本次的 加权历史平均梯度)

    AdaGrad:        只从 学习率角度 优化, AdaGrad的学习率总体会逐渐减小.
        公式:
            小常数σ:       默认是1e-10, 作用是: 防止分母变为0
            累计平方梯度:   St = St-1 + Gt²
            优化后的学习率: lr新 = lr旧 / (√St + σ)
            最终:
                W新 = W旧 - lr新 * Gt
        问题:
            后期学习率缓慢, 易陷入局部最优, 部分参数更新激进, 可能还存在学习率过早, 过量的降低.

    RMSProp:      只从 学习率角度 优化, RMSProp的学习率会逐渐减小. 可以理解为: RMS Prop是针对于AdaGrad的优化版.
        公式:
            小常数σ:              默认是1e-10, 作用是: 防止分母变为0
            指数加权累计平方梯度:   St = β * St-1 + (1 - β) * Gt²
            优化后的学习率:        lr新 = lr旧 / (√St + σ)
            最终:
                                W新 = W旧 - lr新 * Gt
        解释:
            RMS Propagation 通过引入衰减系数β, 控制历史梯度 对 历史梯度信息获取的多少.

    Adam: 自适应矩估计        从学习率 和 梯度两个角度优化.
        即: 修正梯度 和 学习率, 即: Adam = 动量法 + RMSProp

        公式:
            一阶矩估计(平均值): m_t = β1 * m_t-1 + (1 - β1) * Gt
            二阶矩估计(梯度的方差): s_t = β2 * s_t-1 + (1 - β2) * Gt²
            偏差矫正后的估计:
                m_t^ = m_t / (1 - β1^t)
                s_t^ = s_t / (1 - β2^t)

            更新后的学习率:
                lr新 = lr旧 / (√s_t^ + σ)

            W新 = W旧 - lr新 * m_t^
        解释:
            需要传入2个β
            β1 -> 更新梯度
            β2 -> 更新累计平方梯度 -> 更新学习率.

总结:  如何选择梯度下降优化方法
    简单任务和较小的模型：     SGD 或 Momentum
    复杂任务或有大量数据：     Adam 是最常用的选择，因其在大部分任务上都表现优秀
    需要处理稀疏数据或文本数据：Adagrad 或 RMSProp
"""

# import modules
import torch
import torch.nn as nn
import torch.optim as optim


# todo 1.定义函数, 演示: 梯度下降优化算法 -> 动量法(Momentum)
def dm01_momentum():
    # 1. 准备初始化的 权重系数.
    # 参1: 权重系数(理解为: w旧), 参2: 开启自动微分(自动求导), 参3: 数据类型.
    w = torch.tensor([1.0], requires_grad=True, dtype=torch.float32)

    # 2. 定义损失函数.
    criterion = ((w ** 2) / 2.0).sum()       # 1/2 w^2 , 对w求导,结果是: loss' = w

    # 3. 定义优化器.
    # 参1: 要被优化的权重系数(理解为: w旧,可以是具体参数或者是参数矩阵), 参2: 学习率, 参3: 动量因子(就是 β)
    optimizer = optim.SGD(params=[w], lr=0.01, momentum=0.9)

    # 4. 第1次优化.
    # 4.1 清空梯度.
    optimizer.zero_grad()
    # 4.2 反向传播(计算梯度)
    criterion.backward()
    # 4.3 参数更新.
    optimizer.step()        # 底层就是: W新 = W旧 - 学习率 * St
    print(f'第一次优化: 加权历史平均梯度 w.grad: {w.grad}, \n更新后的权重w: {w}')


    # 5. 第2次优化.
    # 细节: 重新计算损失.
    criterion = ((w ** 2) / 2.0).sum()
    # 5.1 清空梯度.
    optimizer.zero_grad()
    # 5.2 反向传播(计算梯度)
    criterion.backward()
    # 5.3 参数更新.
    optimizer.step()        # 底层就是: W新 = W旧 - 学习率 * St
    print(f'第二次优化: 加权历史平均梯度 w.grad: {w.grad}, \n更新后的权重w: {w}')

    # 6. 第3次优化.
    # 细节: 重新计算损失.
    criterion = ((w ** 2) / 2.0).sum()
    # 6.1 清空梯度.
    optimizer.zero_grad()
    # 6.2 反向传播(计算梯度)
    criterion.backward()
    # 6.3 参数更新.
    optimizer.step()        # 底层就是: W新 = W旧 - 学习率 * St
    print(f'第三次优化: 加权历史平均梯度 w.grad: {w.grad}, \n更新后的权重w: {w}')


# # todo 2. 定义函数, 演示: 梯度下降优化算法 -> 自适应梯度下降(AdaGrad) Adaptive Gradient algorithm
def dm02_adagrad():
    # 1. 准备初始化的 权重系数.
    # 参1: 权重系数(理解为: w旧), 参2: 开启自动微分(自动求导), 参3: 数据类型.
    w = torch.tensor([1.0], requires_grad=True, dtype=torch.float32)

    # 2. 定义损失函数.
    criterion = ((w ** 2) / 2.0).sum()  # 1/2 w^2 , 对w求导,结果是: loss' = w

    # 3. 定义优化器.
    # 参1: 要被优化的权重系数(理解为: w旧,可以是具体参数或者是参数矩阵), 参2: 学习率, 参3: 动量因子(就是 β)
    optimizer = optim.Adagrad(params=[w], lr=0.01)

    # 4. 第1次优化.
    # 4.1 清空梯度.
    optimizer.zero_grad()
    # 4.2 反向传播(计算梯度)
    criterion.backward()
    # 4.3 参数更新.
    optimizer.step()  # 底层就是: W新 = W旧 - 学习率 * Gt
    print(f'第一次优化: 加权历史平均梯度 w.grad: {w.grad}, \n更新后的权重w: {w}')

    # 5. 第2次优化.
    # 细节: 重新计算损失.
    criterion = ((w ** 2) / 2.0).sum()
    # 5.1 清空梯度.
    optimizer.zero_grad()
    # 5.2 反向传播(计算梯度)
    criterion.backward()
    # 5.3 参数更新.
    optimizer.step()  # 底层就是: W新 = W旧 - 学习率 * Gt
    print(f'第二次优化: 加权历史平均梯度 w.grad: {w.grad}, \n更新后的权重w: {w}')

    # 6. 第3次优化.
    # 细节: 重新计算损失.
    criterion = ((w ** 2) / 2.0).sum()
    # 6.1 清空梯度.
    optimizer.zero_grad()
    # 6.2 反向传播(计算梯度)
    criterion.backward()
    # 6.3 参数更新.
    optimizer.step()  # 底层就是: W新 = W旧 - 学习率 * St
    print(f'第三次优化: 加权历史平均梯度 w.grad: {w.grad}, \n更新后的权重w: {w}')

# # todo 3. 定义函数, 演示: 梯度下降优化算法 -> 自适应梯度下降(RMSProp)
def dm03_rmsprop():
    # 1. 准备初始化的 权重系数.
    # 参1: 权重系数(理解为: w旧), 参2: 开启自动微分(自动求导), 参3: 数据类型.
    w = torch.tensor([1.0], requires_grad=True, dtype=torch.float32)

    # 2. 定义损失函数.
    criterion = ((w ** 2) / 2.0).sum()  # 1/2 w^2 , 对w求导,结果是: loss' = w

    # 3. 定义优化器.
    # 参1: 要被优化的权重系数(理解为: w旧,可以是具体参数或者是参数矩阵), 参2: 学习率, 参3: 动量因子(就是 β)
    optimizer = optim.RMSprop(params=[w], lr=0.01,alpha=0.9)

    # 4. 第1次优化.
    # 4.1 清空梯度.
    optimizer.zero_grad()
    # 4.2 反向传播(计算梯度)
    criterion.backward()
    # 4.3 参数更新.
    optimizer.step()  # 底层就是: W新 = W旧 - 学习率 * Gt
    print(f'第一次优化: 加权历史平均梯度 w.grad: {w.grad}, \n更新后的权重w: {w}')

    # 5. 第2次优化.
    # 细节: 重新计算损失.
    criterion = ((w ** 2) / 2.0).sum()
    # 5.1 清空梯度.
    optimizer.zero_grad()
    # 5.2 反向传播(计算梯度)
    criterion.backward()
    # 5.3 参数更新.
    optimizer.step()  # 底层就是: W新 = W旧 - 学习率 * Gt
    print(f'第二次优化: 加权历史平均梯度 w.grad: {w.grad}, \n更新后的权重w: {w}')

    # 6. 第3次优化.
    # 细节: 重新计算损失.
    criterion = ((w ** 2) / 2.0).sum()
    # 6.1 清空梯度.
    optimizer.zero_grad()
    # 6.2 反向传播(计算梯度)
    criterion.backward()
    # 6.3 参数更新.
    optimizer.step()  # 底层就是: W新 = W旧 - 学习率 * St
    print(f'第三次优化: 加权历史平均梯度 w.grad: {w.grad}, \n更新后的权重w: {w}')


# # todo 4. 定义函数, 演示: 梯度下降优化算法 -> 自适应矩估计(Adam)
def dm04_adam():
    # 1. 准备初始化的 权重系数.
    # 参1: 权重系数(理解为: w旧), 参2: 开启自动微分(自动求导), 参3: 数据类型.
    w = torch.tensor([1.0], requires_grad=True, dtype=torch.float32)

    # 2. 定义损失函数.
    criterion = ((w ** 2) / 2.0).sum()  # 对w求导,结果是: loss' = w

    # 3. 定义优化器.
    # 参1: 要被优化的权重系数(理解为: w旧), 参2: 学习率, 参3: (β1, β2)
    optimizer = optim.Adam(params=[w], lr=0.01, betas=(0.9, 0.999))

    # 4. 第1次优化.
    # 4.1 清空梯度.
    optimizer.zero_grad()
    # 4.2 反向传播(计算梯度)
    criterion.backward()
    # 4.3 参数更新.
    optimizer.step()  # 底层就是: W新 = W旧 - 新学习率 * 新的梯度
    print(f'第一次优化: (加权历史平均梯度)w.grad: {w.grad}, (更新后的权重)w: {w}')

    # 5. 第2次优化.
    # 细节: 从新计算损失.
    criterion = ((w ** 2) / 2.0).sum()
    # 5.1 清空梯度.
    optimizer.zero_grad()
    # 5.2 反向传播(计算梯度)
    criterion.backward()
    # 5.3 参数更新.
    optimizer.step()  # 底层就是: W新 = W旧 - 新学习率 * 新的梯度
    print(f'第二次优化: (加权历史平均梯度)w.grad: {w.grad}, (更新后的权重)w: {w}')

    # 6. 第3次优化.
    # 细节: 从新计算损失.
    criterion = ((w ** 2) / 2.0).sum()
    # 6.1 清空梯度.
    optimizer.zero_grad()
    # 6.2 反向传播(计算梯度)
    criterion.backward()
    # 6.3 参数更新.
    optimizer.step()  # 底层就是: W新 = W旧 - 新学习率 * 新的梯度
    print(f'第三次优化: (加权历史平均梯度)w.grad: {w.grad}, (更新后的权重)w: {w}')


# # todo 5.测试代码
if __name__ == '__main__':
     # 1. 测试 动量法(Momentum)
     # dm01_momentum()

     # 2. 测试 自适应梯度下降(AdaGrad)
     # dm02_adagrad()

     # 3. 测试 自适应梯度下降(RMSProp)
     # dm03_rmsprop()

     # 4. 测试 自适应矩估计(Adam)
     dm04_adam()





