# GPT-2 を実装して動かす（『ゼロから作るDeep Learning ❻』2.9–2.10）

KaiRA（京都大学人工知能研究会）の輪読会で担当した、『ゼロから作るDeep Learning ❻ ―LLM編』（斎藤康毅著、オライリー・ジャパン）2章の **2.9 Transformerブロック** と **2.10 GPT-2** の発表資料と、実際に動かして確かめた実験コードです。

- 発表：KaiRA 輪読会 2026/12/17
- 担当：神原 みちる（京都大学 総合人間学部 4回）
- 書籍の公式リポジトリ：[oreilly-japan/deep-learning-from-scratch-6](https://github.com/oreilly-japan/deep-learning-from-scratch-6)

## ディレクトリ構成

```
.
├── gpt2/                 # モデル本体（本書のコードを公式リポジトリから引用）
│   └── model.py          #   MultiHeadAttention, LayerNorm, GELU, FFN, Block, GPT
├── experiments/          # スライドの内容を 1 つずつ確かめる実験
│   ├── 01_layernorm.py
│   ├── 02_gelu.py
│   ├── 03_block.py
│   ├── 04_gpt2_forward.py
│   ├── 05_param_count.py
│   ├── 06_weight_tying.py
│   ├── 07_save_load.py
│   ├── 08_prenorm_vs_postnorm.py   # 追加実験（本書にはない）
│   └── 09_tiny_train.py            # 追加実験（本書にはない）
├── docs/
│   ├── figures/          # 実験で作った図
│   └── logs/             # 各実験の実行結果（そのままの出力）
├── slides/               # 発表スライド（Marp）とスピーカーノート
│   ├── slide.md / slide.pdf
│   ├── speaker_notes.md
│   └── figs/             # スライド用の図（make_figs.py で生成）
└── outputs/              # 保存したモデルなど（git 管理外）
```

## 動かし方

Python 3.10 以上と PyTorch 2.x を使います。GPU は不要です（CPU で全部動きます）。

```bash
pip install -r requirements.txt

python experiments/04_gpt2_forward.py   # 本書 2.10.4 の動作確認
python experiments/05_param_count.py    # パラメータ数の内訳
```

`experiments/` のスクリプトは、どのフォルダから実行しても動きます。

## 実験と結果

実行環境：Python 3.13、PyTorch 2.15（CPU）。出力の全文は [`docs/logs/`](docs/logs/) にあります。

| # | 確かめたこと | 結果 |
|:--|:--|:--|
| 01 | 自作 LayerNorm と `nn.LayerNorm` の一致 | 最大誤差 4.8e-7。正規化後はトークンごとに平均 0・分散 1。1 トークンだけ入れても結果は同じ（長さに依存しない） |
| 02 | 本書の GELU（tanh 近似）と厳密な定義の差 | [-4, 4] で最大 4.7e-4。最小値は x ≈ -0.75 で -0.17 |
| 03 | Block の形と Causal マスク | 入出力とも (2, 16, 384)。10 番目以降のトークンを変えても 0–9 番目の出力は完全に同じ。n_head を 1/2/6/12 と変えても Attention のパラメータ数は 589,824 で一定 |
| 04 | 本書 2.10.4 の動作確認 | `torch.Size([1, 256, 1000])`。学習前の損失 6.999 ≈ ln 1000 = 6.908 |
| 05 | パラメータ数 | **11,121,640**（スライドの計算値と一致）。重み共有なしなら 11,505,640 |
| 06 | 重み共有 | `embed.weight is unembed.weight` が True。勾配は入力側と出力側の両方から入る |
| 07 | save / load_from | 保存前後で出力の誤差 0。重み共有も保たれる |
| 08 | pre-norm と post-norm（追加実験） | 下の「注意」を参照 |
| 09 | 小さな GPT を文字単位で学習（追加実験） | 損失 5.11（≈ ln V = 5.15）→ 0.22。学習後は本書のコードに似た Python を生成 |

### 09：小さな GPT を少しだけ学習

![学習曲線](docs/figures/tiny_train_loss.png)

4 層・128 次元・約 82 万パラメータの GPT を、`gpt2/model.py` の文字列（約 6,800 文字）で 1,500 ステップ学習しました（CPU で約 4 分）。データがとても小さいので、ほぼ丸暗記です。「2 章で作ったモデルが学習できる形になっていること」の確認にとどまります。本格的な学習は本書 3 章の内容です。

### 08：pre-norm と post-norm（注意：論文と逆の結果）

![pre-norm と post-norm](docs/figures/prenorm_vs_postnorm_loss.png)

12 層の小さな GPT で、学習率 warmup なしのまま pre-norm と post-norm を比べました。**この小さな設定では、post-norm のほうが速く損失が下がりました**（300 ステップ後の損失：学習率 1e-3 で pre-norm 2.19 / post-norm 0.45、3e-3 で 2.86 / 0.36）。

本書や Xiong+ 2020 の「pre-norm のほうが学習が安定しやすい」とは逆の結果です。ただし、この実験は次の点でかなり限定的です。

- モデル（128 次元）もデータ（約 6,800 文字）も非常に小さく、学習も 300 ステップだけ
- 1 つのシード・2 つの学習率しか試していない
- pre-norm の不安定さの改善が効いてくるのは、より深い・大きいモデルや高い学習率の場合とされる

「小さな規模では pre-norm の利点は見えにくく、むしろ序盤の学習が遅いこともある」という観察として載せています。結論を出すには、規模やシードを変えた比較が必要です。

## スライド

[`slides/slide.pdf`](slides/slide.pdf) が発表資料、[`slides/speaker_notes.md`](slides/speaker_notes.md) がスピーカーノートです。`slides/slide.md` は KaiRA の Marp テンプレートで書いていて、次のコマンドで PDF にできます。

```bash
cd slides
npx @marp-team/marp-cli slide.md --html --allow-local-files --pdf -o slide.pdf
```

## ライセンスと出典

- `gpt2/model.py` のコードは、書籍の公式リポジトリ [oreilly-japan/deep-learning-from-scratch-6](https://github.com/oreilly-japan/deep-learning-from-scratch-6) からの引用です（MIT ライセンス）。
  - MultiHeadAttention：`codebot/model.py`
  - LayerNorm, GELU, FFN, Block：`ch02/09_norm_gelu.py`
  - GPT：`ch02/10_gpt2.py`
- スライドのコード例も同じ公式リポジトリのコードです。
- それ以外（実験スクリプト、スライドの本文と図、スピーカーノート）は MIT ライセンスで公開します。詳しくは [LICENSE](LICENSE) を参照してください。

## 参考文献

- 斎藤康毅『ゼロから作るDeep Learning ❻ ―LLM編』オライリー・ジャパン, 2026.
- A. Radford et al., "Language Models are Unsupervised Multitask Learners," 2019.
- A. Karpathy, nanoGPT. https://github.com/karpathy/nanoGPT
- Q. Wang et al., "Learning Deep Transformer Models for Machine Translation," ACL 2019.
- R. Xiong et al., "On Layer Normalization in the Transformer Architecture," ICML 2020.
- J. Devlin et al., "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding," NAACL 2019.
- D. Hendrycks, K. Gimpel, "Gaussian Error Linear Units (GELUs)," 2016.
