import random
import time

n = int(input("Введите количество примеров: "))
correct_count = 0
total_time = 0

for i in range(n):
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    print(f"Вопрос {i + 1}/{n}")
    start_time = time.time()

    while True:
        try:
            answer = int(input(f"{a} × {b} = "))
            break
        except ValueError:
            print("Пожалуйста, введите целое число!")

    time_spent = time.time() - start_time
    total_time = total_time + time_spent

    if answer == a * b:
        correct_count = correct_count + 1
        print(f"Верно! (Время: {round(time_spent, 1)} сек)")
    else:
        print(f"Неверно! Правильно: {a * b} (Время: {round(time_spent, 1)} сек)")
    print()

avg_time = total_time / n
percent = (correct_count / n) * 100

print("=" * 40)
print("СТАТИСТИКА:")
print("=" * 40)
print(f"Общее время: {round(total_time, 1)} секунд")
print(f"Среднее время на вопрос: {round(avg_time, 1)} сек")
print(f"Правильных ответов: {correct_count}/{n}")
print(f"Процент правильных: {round(percent, 1)}%")