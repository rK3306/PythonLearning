print(1)
"""
这是多行注释哦
"""
money=1
print(" I have", money, "yuan")
print(" I have", money, "yuan")
#crtl+d 快捷复制一行
print(type("hello"))
print(type(type("hello")))
#python变量无类型，数据有类型
print(int("12324"))
print(float("12324"))
print(int(1.999))
print(str(12.23))#类型转换
#标识符只能英文 中文 数字 下划线_  数字不可以开头
文俊="文俊"#不推荐
print(文俊)
print(9//2)#取整数，与取余对应
print(2**3)#求指数
name='wenjun'#字符串有三种定义，单引号 双引号 三引号
name2="""hello"""#不用变量接受就是注释
print(name,name2)
test='"'
test2="''"
test3="\"heh\"\""
print(test,test2,test3)
print('woshi'+"shuaige")#combine string
_1='he'
_2='%sllo'%_1#占位符%s 拼接，这种方法甚至可以拼接数字
print(_2)
_3='%s%s,world'%(_1,_2)
print(_3)
""" %s %d %f 都是占位符，分别代替不同的str int float类型
m.n控制占位精度 %5d %5.2f m控制宽度，n控制小数点精度（回四舍五入）
"""
公司="文氏集团"
年份=2027
股价=234.90
print(f"{公司}成立于{年份}年，现在股价是{股价}")#第二种格式化方法，f"{变量}"，不做精度控制
print("1*1=%d"%(1*1))
print(f"{type(公司)}")#两种格式化方法都还可以用于表达式
print("输入你的名字:")
print(input())
print(input("再输入你的名字"))#这两种方式等效
#input 输入默认都是字符串，需要使用请转换