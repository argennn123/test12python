def sum(*args):
    ls = 0
    for i in args:
        ls += i
    print(ls)

sum(2, 3,4, 5,6, 5,7)