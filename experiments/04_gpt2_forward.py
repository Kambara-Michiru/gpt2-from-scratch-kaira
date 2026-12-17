"""2.10.4 動作確認（本書 ch02/10_gpt2.py の末尾と同じ）。"""
import _common  # noqa: F401
import math

import torch
import torch.nn.functional as F

from gpt2 import GPT

_common.header("04 GPT-2 の動作確認")
torch.manual_seed(0)

vocab_size = 1000
max_context_len = 256
embed_dim = 384
n_head = 6
n_layer = 6
ff_dim = 4 * embed_dim
dropout_rate = 0.1

# モデルを作成
model = GPT(vocab_size, max_context_len, embed_dim, n_head,
            n_layer, ff_dim, dropout_rate)

# 動作テスト
dummy_input = torch.randint(0, vocab_size, (1, max_context_len))
logits = model(dummy_input)
print(f"出力形状: {logits.shape}")

# 学習前の損失は「ランダムに当てる」水準 ln(V) に近いか
target = torch.randint(0, vocab_size, (1, max_context_len))
loss = F.cross_entropy(logits.view(-1, vocab_size), target.view(-1))
print(f"学習前の損失: {loss.item():.3f}（ln {vocab_size} = {math.log(vocab_size):.3f}）")
print(f"ロジットの標準偏差: {logits.std().item():.3f}（std=0.02 の初期化で小さく保たれている）")
