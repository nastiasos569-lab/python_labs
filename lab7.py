# Завдання 1:
# Створити файл. Записати у файл своє ім’я та прізвище.
with open("my_name.txt", "w", encoding="utf-8") as file:
    file.write("Анастасія Шестакова")


# Завдання 2:
# Створити текстовий файл, записати в нього дані, які вводить користувач. 
# Закінченням введення служить порожній рядок.
print("Вводьте дані для запису у файл (для завершення натисніть Enter на порожньому рядку):")
with open("user_input.txt", "w", encoding="utf-8") as file:
    while True:
        line = input()
        if line == "":
            break
        file.write(line + "\n")


# Завдання 3:
# Напишіть програму, яка читає текстовий файл poetry.txt і підраховує 
# кількість рядків та слів у ньому. Виведіть результат на екран.
line_count = 0
word_count = 0

with open("poetry.txt", "r", encoding="utf-8") as file:
    for line in file:
        line_count += 1
        words = line.split()
        word_count += len(words)

print(f"Кількість рядків: {line_count}")
print(f"Кількість слів: {word_count}")


# Завдання 4:
# Напишіть програму яка зчитує файл mbox-short.txt та друкує його вміст (рядок за рядком) у верхньому регістрі.

with open("mbox-short.txt", "r", encoding="utf-8") as file:
     for line in file:
                print(line.strip().upper())

# Завдання 5:
# Написати програму, яка відкриває файл mbox-short.txt, 
# виводить на друк усі рядки, що містять значок «@» та рахує їх кількість.
at_count = 0

with open("mbox-short.txt", "r", encoding="utf-8") as file:
    for line in file:
        if "@" in line:
            print(line.strip())
            at_count += 1

print(f"\nЗагальна кількість рядків зі знаком '@': {at_count}")


# Завдання 6:
# Створіть програму, яка зчитує текст з файлу mbox-short.txt, 
# заміняє всі слова “From” на “Email” та зберігає змінений текст у новий файл mbox-new.txt.
with open("mbox-short.txt", "r", encoding="utf-8") as infile, \
     open("mbox-new.txt", "w", encoding="utf-8") as outfile:
    for line in infile:
        new_line = line.replace("From", "Email")
        outfile.write(new_line)

print("Змінений текст успішно збережено у файл mbox-new.txt")


# Завдання 7*:
# Написати програму, яка з файлу 'feedback.txt' переписує у файл ‘positive.txt’ 
# всі позитивні відгуки, а у файл ‘negative.txt‘ усі негативні відгуки. 
# У файлі feedback_analysis.txt вивести інформацію про загальну кількість відгуків, 
# кількість позитивних та кількість негативних відгуків 
# (Total feedbacks, Count of positive feedbacks, Count of negative feedbacks)
total_feedbacks = 0
positive_count = 0
negative_count = 0

with open("feedback.txt", "r", encoding="utf-8") as feedback_file, \
     open("positive.txt", "w", encoding="utf-8") as positive_file, \
     open("negative.txt", "w", encoding="utf-8") as negative_file:
    
    for line in feedback_file:
        stripped_line = line.strip()
        if not stripped_line:
            continue
        
        total_feedbacks += 1
        if stripped_line.startswith("Positive:"):
            positive_file.write(stripped_line + "\n")
            positive_count += 1
        elif stripped_line.startswith("Negative:"):
            negative_file.write(stripped_line + "\n")
            negative_count += 1

with open("feedback_analysis.txt", "w", encoding="utf-8") as analysis_file:
    analysis_file.write(f"Total feedbacks: {total_feedbacks}\n")
    analysis_file.write(f"Count of positive feedbacks: {positive_count}\n")
    analysis_file.write(f"Count of negative feedbacks: {negative_count}\n")

print("Аналіз відгуків завершено. Результати записано у файл feedback_analysis.txt")