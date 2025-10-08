#字符串取值 不可修改的数据容器
my_str = "itheima and itcast"
value = my_str[2]
value2 = my_str[-16]
print(f"{value}")
print(f"{value2}")
#index 查找方法
vlue = my_str.index("and")
print(f"{vlue}")
#字符串的替换 得到一个新的字符串 有返回值
new_my_str= my_str.replace("it","chengxu")
print(f"替换后的新字符串为{new_my_str},原本为{my_str}")
#字符串的分割 split 得到哟个新的列表
her_str = "hello everyone"
her_str_list = her_str.split(" ")
print(f"将字符串{her_str}进行split分割后得到：{her_str_list},类型是：{type(her_str_list)}")
# strip 字符串的规整操作
my_str = "  itheima and itcast    "
new_my_str = my_str.strip()#不传入参数，去除前后空格
print(f"字符串{my_str}被strip后，结果为{new_my_str}")

his_str ="12 it is my lover 21"
new_his_str = his_str.strip("12")#去除字符串1 去除字符串2
print(f"字符串{his_str}使用后strip（12）后得到{new_his_str}")

#count 统计次数
count = his_str.count("12")
print(f"{count}")
num = len(his_str)
print(f"{num}")
#while for 遍历
ta_str = "itheima and itcast"
index = 0
while index < len(ta_str):
    element = ta_str[index]
    print(f"使用while进行遍历 {element}")
    index +=1
for element in ta_str:
    print(f"使用for 进行遍历{element}")
#练习
a_str = "itheima itcast boxuegu"
count = a_str.count("it")
print(f"字符串有{count}个 it")
new_a_str = a_str.replace(" ","l")
print(f"字符串，被替换空格后，结果为{new_a_str}")
h_a_str = new_a_str.split("l")
print(f"被分割后{h_a_str}")