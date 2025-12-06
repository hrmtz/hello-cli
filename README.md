# Python Phase1 練習リポジトリ

## 目的

このリポジトリは、Pythonの基礎体力を養成するための練習用リポジトリです。
アルゴリズムの基本問題を通じて、プログラミングの基礎力を身につけることを目的としています。

## 重要な注意事項

**⚠️ 解答コードは含まれていません。自分で実装してください。**

各問題には以下が含まれています：
- 問題の説明（日本語のdocstring）
- 関数のシグネチャ（引数と戻り値の型）
- 入出力の例

自分の力で考え、実装することで、プログラミングスキルが向上します。

## 問題一覧

`exercises/` ディレクトリには以下の10問が用意されています：

1. **ex_01_fizzbuzz.py** - FizzBuzz問題
2. **ex_02_remove_duplicates.py** - 重複除去
3. **ex_03_manual_max_min.py** - 手動max/min
4. **ex_04_rle.py** - Run-Length Encoding（連長圧縮）
5. **ex_05_binary_search.py** - 二分探索
6. **ex_06_factorial.py** - 階乗計算
7. **ex_07_matrix_transpose.py** - 行列転置
8. **ex_08_simple_hash.py** - 簡易ハッシュ関数
9. **ex_09_word_frequency.py** - 単語頻度カウント
10. **ex_10_virus_simulation.py** - ウイルス増殖シミュレーション

## 使い方

### 1. 問題を読む

各ファイルを開いて、問題の説明と入出力例を確認してください。

```bash
cat exercises/ex_01_fizzbuzz.py
```

### 2. 実装する

`pass` となっている部分に、自分で実装を書いてください。

### 3. テストする

`tests/` ディレクトリにテストファイルが用意されています。
pytest を使ってテストを実行できます。

```bash
# pytestのインストール（まだの場合）
pip install pytest

# 全テストの実行
pytest

# 特定の問題のテストのみ実行
pytest tests/test_01_fizzbuzz.py
```

最初はすべてのテストが失敗しますが、実装が正しければテストをパスするようになります。

## 学習のヒント

- まずは簡単な問題から始めましょう（FizzBuzzや階乗など）
- わからない場合は、紙に書いて手で計算してみると理解が深まります
- 一度解けた問題も、別の方法で実装してみると良い練習になります
- テストを見て、どのような入力に対してどのような出力が期待されているか確認しましょう

## 環境構築

```bash
# Pythonのバージョン確認（3.8以上推奨）
python --version

# 仮想環境の作成（推奨）
python -m venv venv
source venv/bin/activate  # Windowsの場合: venv\Scripts\activate

# pytestのインストール
pip install pytest
```

頑張ってください！ 🚀