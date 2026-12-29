a = int(input("ведите первое число"))
b = int(input("ведите второе число"))
с = int(input("ведите третье число число"))
operation = input("что делаем? (+ - * / ** //): ") 

if operation == "+":
    print("результат: ", a+b)
elif operation == "-":
    print("результат: ", a-b)
elif operation == "*":
    print("результат: ", a*b)
elif operation == "/":
    print("результат:" , a/b )
elif operation == "**":
    print("результат: ", a**b)
elif operation == "//":
    print("результат: ", a//b)
