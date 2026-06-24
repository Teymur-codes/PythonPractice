password = input("Введите пароль: ")

# Проверка на цифру 
has_digit = False
for char in password:
    if char.isdigit():
        has_digit = True
        break
if len(password) < 8:
    print("Пароль слишком короткий")
elif not has_digit:
    print("В пароле нет цифр")
elif password.upper == "PASSWORD" or password == "12345678":
    print("Пароль слишком простой")
else:
    print("Пароль надежный")

