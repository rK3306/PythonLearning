# 多态  同样的函数，传入不同的对象，得到不同的状态  多态常用在继承关系上
class Animal: # 含有抽象方法的类是抽象类  多态也经常和抽象类配合
    def speak(self): # 这是一个抽象方法：即方法体是空的pass    父类来确定有哪些方法，子类来实现它  抽象方法必须复写
        pass


class Dog(Animal):
    def speak(self):
        print('dog')


class Cat(Animal):
    def speak(self):
        print('cat')


def make_noise(data: Animal):
    data.speak()


make_noise(Dog())
make_noise(Cat())
