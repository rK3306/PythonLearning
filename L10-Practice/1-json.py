# json本质上是一个带有特定格式的字符串 可以按照JSON指定的格式组织封装数据
# JSON是在各个编程语言流通的数据格式，负责不同语言的数据传递和交互
import json

data = [{'name': 'wen', 'age': 11}, {'name': 'wang', 'age': 12}] # json 1是列表嵌套字典
print(json.dumps(data))
print(type(json.dumps(data)))

d = {'name': 'zhou', 'age': 45} # json 2 是单纯的字典
print(json.dumps(d))
print(type(json.dumps(d)))

s = '[{"name": "wen", "age": 11}, {"name": "wang", "age": 12}]' # json字符串里面好像必须用双引号，外面用单引号
l = json.loads(s)
print(l)  # 将JSON字符串转换为列表
print(type(l))

s = '{"name": "zhou", "age": 45}' # python里面好像变量名可以重复
l = json.loads(s) # 将JSON字符串转换为字典
print(l)
print(type(l))