#!/usr/bin/python3
def uppercase(a):
    c = ""
    for i in range(0, len(a)):
        if ord(a[i]) < 123 and ord(a[i]) > 96:
            c = c + '{}'.format(chr(ord(a[i]) - 32))
        else:
            c = c + '{}'.format(a[i])
    print(c)
