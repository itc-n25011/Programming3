
import random

# 1〜20の乱数を発生させる
r = random.randint(1, 20)

# 6回繰り返す
for i in range(1, 7):
    n = int(input("1〜20の数を入力してください："))

    if n < r:
        print("あなたの推定値は小さいです")
    elif n > r:
        print("あなたの推定値は大きいです")
    else:
        break

# 結果を表示する
if n == r:
    print(f"当たり！ {i}回で当てました！")
else:
    print(f"残念！ 正解は{r}でした")

