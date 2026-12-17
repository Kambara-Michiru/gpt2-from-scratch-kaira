"""2.10.2 重み共有：embed と unembed が本当に同じテンソルか、勾配はどう流れるかを見る。"""
import _common  # noqa: F401
import torch
import torch.nn.functional as F

from gpt2 import GPT

_common.header("06 重み共有")
torch.manual_seed(0)

V = 100
model = GPT(V, 32, 64, 4, 2, 256, 0.0)

print("embed.weight is unembed.weight :", model.embed.weight is model.unembed.weight)
print("形状（どちらも (vocab_size, embed_dim)）:", tuple(model.embed.weight.shape),
      tuple(model.unembed.weight.shape))
print("メモリ上の場所が同じ             :",
      model.embed.weight.data_ptr() == model.unembed.weight.data_ptr())

# 勾配は入力側と出力側の両方から足し合わされる
ids = torch.randint(0, V, (4, 32))
target = torch.randint(0, V, (4, 32))
loss = F.cross_entropy(model(ids).view(-1, V), target.view(-1))
loss.backward()
g = model.unembed.weight.grad
used = torch.zeros(V, dtype=torch.bool)
used[ids.unique()] = True
print(f"勾配のノルム（入力に出てきたトークンの行）: {g[used].norm().item():.4f}")
print(f"勾配のノルム（入力に出てこなかった行）    : {g[~used].norm().item():.4f}")
print("→ どの行も出力側（unembed）から勾配を受け取り、入力に出た行は埋め込み側の勾配も加わる")
