# 第三方库 pymysql 用来操作mysql数据库
from pymysql import Connection
con = Connection(
    host='localhost',
    port=3306,
    user='root',
    password='613209',
    autocommit='True' # 这样就会自动提交，不用额外添加commit
)
print(con.get_server_info())
# 执行非查询语言
cursor = con.cursor() # 拿到游标对象
con.select_db('test') # 选择数据库
# cursor.execute('create table test(id int);') # 执行SQL语句    分号可写可不写
# 获取查询语言的查询结果
con.select_db('spsc')
cursor.execute('select*from t_type')
result = cursor.fetchall()
print(result)
for x in result:
    print(x)
# 数据插入
cursor.execute('insert into t_type values("1111","1111")')
con.commit() # 确认更改 保护数据安全

cursor.execute('select*from t_type')
result = cursor.fetchall()
print(result)
for x in result:
    print(x)


