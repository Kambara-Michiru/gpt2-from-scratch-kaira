"""2.9.4 Transformer ブロック：形が変わらないこと、未来のトークンを見ないこと（Causal）を確かめる。"""
import _common  # noqa: F401
import torch

from gpt2 import Block

_common.header("03 Transformer ブロック")
torch.manual_seed(0)

embed_dim, n_head = 384, 6
block = Block(embed_dim, n_head)
block.eval()  # Dropout を止めて結果を決定的にする

print("head_dim =", block.attn.head_dim, f"（{embed_dim} // {n_head}）")

x = torch.randn(2, 16, embed_dim)
y = block(x)
print("入力形状 → 出力形状:", tuple(x.shape), "→", tuple(y.shape))

# 未来のトークンを書き換えても、それより前の位置の出力は変わらない
x2 = x.clone()
x2[:, 10:, :] = torch.randn(2, 6, embed_dim)
y2 = block(x2)
print(f"位置 0–9 の出力の差（10 以降だけ変更）: {(y[:, :10] - y2[:, :10]).abs().max().item():.2e}")
print(f"位置 10–15 の出力の差                : {(y[:, 10:] - y2[:, 10:]).abs().max().item():.2e}")

# ヘッド数を変えても Attention のパラメータ数は同じ
for h in (1, 2, 6, 12):
    b = Block(embed_dim, h)
    n = sum(p.numel() for p in b.attn.parameters())
    print(f"n_head = {h:2d}: head_dim = {embed_dim // h:3d}, Attention のパラメータ数 = {n:,}")

print("ブロック 1 つのパラメータ数:", f"{sum(p.numel() for p in block.parameters()):,}")
