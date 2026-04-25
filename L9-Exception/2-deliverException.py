def fun1():
    print('begin1')
    1/0
    print('end1')


def fun2():
    print('begin2')
    fun1()
    print('end2')


def main():
    try:
        fun2()
    except Exception as e:
        print(e) # 异常具有传递性


main()

