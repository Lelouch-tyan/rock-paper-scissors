import random

ugrok = 0
ai = 0

print("камень > ножницы, ножницы > бумага, бумага > камень")

while ugrok < 3 and ai < 3:
    player = input("камень, ножницы или бумага: ").lower().strip()
    if player not in ("камень", "ножницы", "бумага"):
        print("Такого варианта нет, попробуй ещё раз.")
        continue

    computer = random.choice(["камень", "ножницы", "бумага"])
    print("Компьютер:", computer)

    if player == computer:
        print("Ничья (Не честно)")
    elif (
        (player == "камень" and computer == "ножницы")
        or (player == "ножницы" and computer == "бумага")
        or (player == "бумага" and computer == "камень")
    ):
        print("Я виноград")
        ugrok += 1
    else:
        print("ИИ выиграл")
        ai += 1

    print(f"Счёт: Игрок {ugrok} : {ai} ИИ\n")

if ugrok > ai:
    print("Я виноград! Победа в матче!")
else:
    print("Не честный проигрыш")
