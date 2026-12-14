import torch
from torch import nn
import math
B=2
T=4#token数
d_model=16#模型维度
d_k=8#注意力头维度
x=torch.randn(B,T,d_model)
# W_q=nn.Linear(d_model,d_k)
# W_k=nn.Linear(d_model,d_k)
# W_v=nn.Linear(d_model,d_k)
# Q=W_q(x)
# K=W_k(x)
# V=W_v(x)
# scores= (Q@K.transpose(-2,-1))/math.sqrt(d_k)
#             #倒数第二维和倒数第一维交换，转置一下
# print("scores",scores.shape)
# mask=torch.triu(torch.ones(T,T,dtype=torch.bool),diagonal=1)
# scores=scores.masked_fill(mask,-float('inf'))
# attn_weights=torch.softmax(scores,dim=-1)
# # print(attn_weights[0],attn_weights.sum(dim=-1))
# out=attn_weights@V
# print(attn_weights,out.shape)
class SampleSelfAttention(nn.Module):
    def __init__ (self,d_model,d_k):
        super().__init__()
        self.W_q=nn.Linear(d_model,d_k)
        self.W_k=nn.Linear(d_model,d_k)
        self.W_v=nn.Linear(d_model,d_k)
        self.W_o=nn.Linear(d_k,d_model)
        self.d_model=d_model
        self.d_k=d_k
        # Q=W_q(x)
        # K=W_k(x)
        # V=W_v(x)
        # scores= (Q@K.transpose(-2,-1))/math.sqrt(d_k)        
    def forward(self,x):
        Q=self.W_q(x)
        K=self.W_k(x)
        V=self.W_v(x)
        scores= (Q@K.transpose(-2,-1))/math.sqrt(self.d_k)
        mask=torch.triu(torch.ones(x.shape[1],x.shape[1],dtype=torch.bool),diagonal=1)
        scores=scores.masked_fill(mask,-float('inf'))
        attn_weights=torch.softmax(scores,dim=-1)
        out=attn_weights@V
        final=self.W_o(out)+x
        return final
self_attention=SampleSelfAttention(d_model,d_k)
print(self_attention(x))