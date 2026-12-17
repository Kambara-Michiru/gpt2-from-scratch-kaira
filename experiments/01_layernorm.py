"""2.9.1–2.9.2 LayerNorm：自作版が nn.LayerNorm と一致するか、何がそろうのかを確かめる。"""
import _common  # noqa: F401
import torch
import torch.nn as nn

from gpt2 import LayerNorm

_common.header("01 LayerNorm")
torch.manual_seed(0)

# 本書の例と同じ形 (バッチ, コンテキスト長, 埋め込み次元) = (2, 5, 512)
x = torch.randn(2, 5, 512) * 3.0 + 1.5

# keepdim の違い
print("x.mean(dim=-1).shape               :", tuple(x.mean(dim=-1).shape))
print("x.mean(dim=-1, keepdim=True).shape :", tuple(x.mean(dim=-1, keepdim=True).shape))

ln = LayerNorm(512)
ref = nn.LayerNorm(512)
y, y_ref = ln(x), ref(x)
print(f"自作 LayerNorm と nn.LayerNorm の最大誤差: {(y - y_ref).abs().max().item():.2e}")

# トークンごとに平均0・分散1になっているか
mean = y.mean(dim=-1)
var = y.var(dim=-1, unbiased=False)
print(f"正規化後の平均（トークンごと）: 絶対値の最大 {mean.abs().max().item():.2e}")
print(f"正規化後の分散（トークンごと）: {var.min().item():.5f} 〜 {var.max().item():.5f}")

# コンテキスト長に依存しない：1トークンだけ取り出して正規化しても結果は同じ
y_one = ln(x[:, :1, :])
print(f"先頭トークンだけ入れたときとの差: {(y_one - y[:, :1, :]).abs().max().item():.2e}")

# γ・β を変えると分布を調整できる
with torch.no_grad():
    ln.gamma.fill_(2.0)
    ln.beta.fill_(0.5)
y2 = ln(x)
print(f"γ=2, β=0.5 にすると 平均 {y2.mean().item():.3f}・標準偏差 {y2.std(unbiased=False).item():.3f}")
