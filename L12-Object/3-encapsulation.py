# 封装
class Student:
    __grade = 100 # __ 开头即是私有变量

    def __hi(self): # __ 开头即为私有方法
        print('hi')

    def test(self):
        self.__hi() # 类的内部可以使用私有变量成员
        print(self.__grade) # 类的内部可以使用私有方法


stu = Student()
# print(__grade) # 类的外部无法使用私有变量
# stu.__hi() # 类的外部无法使用私有方法
stu.test()
