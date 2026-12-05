# 1. Завдання 
text = 'PythonProgrammingIsFun'
print(text[:])
print(text[6:])
print(text[:6])
print(text[6:17])
print(text[-4:-1])
print(text[2::3])
print(text[6:15:2])
print(text[::-1])
print(len(text))

# 2. Завдання
text = input ( "Введіть рядок: " )
print("Довжина рядка:",len(text))

# 3. Завдання
text = input ( "Введіть рядок: " )
words_count = text.count(' ') + 1 if text.strip() != "" else 0
print("Кількість слів у реченні:", words_count)

# 4. Завдання
text = 'Find the position of Python'
position = text.find('Python')
print("Позиція першого входження:", position)

# 5. Завдання
text = 'make this uppercase'
result = text.upper()
print(result)

# 6. Завдання
filename = 'example.txt'
result = filename.startswith('example')
print("Чи починається з 'example':", result)

# 7. Завдання
phone = "+38(099)-123-12-13"
cleaned_phone = phone.replace("+", "").replace("(", "").replace(")", "").replace("-", "").replace(" ", "")
print("Очищений номер телефону:", cleaned_phone)