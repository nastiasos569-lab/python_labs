# Завдання 1: 
# Написати програму, яка до словника dictionary = {"Name" : "Ram" , "Age" : 23} додає нові значення add_key = {"City" : "Salem"}. 

dictionary = {"Name": "Ram", "Age": 23}
add_key = {"City": "Salem"}
dictionary.update(add_key)
print("Завдання 1:", dictionary)


# Завдання 2:
# Написати програму, яка виводить елементи словника {"Name" : "Ram" , "Age" : 23 , "City" : "Salem", "Gender" : "Male"} у наступному вигляді
# Name : Ram
# Age : 23
# City : Salem
# Gender : Male

person = {"Name": "Ram", "Age": 23, "City": "Salem", "Gender": "Male"}

print("Завдання 2:")
for key, value in person.items():
    print(f"{key} : {value}")


# Завдання 3:
# Створіть словник student з ключами 'name', 'age' та 'grades', де 'grades' є списком оцінок. Виведіть словник на екран.
# Використовуючи словник student, додайте новий ключ 'major' і присвойте йому значення, наприклад, 'Computer Science'. Виведіть оновлений словник.
# У словнику student змініть значення ключа 'age' на нове. Виведіть оновлений словник.
# Перевірте, чи існує ключ 'grades' у словнику student. Виведіть відповідне повідомлення.
# Використайте метод get() для отримання значення ключа 'name' зі словника student. Якщо ключ не існує, поверніть 'Not found'.
# Використайте метод pop() для видалення ключа 'grades' зі словника student. Виведіть видалене значення та оновлений словник.

student = {'name': 'Oleh', 'age': 20, 'grades': [90, 85, 95]}
print("\nЗавдання 3:")
print("Початковий словник:", student)

student['major'] = 'Computer Science'
print("Після додавання major:", student)

student['age'] = 21
print("Після зміни age:", student)

if 'grades' in student:
    print("Ключ 'grades' існує у словнику.")
else:
    print("Ключ 'grades' не існує у словнику.")

name_value = student.get('name', 'Not found')
print("Значення ключа 'name' (метод get):", name_value)

removed_grades = student.pop('grades')
print("Видалене значення ('grades'):", removed_grades)
print("Оновлений словник після pop:", student)


# Завдання 4
# Ви створюєте гру, структура даних для інвентаря гравця – словник. В якому ключі – рядкові величини, що описують інвентар, а значення – кількість одиниць даного інвентаря. Наприклад: 
# Напишіть програму, яка приймає за аргумент опис інвентаря і відображає його в наступному вигляді:

def display_inventory(inventory):
    print("\nЗавдання 4 (Інвентар):")
    print("Inventory:")
    item_total = 0
    for k, v in inventory.items():
        print(f"{v} {k}")
        item_total += v
    print(f"Total number of items: {item_total}")

player_inventory = {'rope': 1, 'torch': 6, 'gold coin': 42, 'dagger': 1, 'arrow': 12}
display_inventory(player_inventory)


# Завдання 5:
# Написати програму, яка створює словник, що в якості ключа містить числа (від 1 до n), а у якості значень квадрат цього числа.

n = 5
squares_dict = {x: x**2 for x in range(1, n + 1)}
print("\nЗавдання 5:", squares_dict)


# Завдання 6*:
# Відкрийте файл mbox-short.txt і прочитайте його рядок за рядком. Коли знайдете рядок, який починається словом 'From', як наведено нижче :
# From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008 
# такий рядок необхідно розбити на слова за допомогою split () і записати друге слово в рядку в словник (тобто всю адресу особи, яка відправила повідомлення). Програма створює словник Python, який відображає поштову адресу відправника з урахуванням кількості випадків їх появи у файлі. Після створення словника програма читає словник, використовуючи максимальний цикл, щоб знайти адресата, який відправив найбільшу кількість листів.


name = "mbox-short.txt"

try:
    handle = open(name)
    counts = dict()
    
    for line in handle:
        line = line.rstrip()
        words = line.split()
        if len(words) > 1 and words[0] == 'From':
            email = words[1]
            counts[email] = counts.get(email, 0) + 1

    bigcount = None
    bigemail = None
    for email, count in counts.items():
        if bigcount is None or count > bigcount:
            bigcount = count
            bigemail = email

    print("\nЗавдання 6* результати:")
    if bigemail is not None:
        print(bigemail, bigcount)
    else:
        print("Адреси не знайдено.")
        
except FileNotFoundError:
    print(f"Файл '{name}' не знайдено.")