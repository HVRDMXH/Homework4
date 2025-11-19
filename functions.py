'''
Задание 1. Приветствие пользователя
Создай функцию greet(), которая запрашивает имя пользователя и выводит сообщение:

Привет, <имя>!
Пример вызова:

greet()
'''
#def greet():
#    a = input("Введите имя: ")
#    print(f"Здарова, {a}")
#
#greet()
'''
Задание 2. Сумма двух чисел
Создай функцию add(a, b), которая принимает два числа и возвращает их сумму.
Выведи результат вызова функции на экран.
'''
#a=int(input("Введите первое число"))
#b=int(input("Введите второе число"))
#
#def add(a,b):
#    return a+b
#print(add(a,b))
'''
Задание 3. Возведение числа в степень
Напиши функцию power(base, exponent),
которая возвращает результат возведения числа base в степень exponent.

Пример:

print(power(2, 3))  # 8
'''
#base=int(input("Введите число:"))
#exponent=int(input("Введите степень"))
#def power(base, exponent):
#    """Возвращает base в степени exponent"""
#    result = 1
#    for i in range(exponent):
#        result *= base
#    return result
#print(power(base, exponent))
'''
Задание 4. Проверка чётности
Создай функцию is_evenНет, которая возвращает True, если число чётное, и False, если нечётное.
Выведи на экран результат вызова функции.

Пример:

print(is_even(4))  # True
'''
#n=int(input("Введите число"))
#def is_even(n):
#    return n % 2 == 0
#if is_even(n)==True:
#    print("Число четное")
#else:print("Число нечетное")

'''
Задание 5. Максимум из трёх чисел
Напиши функцию max_of_three(a, b, c),
которая возвращает наибольшее из трёх переданных чисел (без использования max()).
'''
#a=int(input("Введите первое число:"))
#b=int(input("Введите второе число"))
#c=int(input("введите третье число"))
#ef max_of_three(a, b, c):
#    if a > b and a > c:
#        return a
#    elif b > c and b > a:
#       return b
#    elif c > a and c > b:
#        return c
#   else:
#       return 0
#print (max_of_three(a, b, c))
'''
Задание 6. Преобразование температуры
Создай две функции:

c_to_f(c) — переводит температуру из Цельсия в Фаренгейты,

f_to_c(f) — наоборот.

Выведи пример использования обеих функций.
'''
#def c_to_f():
#    c = int(input("Введите температуру в цельсиях"))
#    f=c*(9/5)+32
#    print(f)
#    return f
#
#def f_to_c(2):
#    f=int(input("Введите температуру в фаренгейтах"))
#    c = (f-32)*5/9
#    print(c)
#
#
#a=int(input(f"{"Выберите операцию:"}\n {"1 Преревод температуры из целисия в фаренгейт"}\n{"2. Перевести температуру из фаренгейта в цельсии"}\n"))
#if a==1:
#    c_to_f()
#elif a==2:
#    f_to_c()
#else:print("Введена некорректная оперция")
'''
Задание 7. Подсчёт гласных в слове
Напиши функцию count_vowels(word), которая считает количество гласных букв в слове.
Подсказка: используй цикл и строку 'аеёиоуыэюя' (для русского) или 'aeiou' (для английского).
'''
#def count_vowels(word):
#    russian_vowels = 'аеёиоуыэюя'
#    english_vowels = 'aeiou'
#
#    word_lower = word.lower()
#
#    count = 0
#    for letter in word_lower:
#        if letter in russian_vowels or letter in english_vowels:
#            count += 1
#
#   return count
#
#
#rint(count_vowels("Привет"))  # 2
#print(count_vowels("Hello"))  # 2
#print(count_vowels("Программирование"))  # 6
#print(count_vowels("Python"))  # 1
#print(count_vowels("Аэрофотосъёмка"))  # 7
'''
Задание 8. Таблица умножения
Создай функцию multiplication_tableНет, которая выводит таблицу умножения для числа n (от 1 до 10).
Пример:

5 × 1 = 5  
5 × 2 = 10  
...
'''


#def multiplication_table(n):
#
#    print(f"Таблица умножения для числа {n}:")
#    for i in range(1, 11):
#        result = n * i
#        print(f"{n} × {i} = {result}")
#
#
#multiplication_table(int(input("Введите число")))
'''
Задание 9. Факториал (через функцию)
Напиши функцию factorialНет, которая возвращает факториал числа n.
Пример:

print(factorial(5))  # 120
'''


#def factorial(n):
#    if n < 0:
#        raise ValueError("Факториал определён только для неотрицательных чисел")
#    if n == 0 or n == 1:
#        return 1
#
#    result = 1
#    for i in range(2, n + 1):
#        result *= i
#    return result
#
#factorial(int(input("Введите число")))
'''
Задание 10. Калькулятор
Создай функцию calculator(a, b, op),
где op — это строка с операцией: "+", "-", "*", "/".
Функция должна выполнять соответствующую операцию и возвращать результат.
Если операция неверная — возвращай сообщение об ошибке.

Пример:

print(calculator(10, 2, '/'))  # 5.0
'''


#def calculator(a, b, op):
#    if op == "+":
#        return a + b
#    elif op == "-":
#        return a - b
#    elif op == "*":
#        return a * b
#    elif op == "/":
#        if b == 0:
#            return "Ошибка: деление на ноль!"
#        return a / b
#    else:
#        return "Ошибка: неверная операция! Используйте '+', '-', '*', '/'"

