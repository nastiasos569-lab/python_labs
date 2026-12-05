# 1. Завдання 
a = int(input("Введіть перше число: "))
b = int(input("Введіть друге число: "))
s = a + b 
print(s) 

# 2. Завдання 
trueResult=4*100-54
print("Спробуйте вирішити приклад: 4*100 – 54")
userResult=input("Ваша відповідь: ")
print(f"Правильна відповідь: {trueResult}, ваша відповідь: {userResult}")

# 3. Завдання 
a = float(input("Введіть число a: "))
b = float(input("Введіть число b: "))
print(a + b)   
print(a - b)   
print(a * b)   
print(a ** b)  
print(a + 1)   

# 4. Завдання 
a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))
c = float(input("Введіть третє число: "))
d = float(input("Введіть четверте число: "))
sum1 = a + b
sum2 = c + d
if sum2 != 0:
    result = sum1 / sum2
    print("Результат ділення першої суми на другу:", result)
else:
    print("Помилка: сума других двох чисел дорівнює нулю, ділення неможливе.")

# 5. Завдання 
a = int(input("Введіть число: "))%10
print("Остання цифра натурального числа:", a)

# 6. Завдання
n = int(input("Введіть натуральне двозначне число n: "))
tens = n // 10
units = n % 10
digitSum = tens + units
print("Сума цифр числа n:", digitSum)

# 7. Завдання
kilometers = float(input("Введіть відстань у кілометрах: "))
meters = kilometers * 1000
print(f"{kilometers} км дорівнює {meters} метрів.")

# 8. Завдання
dollars = float(input("Введіть суму в доларах (USD): "))
exchangeRate = float(input("Введіть поточний курс долара до гривні: "))
uah = dollars * exchangeRate
print(f"{dollars} USD = {uah:.2f} UAH")