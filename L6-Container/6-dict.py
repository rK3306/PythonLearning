# 字典 有点类似于map 的一一映射
dict1 = {'zhangsan': 99, 'wangwu': 60, 'wangwu': 61,'hello':'world'} # key : value  key不能重复，value可以 重复的后面会覆盖前面的
print(dict1)

print(dict1['wangwu'])

# key不能是字典，value可以为任意类型 即可以字典嵌套
dict2 = {'wj': {'grade1':100,'grade2':99}}
print(dict2)
print(dict2['wj']['grade1'])

dict3 = {}
dict3['hello'] = 'world'# key不存在即为新增元素
print(dict3)
dict3['hello'] = 'world!'# key存在即为更新元素
print(dict3)

print(dict3.pop('hello'))# delete 对应的key和value ，同时返回value
print(dict3)

print(dict2.clear())

print(dict1.keys()) # 拿到全部的key

for key in dict1.keys(): # 遍历方式1
    print(f"{dict1[key]} ",end='')

print()

for x in dict1: # 遍历方式2,更简便         不能用while遍历
    print(f"{dict1[x]} ", end='')
print()
print(len(dict1))

for x in dict1:
    print(str(x)+':'+str(dict1[x]))
