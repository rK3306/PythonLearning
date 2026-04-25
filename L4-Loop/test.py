i = 1
while i < 5: # 冒号注意
    print(i)
    i += 1 # no i++!

k = 1
j = 1
while k <= 9:
    while j <= k:
        print(f"{j}*{k}={j*k}\t", end='')# \t是tab制表符可以用于对齐 ， end=''可以让其不换行
        j += 1
    if k != 9:
        print()# 换行
    j = 1
    k += 1
print()

name = "wenJun"
for x in name:# 注意冒号 for没有循环条件，理论上无法无限循环
    print(x)

# range(num) 从0开始，到num结束的数字序列，不包括Num,range(num1,num2),range(num1,num2,step步长)
for x in range(5):
    print(f"{x}", end="")
print()
for x in range(2, 5):
    print(f"{x}", end="")
print()
for x in range(2, 11, 3):
    print(x, end="")
print()
for x in range(1):
    print()
print(x)# 理论上不允许访问到x，实际上可以，为了规范应在循环之前定义x

# continue break
