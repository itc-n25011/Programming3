
import random

# 勝ち・負け・あいこの回数
win = 0
lose = 0
draw = 0

# じゃんけんを繰り返す
while True:
    print("勝ち:", win, "負け:", lose, "あいこ:", draw)

    # プレイヤーの入力
    while True:
        player = input("じゃんけん！ r(グー) p(パー) s(チョキ) q(終了)：")

        if player == "q":
            print("ゲームを終了します")
            exit()
        elif player in ["r", "p", "s"]:
            break
        else:
            print("r、p、s、qのどれかを入力してください")

    # プレイヤーの手を表示
    hands = {"r": "グー", "p": "パー", "s": "チョキ"}
    print("あなた:", hands[player])

    # コンピュータの手をランダムに決める
    computer = random.choice(["r", "p", "s"])
    print("コンピュータ:", hands[computer])

    # 勝敗判定
    if player == computer:
        print("あいこです")
        draw += 1
    elif (player == "r" and computer == "s") or \
         (player == "p" and computer == "r") or \
         (player == "s" and computer == "p"):
        print("あなたの勝ちです！")
        win += 1
    else:
        print("あなたの負けです")
        lose += 1

    print()

