"""
PyTorch框架
请使用PyTorch框架，构建一个基础的RNN模型，并用于一个简化的情感分类任务。
任务目标：
根据一个长度为5的整数序列（代表一句话中每个词的索引），判断其情感倾向是正面还是负面。假设词表大小为10（索引0-9），情感类别数为2（0代表负面，1代表正面）。
要求：
1.定义RNNModel类，该类继承自 nn.Module。
2.在init方法中，定义一个nn.Embedding层（embedding维度设为8），一个nn.RNN层（隐藏层维度设为16，层数为1，batch_first=True），以及一个将RNN最终隐藏状态映射到2个情感类别的nn.Linear层。
3.定义forward方法，接收输入x(形状为[batch_size, seq_len])，依次通过词嵌入层和RNN层。RNN层输出的output形状为[batch_size, seq_len, hidden_dim]，hn形状为[num_layers, batch_size, hidden_dim]。取最后一个时间步的隐藏状态hn[-1]作为序列的压缩表示。
4.将压缩后的表示通过nn.Linear层得到最终的分类logits。

采分点：

正确导入 torch 和 torch.nn 1 分；
定义继承 nn.Module 的 RNNModel 类 2 分；
在 init 中正确定义 nn.Embedding，词表大小为 10、嵌入维度为 8； 2 分
正确定义 nn.RNN，输入维度 8、隐藏维度 16、层数 1、batch_first=True； 3 分
正确定义 nn.Linear(16, 2) 分类层 2 分；
前向传播中正确依次调用嵌入层和 RNN 层 1 分；正确取 hn[-1] 作为序列表示 1 分；返回分类 logits ；1分
"""

# import modules
import torch
import torch.nn as nn

class RNNModel(nn.Module):
    def __init__(self):
        super(RNNModel, self).__init__()
        # 定义词嵌入层
        self.embedding = nn.Embedding(num_embeddings=10, embedding_dim=8)
        # 定义RNN层
        self.rnn = nn.RNN(input_size=8, hidden_size=16, num_layers=1, batch_first=True)
        # 定义分类层，将RNN的最终隐藏状态映射到2个情感类别
        self.fc = nn.Linear(16, 2)

    def forward(self, x):
        # 通过词嵌入层
        x = self.embedding(x)  # [batch_size, seq_len, embedding_dim]
        # 通过RNN层
        output, hn = self.rnn(x)  # output: [batch_size, seq_len, hidden_dim], hn: [num_layers, batch_size, hidden_dim]
        # 取最后一个时间步的隐藏状态作为序列表示
        seq_representation = hn[-1]  # [batch_size, hidden_dim]
        # 通过分类层得到最终的分类logits
        logits = self.fc(seq_representation)  # [batch_size, num_classes]
        return logits


if __name__ == '__main__':
    # 测试模型
    model = RNNModel()
    # 创建一个随机的输入序列，形状为[batch_size, seq_len]
    input_seq = torch.randint(0, 10, (4, 5))  # batch_size=4, seq_len=5
    # 前向传播
    output_logits = model(input_seq)
    print("Input sequence:\n", input_seq)
    print("Output logits:\n", output_logits)