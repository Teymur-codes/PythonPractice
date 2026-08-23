all_attempts = 0
while True:
    import random

    secret = random.randint (1, 100)
    attempts = 0
    x = input("Это игра угадай число\nЯ загадал число от 1 до 100\nСыграем?\nВведите 'да' или 'выход': ")
    if x == "выход":
        print("До встречи")
        break
    while True:
        try:
            guess = int(input("Введите число: "))
            attempts += 1
            all_attempts += 1
            if guess > secret + 25 or guess < secret - 25:
                print("Холодно")
            elif guess > secret + 10 or guess < secret - 10:
                print("Теплее")
            elif guess > secret + 5 or guess < secret - 5:
                print("Горячо")
            elif guess == secret:
                print(f"Поздравляю! Ты выиграл за {attempts} попыток")
                print(f"Общее число попыток: {all_attempts}")
                break
            else:
                print("Ты уже рядом!")
        except ValueError:
           print("Ошибка: нужно ввести натуральное число! Попробуйте снова")