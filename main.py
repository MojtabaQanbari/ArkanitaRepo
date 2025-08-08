#!/usr/bin/env python3
import sys


def read_two_numbers():
    tokens = []
    for line in sys.stdin:
        tokens.extend(line.strip().split())
        if len(tokens) >= 2:
            break
    if len(tokens) < 2:
        print("ورودی نامعتبر است", file=sys.stderr)
        sys.exit(1)

    def parse_number(text):
        try:
            return float(text)
        except Exception:
            print("ورودی نامعتبر است", file=sys.stderr)
            sys.exit(1)

    first_number = parse_number(tokens[0])
    second_number = parse_number(tokens[1])
    return first_number, second_number


def format_number(value):
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def main():
    first_number, second_number = read_two_numbers()

    multiplication_result = first_number * second_number
    addition_result = first_number + second_number
    subtraction_result = first_number - second_number

    if second_number == 0:
        division_result_str = "خطای تقسیم بر صفر"
    else:
        division_result_str = format_number(first_number / second_number)

    print(format_number(multiplication_result))
    print(format_number(addition_result))
    print(format_number(subtraction_result))
    print(division_result_str)


if __name__ == "__main__":
    main()