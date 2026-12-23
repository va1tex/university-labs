packets = input("Введите последовательность из 0 и 1 (не менее 5 символов): ")

if len(packets) < 5:
    print("Ошибка: длина строки должна быть не меньше 5!")
else:
    valid = True
    for char in packets:
        if char != "0" and char != "1":
            valid = False

    if not valid:
        print("Неверный ввод. Используйте только символы '0' и '1'!")
    else:
        total = len(packets)
        lost = packets.count("0")

        max_streak = 0
        current_streak = 0
        for packet in packets:
            if packet == "0":
                current_streak = current_streak + 1
                if current_streak > max_streak:
                    max_streak = current_streak
            else:
                current_streak = 0

        loss_percent = (lost / total) * 100

        if loss_percent <= 1:
            quality = "отличное"
        elif loss_percent <= 5:
            quality = "хорошее"
        elif loss_percent <= 10:
            quality = "удовлетворительное"
        elif loss_percent <= 20:
            quality = "плохое"
        else:
            quality = "критическое состояние сети"

        print(f"Общее количество пакетов: {total}")
        print(f"Количество потерянных пакетов: {lost}")
        print(f"Длина самой длинной последовательности потерянных пакетов: {max_streak}")
        print(f"Процент потерь: {round(loss_percent, 1)}%")
        print(f"Качество связи: {quality}")