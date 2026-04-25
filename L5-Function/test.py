"""
def 函数名(传入参数):
    函数体
    return 返回值
"""


def hey():
    print("helloWorld")


hey()


def add(x, y):
    print(f"{x}+{y}={x+y}")


add(1, 2)


def add2(x, y):
    return x+y


print(f"1+2={add2(1,2)}")
# 无返回值函数即返回None 在if中None等同false 注意N大写 None也可用于定义一些无初值变量


def example():
    """
    这是说明文档，三个引号后会自定生成
    :return:
    """
    return None


example()# 鼠标悬停会自动显示函数说明文档内容


def test():
    global num # 声明为全局变量，这样既可以在外部调用num，也可以通过函数修改已有全局变量的值
    num = 10


test()# 要调用才生效
print(num)



