# 匿名函数 lambda
def test(fun):
    return fun(1, 2)


print(test(lambda x, y: x+y)) # 匿名函数只能写一行，而且只能使用一次
