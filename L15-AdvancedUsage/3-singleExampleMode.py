# 设计模式之单例模式
# 单例模式就是对一个类，只获取其唯一的类实例对象，持续复用它   节省内存&节省创建变量的开销
class StrTools:
    pass


str_tool = StrTools()

s1 = str_tool
s2 = str_tool

print(id(s1))
print(id(s2))

"""
演示非单例模式的效果
"""

s1 = StrTools()
s2 = StrTools()
print(id(s1))
print(id(s2))
