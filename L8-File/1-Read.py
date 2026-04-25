# open(name,mode,encoding) 其中encoding的顺序不是第三位，不能用位置参数，用关键字直接指定
print(type(open('test.txt', 'r')))
f = open('test.txt', 'r')
print(f.read(5), end='') # 读取五个字节 换行符也是一个字节
print(f.read()) # 默认读取全部   但是注意多次调用read会在上次read的结尾继续调用

f.close() # 先关闭避免前面指针影响
f = open('test.txt', 'r') # 关闭后要重新命名
print(f.readlines()) # 读取全部行,返回列表类型容器

f.close() # 先关闭避免前面指针影响
f = open('test.txt', 'r') # 关闭后要重新命名
print(f.readline()) # 没有s 一次读取一行

f.close() # 先关闭避免前面指针影响
f = open('test.txt', 'r') # 关闭后要重新命名
for line in f: # for循环每一行读取
    print(line)
f.close() # close()另外的功能是不让python程序一直占用文件

with open('test.txt', 'r') as f: # with open在执行语句块后会自动close
    print('result:')
    print(f.read())
