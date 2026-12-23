text = input("Введите текст: ")
words = text.split()

abbreviation = ""

for word in words:
    if len(word) >= 3:
        first_letter = word[0].upper()
        abbreviation = abbreviation + first_letter

print(abbreviation)