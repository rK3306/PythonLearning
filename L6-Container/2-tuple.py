# 元组不可修改，可以理解为只读的list
tuple1 = ('hello', True, 18, 1.0234)
tuple2 = ()
print(tuple1)
print(tuple2)
tuple3 = ('hello',)# 单个元组元素必须加上单独的逗号
t4 = (tuple3, tuple1)
print(t4)
print(t4[0][0])

print(tuple1.index("hello"))
print(tuple1.count(True))
print(len(tuple1))

index = 0
while index < len(tuple1):
    print(f"{tuple1[index]} ", end='')
    index += 1
print()
for x in tuple1:
    print(f"{x} ", end='')
print()

t = (12, [9, 8])
print(t)
t[1][0] = 900# 元组不可修改，但元组中的列表的值可以修改
print(t)
