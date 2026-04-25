def test1(a, b):
    print(a+b)


# test(1, 2)
if __name__ == '__main__': # main是内嵌变量，在本代码运行时if为True，惠之星下面的代码，但是调用模块时不会，可以让代码仅做测试用
    test1(1, 2)


def test2(a, b):
    print(a*b)


__all__ = ['test1']  # 这样用*导入就只能导指定的函数了  这里面也必须是字符串
