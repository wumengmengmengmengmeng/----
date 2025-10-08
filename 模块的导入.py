''' 使用import 导入time 使用sleep功能
import time
print("你好")
time.sleep(5)#睡眠5秒钟 通过点就可以使用内部的全部功能（内）
print("我好")
print()

#使用from 导入time的sleep功能（函数）
from time import sleep
print("你好")
sleep(5)
print("我好")

#使用 * 导入time的全部功能
from time import * #*表示的是全部的意思
print("你好")
sleep(5)
print("我好")

#使用as 给 特定功能 加上别名
import time as t
print("你好")
t.sleep(5)#使用time 直接写为t 不用写 time
print("我好")
'''
from time import sleep as sl
print("你好")
sl(5)
print("我好")