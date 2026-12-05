#Завдання 1: Напишіть функцію sum_numbers(a, b), яка приймає два числа як аргументи та повертає їхню суму. 
#Використайте цю функцію для обчислення суми двох чисел.
def sum_numbers(a,b):
    return a+b
print(sum_numbers(1,2))

#Завдання 2:Напишіть функцію is_even(number), яка приймає число як аргумент 
# і повертає True, якщо число парне, і False в іншому випадку. Протестуйте функцію з різними числами.
def is_even(number):
    if (number %2==0):
        return True;
    return False

print(is_even(2))
print(is_even(11))

#Завдання 3:Напишіть програму, яка за допомогою функції перетворює текст в нижньому реєстрі на текст у верхньому реєстрі.
def to_uppercase(text):
    return text.upper()

print("Результат у верхньому регістрі:", to_uppercase("python"))

#Завдання 4: Напишіть функцію reverse_string(s), яка приймає рядок і повертає його у зворотному порядку. Протестуйте функцію на кількох рядках.
def reverse_string(s):
    return s[::-1]

test_strings = [
    "Hello World !",
    "Python",
    "Привіт, світе!",
    "123456"]

for text in test_strings:
    print(f"{text!r} -> {reverse_string(text)!r}")

#Завдання 5: Користувач робить внесок у розмірі x грн  терміном на n роки під 10% річних (кожний рік розмір його вкладу збільшується на 10%. Ці гроші додаються до суми вкладу, і на них наступного року теж будуть відсотки).
#Написати функцію bank, яка приймає аргументи x та years, і повертає суму, яка буде на рахунку користувача.d
def bank(payment, years):
    for i in range(years):
        payment += payment*0.1
    return payment

print(bank(1000,5))
     


#Завдання 6: Дано рядок і символ. Реалізуйте функцію, яка малює рамку із символу навколо цього рядка, наприклад:
#***************
#*Текст в рамці*
#***************
def string_character(string, character):
    print (character*15)
    print(character,string,character)
    print (character*15)

string_character("Hello World!","$")


#Завдання 7: Напишіть функцію convert_temperature(value, scale), яка приймає числове значення температури та шкалу ('C', 'F', 'K')
#  і повертає відповідні значення в інших шкалах (за формулою).
def convert_temperature(value, scale):
    scale = scale.upper()
    if scale == "C":
        c = value
        f = c * 9 / 5 + 32
        k = c + 273.15
    elif scale == "F":
        f = value
        c = (f - 32) * 5 / 9
        k = c + 273.15
    elif scale == "K":
        k = value
        c = k - 273.15
        f = c * 9 / 5 + 32
    else:
        raise ValueError("Невідома шкала. Використовуйте 'C', 'F' або 'K'.")

    return {
        "C": round(c, 2),
        "F": round(f, 2),
        "K": round(k, 2),
    }
print(convert_temperature(25, "C"))
print(convert_temperature(77, "F"))
print(convert_temperature(300, "K"))
