if 10 > 2:# 这里有个冒号，而且不太需要括号
    print("yes")
    print("yes")# 4个空格缩进 python通过空格判断语句归属

if 10 < 2:
    print("")
else:# 主要冒号
    print("no")
if 10 == 1:
    print()
elif 10 == 10:# elif 等效于else if
    print("elif")
else:
    print("")
import random
print(random.randrange(1, 10))