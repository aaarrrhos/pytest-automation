a = float(input("Введите сумму продажи: "))

if a > 0:
    if a > 25000:
        disc = a * 0.3
    elif a > 15000:
        disc = a * 0.2
    elif a > 5000:
        disc = a * 0.12
    else:
        disc = a * 0.05
    print("Скидка: ", disc)
    print("Сумма с учетом скидки : ", a - disc)
else:
    print("Некорректная сумма")
    