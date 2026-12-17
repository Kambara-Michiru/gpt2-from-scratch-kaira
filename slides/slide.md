---
marp: true
theme: default
size: 16:9
math: katex
highlight: github
paginate: true
---

<style>
/* ============ Variables ============ */
:root {
  --kaira-blue: #0b4b78;
  --kaira-blue-dark: #083a5e;
  --kaira-blue-text: #0b4b78;
  --kaira-gray: #a8a8a8;
  --kaira-gray-bg: #c9c9c9;
  --kaira-white: #ffffff;
  --kaira-logo-url: url("./KaiRA_logo_blue_trans.png");
  --kaira-logo-scale: 3;
  --kaira-content-logo-reserve: calc(150px * var(--kaira-logo-scale));
  --kaira-content-logo-box: calc(40px * var(--kaira-logo-scale));
  --kaira-red: #c9342f;
}

/* ============ Base Layout ============ */
section {
  font-family: "Noto Sans JP", "Hiragino Kaku Gothic ProN", "Yu Gothic", "Meiryo", sans-serif;
  color: #111111;
  background: var(--kaira-white);
  padding: 48px 80px;
  box-sizing: border-box;
}

/* ============ Title Slide ============ */
/* title: layout */
section.title {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-start;
  position: relative;
  padding-top: calc(60px * var(--kaira-logo-scale));
}

/* title: logo */
section.title .logo {
  position: absolute;
  top: -20px;
  width: calc(300px * var(--kaira-logo-scale));
  height: calc(90px * var(--kaira-logo-scale));
  margin: 0;
  background-image: var(--kaira-logo-url);
  background-size: contain;
  background-repeat: no-repeat;
  background-position: center;
}

/* title: subtitle */
section.title .subtitle {
  width: 90%;
  border: 0;
  text-align: center;
  font-size: 26px;
  color: var(--kaira-blue-text);
  padding: 12px 16px;
  margin-top: 0px;
  margin-bottom: 0px;
}

/* title: main title */
section.title .maintitle {
  width: 90%;
  border: 0;
  text-align: center;
  font-size: 50px;
  font-weight: 800;
  color: var(--kaira-blue-text);
  padding: 14px 16px;
}

