#!/usr/bin/python3
def uppercase(a):
    for i in range(0, len(a)):
        if ord(a[i]) < 123 and ord(a[i]) > 96:
            print('{}'.format(chr(ord(a[i])-32)), end="")
        else:
            print('{}'.format(a[i]), end="")
