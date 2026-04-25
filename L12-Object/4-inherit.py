# 继承
class People:
    name = None
    age = None

    def hi(self):
        print("hi")


class People2:
    name = None
    age = None

    def hi(self):
        print("hi")


class Student(People): # 单继承
    id = None

    def hello(self):
        print("hello,i'm student")


stu = Student()
print(stu.name)
stu.hi()
stu.hello()


class Test(People, People2): # 多继承
    pass # 表示不想再补充新功能了，为了语法不报错，pass本身也表示空
# 如果是继承同名的成员，括号越左边的优先级更高  方法同理


class Test2(Test):
    id = '1001'  # 复写父类属性 即直接覆盖

    def hello(self): # 复写父类方法
        print('hellohello!')


print(Test2().id)
print(Test2().hello())


class Father:
    name = 'father'

    def print(self):
        print('this is father')


class Son(Father):
    name = 'son'

    def print(self):
        print('this is son')

    def test(self):
        print(Father.name) # 调用父类同名属性 方法1
        Father.print(self) # 调用父类同名方法 括号里必须加上self 方法1
        
        print(super().name)# 调用父类同名属性 方法2  super() 和 super(Son, self) 貌似等效
        super().print()# 调用父类同名方法 方法2


Son().test()