/* title: bottom blue band */
section.title .bottom-band {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 45%;
  background: var(--kaira-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0 80px 28px;
  box-sizing: border-box;
}

/* title: name line */
section.title .name-box {
  width: 90%;
  border: 0;
  color: var(--kaira-white);
  text-align: center;
  padding: 12px 16px;
  font-size: 24px;
  font-weight: 700;
  white-space: nowrap;
  overflow: visible;
  text-overflow: clip;
}

/* title: second name line */
section.title .name-box + .name-box {
  font-size: 30px;
}

/* ============ Agenda Slide ============ */
/* agenda: section */
section.agenda {
  padding: 24px 60px 48px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* agenda: header (left) */
section.agenda .header {
  position: absolute;
  left: 22px;
  top: 16px;
  display: flex;
  align-items: center;
  gap: 14px;
}

/* agenda: title text */
section.agenda .title-block {
  display: flex;
  align-items: center;
  gap: 14px;
  font-size: 34px;
  font-weight: 800;
  color: #111111;
}

/* agenda: title mark */
section.agenda .title-block .mark {
  width: 16px;
  height: 32px;
  background: var(--kaira-blue);
  transform: translateY(2px);
}

/* agenda: logo (right) */
section.agenda .logo-right {
  position: absolute;
  right: 20px;
  top: -23px;
  width: calc(160px * var(--kaira-logo-scale));
  height: calc(44px * var(--kaira-logo-scale));
  background-image: var(--kaira-logo-url);
  background-size: contain;
  background-repeat: no-repeat;
  background-position: right top;
}

/* agenda: center box */
section.agenda .dashed-box {
  border: 0;
  width: 70%;
  max-width: 900px;
  min-height: 360px;
  margin: 0 auto;
  padding: 28px 24px;
  color: var(--kaira-blue-text);
  font-size: 32px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
}

section.agenda .agenda-list {
  width: 100%;
  max-width: 720px;
}

/* agenda: item row */
section.agenda .agenda-item {
  display: flex;
  align-items: center;
  gap: 18px;
}

/* agenda: item square */
section.agenda .agenda-item::before {
  content: "";
  width: 18px;
  height: 18px;
  background: var(--kaira-blue);
  flex: 0 0 auto;
  transform: translateY(2px);
}

/* ============ Gray Content Slide (Markdown-only) ============ */
/* gray: section */
section.content-gray {
  --card-outer-pad: 24px;
  --card-pad-top: 18px;
  --card-pad-x: 32px;
  --card-pad-bottom: 32px;
  --card-radius: 20px;
  --card-width: 1232px;
  --card-height: 672px;
  --logo-top-offset: -38px;
  background-color: var(--kaira-gray-bg);
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  align-items: stretch;
  background-image:
    var(--kaira-logo-url),
    url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='1232' height='672' viewBox='0 0 1232 672'><rect x='0' y='0' width='1232' height='672' rx='20' ry='20' fill='%23ffffff'/></svg>");
  background-repeat: no-repeat, no-repeat;
  background-size:
    var(--kaira-content-logo-box) var(--kaira-content-logo-box),
    var(--card-width) var(--card-height);
  background-position:
    right calc(var(--card-outer-pad) + var(--card-pad-x)) top calc(var(--card-outer-pad) + var(--card-pad-top) + var(--logo-top-offset)),
    var(--card-outer-pad) var(--card-outer-pad);
  position: relative;
  box-sizing: border-box;
  padding:
    calc(var(--card-outer-pad) + var(--card-pad-top))
    calc(var(--card-outer-pad) + var(--card-pad-x))
    calc(var(--card-outer-pad) + var(--card-pad-bottom))
    calc(var(--card-outer-pad) + var(--card-pad-x));
}


/* gray: heading */
section.content-gray h2 {
  position: relative;
  margin: 0 0 12px 0;
  padding-left: 40px;
  padding-right: calc(var(--kaira-content-logo-reserve) + 16px);
  font-size: 26px;
  font-weight: 700;
  color: #111111;
}

section.content-gray h2::before {
  content: "";
  position: absolute;
  left: 0;
  top: 50%;
  width: 28px;
  height: 6px;
  background: var(--kaira-blue);
  border-radius: 2px;
  transform: translateY(-50%);
}

section.content-gray p {
  margin: 0 0 10px 0;
}

section.content-gray pre {
  margin: 8px 0 0 0;
  display: block;
  width: 100%;
  max-width: 100%;
  align-self: flex-start;
  box-sizing: border-box;
  overflow-x: visible;
  white-space: pre-wrap;
  overflow-wrap: break-word;
  min-width: 0;
  max-width: 100%;
  font-size: 18px;
  line-height: 1.4;
  background: #f5f7fa;
  border: 1px solid #d7dde5;
  border-radius: 8px;
  padding: 16px 18px;
}

/* ============ Utilities (Content Page) ============ */
/* util: two-column layout */
.two-col {
  display: flex;
  gap: 28px;
}

.two-col > .col {
  flex: 1 1 0;
}

/* util: top-half two columns, bottom single column */
.two-top-one-bottom {
  display: grid;
  grid-template-columns: 1fr 1fr;
  grid-template-rows: 1fr auto;
  gap: 20px 28px;
}

.two-top-one-bottom .top-left {
  grid-column: 1;
  grid-row: 1;
}

.two-top-one-bottom .top-right {
  grid-column: 2;
  grid-row: 1;
}

.two-top-one-bottom .bottom {
  grid-column: 1 / span 2;
  grid-row: 2;
}

/* util: red text (for emphasis) */
.red-text {
  color: var(--kaira-red);
}

/* util: dark blue text (for emphasis) */
.blue-text {
  color: var(--kaira-blue-dark);
}

/* util: bold text */
.bold {
  font-weight: 700;
}
/* util: image block */
.image-sample {
  width: 240px;
  height: 70px;
  background-image: var(--kaira-logo-url);
  background-size: contain;
  background-repeat: no-repeat;
  background-position: center;
}

/* util: code block */
pre code {
  font-family: "Consolas", "Menlo", "Monaco", monospace;
  font-size: inherit;
  line-height: inherit;
  color: #1b1b1b;
  display: inline-block;
  width: auto;
  background: transparent;
  padding: 0;
  border: 0;
}

/* util: text align */
.text-center {
  display: block;
  text-align: center;
}
.text-right {
  display: block;
  text-align: right;
}

/* util: underline */
.underline {
  display: block;
  text-decoration: underline;
  text-decoration-thickness: 3px;
  text-underline-offset: 6px;
}

/* ============ Pagination ============ */
section::after {
  content: attr(data-marpit-pagination);
  position: absolute;
  right: 8px;
  bottom: 0px;
  font-size: 32px;
  color: #111111;
}

/* ============ GPT-2 deck additions ============ */
section.content-gray { font-size: 24px; }
section.content-gray ul { margin: 4px 0 8px 0; padding-left: 1.2em; }
section.content-gray li { margin: 2px 0; }
section.content-gray pre { font-size: 17px; line-height: 1.35; padding: 12px 14px; }
section.content-gray table { font-size: 22px; border-collapse: collapse; margin: 6px 0; }
section.content-gray th { background: var(--kaira-blue); color: #fff; padding: 6px 12px; }
section.content-gray td { background: #fff; padding: 6px 12px; border-bottom: 1px solid #d7dde5; }
section.content-gray p > img { display: block; margin: 0 auto; }
section.content-gray .katex-display { margin: 6px 0; }
section.content-gray .two-col { align-items: flex-start; }
section.content-gray div[style*='font-size: 18px'] table { font-size: 18px; }
section.content-gray div[style*='font-size: 18px'] td, section.content-gray div[style*='font-size: 18px'] th { padding: 3px 10px; }
</style>

<!-- class: title -->

<div class="logo"></div>
<div class="subtitle">KaiRA 輪読会『ゼロから作るDeep Learning ❻ ―LLM編』 2026/12/17</div>
<div class="maintitle">GPT-2の実装（2.9–2.10）</div>

<div class="bottom-band">
  <div style="width: 100%;">
    <div class="name-box">京都大学 総合人間学部 4回</div>
    <div class="name-box">神原 みちる</div>
  </div>
</div>

<!--
【目安 0:30】
総合人間学部4回の神原です。今日は『ゼロから作るDeep Learning ❻ LLM編』の2章のうち、2.9「Transformerブロック」と2.10「GPT-2」を担当します。
前回までで、Attentionとマルチヘッドアテンションができあがりました。今日はそこに残りの部品を足して、GPT-2というモデルを最後まで組み上げます。2章の締めくくりにあたる回です。
-->

---

<!-- class: agenda show-page -->

<div class="header">
  <div class="title-block"><span class="mark"></span><span>アジェンダ</span></div>
</div>
<div class="logo-right"></div>

<div class="dashed-box">
  <div class="agenda-list">
    <div class="agenda-item">GPT-2は元のTransformerと何が違うか</div>
    <div class="agenda-item">2.9.1–2.9.2　LayerNorm</div>
    <div class="agenda-item">2.9.3　FFNとGELU</div>
    <div class="agenda-item">2.9.4　Transformerブロック</div>
    <div class="agenda-item">2.10.1–2.10.2　GPT-2の実装と改良</div>
    <div class="agenda-item">2.10.3–2.10.4　保存・読み込みと動作確認</div>
    <div class="agenda-item">まとめ</div>
  </div>
</div>

<!--
【目安 0:30】
流れはこのとおりです。最初に、GPT-2が元のTransformerからどこを変えたかを確認します。
そのあと部品を1つずつ見ていきます。LayerNorm、FFNとGELU、それらをまとめたTransformerブロックの順です。
後半はそのブロックを積み上げてGPT-2を作り、重み共有と初期化という2つの改良、保存と読み込み、最後に動作確認をします。
コードはすべて本書のものをそのまま載せています。
-->

---

<!-- class: content-gray show-page -->

## 今回のゴール：部品を組み上げて GPT-2 を完成させる

<div class="two-col">
<div class="col">

**ここまで（2.8）でできているもの**

- Attention（Causal マスク付き）
- マルチヘッドAttention（`MultiHeadAttention`）

**今回つくるもの**

- <span class="bold blue-text">LayerNorm</span>・<span class="bold blue-text">GELU</span>・<span class="bold blue-text">FFN</span>
- それらをまとめた <span class="bold blue-text">Transformerブロック</span>（`Block`）
- ブロックを積んだ <span class="bold red-text">GPT-2</span>（`GPT`）

**記号（本書のコードに合わせる）**

B：バッチサイズ　C：コンテキスト長
E：埋め込み次元（embed_dim）　V：語彙サイズ

</div>
<div class="col">

**GPT-2 で変わった点**

| | 元のTransformer | GPT-2 |
|:--|:--|:--|
| 構成 | Encoder–Decoder | Decoder のみ |
| 正規化の位置 | post-norm | <span class="red-text">pre-norm</span> |
| FFNの活性化 | ReLU | <span class="red-text">GELU</span> |

<span class="red-text">※ 学習（事前学習・事後学習）は3章で扱う</span>

</div>
</div>

<!--
【目安 1:00】
まず全体の位置づけです。2.8までで、マルチヘッドアテンション、つまり「トークンどうしが情報をやり取りする仕組み」はできています。
ただ、実際のTransformerブロックはAttentionだけでは動きません。LayerNormという正規化の層と、FFNというトークンごとの変換の層が必要です。今日はこの2つを作り、Attentionと合わせてBlockクラスにします。Blockを積み重ねれば、GPTクラスの完成です。

記号は本書のコードに合わせます。Bはバッチサイズ、Cはコンテキスト長つまり文の長さ、Eは埋め込み次元、Vは語彙サイズです。Cをチャンネルと読みがちなので注意してください。本書ではCはコンテキスト長です。

右の表は、元のTransformerとGPT-2の違いです。GPT-2はデコーダだけの構成で、正規化の位置がpre-normに、FFNの活性化関数がGELUに変わっています。本書では、この2つの改良でオリジナルより性能が上がったと説明されています。
なお、今日はモデルを作るところまでです。実際の学習は3章で扱います。
-->

---

<!-- class: content-gray show-page -->

## post-norm と pre-norm：LayerNorm をどこに置くか

<div class="two-col">
<div class="col" style="flex: 1.25;">

<img src="figs/prepost.svg" style="width:100%;height:auto;display:block;margin:0 auto;">

</div>
<div class="col">

- **post-norm**：残差接続の<span class="bold">後</span>に正規化
  元のTransformer論文の構成
- **pre-norm**：Attention・FFN の<span class="bold">前</span>に正規化
  → 入力 x が<span class="bold blue-text">素通りする道</span>が最後まで残る

<br>

<span class="bold">pre-norm のほうが学習が安定しやすい</span>（Wang+ 2019, Xiong+ 2020）

→ 現在は多くのモデルが pre-norm を採用

</div>
</div>

<!--
【目安 1:00】
1つ目の違い、LayerNormの置き場所です。
左がpost-normです。元のTransformer論文の形で、AttentionやFFNの出力に入力xを足した「後」で正規化します。すると、残差接続、つまり入力をそのまま足し込む近道にも、毎回正規化がかかります。
右がpre-normで、GPT-2はこちらです。AttentionやFFNに入る「前」で正規化し、残差の経路には手を加えません。図の青い線が、入力xが最後まで素通りできる道です。

この素通りの道があると、層を深くしても勾配が入力側まで届きやすくなります。Wangらの2019年とXiongらの2020年の研究で、pre-normのほうが学習が安定しやすいことが示され、今では多くのモデルがpre-normを使っています。
ひとことで言うと、「整えてから処理し、元の値はそのまま足す」のがpre-normです。
-->

---

<!-- class: content-gray show-page -->

## 2.9.1 LayerNorm の仕組み：どの方向で正規化するか

![w:860](figs/layernorm.svg)

入力の形は (B, C, E)。LayerNorm は<span class="bold red-text">トークンごとに独立して、埋め込み次元 E の方向</span>で平均0・分散1にそろえる
→ 文章の長さ（C）に左右されず、常に「1トークン分のベクトル」を単位に正規化できる

<!--
【目安 1:15】
では、LayerNormが何をするかです。正規化とは、データの分布を平均0、分散1のように決まった形にそろえることです。値が極端に偏るのを防ぎ、学習を安定させます。

Transformerの中を流れるテンソルの形は (B, C, E) です。LayerNormは、最後の軸、つまり埋め込み次元Eの方向で平均と分散を計算します。左の図の赤い横長の帯がそれで、1トークン分のベクトルを単位に、トークンごとに独立して正規化します。

右は比較のためのBatchNormです。画像認識でよく使われ、バッチの中の同じ特徴量どうし、つまり縦方向で正規化します。ただ自然言語処理では文の長さ、つまりコンテキスト長がデータごとに違うので、位置ごとの統計量が安定しません。
LayerNormはトークン1つの中で完結するので、文の長さにもバッチの大きさにも左右されません。これがTransformerでLayerNormを使う理由です。
-->

---

<!-- class: content-gray show-page -->

## 2.9.2 LayerNorm の実装

$$
\mathrm{LayerNorm}(\mathbf{x}) = \boldsymbol{\gamma} \odot \frac{\mathbf{x} - \mu}{\sqrt{\sigma^2 + \varepsilon}} + \boldsymbol{\beta}
$$

<div class="two-col">
<div class="col" style="flex: 1.2;">

```python
class LayerNorm(nn.Module):
    def __init__(self, embed_dim):
        super().__init__()
        self.gamma = nn.Parameter(torch.ones(embed_dim))
        self.beta = nn.Parameter(torch.zeros(embed_dim))
        self.eps = 1e-5

    def forward(self, x):
        mean = x.mean(dim=-1, keepdim=True)
        var = x.var(dim=-1, keepdim=True, unbiased=False)
        norm_x = (x - mean) / torch.sqrt(var + self.eps)
        return self.gamma * norm_x + self.beta
```

<span style="font-size: 16px;">出典：本書 ch02/09_norm_gelu.py</span>

</div>
<div class="col">

- `dim=-1`：最後の次元＝埋め込み次元に沿って平均・分散
- `keepdim=True`：(2, 5, 512) → (2, 5, 1) と次元数を保つ
  → ブロードキャストが正しく働く
- γ（スケール）・β（シフト）は学習可能
  → 出力の分布をモデルが最適化できる
- `nn.LayerNorm` で置き換えてもよい

</div>
</div>

<!--
【目安 1:15】
数式はこうです。各要素から平均μを引くと平均が0になり、標準偏差で割ると分散が1になります。実際は、ゼロ割りを避けるために小さな定数イプシロンを足してから平方根をとります。

大事なのは、そのあとに掛けるγ（ガンマ）と足すβ（ベータ）です。どちらも学習可能なパラメータで、γがスケール、βがシフトの役割をします。正規化で強制的に「平均0、分散1」にしたあと、モデルが必要に応じて分布を調整し直せるようにするためです。初期値は、γが全部1、βが全部0なので、最初はただの正規化として動きます。

コードのポイントは2つです。
1つ目は dim=-1 です。マイナス1は「最後の次元」の意味なので、埋め込み次元に沿って平均と分散を計算します。
2つ目は keepdim=True です。(2, 5, 512) のテンソルで平均をとると、keepdim=Falseでは (2, 5) に潰れますが、Trueなら (2, 5, 1) と次元の数が残ります。そのため、元の (2, 5, 512) との引き算でブロードキャストが正しく働きます。
unbiased=False は、分散をNで割る、つまり不偏分散ではなく標本分散にするという指定です。
なお、PyTorch標準の nn.LayerNorm でも置き換えられます。
-->

---

<!-- class: content-gray show-page -->

## 2.9.3 FFN の構成

![w:900](figs/ffn.svg)

- GPT-2 で採用された 2 層構造の FFN。最後の Dropout で過学習を防ぐ
- 中間層 `hidden_dim` は入力の 4 倍がデフォルト（性能と計算効率のバランスが良いとされる経験的な値）

<!--
【目安 0:45】
次はFFN、フィードフォワードネットワークです。
Attentionが「トークンどうしで情報を混ぜる」部分だとすると、FFNは「各トークンが自分の中で情報を加工する」部分です。全トークンに同じ重みを使いますが、トークンどうしは混ざりません。

構成は、GPT-2で採用された2層構造です。線形層で384次元を4倍の1536次元に広げ、GELUで非線形性を入れ、もう一度線形層で384次元に戻します。最後のDropoutは過学習を防ぐためのものです。
中間層を4倍にするのはGPT-2を含む多くのモデルの標準設定で、本書では「性能と計算効率のバランスが良いとされる経験的な値」と説明されています。いったん広い空間に広げて表現力を確保してから、元の次元に戻すイメージです。
-->

---

<!-- class: content-gray show-page -->

## GELU と FFN の実装

<div class="two-col">
<div class="col">

```python
class GELU(nn.Module):
    def forward(self, x):
        return 0.5 * x * (1 + torch.tanh(
            torch.sqrt(torch.tensor(2.0 / torch.pi)) *
            (x + 0.044715 * torch.pow(x, 3))
        ))

class FFN(nn.Module):
    def __init__(self, x_dim, hidden_dim=None, dropout_rate=0.1):
        super().__init__()
        if hidden_dim is None:
            hidden_dim = int(4 * x_dim)

        self.layers = nn.Sequential(
            nn.Linear(x_dim, hidden_dim),
            GELU(),
            nn.Linear(hidden_dim, x_dim),
            nn.Dropout(dropout_rate)
        )

    def forward(self, x):
        return self.layers(x)
```

<span style="font-size: 16px;">出典：本書 ch02/09_norm_gelu.py</span>

</div>
<div class="col">

<img src="figs/gelu.svg" style="width:92%;height:auto;display:block;margin:0 auto;">

$$
\mathrm{GELU}(x) = x\,\Phi(x) \approx 0.5x\left(1+\tanh\!\left[\sqrt{2/\pi}\,(x+0.044715x^3)\right]\right)
$$

- ReLU より<span class="bold red-text">滑らか</span>で、負の入力にも小さな値を出す → 勾配が流れやすい
- 実装は近似式（`nn.GELU` でもよい）

</div>
</div>

<!--
【目安 1:15】
活性化関数のGELU、Gaussian Error Linear Unitです。右のグラフで、点線がReLU、赤い線がGELUです。
ReLUは0を境にカクッと折れ、負の入力はすべて0になります。GELUは滑らかな曲線で、負の入力にも小さな値、最小でマイナス0.17くらいを出します。そのため勾配の流れがよくなり、深いネットワークの学習が安定する、というのが本書の説明です。

定義は x × Φ(x) です。Φは標準正規分布の累積分布関数で、「入力xを、xが大きいほど高い確率で通す」と解釈できます。ただ、この定義は計算が重いので、実装ではtanhを使った近似式を使います。本書のGELUクラスもこの近似式そのままです。私が確かめたところ、−4から4の範囲で、元の式との差は最大0.0005ほどでした。PyTorch標準の nn.GELU でもかまいません。

左下のFFNクラスは、nn.Sequentialで「Linear → GELU → Linear → Dropout」を順につないでいるだけです。hidden_dimを指定しなければ、入力次元の4倍になります。
-->

---

<!-- class: content-gray show-page -->

## 2.9.4 Transformer ブロックの実装

<div class="two-col">
<div class="col" style="flex: 1;">

<img src="figs/block.svg" style="width:100%;height:auto;display:block;margin:0 auto;">

</div>
<div class="col" style="flex: 1.15;">

```python
class Block(nn.Module):
    def __init__(self, embed_dim, n_head,
                 ff_dim=None, dropout_rate=0.1):
        super().__init__()
        head_dim = embed_dim // n_head
        self.norm1 = LayerNorm(embed_dim)
        self.attn = MultiHeadAttention(
            embed_dim, n_head, head_dim, dropout_rate)
        self.norm2 = LayerNorm(embed_dim)
        self.ffn = FFN(embed_dim, ff_dim, dropout_rate)

    def forward(self, x):
        x = x + self.attn(self.norm1(x))
        x = x + self.ffn(self.norm2(x))
        return x
```

<span style="font-size: 16px;">出典：本書 ch02/09_norm_gelu.py</span>

- `x = x + ...` が残差接続
- `head_dim = embed_dim // n_head`（384 // 6 = 64）
  → ヘッド数を変えても Attention のパラメータ数が一定

</div>
</div>

<!--
【目安 1:15】
ここまでの部品をまとめると、Transformerブロックになります。本書ではBlockクラスです。

forwardの2行が、このブロックのすべてです。
1行目：x = x + attn(norm1(x))。正規化してからAttentionに通し、その結果を元のxに足します。
2行目：x = x + ffn(norm2(x))。同じように、正規化してからFFNに通して足します。
どちらも「x = x + ...」の形で、これが残差接続です。2.4で出てきたとおり、深いネットワークでも勾配が消えにくくなります。
左の図と見比べると、さっきのpre-normの形がそのまま2段重なっているのがわかります。

もう1つ注目したいのが、head_dim = embed_dim // n_head です。1つのヘッドが持つ次元を、埋め込み次元をヘッド数で割った値にしています。本書の設定では384 ÷ 6で64です。こうすると、ヘッドを増やしても1ヘッドあたりの次元が小さくなるだけなので、Attention全体のパラメータ数は変わりません。

ブロックの入力と出力はどちらも (B, C, E) で同じ形です。だから何段でも積み重ねられます。
-->

---

<!-- class: content-gray show-page -->

## 2.10.1 GPT-2 のアーキテクチャ

<div class="two-col">
<div class="col" style="flex: 1.15;">

<img src="figs/gpt2.svg" style="width:100%;height:auto;display:block;margin:0 auto;">

</div>
<div class="col">

**処理の流れ**

1. Embed でトークンIDをベクトルに変換し、PosEmbed を足して Dropout
2. Transformer ブロックを N 回通す
3. LayerNorm → Linear で語彙サイズの次元へ

**データの形**

| 段階 | 形 |
|:--|:--|
| 入力 ids | (B, C) |
| 埋め込み〜ブロック | (B, C, E) |
| 出力 logits | <span class="red-text">(B, C, V)</span> |

- 出力は<span class="bold">ロジット</span>のまま（softmax なし）
  → 学習時は CrossEntropyLoss が softmax を含む

</div>
</div>

<!--
【目安 1:00】
いよいよGPT-2の全体像です。図は下から上に読みます。
1．トークンのID列を、Embed、つまり埋め込み層でベクトルにします。そこにPosEmbed、つまり位置埋め込みを足します。Attentionはそのままでは語順がわからないので、「何番目のトークンか」という情報をここで加えます。最後にDropoutを通します。
2．Transformerブロックを N 回通します。本書では6回です。
3．最後にLayerNormをかけ、Linear層で語彙サイズの次元、つまり語彙1000個それぞれのスコアに変換します。
pre-normはブロックの「入口」で正規化するので、最後のブロックの出力はまだ正規化されていません。そのため、出口にもう1回LayerNormを置いています。

形は、入力が (B, C)、途中はずっと (B, C, E)、出力が (B, C, V) です。

1つ注意点です。出力はソフトマックスをかける前のロジット、つまり各語彙の生のスコアです。学習ではソフトマックスと損失関数が一体になったCrossEntropyLossを使うので、モデル側ではソフトマックスをかけません。
-->

---

<!-- class: content-gray show-page -->

## 2.10.1 GPT クラスの実装

<div class="two-col">
<div class="col">

```python
class GPT(nn.Module):
    def __init__(self, vocab_size, max_context_len, embed_dim,
                 n_head, n_layer, ff_dim, dropout_rate):
        super().__init__()
        self.vocab_size = vocab_size
        # ...（ハイパーパラメータを保存。省略）

        # 埋め込み層
        self.embed = nn.Embedding(vocab_size, embed_dim)
        self.pos_embed = nn.Embedding(max_context_len, embed_dim)
        self.dropout = nn.Dropout(dropout_rate)

        # Transformerブロック
        self.blocks = nn.ModuleList([
            Block(embed_dim, n_head, ff_dim, dropout_rate)
            for _ in range(n_layer)
        ])

        # 出力層
        self.norm = nn.LayerNorm(embed_dim)
        self.unembed = nn.Linear(embed_dim, vocab_size)
```

</div>
<div class="col">

```python
    def forward(self, ids):
        B, C = ids.shape  # B: バッチサイズ、C: コンテキスト長
        device = ids.device

        # 埋め込み
        pos = torch.arange(0, C, dtype=torch.long, device=device)
        emb = self.embed(ids)
        pos_emb = self.pos_embed(pos)
        x = self.dropout(emb + pos_emb)

        # Transformerブロック
        for block in self.blocks:
            x = block(x)
        x = self.norm(x)

        # 出力
        logits = self.unembed(x)  # (B, C, vocab_size)
        return logits
```

- `nn.ModuleList`：中のパラメータがモデルに自動登録される
  → `model.parameters()` や `model.to(device)` が正しく動く

<span style="font-size: 16px;">出典：本書 ch02/10_gpt2.py（一部省略）</span>

</div>
</div>

<!--
【目安 1:15】
コードで見ていきます。左が __init__ です。
最初にハイパーパラメータをself に保存しています。スライドでは省略しましたが、これはあとで保存・読み込みのときに使います。
次に層を用意します。トークン用の embed と位置用の pos_embed は、どちらも nn.Embedding です。pos_embedは最大コンテキスト長ぶんの行を持ちます。
Transformerブロックは nn.ModuleList で6個並べます。普通のPythonリストとの違いは、中のモジュールのパラメータがモデルに自動で登録されることです。そのため model.parameters() や model.to(device) が正しく動きます。普通のリストに入れると、オプティマイザがパラメータを見つけられないという事故が起きます。
出力層は、最後の正規化 norm と、語彙サイズに戻す unembed です。名前のとおり「埋め込みの逆」をする層です。

右が forward です。ids.shape から B と C を取り出します。ここでもCはコンテキスト長です。
torch.arange(0, C) で 0, 1, 2, … という位置番号を作り、位置埋め込みに通します。トークン埋め込みと足して、Dropout、ブロック6段、LayerNorm、unembedの順に通せば、(B, C, vocab_size) のロジットが出ます。
-->

---

<!-- class: content-gray show-page -->

## 2.10.2 モデルの改良①：重み共有（Weight tying）

![w:660](figs/tying.svg)

```python
# 重み共有（__init__ 内）
self.embed.weight = self.unembed.weight
```

- `nn.Linear` は内部で重みを転置して計算する → どちらも形状 (vocab_size, embed_dim) で、<span class="bold">そのまま共有できる</span>
- 埋め込み空間と語彙空間で一貫した表現を学習でき、パラメータ数とメモリも減る

<!--
【目安 1:00】
ここから2つの改良です。1つ目は重み共有、weight tyingです。
入力側のembedは「トークンID → ベクトル」、出力側のunembedは「ベクトル → 各トークンのスコア」で、ちょうど逆向きの変換です。そこで、この2つに同じ重み行列を使います。
出力側で何をしているかというと、最後のベクトルhと、各単語の埋め込みベクトルとの内積をとっています。つまり「いまの文脈ベクトルに一番近い単語」ほどスコアが高くなる、という形になります。

実装は1行で、self.embed.weight = self.unembed.weight です。理論上は転置の関係ですが、PyTorchの nn.Linear は内部で重みを転置して計算するので、どちらも同じ (vocab_size, embed_dim) の形のまま共有できます。

効果は2つです。埋め込み空間と語彙空間で一貫した表現を学べること、そして独立したパラメータが減ってメモリが節約できることです。本書の設定では 1000 × 384 で、38万4000個減ります。
-->

---

<!-- class: content-gray show-page -->

## 2.10.2 モデルの改良②：重みの初期化

<div class="two-col">
<div class="col">

```python
class GPT(nn.Module):
    def __init__(...):
        # ...（省略）

        # 重みの初期化
        self.apply(self._init_weights)

    def _init_weights(self, module):
        if isinstance(module, nn.Linear):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)
            if module.bias is not None:
                torch.nn.init.zeros_(module.bias)
        elif isinstance(module, nn.Embedding):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)
```

<span style="font-size: 16px;">出典：本書 ch02/10_gpt2.py</span>

</div>
<div class="col">

- `nn.Linear` と `nn.Embedding` の重みを<span class="bold">平均 0・標準偏差 0.02</span> の正規分布で初期化（BERT・GPT と同じ。Devlin+ 2019）
- 小さな標準偏差で、深いネットワークの勾配の問題を和らげる
- `apply`：すべてのサブモジュールに関数を再帰的に適用

<br>

<span class="bold">GPT-2 本来の初期化との違い</span>

- GPT-2 論文は、深い層ほど残差接続で値がたまる問題に対し、残差層のスケーリング補正を入れている
- 本書では簡潔さを優先して省略

</div>
</div>

<!--
【目安 1:00】
2つ目の改良は重みの初期化です。ディープラーニングでは、重みの初期値が学習の成否を左右します。
BERTやGPTと同じように、すべての nn.Linear と nn.Embedding の重みを、平均0、標準偏差0.02の正規分布で初期化します。バイアスがあれば0にします。標準偏差を小さくしておくことで、深いネットワークで起きる勾配の問題を和らげ、学習を安定させます。

実装では nn.Module の apply メソッドを使います。apply に関数を渡すと、モデルの中のすべてのサブモジュールに、再帰的にその関数が適用されます。_init_weights の中で、Linear と Embedding を isinstance で見分けて初期化しています。

補足として、本物のGPT-2はもう一工夫しています。層が深くなると、残差接続で値がどんどん足し込まれて大きくなるので、残差層の初期値をスケーリングして補正しています。本書では、わかりやすさを優先してこの補正を省いています。
-->

---

<!-- class: content-gray show-page -->

## 2.10.3 モデルの保存と読み込み

<div class="two-col">
<div class="col">

```python
def save(self, file_path):
    checkpoint = {
        'model_state_dict': self.state_dict(),
        'vocab_size': self.vocab_size,
        'max_context_len': self.max_context_len,
        'embed_dim': self.embed_dim,
        'n_head': self.n_head,
        'n_layer': self.n_layer,
        'ff_dim': self.ff_dim,
        'dropout_rate': self.dropout_rate,
    }
    torch.save(checkpoint, file_path)
```

- 重み（state_dict）と<span class="bold">ハイパーパラメータ</span>を1つのディクショナリにまとめて保存

</div>
<div class="col">

```python
@classmethod
def load_from(cls, file_path, device='cpu'):
    checkpoint = torch.load(file_path, map_location=device)

    model = cls(
        vocab_size=checkpoint['vocab_size'],
        # ...（ほかのハイパーパラメータも同様。省略）
        dropout_rate=checkpoint['dropout_rate']
    )
    # 重みの読み込み
    model.load_state_dict(checkpoint['model_state_dict'])
    model.to(device)

    return model
```

- <span class="bold blue-text">classmethod</span>：保存したハイパーパラメータからモデルを作り直し、重みを読み込む
- `map_location`：CPU・GPU など好きなデバイスに読み込める

<span style="font-size: 16px;">出典：本書 ch02/10_gpt2.py（一部省略）</span>

</div>
</div>

<!--
【目安 0:50】
次は、学習したモデルを保存して読み込む機能です。3章で学習を始めると、途中経過や学習済みモデルを残す必要があるので、ここで用意しておきます。

左の save では、重み、つまり state_dict と、vocab_size や n_layer などのハイパーパラメータを、1つのディクショナリにまとめて torch.save します。重みだけを保存すると、読み込むときに同じ形のモデルを作るための設定がわからなくなるので、設定も一緒に保存するのがポイントです。

右の load_from は、@classmethod、つまりクラスメソッドです。インスタンスがなくても GPT.load_from("ファイル名") と呼べ、保存しておいたハイパーパラメータで cls(...) としてモデルを作り直し、重みを読み込んで返します。
map_location を指定すると、GPUで学習したモデルをCPUで読み込むといった、デバイスの切り替えもできます。
-->

---

<!-- class: content-gray show-page -->

## 2.10.4 動作確認

<div class="two-col">
<div class="col">

```python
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
```

```text
出力形状: torch.Size([1, 256, 1000])
```

<span style="font-size: 16px;">出典：本書 ch02/10_gpt2.py</span>

</div>
<div class="col">

- 出力は (バッチサイズ, コンテキスト長, 語彙サイズ)：256 個の位置ごとに語彙 1000 個分のスコア

**このモデルのパラメータ数（コードの構成から計算）**

<div style="font-size: 18px; line-height: 1.1;">

| 部分 | パラメータ数 |
|:--|--:|
| MultiHeadAttention（バイアスなし） | 589,824 |
| FFN | 1,181,568 |
| LayerNorm × 2 | 1,536 |
| <span class="bold">ブロック 1 つ</span> | <span class="bold">1,772,928</span> |
| ブロック × 6 | 10,637,568 |
| embed（unembed と共有） | 384,000 |
| pos_embed | 98,304 |
| 最後の LayerNorm＋unembed のバイアス | 1,768 |
| <span class="bold red-text">合計</span> | <span class="bold red-text">11,121,640</span> |

</div>

<span style="font-size: 16px;">重み共有がなければ 11,505,640（+384,000）</span>

</div>
</div>

<!--
【目安 1:15】
最後に動作確認です。ハイパーパラメータは、語彙1000、最大コンテキスト長256、埋め込み次元384、ヘッド6、層6、FFNの隠れ層は4倍の1536、ドロップアウト率0.1です。
長さ256のランダムなID列を1本入れると、出力形状は [1, 256, 1000] になります。バッチサイズ、コンテキスト長、語彙サイズの順で、256個の位置それぞれについて、語彙1000個ぶんのスコアが出ています。期待どおりです。まだ学習前なので、中身の値はでたらめです。

右の表は、このモデルのパラメータ数です。本書には数値が載っていないので、本書のコードの構成から私が計算しました。
ブロック1つあたり約177万で、そのうち約3分の2がFFNです。マルチヘッドアテンションは、Q・K・V・出力の4つの行列がバイアスなしなので、384 × 384 × 4 で約59万です。
それを6段積み、埋め込みなどを足すと、合計で 11,121,640、約1,100万パラメータです。重み共有をしなければ38万4000個増えます。
試すときは sum(p.numel() for p in model.parameters()) で確かめられます。共有された重みは1回だけ数えられます。
-->

---

<!-- class: content-gray show-page -->

## GPT-2 の 4 つのサイズと本書のモデル

| サイズ | パラメータ数 | 層数 | 埋め込み次元 | ヘッド数 |
|:--|--:|--:|--:|--:|
| Small | 124M | 12 | 768 | 12 |
| Medium | 350M | 24 | 1024 | 16 |
| Large | 774M | 36 | 1280 | 20 |
| XL | 1.5B | 48 | 1600 | 25 |
| <span class="red-text">本書のモデル</span> | <span class="red-text">約 11M</span> | <span class="red-text">6</span> | <span class="red-text">384</span> | <span class="red-text">6</span> |

<br>

- 層数と埋め込み次元を増やして、段階的に大きくする設計
- 本書は計算コストを抑えるため、Small よりさらに小さいサイズを使う

<span style="font-size: 16px;">GPT-2 の数値は本書の表より。本書のモデルのパラメータ数は前のスライドの計算値</span>

<!--
【目安 0:45】
参考までに、オリジナルのGPT-2には4つのサイズがあります。Smallが1億2400万パラメータで、12層、768次元、12ヘッドです。そこからMedium、Large、XLと、層数と埋め込み次元を増やして段階的に大きくしていき、XLは15億パラメータ、48層、1600次元です。
構造はまったく同じで、ハイパーパラメータを変えるだけでサイズを変えられる。ここがTransformerの扱いやすいところです。

本書のモデルは、計算コストを抑えるためSmallよりさらに小さく、6層、384次元、6ヘッドで、パラメータ数は約1,100万です。Smallの10分の1以下なので、手元の環境でも学習を試せる大きさです。
-->

---

<!-- class: content-gray show-page -->

## まとめ

<div class="two-col">
<div class="col">

**2.9 Transformer ブロック**

- LayerNorm：トークンごとに埋め込み次元の方向で正規化。γ・β は学習可能
- pre-norm：Attention・FFN の前に正規化すると学習が安定しやすい
- FFN：4 倍に広げて戻す 2 層構造。活性化は GELU
- `Block`：`x = x + attn(norm1(x))`、`x = x + ffn(norm2(x))`

</div>
<div class="col">

**2.10 GPT-2**

- Embed＋PosEmbed → Block × N → LayerNorm → unembed
- 出力は softmax 前のロジット (B, C, V)
- 改良：重み共有と N(0, 0.02²) の初期化
- `save` / `load_from` で重みとハイパーパラメータを保存・復元

<br>

<span class="bold blue-text">次回（3章）：このGPT-2を学習させる（事前学習と事後学習）</span>

</div>
</div>

<!--
【目安 0:45】
まとめです。
2.9では、Transformerブロックを作りました。LayerNormは、トークンごとに埋め込み次元の方向で正規化し、γとβで調整します。それをAttentionとFFNの前に置くpre-normにすると、学習が安定しやすくなります。FFNは4倍に広げて戻す2層構造で、活性化はGELUです。この2つを残差接続でつないだのがBlockです。
2.10では、埋め込み、ブロック6段、LayerNorm、unembedをつないでGPT-2を完成させ、重み共有と初期化の改良、保存・読み込みの機能を加えました。

これで2章は終わりです。トークナイザから始めて、Attention、マルチヘッド、Transformerブロックとすべての部品がそろい、現代のLLMの土台であるGPT-2ができました。次の3章では、このモデルを実際に学習させます。事前学習と事後学習です。
ご清聴ありがとうございました。質問があればどうぞ。
-->

---

<!-- class: content-gray show-page -->

## 参考文献

- 斎藤康毅『ゼロから作るDeep Learning ❻ ―LLM編』オライリー・ジャパン
- A. Radford et al., "Language Models are Unsupervised Multitask Learners," 2019.（GPT-2）
- A. Karpathy, nanoGPT, 2023. https://github.com/karpathy/nanoGPT
- A. Vaswani et al., "Attention Is All You Need," NeurIPS 2017.
- Q. Wang et al., "Learning Deep Transformer Models for Machine Translation," ACL 2019.
- R. Xiong et al., "On Layer Normalization in the Transformer Architecture," ICML 2020.
- J. Devlin et al., "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding," NAACL 2019.
- D. Hendrycks, K. Gimpel, "Gaussian Error Linear Units (GELUs)," 2016.

<!--
【質問対応のメモ】
・pre-normとpost-normの比較：Wang+ 2019、Xiong+ 2020
・初期化の標準偏差0.02：Devlin+ 2019（BERT）。GPT-2の残差スケーリングは Radford+ 2019
・GELUの原論文：Hendrycks & Gimpel 2016
・本書の実装は nanoGPT（Karpathy）を参考にしている

想定される質問：
Q. pre-normなら、なぜ最後にLayerNormが要るのか？
A. ブロックの入口でしか正規化しないので、最後のブロックの出力は正規化されていないため。
Q. 重み共有で、学習の勾配はどうなるのか？
A. 同じテンソルなので、入力側と出力側の両方からの勾配が足し合わされて更新される。
Q. nn.LayerNormと自作版の違いは？
A. 計算は同じ。nn.LayerNormも学習可能なweightとbiasを持ち、epsのデフォルトも1e-5。
-->
