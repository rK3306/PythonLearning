# 对于较长的JSON文件，可以导入在线JSON转化网址，能够快速明白JSON的大致结构和内容 eg:https://www.sojson.com/simple_json.html

import json
from pyecharts.charts import Line

# 加载数据
f_india = open('.\\折线图数据\\印度.txt', 'r', encoding="UTF-8")
india_data = f_india.read()
# 处理JSON开头非法字符
india_data = india_data.replace('jsonp_1629350745930_63180(', '')
# 处理JSON结尾非法字符
# india_data = india_data.replace(');', '') # 防止序列中有多个   );  字符串 所以不推荐用这种方法
india_data = india_data[:-2] # 序列切片截去最后两个字符
# json 转python字典
dict1 = json.loads(india_data)
# 获取字典里面的关键层级
trend = dict1['data'][0]['trend']

line = Line()

line.add_xaxis(trend['updateDate'][:365]) # 横坐标超过365天会出bug

for x in trend['list']:
    line.add_yaxis(x['name'], x['data'][:365]) # 图的横纵坐标接受的参数都是列表

line.render()
