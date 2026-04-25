# 工厂模式
"""
演示设计模式之工厂模式
"""


class Person:
    pass


class Worker(Person):
    pass


class Student(Person):
    pass


class Teacher(Person):
    pass


class PersonFactory:
    def get_person(self, p_type):
        if p_type == 'w':
            return Worker # 加不加括号是有区别的
        elif p_type == 's':
            return Student()
        else:
            return Teacher()


pf = PersonFactory()
worker = pf.get_person('w')
worker2=pf.get_person('w')()
stu = pf.get_person('s')
teacher = pf.get_person('t')
print(worker, worker2, stu, teacher)
