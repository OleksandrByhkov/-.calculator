a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))

operation = input("Введіть необхідну операцію (+, -, *, /): ")
if operation == "+":
    print("Результат: ", (a + b))
elif operation == "-":
    print("Результат: ", (a - b))
elif operation == "*":
    print("Результат: ", (a * b))
elif operation == "/":
    if b!= 0:
        print("Результат: ", (a / b))
    else:
        print("Помилка ділення на 0!!!")
else:
    print("Невідома операція, спробуй ще раз!")
