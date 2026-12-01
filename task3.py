# Завдання 3: покупки інтернет-магазину

def read_sales():
    """Зчитує записи 'Покупець товар кількість' до порожнього рядка."""
    db = {}  # {покупець: {товар: кількість}}
    while True:
        try:
            line = input("> ").split()
        except EOFError:  # Ctrl+Z / кінець файлу
            return db
        if not line:
            return db
        if len(line) != 3 or not line[2].isdigit():
            print("Помилка! Формат: Покупець товар кількість (напр. Ivanov paper 10)")
            continue
        buyer, item, count = line[0], line[1], int(line[2])
        db.setdefault(buyer, {})
        db[buyer][item] = db[buyer].get(item, 0) + count

def print_sales(db):
    """Виводить покупців і їх товари в лексикографічному порядку."""
    for buyer in sorted(db):
        print(buyer + ":")
        for item in sorted(db[buyer]):
            print(item, db[buyer][item])

print("Введіть записи (Покупець товар кількість), порожній рядок - кінець:")
print_sales(read_sales())
