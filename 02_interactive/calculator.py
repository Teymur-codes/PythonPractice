while True:
    znak = input("Введите действие или 'выход' для завершения: ")
    if znak == "выход":
        print("До встречи!")
        break
    try:
       a = float(input("Введите первое число: "))
       b = float(input("Введите второе число: "))
    except ValueError:
       print("Ошибка: нужно ввести число! Попробуйте снова")
       continue
    if znak == "+":
       print(a+b)
    elif znak == "-":
       print(a-b)
    elif znak == "*":
       print(a*b)
    elif znak == "**":
       print(a**b)
    elif znak == "/":
      if b == 0:
        print("На ноль делить нельзя")
      else:
        print(a/b)
    elif znak == "//":
      if b == 0:
        print("На ноль делить нельзя")
      else:
        print(a//b)
    elif znak == "%":
      if b == 0:
        print("На ноль делить нельзя")
      else:
        print(a%b)
    else:
     print("Нет такой операции")