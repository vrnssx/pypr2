# Файл: main.py

# 💡 Імпорт функції з модуля 'mod'
from mod import sum_multiples_3

def main():
    print("--- Програма для знаходження суми чисел, кратних 3 ---")
    
    try:
        # Отримання вводу від користувача (очікуємо цілі числа)
        x_start = int(input("Введіть початкове число x: "))
        y_end = int(input("Введіть кінцеве число y: "))
        
        # 🤝 Виклик імпортованої функції
        result_sum = sum_multiples_3(x_start, y_end)
        
        # Обробка результату
        if result_sum is None:
            print(f"\nПомилка: Некоректний діапазон. Початкове число ({x_start}) повинно бути меншим або рівним кінцевому ({y_end}).")
        else:
            print(f"\nСума чисел, кратних 3, у діапазоні від {x_start} до {y_end} дорівнює: {result_sum}")
            
    except ValueError:
        print("\nПомилка вводу: Будь ласка, введіть коректні цілі числа.")
    except ImportError:
        print("\nПомилка: Не вдалося знайти модуль 'mod'.")

if __name__ == "__main__":
    main()