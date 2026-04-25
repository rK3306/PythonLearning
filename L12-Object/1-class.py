class Student:
    name = None # 类的属性成为成员变量 (不用加逗号)
    age = None

    def hi(self): # 类的函数成为成员方法或方法，以后类中的函数都称为方法，类之外的函数才称为函数
        print(f'hi,i am {self.name}') # 成员方法要访问类中的成员变量，必须通过 self.xx 的形式 self表示类对象本身的意思 类中调用方法也必须括号中加self



stu = Student()
stu.hi() # self 在方法中必须作为参数存在，但在实际传参时可以当其不存在
stu.name = 'wenJun'
stu.hi()

# __init__()构造方法，在创建类对象时会自动执行，在创建类对象时如果有传入参数会将传入参数自动传递给__init__方法使用


class Teacher:
    # name = None

    def __init__(self, name):
        self.name = name # 上面name的定义也可以省略
        print(f"init方法会自动首先执行，name:{name}")


t = Teacher('wenJun')
print(t.name)
