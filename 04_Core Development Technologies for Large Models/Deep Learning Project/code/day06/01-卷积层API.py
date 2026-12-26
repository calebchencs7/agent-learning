"""
    演示 卷积神经网络之 卷积层介绍

卷积神经网络 介绍:
    全称叫: Convolutional neural network, 主要处理 图片, 视频, 音频等数据.
    组成:
        卷积层:    提取图片的局部特征.
        池化层:    降维 降低运算量.
        全连接层:  处理并输出结果.

卷积层:
    作用:
        提取图片的局部特征.
    名词解释:
        卷积计算: 从原始数据中 获取对应元素 和 卷积核(滤波器)做 点乘, 然后结果相加 -> 存储到 特征图中.
    细节:
        1. 1个卷积核 = 1个神经元 = 1张特征图.
        2. 特征图大小的计算方式:
            N = (W - F + 2P) / S    + 1

            N: 特征图大小.
            W: 原图大小
            F: 卷积核大小
            P: 填充
            S: 步长.
"""

# import modules
import torch
import torch.nn as nn
import matplotlib.pyplot as plt



# todo 1.定义函数, 完成图像加载, 可视化.
def dm01():
    # 1. 加载图片, 获取图片数据.
    img1 = plt.imread('./data/img.jpg')
    print(f'img1:{img1}') # HWC
    print(f'img1.shape:{img1.shape}') # img1.shape:(640, 640, 3)

    # 2. 将图片从 HWC 转换为 CHW，思路: 先将图片数据转换为 tensor, 然后使用 permute 函数进行维度变换.
    # img->tensor->permute->CHW
    img2 = torch.tensor(img1,dtype = torch.float32)
    img2 = torch.permute(img2, (2, 0, 1)) # CHW
    print(f'img2:{img2}') # CHW
    print(f'img2.shape:{img2.shape}') # img2.shape:(3, 640, 640)

    # 3. 给图像增加一个维度---> BCHW, 思路: 使用 unsqueeze 函数增加一个维度.
    # 一张图片，将其转为1张3通道640(H) * 640(W)的图片
    img3 = img2.unsqueeze(0) # 在0维度增加一个维度，变为BCHW
    print(f'img3:{img3}') # BCHW
    print(f'img3.shape:{img3.shape}') # img3.shape:(1, 3, 640, 640)

    # 4. 创建卷积层对象 -> 提取特征图.
    # 特征图大小计算公式: N = (W - F + 2P) / S    + 1
    # 参1: 输入图片的通道数, 参2: 输出图片的通道数(即: 特征图数量), 参3: 卷积核大小(如果一致, 可以简写为: 3), 参4: 步长, 参5: 填充.
    conv = nn.Conv2d(in_channels=3, out_channels=4, kernel_size=(3, 3), stride=2, padding=0)

    # 5. 具体的卷积计算, 获取特征图.
    conv_img = conv(img3)
    # print(f'conv_img.shape: {conv_img.shape}')          # (1, 4, 319, 319) -> (N, C, H, W)

    # 6. 获取特征图的数据, 并可视化.
    img4 = conv_img[0]
    # print(f'img4.shape: {img4.shape}')                  # ( 4, 319, 319) -> (C, H, W)

    # 7. 将特征图从 CHW -> HWC.
    img5 = img4.permute(1, 2, 0)
    # print(f'img5.shape: {img5.shape}')                    # (319, 319, 4)   -> (H, W, C)

    # 8. 获取第1个通道的特征图信息, 并转成numpy数组.
    feature1 = img5[:, :, 0].detach().numpy() # H,W,C ,C为4个通道，这里取第一个
    # feature1 = img5[:, :, 1].detach().numpy()
    # feature1 = img5[:, :, 2].detach().numpy()
    # feature1 = img5[:, :, 3].detach().numpy()

    # 9. 显示图片.
    plt.imshow(feature1)
    plt.show()


# todo n. 测试代码
if __name__ == '__main__':
    # 1. 测试：图像加载，可视化
    dm01()








