
from calculations import calc, mx


def main():
    numbers = [10, 20, 30]
    result = calc(numbers)
    print("Ожидаемое среднее: 20")
    print("Фактическое среднее:", result)

    negative_numbers = [-10, -5, -20]
    maximum = mx(negative_numbers)
    print("Ожидаемый максимум: -5")
    print("Фактический максимум:", maximum)


if __name__ == "__main__":
    main()
