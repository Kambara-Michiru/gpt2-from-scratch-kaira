"""おまけ：小さな GPT を文字単位で少しだけ学習させ、損失が下がることと生成の変化を見る。

本格的な学習は本書3章で扱う。ここでは「2章で作ったモデルが学習できる形になっているか」を
CPU で数分以内に確かめるだけの最小構成にしている。
学習データはこのリポジトリの gpt2/model.py 自身（Python のコード）を文字単位で使う。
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

from gpt2 import GPT

_common.header("09 小さな GPT を少しだけ学習")
torch.manual_seed(0)

text = open(os.path.join(_common.ROOT, "gpt2", "model.py"), encoding="utf-8").read()
chars = sorted(set(text))
stoi = {c: i for i, c in enumerate(chars)}
data = torch.tensor([stoi[c] for c in text], dtype=torch.long)
V = len(chars)
print(f"学習テキスト: {len(text):,} 文字, 語彙（文字の種類）: {V}")

# 本書のモデルより小さい設定（CPU 用）
ctx = 64
model = GPT(vocab_size=V, max_context_len=ctx, embed_dim=128, n_head=4,
            n_layer=4, ff_dim=512, dropout_rate=0.1)
print(f"パラメータ数: {sum(p.numel() for p in model.parameters()):,}")

optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
steps, batch = 1500, 32


def get_batch():
    ix = torch.randint(0, len(data) - ctx - 1, (batch,))
    x = torch.stack([data[i:i + ctx] for i in ix])
    y = torch.stack([data[i + 1:i + ctx + 1] for i in ix])  # 1 文字ずらしたものが正解
    return x, y


@torch.no_grad()
def generate(prompt, n=200, temperature=0.8):
    model.eval()
    ids = torch.tensor([[stoi[c] for c in prompt]])
    for _ in range(n):
        logits = model(ids[:, -ctx:])[:, -1, :] / temperature
        nxt = torch.multinomial(F.softmax(logits, dim=-1), 1)
        ids = torch.cat([ids, nxt], dim=1)
    model.train()
    return "".join(chars[i] for i in ids[0].tolist())


prompt = "class "
print("\n--- 学習前の生成 ---")
print(generate(prompt))

losses = []
t0 = time.time()
model.train()
for step in range(1, steps + 1):
    x, y = get_batch()
    logits = model(x)
    loss = F.cross_entropy(logits.view(-1, V), y.view(-1))
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    losses.append(loss.item())
    if step == 1 or step % 250 == 0:
        print(f"step {step:5d}  loss {loss.item():.3f}")
print(f"学習時間: {time.time() - t0:.0f} 秒")
print(f"最初の損失 {losses[0]:.3f}（ln V = {math.log(V):.3f}） → 最後の損失 {sum(losses[-50:]) / 50:.3f}")

print("\n--- 学習後の生成 ---")
print(generate(prompt))

model.save(_common.out_path("tiny_gpt_char.pt"))
print("\nモデルを保存しました: outputs/tiny_gpt_char.pt")

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(losses, color="#0b4b78", alpha=0.35, lw=1)
w = 25
smooth = [sum(losses[max(0, i - w):i + 1]) / len(losses[max(0, i - w):i + 1]) for i in range(len(losses))]
ax.plot(smooth, color="#0b4b78", lw=2, label="training loss (moving avg.)")
ax.axhline(math.log(V), color="#c9342f", ls="--", label=f"ln V = {math.log(V):.2f} (random guess)")
ax.set_xlabel("step")
ax.set_ylabel("cross entropy")
ax.set_title("Tiny GPT (char-level) on gpt2/model.py")
ax.legend()
fig.tight_layout()
fig.savefig(_common.fig_path("tiny_train_loss.png"), dpi=150)
print("図を保存しました: docs/figures/tiny_train_loss.png")
