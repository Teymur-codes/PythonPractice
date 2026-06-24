surname = input("Введите фамилию: ").lower()
name = input("Введите имя: ").lower()

login = surname[:3] + name[0]

print(login)
print("Длина логина: ", len(login))
print("Код первого символа: ", ord(login[0]))
print(f"Привет, {surname} {name}!\nТвой логин: {login}")