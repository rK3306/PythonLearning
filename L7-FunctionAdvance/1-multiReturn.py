def test():
    return "hello", 1


print(type(test()))
print(test()[0], test()[1])

x, y = test()
print(x, y)
