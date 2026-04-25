f = open('test2.txt', 'w', encoding='UTF-8') # w 模式会自动创建文件
f.write('helloWorld') # 放到缓冲区
f.flush() # 写到硬盘
f.close()

f = open('test2.txt', 'w', encoding='UTF-8')
f.write('new') # 写已存在的文件，会删除之前的全部内容写入新的内容
f.close() # close内置flush功能

f = open('test2.txt', 'a', encoding='UTF-8') # 模式变为a即为追加模式，在原有内容后追加新的内容
f.write('\nappend new thing')
f.close()
