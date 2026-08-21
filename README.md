# Linear Regression from Scratch / 線形回帰のスクラッチ実装

Two NumPy exercises that implement linear regression and gradient descent directly, without using a machine-learning model library.

機械学習モデルのライブラリを使わず、NumPy で線形回帰と勾配降下法を直接実装した 2 つの学習用プログラムです。

## Exercises / プログラム

- `linearregression.py`: one-dimensional regression with learned weight and bias / 重みとバイアスを学習する 1 変数線形回帰
- `linearregression_1.py`: two-feature regression using vector operations / ベクトル演算を使った 2 変数線形回帰

The original filenames and source code are intentionally preserved as learning snapshots.

学習時点の記録として、元のファイル名とソースコードを変更せずに保持しています。

## Setup / セットアップ

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Run / 実行方法

```bash
python3 linearregression.py
python3 linearregression_1.py
```

## Learning focus / 学習ポイント

- The prediction rule `y = Xw + b` / 予測式 `y = Xw + b`
- Mean squared error / 平均二乗誤差
- Gradients for weights and bias / 重みとバイアスの勾配
- Iterative parameter updates / 反復によるパラメータ更新
- NumPy vector and matrix operations / NumPy のベクトル・行列演算

## Current limitations / 現在の制限

- The scripts use tiny, fixed datasets for learning. / 学習用の小さな固定データを使用しています。
- They do not include train/test splitting or automated tests. / 学習・テスト分割や自動テストはありません。
- They are educational scripts, not production prediction tools. / 本番用の予測ツールではなく、教育目的のスクリプトです。

## Provenance / 制作情報

The two Python exercises are Kanata Araki's original learning work. The repository packaging and bilingual README were prepared with AI assistance. No open-source license is granted.

2 つの Python プログラムは、荒木奏多が学習の過程で作成したオリジナル作品です。リポジトリの整理とバイリンガル README には AI の支援を利用しています。オープンソースライセンスは付与していません。
