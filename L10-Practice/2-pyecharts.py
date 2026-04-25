# echarts 是百度的开元框架 pyecharts是对应的python版本 网址 ： pyecharts.org    gallery.pyecharts.org(画廊，可以按照里面的格式改)
# pip install pyecharts

# 折线图
from pyecharts.charts import Line
from pyecharts.options import TitleOpts, LegendOpts, ToolboxOpts, VisualMapOpts

line = Line() # 拿到折线图对象
line.add_xaxis(['China', 'American', 'France'])# add x axis data
line.add_yaxis('GDP', [100, 30, 50]) # add y axis data    front parameter is required! it's the name of y axis

# 全局配置项
line.set_global_opts(
    title_opts=TitleOpts(title="这是标题", pos_left="center", pos_bottom="1%"),
    legend_opts=LegendOpts(is_show=True), # 图形示例，默认开启
    toolbox_opts=ToolboxOpts(is_show=True), # 工具箱
    visualmap_opts=VisualMapOpts(is_show=True) # 视觉
    # 剩下的可以去官方网址使用文档详细看
)

line.render() # generate chart
