#定义字典 dict类型 value 不能重复
my_dict1 = {"王力宏":98,"周杰伦":88,"林俊杰":89}
#定义空字典
my_dict2 = {}
my_dict3 = dict()
print(f"{my_dict1}, {type(my_dict1)}")
print(f"{my_dict2}, {type(my_dict2)}")
print(f"{my_dict3}, {type(my_dict3)}")
#通过key 找value 使用 []
socre = my_dict1["王力宏"]
print(f"王力宏的考试成绩是{socre}")
socre = my_dict1["周杰伦"]
print(f"周杰伦的考试成绩是{socre}")
# 嵌套使用
stu_socre_dict = {
    "王力宏":{
        "语文":88,
        "数学":98,
        "外语":90
    },
     "周杰伦":{
         "语文": 78,
         "数学": 68,
         "外语": 70

     },
    "林俊杰":{
        "语文": 68,
        "数学": 88,
        "外语": 58

    }

}
print(f"{stu_socre_dict}")
#查找具体的某个value
wang = stu_socre_dict["王力宏"]["语文"]
zhou = stu_socre_dict["周杰伦"]["数学"]
lin  = stu_socre_dict["林俊杰"]["外语"]
print(f"{wang} {zhou} {lin}")
#常见操作
my_dict1 = {"王力宏":98,"周杰伦":88,"林俊杰":89}
my_dict1["张学友"] = 69
print(f"{my_dict1}")
#更新元素
my_dict1["周杰伦"] = 99
my_dict1["古天乐"] = 100
print(f"{my_dict1}")
#删除元素
value = my_dict1.pop("周杰伦")
print(f"{my_dict1}")
#清空元素 claer
'''
my_dict1.clear()
print(f"{my_dict1}")
'''
#获取全部的key
keys = my_dict1.keys()
print(f"{keys}")
#遍历字典
#方式1：通过获取全部的key来完成遍历
for key in keys:
    print(f"字典的key是：{key}")
    print(f"字典的value是：{my_dict1[key]}")#取出value
#方式2：直接对字典进行for 循环，每一次循环都是直接得到key
for key in my_dict1:
    print(f"字典的key是{key}")
    print(f"字典的value是{my_dict1[key]}")
#len 统计元数量
num = len(my_dict1)
print(f"{num}")
#练习
staff_dict = {
    "王力宏":{
        "部门":"科技部",
        "工资":3000,
        "级别":1
           },
    "周杰伦":{
        "部门":"市场部",
        "工资":5000,
        "级别":2
},
    "林俊杰":
        {
            "部门": "市场部",
            "工资": 7000,
            "级别": 3
        },
    "张学友":
        {
            "部门": "科技部",
            "工资": 4000,
            "级别": 1

        },
    "刘德华":
        {
            "部门": "市场部",
            "工资": 4000,
            "级别": 2

        }
}
print(f"{staff_dict}")
#遍历的是 key
for key in staff_dict:
    if staff_dict[key]["级别"] == 1:
        staff_dict[key]["级别"] += 1
        staff_dict[key]["工资"] +=1000
print(f"{staff_dict}")