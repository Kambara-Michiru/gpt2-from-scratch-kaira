"""2.9.3 GELU：近似式（本書の GELU クラス）と厳密な定義の差、ReLU との違いを見る。"""
import _common
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import torch
import torch.nn as nn

from gpt2 import GELU, FFN

_common.header("02 GELU と FFN")

x = torch.linspace(-4, 4, 8001)
approx = GELU()(x)                          # 本書の実装（tanh 近似）
exact = nn.GELU()(x)                        # x * Φ(x)（erf を使う厳密な定義）
torch_tanh = nn.GELU(approximate="tanh")(x)  # PyTorch の tanh 近似

print(f"本書の GELU と厳密な GELU の最大誤差（[-4, 4]）: {(approx - exact).abs().max().item():.2e}")
print(f"本書の GELU と nn.GELU(approximate='tanh') の最大誤差: {(approx - torch_tanh).abs().max().item():.2e}")
i = torch.argmin(exact)
print(f"GELU の最小値: x = {x[i].item():.3f} で {exact[i].item():.4f}")

# FFN：中間層は 4 倍、入出力の形は同じ
ffn = FFN(384)
h = torch.randn(2, 10, 384)
print("FFN の層構成:", [type(m).__name__ for m in ffn.layers])
print("中間層の次元:", ffn.layers[0].out_features, "（= 4 × 384）")
print("FFN の入力形状 → 出力形状:", tuple(h.shape), "→", tuple(ffn(h).shape))
print("FFN のパラメータ数:", sum(p.numel() for p in ffn.parameters()))

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(x, torch.relu(x), "--", color="gray", label="ReLU")
ax.plot(x, approx, color="#c9342f", lw=2.5, label="GELU (book, tanh approx.)")
ax.axhline(0, color="#999", lw=0.8)
ax.axvline(0, color="#999", lw=0.8)
ax.set_xlim(-4, 4)
ax.set_ylim(-1, 4)
ax.legend()
ax.set_title("GELU vs ReLU")
fig.tight_layout()
fig.savefig(_common.fig_path("gelu_vs_relu.png"), dpi=150)
print("図を保存しました: docs/figures/gelu_vs_relu.png")
