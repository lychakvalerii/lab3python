# Завдання 2: середня вартість журналів з тиражем < 10000

def average_price(mags, limit=10000):
    """Середня ціна журналів, тираж яких менше limit."""
    prices = [price for price, tirage in mags if tirage < limit]
    return sum(prices) / len(prices) if prices else None

def read_mag(i):
    """Зчитує ціну і тираж журналу (через пробіл); при помилці питає ще раз."""
    while True:
        try:
            price, tirage = map(float, input(f"Журнал {i} (ціна тираж, напр. 25.5 8000): ").replace(",", ".").split())
            if price >= 0 and tirage >= 0:
                return price, tirage
        except ValueError:
            pass
        print("Помилка! Введіть два невід'ємні числа через пробіл.")

mags = [read_mag(i + 1) for i in range(5)]
avg = average_price(mags)
print(f"Середня вартість: {avg:.2f}" if avg is not None else "Журналів з тиражем < 10000 немає")
