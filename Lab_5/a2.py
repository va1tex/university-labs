import re

text = input("Введите текст: ")

sentences = re.split(r'(?<=[.?!])\s+', text.strip())

count = 0
for s in sentences:
    s = s.strip()
    if s != "":
        print(s)
        count = count + 1

print("Предложений в тексте:", count)