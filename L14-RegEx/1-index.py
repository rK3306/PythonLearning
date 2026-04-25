text = '身高:178，体重：168，学号：123456，密码:9527'
# 要确定文本中是否包含数字123456，我们可以用in运算符，也可以使用index函数
# 但当问题变得复杂的时候，比如找出字符串中所有数字，用基本的字符串处理就不行了 So choose Regular Expression --> Regex

import re
print(re.findall(r'123456', text)) # 使用re的findall()方法找到所有符合模式的字符串，这里的模式就是123456，也就是说找到字符串中所有的123456
# 模式中会有一些特殊字符，所以用r表示这是一个raw字符串，让Python不要去转义里面的特殊字符

print(re.findall(r'\d', text)) # 某一类字符 这个表达式\d表示所有的数字

print(re.findall(r'\d+', text)) # 重复某一类字符 这个模式\d+在\d的后面增加了+号，表示数字可以出现1到多次
print(re.findall(r'5+', text))

