
from calculations import calc, countpos, mx


def main():
    numbers = [10, 20, 30]
    result = calc(numbers)
    print("Ожидаемое среднее: 20")
    print("Фактическое среднее:", result)

    negative_numbers = [-10, -5, -20]
    maximum = mx(negative_numbers)
    print("Ожидаемый максимум: -5")
    print("Фактический максимум:", maximum)

    mixed_numbers = [-1, 0, 1]
    positive_count = countpos(mixed_numbers)
    print("Ожидаемое количество положительных чисел: 1")
    print("Фактическое количество положительных чисел:", positive_count)


if __name__ == "__main__":
    main()
