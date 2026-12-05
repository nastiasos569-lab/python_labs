# 1. Завдання 
print("Hello, world!")

# 2. Завдання 
print('Hello') 
print('Enter your name:')
name = input() 
print('Hello, ' + name +'!') 

# 3. Завдання 
print('What is your name?')
name = input() 
print('How old are you?')
age = input()
print('Where do you live?')
place = input()

print('This is ' + name + '. ' + "It is "+age+". "+ "(S) he lives in " + place+".")

# 4. Завдання 
num1 = input("Введіть перше число: ")
num2 = input("Введіть друге число: ")
num3 = input("Введіть третє число: ")
print(num1, num2, num3, sep=', ')

# 5. Завдання 
num1 = input("Введіть перше число: ")
num2 = input("Введіть друге число: ")
num3 = input("Введіть третє число: ")
print(num1, num2, num3, sep='\n')

# 6. Завдання
word1 = input("Введіть перше слово: ")
word2 = input("Введіть друге слово: ")
word3 = input("Введіть третє слово: ")
print(word1, word2, word3, sep='; ')

# 7. Завдання
birth_date = input("Введіть дату народження у форматі dd.mm.yyyy: ")
day, month, year = birth_date.split('.')
print(f"Ви народилися: {day} числа {month} місяця {year} року!")