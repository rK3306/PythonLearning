name = 'wenJun'
print(name[0]+name[1])# 字符串是字符的容器
print(name[-3]+name[-2]+name[-1])
# name[0]='a' #字符串不可修改
print(name.index('w'))
print(name.replace('wen', 'Wen'))# 不会改变原字符串，会得到新字符串

test = 'hello world I love you'
print(test.split(' '))# 按照空格分割，返回一个集合

str1 = '   he llo     '
print(str1.strip()) # 不传参数会去掉前后空格和换行符

str2 = 'aaabcdhello aheblb baa'
print(str2.strip('ab')) # 传递参数后去掉前后指定的字符及其子串

print(str2.count('ab'))

print(len(str2))

#可以用while for 循环遍历，与之前类似
