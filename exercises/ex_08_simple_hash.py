"""
簡易ハッシュ関数問題

文字列から簡単なハッシュ値を計算してください。
各文字のASCIIコードを合計し、指定されたサイズで剰余を取ります。

引数:
    text (str): ハッシュ値を計算する文字列
    table_size (int): ハッシュテーブルのサイズ（デフォルト: 100）

戻り値:
    int: ハッシュ値 (0 から table_size-1 の範囲)

例:
    >>> simple_hash("hello", 100)
    32
    
    >>> simple_hash("world", 100)
    52
    
    >>> simple_hash("", 100)
    0
    
    >>> simple_hash("test", 10)
    8
"""


def simple_hash(text, table_size=100):
    pass
