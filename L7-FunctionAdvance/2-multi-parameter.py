# 位置参数
def test(v1, v2, v3):
    print(v1, v2, v3)


test(1, 2, 3)
# 关键字传参
test(v2='hello', v1='rol', v3='het') # 可以不按固定顺序
test('hello', v3='rol', v2='het') # 可以和位置参数混用，位置参数在前，且匹配参数顺序
# 缺省参数/默认参数


def test2(v1, v2, v3='default'): # 默认参数必须写到最后
    print(v1, v2, v3)


test2('1', '2')
test2('1', '2', 'hey')
# 位置不定长参数


def test3(*args):# args是命名规范，args是元组类型
    print(args)


test3('1', '2', '3')
# 关键字不定长参数


def test4(**kwargs):# kwargs是规范，参数是键=值，会根据此组成字典
    print(kwargs)


test4(name='wenJun', age=21)
