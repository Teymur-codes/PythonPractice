text = input("Введите предложение: ").lower()
print(len(text))
print(len(text.split()))
if "python" in text:
    print("Вы упомянули Python")
else:
    print("Попробуйте упомянуть Python")
if text[-1] == "?" or text[-1] == "!":
    print("Это восклицательное или вопросительное предложение")