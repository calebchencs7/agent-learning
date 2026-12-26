"""
案例:
    演示词嵌入层API的应用.

回顾: RNN
    全称叫: Recurrent neural network, 循环神经网络, 包含: 词嵌入层 + 循环层 + 全连接层(输出层)
其中:
    词嵌入层: 把词转成词向量矩阵, 即: word_to_vector(word_2_vector, word_vec, word2vec)
思路:
    语料(句子,文本) -> 切词,去重, 得到: 词汇表 -> 词向量矩阵.
"""

# import modules
import torch
import torch.nn as nn
import jieba        # jieba分词器, 你需要安装一下,即: pip install jieba


# 1. 创建文本(语料)
text = "北京冬奥的进度条已经过半，不少外国运动员在完成自己的比赛后踏上归途。"

# 2. 使用jieba进行分词, 得到: 词汇表.
words = jieba.lcut(text) # list cut 切完放到列表里面
print(f'words: {words}')    # ['北京', '冬奥', '的', '进度条', '已经', '过半', '，', '不少', '外国', '运动员', '在', '完成', '自己', '的', '比赛', '后', '踏上', '归途', '。']

# 3. 去重, 得到: 词汇表.
vocab = list(set(words))


# 4. 创建词嵌入层
# 词嵌入层的参数:
# parm1: num_embeddings: 词汇表的大小, 即: len(vocab);
# param2:embedding_dim: 词向量的维度, 即: 词向量的长度, 也就是词向量的维度.
embed = nn.Embedding(num_embeddings=len(vocab), embedding_dim=4)
# 获取每个词的索引, 即: 词在词汇表中的位置.
print(enumerate(vocab))
for i,word in enumerate(vocab):
    # i为词对应的下表索引
    # word是词本身
    print(f'{i}->{word}')

    # 5. 将词索引转为词向量
    word_vector = embed(torch.tensor([i])) # 将词索引转为词向量

    # 6. 打印词向量
    print(f'{word}的词向量为: {word_vector}')






