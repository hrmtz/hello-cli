"""
ウイルス増殖シミュレーション問題

ウイルスの増殖をシミュレートしてください。
初期個体数から始まり、各日ごとに増殖率に応じて個体数が増加します。
指定された日数後の個体数を返します。

個体数の計算式: population = initial_population * (1 + growth_rate) ^ days
（小数点以下は切り捨て）

引数:
    initial_population (int): 初期個体数
    growth_rate (float): 1日あたりの増殖率（0.0 ~ 1.0）
    days (int): シミュレーション日数

戻り値:
    int: 指定日数後の個体数（小数点以下切り捨て）

例:
    >>> virus_simulation(100, 0.5, 3)
    337
    
    >>> virus_simulation(10, 0.1, 5)
    16
    
    >>> virus_simulation(1000, 0.2, 0)
    1000
    
    >>> virus_simulation(50, 0.3, 10)
    689
"""


def virus_simulation(initial_population, growth_rate, days):
    pass
