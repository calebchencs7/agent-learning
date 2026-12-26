"""
已知一个RNN模型包含三个层，分别是词嵌入层，循环网络层，全连接层（各层的参数自行定义）
同时网络中对词嵌入层和循环网络层的输出结果进行了Dropout计算，请编程实现该网络结构。
"""

# import modules
import torch
import torch.nn as nn

class RNN(nn.Module):
    def __init__(self, vocab_size, embedding_dim, hidden_dim, output_dim, dropout_prob):
        # 初始化RNN模型
        super(RNN, self).__init__()

        # 词嵌入层
        self.embedding = nn.Embedding(vocab_size, embedding_dim)

        # 循环网络层
        self.rnn = nn.RNN(embedding_dim, hidden_dim, batch_first=True)

        # Dropout层
        self.dropout = nn.Dropout(dropout_prob)

        # 全连接层
        self.fc = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):
        # 词嵌入
        embedded = self.embedding(x)

        # Dropout应用于词嵌入层的输出
        embedded = self.dropout(embedded)

        # 循环网络层
        rnn_out, _ = self.rnn(embedded)

        # 取最后一个时间步的输出作为全连接层的输入
        final_output = rnn_out[:, -1, :]

        # 全连接层
        output = self.fc(final_output)

        return output

if __name__ == "__main__":
    # 定义模型参数
    vocab_size = 10000  # 词汇表大小
    embedding_dim = 300  # 词嵌入维度
    hidden_dim = 128     # 隐藏层维度
    output_dim = 2       # 输出维度（例如二分类）
    dropout_prob = 0.5   # Dropout概率

    # 创建RNN模型实例
    model = RNN(vocab_size, embedding_dim, hidden_dim, output_dim, dropout_prob)

    # 打印模型结构
    print(model)