#!/usr/bin/python3
def print_last_digit(number):
    number = str(number)
    fck = number[len(number) - 1]
    print(int(fck), end='')
    return int(fck)

