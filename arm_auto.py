# arm_auto.py # Добавлен комментарий 
import sqlite3

class AutoSalonApp:
    def __init__(self):
        # Подключение к базе данных (создается автоматически)
        self.conn = sqlite3.connect('autosalon.db')
        self.cursor = self.conn.cursor()
        self._init_db()

    def _init_db(self):
        """Создание таблиц, если их нет"""
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                client_id INTEGER PRIMARY KEY,
                name TEXT,
                phone TEXT
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS cars (
                car_id INTEGER PRIMARY KEY,
                vin TEXT,
                model TEXT,
                base_price REAL,
                status TEXT
            )
        """)
        self.conn.commit()

    def add_client(self):
        """Добавление клиента"""
        name = input("Введите ФИО клиента: ")
        phone = input("Введите телефон: ")
        self.cursor.execute("INSERT INTO clients (name, phone) VALUES (?, ?)", (name, phone))
        self.conn.commit()
        print("Клиент успешно добавлен!")

    def add_car(self):
        """Добавление автомобиля"""
        vin = input("Введите VIN-код: ")
        model = input("Введите марку и модель: ")
        try:
            price = float(input("Введите базовую цену: "))
        except ValueError:
            print("Ошибка: цена должна быть числом.")
            return
            
        self.cursor.execute("INSERT INTO cars (vin, model, base_price, status) VALUES (?, ?, ?, 'На складе')", 
                            (vin, model, price))
        self.conn.commit()
        print("Автомобиль успешно добавлен на склад!")

    def calculate_price(self, base_price, options_price, has_discount):
        """Расчет стоимости (соответствует Рисунку А.2)"""
        base_sum = base_price + options_price
        
        if has_discount:
            discount_sum = base_sum * 0.1
            final_sum = base_sum - discount_sum
        else:
            final_sum = base_sum
            
        final_sum = round(final_sum, 2)
        print(f"Итоговая стоимость автомобиля: {final_sum} руб.")
        return final_sum

    def generate_contract(self, client_id):
        """Формирование договора (соответствует Рисунку А.3)"""
        print(f"Формирование договора для клиента ID: {client_id}")
        
        query = "SELECT name, phone FROM clients WHERE client_id = ?"
        data = self.cursor.execute(query, (client_id,)).fetchone()
        
        if data is None:
            print("Ошибка: Клиент с таким ID не найден.")
            return
        else:
            name, phone = data
            print("-------------------------")
            print("ДОГОВОР КУПЛИ-ПРОДАЖИ")
            print(f"ФИО: {name}")
            print(f"Телефон: {phone}")
            print("-------------------------")
            print("[Договор отправлен на принтер]")

    def create_order(self):
        """Оформление заказа (связывает клиента и авто)"""
        try:
            client_id = int(input("Введите ID клиента: "))
            car_id = int(input("Введите ID автомобиля: "))
        except ValueError:
            print("Ошибка: ID должны быть числами.")
            return

        self.cursor.execute("SELECT * FROM clients WHERE client_id = ?", (client_id,))
        if not self.cursor.fetchone():
            print("Ошибка: Клиент не найден.")
            return

        self.cursor.execute("SELECT * FROM cars WHERE car_id = ? AND status = 'На складе'", (car_id,))
        car = self.cursor.fetchone()
        
        if not car:
            print("Ошибка: Автомобиль не найден или уже продан.")
            return

        print("Автомобиль найден. Оформляем заказ...")
        self.generate_contract(client_id)
        
        self.cursor.execute("UPDATE cars SET status = 'Продан' WHERE car_id = ?", (car_id,))
        self.conn.commit()