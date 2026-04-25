print(max([1,2,3,4,5]))
# print(min((1,2,3,'3','0'))) #类型不同即报错
print(min('0','1','2'))
#容器互转
print(type(list([1,2])))
print(type(tuple([1,2])))
print(type(str([1,2])))
print(type(set([1,2])))

# print(type(dict([1,2])))# 报错 只能字符串转其他容器，而且会丢失value值（除了str）

print(sorted((1,0,3))) # 所有容器通用排序方法 排序之后返回的是list
print(sorted((1,0,3),reverse=True)) # 反向排序
