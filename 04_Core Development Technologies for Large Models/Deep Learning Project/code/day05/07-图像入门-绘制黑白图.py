"""
案例：演示CNN入门案例，绘制黑白图

回顾：计算机中图像的分类
     1. 二值图像：黑白图像，只有黑色和白色两种颜色
        1个通道（二维矩阵），像素值：0或者1
     2. 灰度图像：由不同深浅的灰色组成
        1个通道（二维矩阵），像素值：0到255
     3. 索引图像：由一个索引表来决定每个像素点的颜色
        1个通道（二维矩阵），像素值：0到255
        例如：像素数据：          调色板：
            [0, 1, 0]          0 -> 黑色 (0, 0, 0)
            [1, 2, 1]          1 -> 白色 (255, 255, 255)
                               2 -> 红色 (255, 0, 0)
       渲染后的结果是：
        黑 白 黑
        白 红 白

     4. RGB真彩色图：由红、绿、蓝三种基本颜色的不同强度组合而成
        3个通道（三维矩阵），每个通道的像素值：0到255

掌握的3个matplotlib绘制图像的函数：
    imread()        读取图片信息, 并将像素点封装成矩阵, 格式为: (H, W, C), 即: (高, 宽, 通道数)
    imsave()        保存图片
    imshow()        绘制图片
"""
# import modules
import numpy as np
import matplotlib.pyplot as plt


# todo 1. 绘制全黑,全白图片
def dm01():
    # todo 1.1 绘制全黑图片
    # 1. 绘制全黑图片
    # (200,200,3) 图像的宽高：200行，200列；通道数：3个通道。即(H,W,C)
    img1 = np.zeros(shape=(200,200,3))

    # 2. 打印全黑图像的数组内容
    print(f"img1 = {img1}")

    # 3. 打印全黑图像的数组形状
    print(f"img1.shape = {img1.shape}")

    # 4. 使用matplotlib绘制全黑图像
    plt.imshow(img1)

    # 5. 显示图像
    plt.show()

    # todo 1.2 绘制全白图片
    # 1. 绘制全白图片
    img2 = np.full(shape=(200,200,3), fill_value=255)

    # 2. 打印全白图像的数组内容
    print(f"img2 = {img2}")

    # 3. 打印全白图像的数组形状
    print(f"img2.shape = {img2.shape}")

    # 4. 使用matplotlib绘制全白图像
    plt.imshow(img2)

    # 5. 显示图像
    plt.show()

# todo 2. 加载图片
def dm02():
    # 1. 用matplotlib加载图片
    img = plt.imread("data/img.jpg")

    # 2. 打印图片的数组内容
    print(f"img = {img}")

    # 3. 打印图片的数组形状
    print(f"img.shape = {img.shape}") #(H,W,C)(高，宽，通道数)

    # 4. 使用matplotlib绘制图片.
    plt.imshow(img)

    # 5. 显示图像
    plt.show()

    # 6. 保存图片
    plt.imsave("data/img_copy.jpg", img)

# todo 测试代码
if __name__ == "__main__":
    # dm01()
    dm02()