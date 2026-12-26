"""
案例:
    演示 循环网络层(也叫: RNN层) 的用法.

RNN层解释:
    概述:
        它属于循环神经网络的 循环网络层
        目的是: 基于当前时刻的输入(x) 和 上一时刻的隐藏状态(ht-1)
        推测出: 当前时刻的输出(y) 和 当前时刻的隐藏状态(ht)

    API:
        1. 创建 循环网络层对象(即: RNN对象)
            rnn = nn.RNN(输入数据的维度, 隐藏层的维度, 隐藏层的层数 -> 默认是1)

        2. 通过 RNN处理数据.
            output, hn = rnn(x, h0)
"""

# import modules
import torch
import torch.nn as nn


# 在main函数中测试.
if __name__ == '__main__':
    # 1. 创建 循环网络层对象(即: RNN对象)
    # 输入数据的维度 = 128；隐藏层的维度 = 256；隐藏层的层数 = 1
    rnn = nn.RNN(input_size=128, hidden_size=256, num_layers=1)

    # 2. 定义变量,记录输入数据
    x = torch.randn(5, 32, 128)  # batch_size=5, seq_len=32, input_size=128

    # 3. 定义变量,记录隐藏状态
    h0 = torch.randn(1, 32, 256)

    # 4. 调用RNN层，获取：当前预测值和当前的隐藏状态h1
    output,h1 = rnn(x, h0)

    #5. 打印输出结果
    print(f'x(本次的输入): {x.shape}, {x}')                  # shape: [5, 32, 128]
    print(f'h0(上一时刻的隐藏状态): {h0.shape}, {h0}')         # shape: [1, 32, 256]

    print(f'h1(当前的隐藏状态): {h1.shape}, {h1}')            # shape: [1, 32, 256]
    print(f'output(本次的预测值): {output.shape}, {output}')  # shape: [5, 32, 256]

