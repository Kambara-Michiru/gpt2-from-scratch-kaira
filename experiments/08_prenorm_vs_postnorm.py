"""pre-norm と post-norm の比較（本書にはない追加実験）。

本書の Block（pre-norm）と、LayerNorm を残差接続の後に置いた post-norm 版で、
同じ 12 層の小さな GPT を作り、学習率 warmup なし・やや高めの学習率で同じ条件で学習させて
損失の下がり方を比べる。Xiong+ 2020 が指摘した「post-norm は warmup なしだと学習が不安定になりやすい」
を小さな規模で試すもの。データは 09 と同じく gpt2/model.py を文字単位で使う。
"""
import _common
import math
import os
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import torch
import torch.nn.functional as F

from gpt2 import GPT, Block


class PostNormBlock(Block):
    """元の Transformer の形：x = norm(x + sublayer(x))"""

    def forward(self, x):
        x = self.norm1(x + self.attn(x))
        x = self.norm2(x + self.ffn(x))
        return x


text = open(os.path.join(_common.ROOT, "gpt2", "model.py"), encoding="utf-8").read()
chars = sorted(set(text))
stoi = {c: i for i, c in enumerate(chars)}
data = torch.tensor([stoi[c] for c in text], dtype=torch.long)
V, ctx, batch = len(chars), 64, 32


def build(post_norm, seed):
    torch.manual_seed(seed)
    model = GPT(V, ctx, embed_dim=128, n_head=4, n_layer=12, ff_dim=512, dropout_rate=0.0)
    if post_norm:
        for b in model.blocks:
            b.__class__ = PostNormBlock  # 重みはそのまま、forward だけ post-norm に
    return model


def train(post_norm, lr, steps=300, seed=0):
    model = build(post_norm, seed)
    opt = torch.optim.AdamW(model.parameters(), lr=lr)
    g = torch.Generator().manual_seed(123)  # 両方で同じミニバッチを使う
    losses = []
    for _ in range(steps):
        ix = torch.randint(0, len(data) - ctx - 1, (batch,), generator=g)
        x = torch.stack([data[i:i + ctx] for i in ix])
        y = torch.stack([data[i + 1:i + ctx + 1] for i in ix])
        loss = F.cross_entropy(model(x).view(-1, V), y.view(-1))
        opt.zero_grad()
        loss.backward()
        opt.step()
        losses.append(loss.item())
    return losses


_common.header("08 pre-norm と post-norm（12 層・warmup なし）")


def avg(xs):
    return sum(xs) / len(xs)


def smooth(xs, w=10):
    return [avg(xs[max(0, i - w):i + 1]) for i in range(len(xs))]


lrs = (1e-3, 3e-3)
fig, axes = plt.subplots(1, len(lrs), figsize=(11, 4), sharey=True)
for ax, lr in zip(axes, lrs):
    t0 = time.time()
    pre = train(post_norm=False, lr=lr)
    post = train(post_norm=True, lr=lr)
    print(f"\n学習率 {lr}（warmup なし）, 300 ステップ, 学習時間 {time.time() - t0:.0f} 秒")
    print("ステップ     pre-norm   post-norm")
    for s in (1, 50, 100, 200, 300):
        print(f"{s:5d}       {avg(pre[max(0, s - 10):s]):7.3f}    {avg(post[max(0, s - 10):s]):7.3f}")
    print(f"最後の 50 ステップの平均損失 → pre-norm: {avg(pre[-50:]):.3f}, post-norm: {avg(post[-50:]):.3f}")
    ax.plot(smooth(pre), color="#0b4b78", lw=2, label="pre-norm (GPT-2 / book)")
    ax.plot(smooth(post), color="#c9342f", lw=2, label="post-norm (original Transformer)")
    ax.axhline(math.log(V), color="gray", ls="--", lw=1, label="ln V (random guess)")
    ax.set_xlabel("step")
    ax.set_title(f"lr = {lr}, no warmup")
axes[0].set_ylabel("training loss (moving avg.)")
axes[0].legend()
fig.suptitle("12-layer tiny GPT (char-level): pre-norm vs post-norm")
fig.tight_layout()
fig.savefig(_common.fig_path("prenorm_vs_postnorm_loss.png"), dpi=150)
print(f"\n（参考：ランダムに当てたときの損失 ln V = {math.log(V):.3f}）")
print("図を保存しました: docs/figures/prenorm_vs_postnorm_loss.png")
