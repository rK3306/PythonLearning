# 模块 module 是一个 python文件 ，以 .py 结尾
# [from 模块名] import [模块|类|变量|函数|*] [as 别名]
import time

print('begin')
time.sleep(1) # 除此之外还可以   time.xx   使用time中所有功能
print('end')

from time import sleep
print('begin')
sleep(1) # 只能用sleep这个功能
print('end')

from time import * # 和上面第一种功能一样，写法更简便
print('sleep')
sleep(1)

import time as t
print('sleep')
t.sleep(1)

from time import sleep as sl
print('sleep')
sl(1)

# import 2-deliverException # 导入模块必须符合命名规范
import myModule # 但是我们发现导入模块它会自动执行module中的所有代码，因此输出3
myModule.test1(5, 6)

from myModule import *
test1(1, 2)
# test2(1, 2) # 因此自定义了 __all__ 故报错



