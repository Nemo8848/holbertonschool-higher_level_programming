#!/usr/bin/python3
def uppercase(a):
    for i in range(0, len(a)):
        if ord(a) < 123 or ord(a) > 96:
            a[i] = chr(ord(a) - 32)
    return print('{}'.format(a))
