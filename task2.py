import re

def generator_numbers(text: str):
    numbers = re.findall(r"\d+\.\d+", text)

    for number in numbers:
        yield float(number)

def sum_profit(text: str, func):
    numbers = func(text)
    total = sum(numbers)

    return total