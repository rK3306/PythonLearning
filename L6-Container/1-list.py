# 列表
list1 = ['he', 12, 23.23, True]# T大写
print(list1)
list2 = [list1, '13']# 嵌套
print(list2)
print(list2[0][0])# 下标索引
print(list1[-1])# 可以反向索引 ...,-5,-4,-3,-2,-1

print(list2.index('13'))# 元素不存在就会报错，另外不可以查找到嵌套列表的索引值
list1[1]=1200
print(list1)
list1.insert(0, "this is insert")# 插入下标和对应值
print(list1)
list1.append(False)# append只能插入到尾部
print(list1)
list1.extend(list1)# extend(其他数据容器)，将其他数据容器的内容取出，依次追加到列表尾部
print(list1)
# list1.extend(13) error,只能追加容器
del list1[0]# delete method 1
print(list1)
re = list1.pop(0)# delete method 2
print(list1)
print(re)# pop 方法还可以用变量接收删除值
list1.remove(1200) # 删除具体元素值,另外它不会删除全部重复值，只能删掉一个
print(list1)

list2.remove(list1)
print(list2)
list2.clear()# 清空
print(list2)

list3=['shuaige', 'shuaige', 'shuaige']
print(list3.count("shuaige"))# 统计某元素的具体个数
print(len(list3))# 列表元素的总共数量

index = 0
while index < len(list3):
    print(list3[index]+" ", end='')
    index += 1
print()
for x in list3:
    print(x + " ", end='')
