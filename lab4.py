# 1. Завдання 
number = float(input("Введіть число: "))
if number > 100:
  print("Число більше за 100")
else:
  print("Число не перевищує 100 або дорівнює йому")

# 2. Завдання 
a = float(input("Введіть перше число (a): "))
b = float(input("Введіть друге число (b): "))
if a < b:
  print(f"Найменше число: {a}")
elif b < a:
  print(f"Найменше число: {b}")
else:
  print("Числа рівні між собою")

# 3. Завдання 
a = float(input("Введіть перше число (a): "))
b = float(input("Введіть друге число (b): "))
c = float(input("Введіть третє число (с): "))
largest = a
if b > largest:
  largest = b
if c > largest:
  largest = c
print(f"Найбільше число: {largest}")  

# 4. Завдання 
score = int(input("Введіть вашу оцінку (0-100): "))
if score >= 90:
  print("Ваша оцінка А")
elif score >= 82:
  print("Ваша оцінка B")
elif score >= 74:
  print("Ваша оцінка C")
elif score >= 64:
  print("Ваша оцінка D")
elif score >= 60:
  print("Ваша оцінка E")
elif score >= 35:
  print("Ваша оцінка FX")
else:
  print("Ваша оцінка F")

# 5. Завдання 
day = int(input("Введіть номер дня тижня (1-7): "))

if day == 1:
  print("Понеділок")
elif day == 2:
  print("Вівторок")
elif day == 3:
  print("Середа")
elif day == 4:
  print("Четвер")
elif day == 5:
  print("П'ятниця")
elif day == 6:
  print("Субота")
elif day == 7:
  print("Неділя")
else:
  print("Помилка: введено невірний номер дня (треба від 1 до 7)")

# 6. Завдання
amount = float(input("Введіть суму покупки: "))

if amount <= 1000:
  discount = 0
elif amount <= 5000:
  discount = 0.10  
elif amount <= 10000:
  discount = 0.20  
else:
  discount = 0.30  
final_amount = amount * (1 - discount)
print(f"Знижка: {int(discount * 100)}%")
print(f"Сума до сплати з урахуванням знижки: {final_amount:.2f}")

# 7. Завдання
is_student = input("Чи є ви студентом? (так/ні): ").strip().lower()

if is_student == "так":
  course = int(input("На якому курсі ви навчаєтеся? (1-5): "))
  if course == 1:
    print("Перший курс")
  elif course == 2:
    print("Другий курс")
  elif course == 3:
    print("Третій курс")
  elif course == 4:
    print("Четвертий курс")
  elif course == 5:
    print("П'ятий курс")
  else:
    print("Невірний номер курсу")
else:
  print("Користувач не є студентом")

# 8. Завдання
balance = 1000.0 
while True:
  print("\nМЕНЮ БАНКОМАТУ")
  print("1. Перевірити баланс")
  print("2. Внести гроші")
  print("3. Зняти гроші")
  print("4. Вихід")
  choice = input("Оберіть пункт меню (1-4): ")

  if choice == "1":
    print(f"Ваш поточний баланс: {balance:.2f} грн")

  elif choice == "2":
    amount = float(input("Введіть суму для внесення: "))
    if amount > 0:
      balance += amount
      print(f"Успішно внесено! Новий баланс: {balance:.2f} грн")
    else:
      print("Помилка: сума поповнення має бути більшою за 0.")

  elif choice == "3":
    amount = float(input("Введіть суму для зняття: "))
    if amount <= 0:
      print("Помилка: сума має бути більшою за 0.")
    elif amount > balance:
      print("Помилка: недостатньо коштів на рахунку!")
    else:
      balance -= amount
      print(f"Успішно знято! Новий баланс: {balance:.2f} грн")

  elif choice == "4":
    print("До побачення.")
    break
  else:
    print("Помилка: невірний вибір. Будь ласка, оберіть від 1 до 4.")