# main.py
import sys
from arm_auto import AutoSalonApp

def main_menu():
    """Главное меню программы"""
    app = AutoSalonApp()
    
    while True:
        print("\n--- АРМ АДМИНИСТРАТОРА АВТОСАЛОНА ---")
        print("1. Добавить клиента")
        print("2. Добавить автомобиль")
        print("3. Оформить заказ")
        print("0. Выход")
        
        choice = input("Выберите действие: ")
        
        if choice == '1':
            app.add_client()
        elif choice == '2':
            app.add_car()
        elif choice == '3':
            app.create_order()
        elif choice == '0':
            print("Завершение работы...")
            break
        else:
            print("Неверный ввод! Попробуйте снова.")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nПрограмма принудительно завершена.")
        sys.exit(0)