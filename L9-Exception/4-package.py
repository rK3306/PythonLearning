# 物理上看包就是文件夹。逻辑上看包的本质还是模块
import test.module1
import test.module2
test.module1.test()
test.module2.test()

from test import module1
from test import module2
module1.test()
module2.test()

from test.module1 import test
from test.module2 import test
test() # 出现同名的后面的会覆盖前面的


# 第三方包安装 pip install 包名称
# pip install -i 网址 包名称       eg:pip install -i https://pypi.tuna.tsinghua.edu.cn/simple 镜像安装

