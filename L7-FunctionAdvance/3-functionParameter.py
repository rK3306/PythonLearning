# 函数作为参数传递
def test(fun):
    return fun(1, 2)


def add(v1, v2):
    return v1 + v2


def subtract(v1, v2):
    return v1 - v2


print(test(add))
print(test(subtract))

# 将函数传入的作用是  传入计算逻辑而非计算数据
# 即数据固定 ，执行逻辑不固定
