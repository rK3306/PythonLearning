# 装饰器
"""
演示装饰器的写法
"""

# 装饰器的一般写法（闭包）


def outer(func):
    def inner():
        print("我睡觉了")
        func()
        print("我起床了")

    return inner


def sleep():
    import random
    import time
    print("睡眠中......")
    time.sleep(random.randint(1, 5))


fn = outer(sleep)
fn()

# 装饰器的快捷写法（语法糖）


def outer(func):
    def inner():
        print("我睡觉了")
        func()
        print("我起床了")

    return inner


@outer  # outer 对应上面的outer,并非关键字 func = outer (func) @的功能是将@下面的函数当为参数传入@对应的函数里
def sleep():
    import random
    import time
    print("睡眠中......")
    time.sleep(random.randint(1, 5))


sleep()
