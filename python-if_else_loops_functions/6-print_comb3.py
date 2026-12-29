#!/usr/bin/python3
for i in range(0, 9):
    for g in range(i + 1, 10):
        if "89" == str(i) + str(g):
            print("{}".format(str(i) + str(g)))
        else:
            print("{}, ".format(str(i) + str(g)), end="")
