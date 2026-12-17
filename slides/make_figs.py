"""Generate SVG figures for the GPT-2 (2.9-2.10) KaiRA slides."""
import os
import math

OUT = os.path.join(os.path.dirname(__file__), "figs")
os.makedirs(OUT, exist_ok=True)

BLUE = "#0b4b78"
BLUE_L = "#dbe8f2"
RED = "#c9342f"
RED_L = "#f6dcdb"
GRAY = "#6b6b6b"
GRAY_L = "#eeeeee"
GREEN_L = "#e3f1e4"
GREEN = "#2e7d32"
FONT = "'Noto Sans CJK JP','Noto Sans JP',sans-serif"


def svg(w, h, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">
<defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0 0L10 5L0 10z" fill="#333"/></marker>
<marker id="arb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0 0L10 5L0 10z" fill="{BLUE}"/></marker>
<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0 0L10 5L0 10z" fill="{RED}"/></marker>
</defs>
{body}
</svg>"""


def box(x, y, w, h, label, fill=BLUE_L, stroke=BLUE, fs=20, color="#111", bold=False, rx=8, sub=None):
    fw = "700" if bold else "500"
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    if sub:
        s += f'<text x="{x+w/2}" y="{y+h/2-9}" font-size="{fs}" font-weight="{fw}" fill="{color}" text-anchor="middle" dominant-baseline="central">{label}</text>'
        s += f'<text x="{x+w/2}" y="{y+h/2+14}" font-size="{fs-6}" fill="{GRAY}" text-anchor="middle" dominant-baseline="central">{sub}</text>'
    else:
        s += f'<text x="{x+w/2}" y="{y+h/2}" font-size="{fs}" font-weight="{fw}" fill="{color}" text-anchor="middle" dominant-baseline="central">{label}</text>'
    return s


def line(x1, y1, x2, y2, color="#333", w=2, marker="ar", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d}{m}/>'


def path(d, color="#333", w=2, marker="ar", dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{ds}{m}/>'


def text(x, y, s, fs=18, color="#111", anchor="middle", bold=False):
    fw = "700" if bold else "400"
    return f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="{fw}" fill="{color}" text-anchor="{anchor}" dominant-baseline="central">{s}</text>'


def plus(cx, cy, r=15, color="#333"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{color}" stroke-width="2"/>'
            f'<line x1="{cx-r*0.55}" y1="{cy}" x2="{cx+r*0.55}" y2="{cy}" stroke="{color}" stroke-width="2"/>'
            f'<line x1="{cx}" y1="{cy-r*0.55}" x2="{cx}" y2="{cy+r*0.55}" stroke="{color}" stroke-width="2"/>')


def save(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- Post-norm vs Pre-norm
def prepost():
    b = []
    # Post-norm (left)
    ox = 40
    b.append(text(ox + 170, 30, "Post-norm（元のTransformer）", 22, GRAY, bold=True))
    cx = ox + 170
    b.append(text(cx, 470, "x", 20))
    b.append(line(cx, 455, cx, 410))
    b.append(box(cx - 110, 350, 220, 56, "Attention / FFN"))
    b.append(line(cx, 350, cx, 310))
    b.append(plus(cx, 294))
    b.append(path(f"M{cx} 432 L{cx-150} 432 L{cx-150} 294 L{cx-17} 294", GRAY))
    b.append(line(cx, 278, cx, 240))
    b.append(box(cx - 110, 182, 220, 56, "LayerNorm", RED_L, RED))
    b.append(line(cx, 182, cx, 120))
    b.append(text(cx, 100, "出力", 20))
    b.append(text(cx, 60, "残差の経路にも正規化がかかる", 17, RED))
    # Pre-norm (right)
    ox = 470
    cx = ox + 170
    b.append(text(cx, 30, "Pre-norm（GPT-2）", 22, BLUE, bold=True))
    b.append(text(cx, 470, "x", 20))
    b.append(line(cx, 455, cx, 410))
    b.append(box(cx - 110, 350, 220, 56, "LayerNorm", RED_L, RED))
    b.append(line(cx, 350, cx, 300))
    b.append(box(cx - 110, 242, 220, 56, "Attention / FFN"))
    b.append(line(cx, 242, cx, 200))
    b.append(plus(cx, 184, color=BLUE))
    b.append(path(f"M{cx} 432 L{cx+150} 432 L{cx+150} 184 L{cx+17} 184", BLUE, 3, "arb"))
    b.append(line(cx, 168, cx, 120))
    b.append(text(cx, 100, "出力", 20))
    b.append(text(cx, 60, "残差の経路はそのまま素通り", 17, BLUE))
    b.append(text(cx + 150, 450, "", 16))
    return svg(860, 500, "\n".join(b))


# ---------------------------------------------------------------- LayerNorm vs BatchNorm direction
def layernorm():
    b = []
    cell = 34
    rows, cols = 5, 8
    oy = 110

    def grid(ox, hl):
        s = []
        for r in range(rows):
            for c in range(cols):
                fill = "#fff"
                if hl == "row" and r == 2:
                    fill = RED_L
                if hl == "col" and c == 3:
                    fill = BLUE_L
                s.append(f'<rect x="{ox+c*cell}" y="{oy+r*cell}" width="{cell}" height="{cell}" fill="{fill}" stroke="#888" stroke-width="1"/>')
        return "".join(s)

    def axes(ox, xlab, ylab):
        s = []
        # 横軸（上）
        s.append(line(ox, oy - 14, ox + cols * cell + 18, oy - 14, "#333", 2, "ar"))
        s.append(text(ox + cols * cell / 2, oy - 34, xlab, 17, "#333", bold=True))
        # 縦軸（左、下向き）
        s.append(line(ox - 14, oy, ox - 14, oy + rows * cell + 18, "#333", 2, "ar"))
        cy = oy + rows * cell / 2
        s.append(f'<text x="{ox-36}" y="{cy}" font-size="17" font-weight="700" fill="#333" text-anchor="middle" dominant-baseline="central" transform="rotate(-90 {ox-36} {cy})">{ylab}</text>')
        return "".join(s)

    # LayerNorm
    ox = 90
    b.append(text(ox + cols * cell / 2, 28, "LayerNorm", 24, RED, bold=True))
    b.append(axes(ox, "埋め込み次元 E", "トークン"))
    b.append(grid(ox, "row"))
    b.append(f'<rect x="{ox-3}" y="{oy+2*cell-3}" width="{cols*cell+6}" height="{cell+6}" fill="none" stroke="{RED}" stroke-width="3" rx="4"/>')
    b.append(line(ox + cols * cell + 10, oy + 2.5 * cell, ox + cols * cell + 10, oy + 2.5 * cell, RED, 0, None))
    b.append(text(ox + cols * cell / 2, oy + rows * cell + 34, "正規化の単位：1 トークン（横 1 行）", 17, RED, bold=True))
    b.append(text(ox + cols * cell / 2, oy + rows * cell + 66, "トークン1つ分のベクトルで平均・分散", 17))
    b.append(text(ox + cols * cell / 2, oy + rows * cell + 92, "→ バッチの大きさや文の長さに依存しない", 17, RED))

    # BatchNorm
    ox = 560
    b.append(text(ox + cols * cell / 2, 28, "BatchNorm（参考）", 24, BLUE, bold=True))
    b.append(axes(ox, "特徴量（チャンネル）", "サンプル（バッチ）"))
    b.append(grid(ox, "col"))
    b.append(f'<rect x="{ox+3*cell-3}" y="{oy-3}" width="{cell+6}" height="{rows*cell+6}" fill="none" stroke="{BLUE}" stroke-width="3" rx="4"/>')
    b.append(text(ox + cols * cell / 2, oy + rows * cell + 34, "正規化の単位：1 つの特徴量（縦 1 列）", 17, BLUE, bold=True))
    b.append(text(ox + cols * cell / 2, oy + rows * cell + 66, "同じ特徴を複数サンプルで平均・分散", 17))
    b.append(text(ox + cols * cell / 2, oy + rows * cell + 92, "→ 可変長の系列や小さいバッチと相性が悪い", 17, BLUE))
    return svg(940, 400, "\n".join(b))


# ---------------------------------------------------------------- FFN
def ffn():
    b = []
    y = 60
    h = 70
    items = [
        ("入力", "E = 384", GRAY_L, GRAY, 120),
        ("Linear", "384 → 1536", BLUE_L, BLUE, 160),
        ("GELU", "非線形", RED_L, RED, 120),
        ("Linear", "1536 → 384", BLUE_L, BLUE, 160),
        ("Dropout", "", GRAY_L, GRAY, 130),
    ]
    x = 20
    xs = []
    for i, (lab, sub, f, s, w) in enumerate(items):
        b.append(box(x, y, w, h, lab, f, s, 22, bold=True, sub=sub or None))
        xs.append((x, w))
        if i < len(items) - 1:
            b.append(line(x + w + 4, y + h / 2, x + w + 36, y + h / 2))
        x += w + 40
    # width bars to show 4x
    bx = 20
    b.append(text(450, 190, "中間層だけ 4 倍に広げてから、元の次元に戻す", 19, "#111"))
    # bars
    base_y = 250
    bars = [(1, "384"), (4, "1536"), (4, "1536"), (1, "384")]
    xx = 190
    for k, (m, lab) in enumerate(bars):
        hh = 30 * m
        b.append(f'<rect x="{xx}" y="{base_y + (120-hh)/2}" width="70" height="{hh}" fill="{BLUE if m==4 else BLUE_L}" stroke="{BLUE}" stroke-width="1.5" rx="3"/>')
        b.append(text(xx + 35, base_y + 138, lab, 15, GRAY))
        if k < 3:
            b.append(line(xx + 74, base_y + 60, xx + 116, base_y + 60, GRAY, 1.5))
        xx += 120
    return svg(900, 410, "\n".join(b))


# ---------------------------------------------------------------- GELU vs ReLU plot
def gelu():
    W, H = 640, 420
    x0, x1 = -4, 4
    y0, y1 = -1, 4
    L, R, T, B = 70, 610, 30, 370

    def px(x):
        return L + (x - x0) / (x1 - x0) * (R - L)

    def py(y):
        return B - (y - y0) / (y1 - y0) * (B - T)

    def g(x):
        return 0.5 * x * (1 + math.erf(x / math.sqrt(2)))

    def g_tanh(x):
        return 0.5 * x * (1 + math.tanh(math.sqrt(2 / math.pi) * (x + 0.044715 * x ** 3)))

    b = []
    # grid
    for gx in range(-4, 5):
        b.append(f'<line x1="{px(gx)}" y1="{T}" x2="{px(gx)}" y2="{B}" stroke="#e5e5e5"/>')
        b.append(text(px(gx), B + 18, str(gx), 15, GRAY))
    for gy in range(-1, 5):
        b.append(f'<line x1="{L}" y1="{py(gy)}" x2="{R}" y2="{py(gy)}" stroke="#e5e5e5"/>')
        b.append(text(L - 16, py(gy), str(gy), 15, GRAY))
    b.append(f'<line x1="{L}" y1="{py(0)}" x2="{R}" y2="{py(0)}" stroke="#999" stroke-width="1.5"/>')
    b.append(f'<line x1="{px(0)}" y1="{T}" x2="{px(0)}" y2="{B}" stroke="#999" stroke-width="1.5"/>')
    n = 200
    relu = " ".join(f"{px(x0+(x1-x0)*i/n):.1f},{py(max(0, x0+(x1-x0)*i/n)):.1f}" for i in range(n + 1))
    gl = " ".join(f"{px(x0+(x1-x0)*i/n):.1f},{py(g(x0+(x1-x0)*i/n)):.1f}" for i in range(n + 1))
    b.append(f'<polyline points="{relu}" fill="none" stroke="{GRAY}" stroke-width="3" stroke-dasharray="8 6"/>')
    b.append(f'<polyline points="{gl}" fill="none" stroke="{RED}" stroke-width="4"/>')
    # min point of GELU
    xm = -0.7518
    b.append(f'<circle cx="{px(xm)}" cy="{py(g(xm))}" r="5" fill="{RED}"/>')
    b.append(text(px(xm) + 14, py(g(xm)) + 28, "負の側にも少し値が残る（最小 ≈ −0.17）", 15, RED, "start"))
    # legend
    b.append(f'<line x1="{L+20}" y1="{T+20}" x2="{L+60}" y2="{T+20}" stroke="{RED}" stroke-width="4"/>')
    b.append(text(L + 70, T + 20, "GELU", 18, RED, "start", True))
    b.append(f'<line x1="{L+20}" y1="{T+50}" x2="{L+60}" y2="{T+50}" stroke="{GRAY}" stroke-width="3" stroke-dasharray="8 6"/>')
    b.append(text(L + 70, T + 50, "ReLU", 18, GRAY, "start", True))
    # check tanh approx max error
    err = max(abs(g(x0 + (x1 - x0) * i / 2000) - g_tanh(x0 + (x1 - x0) * i / 2000)) for i in range(2001))
    print("max |GELU - tanh approx| on [-4,4]:", err)
    return svg(W, H, "\n".join(b))


# ---------------------------------------------------------------- Transformer block
def block():
    b = []
    cx = 230
    b.append(f'<rect x="40" y="40" width="400" height="560" rx="16" fill="#fafafa" stroke="{BLUE}" stroke-width="2" stroke-dasharray="8 6"/>')
    b.append(text(240, 22, "Block（× N 層）", 20, BLUE, bold=True))
    b.append(text(cx, 650, "x  (B, C, E)", 20))
    b.append(line(cx, 632, cx, 590))
    # first sublayer
    b.append(box(cx - 110, 500, 220, 52, "LayerNorm 1", RED_L, RED))
    b.append(line(cx, 590, cx, 554))
    b.append(box(cx - 110, 410, 220, 62, "Causal Self-Attention", BLUE_L, BLUE, 18, sub="n_head 個のヘッド"))
    b.append(line(cx, 500, cx, 474))
    b.append(line(cx, 410, cx, 378))
    b.append(plus(cx, 362, color=BLUE))
    b.append(path(f"M{cx} 572 L{cx+160} 572 L{cx+160} 362 L{cx+17} 362", BLUE, 3, "arb"))
    # second sublayer
    b.append(line(cx, 346, cx, 316))
    b.append(box(cx - 110, 262, 220, 52, "LayerNorm 2", RED_L, RED))
    b.append(line(cx, 262, cx, 230))
    b.append(box(cx - 110, 170, 220, 58, "FFN", BLUE_L, BLUE, 20, sub="Linear → GELU → Linear"))
    b.append(line(cx, 170, cx, 138))
    b.append(plus(cx, 122, color=BLUE))
    b.append(path(f"M{cx} 332 L{cx+160} 332 L{cx+160} 122 L{cx+17} 122", BLUE, 3, "arb"))
    b.append(line(cx, 106, cx, 60))
    b.append(text(cx + 85, 75, "x  (B, C, E)", 20, "#111"))
    # annotations
    b.append(text(470, 470, "x = x + attn(norm1(x))", 19, BLUE, "start", True))
    b.append(text(470, 225, "x = x + ffn(norm2(x))", 19, BLUE, "start", True))
    b.append(text(470, 560, "入出力の形は同じ", 17, GRAY, "start"))
    b.append(text(470, 586, "→ 何層でも積み重ねられる", 17, GRAY, "start"))
    return svg(760, 670, "\n".join(b))


# ---------------------------------------------------------------- GPT-2 overall
def gpt2():
    b = []
    cx = 260
    y = 690
    b.append(text(cx, y, "トークンID  (B, C)", 20))
    b.append(line(cx, y - 18, cx, 640))
    b.append(box(cx - 200, 584, 180, 54, "Embed", BLUE_L, BLUE, 18, sub="(V, E)"))
    b.append(box(cx + 20, 584, 180, 54, "PosEmbed", BLUE_L, BLUE, 18, sub="(max_context_len, E)"))
    b.append(path(f"M{cx} 650 L{cx-110} 650 L{cx-110} 640", "#333"))
    b.append(path(f"M{cx} 650 L{cx+110} 650 L{cx+110} 640", "#333"))
    b.append(line(cx - 110, 584, cx - 18, 556))
    b.append(line(cx + 110, 584, cx + 18, 556))
    b.append(plus(cx, 542))
    b.append(line(cx, 526, cx, 500))
    b.append(box(cx - 130, 450, 260, 48, "Dropout", GRAY_L, GRAY, 18))
    b.append(line(cx, 450, cx, 418))
    # stacked blocks
    for k in range(3):
        off = k * 8
        b.append(f'<rect x="{cx-130+off}" y="{300-off}" width="260" height="116" rx="10" fill="{BLUE_L if k<2 else "#fff"}" stroke="{BLUE}" stroke-width="2"/>')
    b.append(text(cx + 16, 340, "Transformer Block", 21, BLUE, bold=True))
    b.append(text(cx + 16, 372, "× N（本書: 6 層）", 18, "#111"))
    b.append(line(cx, 284, cx, 252))
    b.append(box(cx - 130, 198, 260, 52, "LayerNorm（最後に1回）", RED_L, RED, 18))
    b.append(line(cx, 198, cx, 168))
    b.append(box(cx - 130, 112, 260, 54, "Linear（unembed）", BLUE_L, BLUE, 18, sub="E → V"))
    b.append(line(cx, 112, cx, 76))
    b.append(text(cx, 56, "ロジット  (B, C, V)", 20, RED, bold=True))
    b.append(text(cx, 24, "softmax はかけずに返す", 16, GRAY))
    # side notes
    nx = 560
    b.append(text(nx, 610, "① 単語の意味 ＋ 位置の情報", 18, "#111", "start"))
    b.append(text(nx, 358, "② 同じ形のブロックを積む", 18, "#111", "start"))
    b.append(text(nx, 224, "③ Pre-norm なので最後に", 18, "#111", "start"))
    b.append(text(nx + 26, 250, "LayerNorm を足す", 18, "#111", "start"))
    b.append(text(nx, 140, "④ 語彙サイズ V 個のスコア", 18, "#111", "start"))
    return svg(860, 710, "\n".join(b))


# ---------------------------------------------------------------- weight tying
def tying():
    b = []
    # embedding matrix
    b.append(text(150, 30, "入力：embed", 20, BLUE, bold=True))
    b.append(f'<rect x="90" y="60" width="120" height="260" fill="{BLUE_L}" stroke="{BLUE}" stroke-width="2"/>')
    for i in range(1, 10):
        b.append(f'<line x1="90" y1="{60+i*26}" x2="210" y2="{60+i*26}" stroke="#9fb9cf"/>')
    b.append(f'<rect x="90" y="138" width="120" height="26" fill="{BLUE}" opacity="0.6"/>')
    b.append(text(150, 345, "W  (V × E)", 19))
    b.append(text(60, 151, "ID→", 16, GRAY))
    b.append(text(150, 375, "ID の行を取り出す", 16, GRAY))
    # output
    b.append(text(610, 30, "出力：unembed", 20, BLUE, bold=True))
    b.append(text(470, 190, "h", 22, "#111", bold=True))
    b.append(text(470, 214, "(E)", 15, GRAY))
    b.append(line(490, 190, 540, 190))
    b.append(f'<rect x="550" y="60" width="120" height="260" fill="{BLUE_L}" stroke="{BLUE}" stroke-width="2"/>')
    for i in range(1, 10):
        b.append(f'<line x1="550" y1="{60+i*26}" x2="670" y2="{60+i*26}" stroke="#9fb9cf"/>')
    b.append(line(680, 190, 730, 190))
    b.append(text(770, 190, "ロジット", 18, RED, bold=True))
    b.append(text(770, 214, "(V)", 15, GRAY))
    b.append(text(610, 345, "同じ W を使う（h·Wᵀ）", 19))
    b.append(text(610, 375, "各単語ベクトルとの内積＝スコア", 16, GRAY))
    # share arrow
    b.append(path("M215 130 C 330 80, 440 80, 545 130", RED, 3, "arr"))
    b.append(text(380, 72, "同じパラメータ", 18, RED, bold=True))
    b.append(text(450, 430, "V × E 個のパラメータを 1 回分だけ持てばよい（本書の設定では 1000 × 384 = 384,000 個の削減）", 17, "#111"))
    return svg(900, 460, "\n".join(b))


save("prepost.svg", prepost())
save("layernorm.svg", layernorm())
save("ffn.svg", ffn())
save("gelu.svg", gelu())
save("block.svg", block())
save("gpt2.svg", gpt2())
save("tying.svg", tying())
print("ok")
