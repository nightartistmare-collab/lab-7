
from calculations import calc


def main():
    numbers = [10, 20, 30]
    result = calc(numbers)
    print("Ожидаемое среднее: 20")
    print("Фактическое среднее:", result)


if __name__ == "__main__":
    main()
