'''
import my_model
my_model.test(2,3)

from my_model import test
test(1,2)


#同时使用调入函数 第一个会被覆盖 代码执行第二个
from my_model1 import test
from my_model2 import test
test(1,2)



from my_model1 import test
'''
#___all___变量
from 第一阶段.my_model1 import * #导入全部
test_a(1,2)
test_b(2,1)