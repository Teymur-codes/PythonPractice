try:
    x = int(input("Введите свой возраст: "))
    if x < 0:
        print("Возраст не может быть отрицательным!")
    else:
        y = input("У вас есть права администратора? (True или False): ")
        if y == "True":
            y = True
        else:
            y = False

        if x >= 18 and y == True:
            print("Доступ к панели управления разрешен")
        elif x >= 18 and y == False:
            print("Доступ к панели управления ограничен - недостаточно прав")
        elif x < 18 and y == True:
            print("Доступ запрещен - возраст меньше 18 лет")
        else:
            print("Доступ запрещен")
except ValueError:
    print("Ошибка! Введите целое число")