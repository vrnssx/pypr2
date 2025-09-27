import math

def calculate_z(x):

    try:
        if x < 0:
            print("Помилка: x має бути невід'ємним для обчислення кореня (sqrt(x)).")
            return None
        
        if x == 0:
            print("Помилка: Ділення на нуль (x не може дорівнювати 0).")
            return None
        
        
        numerator = 2 * math.tan(x) - math.sqrt(x)
        z = numerator / x
        return z
    except ValueError as e:
        print(f"Помилка при обчисленні z: {e}")
        return None
    except Exception as e:
        print(f"Невідома помилка: {e}")
        return None

def sum_of_multiples_of_3(x, y):
   
    if x > y:
        print("Помилка: Початкове число (x) повинно бути меншим або рівним кінцевому (y).")
        return None
        
    total_sum = 0
    for num in range(int(x), int(y) + 1):
        if num % 3 == 0:
            total_sum += num
            
    return total_sum

def main():
    print("--- 1) Обчислення виразу")
    try:
        x_input = input("Введіть число x для обчислення z: ")
        x_float = float(x_input)
        
        result_z = calculate_z(x_float)
        
        if result_z is not None:
            print(f"Для x = {x_float}, значення z = {result_z}")
    except ValueError:
        print("Некоректний ввід для x. Будь ласка, введіть число.")
    
    print("\n" + "-"*50)
    
    print("--- 2) Знайти суму всіх чисел від x до y, кратних числу 3 ---")
    try:
        x_start_input = input("Введіть початкове число x для діапазону (очікується ціле число): ")
        y_end_input = input("Введіть кінцеве число y для діапазону (очікується ціле число): ")
        
        x_start = int(x_start_input)
        y_end = int(y_end_input)
        
        result_sum = sum_of_multiples_of_3(x_start, y_end)
        
        if result_sum is not None:
            print(f"Сума чисел, кратних 3, у діапазоні від {x_start} до {y_end} дорівнює: {result_sum}")
            
    except ValueError:
        print("Некоректний ввід для діапазону. Будь ласка, введіть цілі числа.")

if __name__ == "__main__":
    main()