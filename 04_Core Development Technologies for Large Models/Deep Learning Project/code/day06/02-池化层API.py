"""
案例：
    演示池化层API

涉及到的池化层API：
    最大池化：torch.nn.MaxPool2d(kernel_size=2, stride=2,padding=1)
    
    MaxPool2d needs to know where the channel dimension is.
    It accepts either a 3D tensor shaped [channels, height, width]
    or a 4D tensor shaped [batch, channels, height, width].
    
    平均池化：torch.nn.AvgPool2d(kernel_size=2, stride=2,padding=1)

    参数说明：
        kernel_size：池化核的大小
        stride：步长
        padding：四周加入padding的大小，默认填充0

"""


# import modules
import torch
import torch.nn as nn

# todo 1. 定义函数，实现单通道卷积层的池化操作
def dm01():
    # 定义变量，模拟卷积层处理后的数据数据
    input = torch.tensor([[0,1,2],[3,4,5],[6,7,8]])
    print(f'input data\n{input}')
    print(f'input.shape = {input.shape}\n')

    # 场景1. 最大池化
    print('MaxPool2d')
    # 1.1 定义池化层对象 -> 最大池化对象
    maxpool = nn.MaxPool2d(kernel_size=(2,2), stride=1, padding=0)
    # 1.2 调用池化层对象，进行池化操作
    output = maxpool(input.unsqueeze(0))
    print(f'output data\n{output}')
    print(f'output.shape = {output.shape}')
    print('=' * 40)

    # 场景2. 平均池化
    print('AvgPool2d')
    # 2.1 定义池化层对象 -> 平均池化对象
    avgpool = nn.AvgPool2d(kernel_size=(2,2), stride=1, padding=0)
    # 3. 调用池化层对象，进行池化操作
    output = avgpool(input.unsqueeze(0))
    print(f'output data\n{output}')
    print(f'output.shape = {output.shape}')
    print('=' * 40)

# todo 2. 定义函数，实现多通道卷积层的池化操作
def dm02():
    # 定义变量，模拟卷积层处理后的数据数据
    input = torch.tensor([
        [
            [0, 1, 2], [3, 4, 5], [6, 7, 8]
        ],
        [
            [10, 20, 30],[40, 50, 60],[70, 80, 90]
        ],
        [
            [11,22,33],[44,55,66],[77,88,99]
        ]
    ])
    print(f'input data\n{input}')
    print(f'input.shape = {input.shape}\n')

    # 场景1. 最大池化
    print('MaxPool2d')
    # 1.1 定义池化层对象 -> 最大池化对象
    maxpool = nn.MaxPool2d(kernel_size=(2, 2), stride=1, padding=0)
    # 1.2 调用池化层对象，进行池化操作
    output = maxpool(input)
    print(f'output data\n{output}')
    print(f'output.shape = {output.shape}')
    print('=' * 40)

    # 场景2. 平均池化
    print('AvgPool2d')
    # 2.1 定义池化层对象 -> 平均池化对象
    avgpool = nn.AvgPool2d(kernel_size=(2, 2), stride=1, padding=0)
    # 3. 调用池化层对象，进行池化操作
    output = avgpool(input)
    print(f'output data\n{output}')
    print(f'output.shape = {output.shape}')
    print('=' * 40)

# todo 2. 测试代码
if __name__ == '__main__':
    # dm01()
    dm02()