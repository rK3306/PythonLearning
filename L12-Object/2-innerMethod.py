# 介绍一些python内部的class内置方法，__init__也是其中一种
class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self): # 改变类对象返回的东西，不写的话会返回内存地址
        return f'return String : name - {self.name}'

    def __lt__(self, other): # 可以比较两个类对象True or False （理论上是比较 < , 实际上也可比较 > ）
        return self.name < other.name # 比较的条件

    def __le__(self, other): # 和 lt 逻辑一样，多了个等号
        return self.name <= other.name

    def __eq__(self, other): # 和上面逻辑一样，比较相等
        return self.name == other.name


stu = Student('wenJun')
print(stu)
print(str(stu))

print(Student('zhangSan') < Student('liSi'))