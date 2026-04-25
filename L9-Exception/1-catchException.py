try:
    open('q.txt', 'r')
except:  # 捕获所有异常   except Exception这种写法等效
    print('ERROR!')

try:
    print(name)
    # 1/0
except NameError as e: # 捕获指定的异常
    print('name没有定义')
    print(e)

try:
    # 1/0
    1/1
except(NameError, ZeroDivisionError):
    print('出现了两者之一的异常')
else: # 没有异常我就执行
    print('No exception')
finally:
    print('有没有异常我都要执行')
