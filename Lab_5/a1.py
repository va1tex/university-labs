def remove_brackets(text):
    while "(" in text and ")" in text:
        left = text.rfind("(")
        right = text.find(")", left)
        if right == -1:
            break
        text = text.replace(text[left:right + 1], "")

    while "  " in text:
        text = text.replace("  ", " ")

    text = text.replace(" .", ".")
    text = text.replace(" ,", ",")
    text = text.replace(" !", "!")
    text = text.replace(" ?", "?")

    return text.strip()


user_text = input("Исходный текст: ")
result = remove_brackets(user_text)
print("Укороченный текст:", result)