"""パラメータ数の内訳（スライド「2.10.4 動作確認」の表を実際のモデルで確かめる）。"""
import _common  # noqa: F401

from gpt2 import GPT

_common.header("05 パラメータ数")


def count(module):
    return sum(p.numel() for p in module.parameters())


V, Cmax, E, H, L = 1000, 256, 384, 6, 6
model = GPT(V, Cmax, E, H, L, 4 * E, 0.1)
b = model.blocks[0]

rows = [
    ("MultiHeadAttention（バイアスなし）", count(b.attn)),
    ("FFN", count(b.ffn)),
    ("LayerNorm × 2", count(b.norm1) + count(b.norm2)),
    ("ブロック 1 つ", count(b)),
    (f"ブロック × {L}", sum(count(blk) for blk in model.blocks)),
    ("embed（unembed と共有）", model.embed.weight.numel()),
    ("pos_embed", count(model.pos_embed)),
    ("最後の LayerNorm ＋ unembed のバイアス", count(model.norm) + model.unembed.bias.numel()),
]
for name, n in rows:
    print(f"{name:<36s} {n:>12,}")

total = count(model)
print(f"{'合計（model.parameters()）':<36s} {total:>12,}")

expected = rows[4][1] + rows[5][1] + rows[6][1] + rows[7][1]
assert total == expected, (total, expected)
assert total == 11_121_640
print("→ スライドの値 11,121,640 と一致")

# 重み共有がない場合（Python のリストとして数えると共有分も 2 回数えられる）
untied = sum(p.numel() for _, p in model.named_parameters(remove_duplicate=False))
print(f"重み共有がない場合: {untied:,}（差 {untied - total:,} = {V} × {E}）")
