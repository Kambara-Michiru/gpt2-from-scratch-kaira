"""2.10.3 保存と読み込み：save → load_from で同じ出力に戻るかを確かめる。"""
import _common
import os

import torch

from gpt2 import GPT

_common.header("07 保存と読み込み")
torch.manual_seed(0)

model = GPT(1000, 256, 384, 6, 6, 1536, 0.1)
model.eval()

path = _common.out_path("gpt2_untrained.pt")
model.save(path)
print(f"保存しました: outputs/{os.path.basename(path)}（{os.path.getsize(path) / 1e6:.1f} MB）")

loaded = GPT.load_from(path, device="cpu")
loaded.eval()

ids = torch.randint(0, 1000, (2, 64))
with torch.no_grad():
    diff = (model(ids) - loaded(ids)).abs().max().item()
print(f"保存前後の出力の最大誤差: {diff:.1e}")
print("読み込んだモデルのハイパーパラメータ:",
      dict(vocab_size=loaded.vocab_size, max_context_len=loaded.max_context_len,
           embed_dim=loaded.embed_dim, n_head=loaded.n_head, n_layer=loaded.n_layer,
           ff_dim=loaded.ff_dim, dropout_rate=loaded.dropout_rate))
print("読み込み後も重み共有が保たれている:", loaded.embed.weight is loaded.unembed.weight)
