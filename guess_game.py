import os
import random
import sys

SCORE_FILE = "best_score.txt"
MAX_TRIES = 5

if os.path.exists(SCORE_FILE):
    with open(SCORE_FILE, "r") as file:
        best_score = int(file.read())
else:
    best_score = None

level = input("難易度を選択してください（1 / 2 / 3）：")
if level == "1":
    max_number = 20
elif level == "2":
    max_number = 100
elif level == "3":
    max_number = 500
else:
    print("無効な選択です。")
    sys.exit()

while True:
    answer = random.randint(1, max_number)
    count = 0
    while True:
        text = input(f"数字を入力してください(1-{max_number})：")
        try:
            guess = int(text)
        except ValueError:
            print("数字を入力してください。")
            continue

        count += 1
        if guess < answer:
            print("もっと大きい！")
        elif guess > answer:
            print("もっと小さい！")
        else:
            print(f"正解です！試行回数は {count} 回です。")
            if best_score is None or count < best_score:
                best_score = count
                with open(SCORE_FILE, "w") as file:
                    file.write(str(best_score))
            print(f"現在の最高記録は {best_score} 回")
            break

        if count == MAX_TRIES:
            print(f"失敗です。正解は {answer} でした。GG")
            break

    again = input("continue?(y/n)：")
    if again == "n":
        break
