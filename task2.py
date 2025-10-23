from re import findall


def generator_numbers(text):
    matches = findall(r'\s(\d+(\.\d+)?)\s', text)
    for match, _ in matches:
        yield float(match.strip())


def sum_profit(text, generator_function):
    total = 0.0
    for number in generator_function(text):
        total += number
    return total


def main():
    text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}") # Виведе: Загальний дохід: 1351.46


if __name__ == "__main__":
    main()
