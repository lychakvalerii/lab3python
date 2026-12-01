# Завдання 1: перестановка рядків матриці за неспаданням характеристик

def neg_sum(v):
    """Сума модулів від'ємних елементів вектора."""
    s = 0
    for x in v:
        if x < 0:
            s += abs(x)
    return s

def transform(a):
    """ переставляє рядки матриці за   характеристик."""
    a.sort(key=neg_sum)

def read_ints(prompt, count):
    """Зчитує рівно count цілих чисел; при помилці питає ще раз."""
    while True:
        try:
            nums = list(map(int, input(prompt).split()))
            if len(nums) == count:
                return nums
        except ValueError:
            pass
        print(f"Помилка! Потрібно {count} цілих чисел через пробіл.")

n = read_ints("n (1..15) = ", 1)[0]
while not 1 <= n <= 15:
    n = read_ints("Помилка! n (1..15) = ", 1)[0]

a = [read_ints(f"Рядок {i + 1} ({n} чисел): ", n) for i in range(n)]

transform(a)
print("Перетворена матриця:")
for row in a:
    print(*row, "  | характеристика:", neg_sum(row))
