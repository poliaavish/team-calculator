# calculator.py
from addition import add
from subtraction import subtract
from multiplication import multiply

def main():
    print("Калькулятор")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    
    choice = input("Выберите операцию (1-3): ")
    num1 = float(input("Введите первое число: "))
    num2 = float(input("Введите второе число: "))
    
    if choice == '1':
        result = add(num1, num2)
        operation = "+"
    elif choice == '2':
        result = subtract(num1, num2)
        operation = "-"
    elif choice == '3':
        result = multiply(num1, num2)
        operation = "*"
    else:
        print("Неверный выбор")
        return
    
    print(f"{num1} {operation} {num2} = {result}")

if __name__ == "__main__":
    main()