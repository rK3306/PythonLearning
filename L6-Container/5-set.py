# 集合不允许重复且内容顺序无法保证
noneSet=set()
print(noneSet)

set1 = {'hello', 1, 2, 3, 2, 2, 3, 1}
print(set1)

set1.add('world')
set1.add('hello')
print(set1)

set1.remove(3)
print(set1)

print(set1.pop())# 随机取出一个元素 ,取出后元素不存在于set中了
print(set1)

print(set1.clear())

s1 = {1, 2, 3}
s2 = {1, 5, 6}
print(s1.difference(s2))# 取出s1中有而s2中没有的，不改变s1 s2

s1.difference_update(s2)# 在s1中删除s1和s2的差集，不改变s2，消除后s1中有的s2都没有了
print(s1)
print(s2)

print(s1.union(s2)) # 合并

print(len({1, 1, 2, 2}))

# 不能用while遍历，可以用for遍历
for x in s1.union(s2):
    print(x,end='')