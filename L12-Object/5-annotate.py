# 类型注解  主要是方便第三方IDE工具进行提示和自己的注释查看
# 基础注解
var1: int = 101
v2: str = "101"
v3: bool = True
# 类注解


class Stu:
    name = None


s: Stu = Stu()
#容器注解
l: list = [1, 2]
t: tuple = (1, 2)
d: dict = {"num": 2}

l2: list = [1, 2]
t2: tuple = (1, 2)
d2: dict = {"num": 2}
#方法2 用注释来标记类型 #type:类型
test = 3 # type:int

# 一眼能看出的一般无需注释，无法直接看出变量类型的可以使用注释
# 另外注解只是IDE用来提示，不起决定性作用，只会变黄，不会变红，程序也不会出错


def add(x: int, y: int): # 函数（方法）的形参注解
    return x+y


def fun(data: list) -> list: # 对函数返回值注解
    return data


# Union类型注解
from typing import Union
# myList: list[int, str] = [1, 2, 'he']      # 要python3.8以上才支持 list[int]这种写法


def fun2(data: Union[int, str]) -> Union[int, str]:      # 表示数据类型可以是int或str
    return data
