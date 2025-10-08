#定义元组 tuple元组类型本体  元组不可修改 只有index 查找  count 数数 len() 长度
t1 = (1,"hello",True)
t2 = ()
t3 = tuple()
print(f"t1的类型是：{type(t1)},内容是：{t1}")
print(f"t2的类型是：{type(t2)},内容是：{t2}")
print(f"t3的类型是：{type(t3)},内容是：{t3}")
#定义 单个元组要在后面加逗号，要不然就不是元组了
t4 = ("hello",)
print(f"t4的类型是：{type(t4)},t4的内容是：{t4}")
#元组的嵌套
t5 = ((1,2,3),(4,5,6))
print(f"t5的类型是：{type(t5)}{t5}")
name = t5[1][2]
print(f"{name}")
#元组的操作，Index查找方法
t6 = ("heima",666,"gogle",666,888,666)
# index = t6.index("gogle")
#print(f"在元组t6中查找gogle的下标是：{index}")
num = t6.count(666)
print(f"{num}")
num_1 = len(t6)
print(f"元组t6中的元素一共有{num_1}个")
#while 元组的遍历
index = 0
while index < len(t6):
    print(f"1元组的元素有：{t6[index]}")
    index +=1
#for 元组的遍历
for element in t6 :
    print(f"2元组的元素有：{element}")
#修改元组内容 在元组中嵌套list 修改list中的元素可以修改
t7 = (1,2,["itheima","youyou",999])
print("t9的内容是：{t9}")
t7[2][0] = "sucess"
t7[2][1] = "船只"
print(f"t7的内容是：{t7}")
#元组题目
ti = ('周杰伦',11,['football','music'])
index = ti.index(11)#定义元组 tuple元组类型本体  元组不可修改 只有index 查找  count 数数 len() 长度
t1 = (1,"hello",True)
t2 = ()
t3 = tuple()
print(f"t1的类型是：{type(t1)},内容是：{t1}")
print(f"t2的类型是：{type(t2)},内容是：{t2}")
print(f"t3的类型是：{type(t3)},内容是：{t3}")
#定义 单个元组要在后面加逗号，要不然就不是元组了
t4 = ("hello",)
print(f"t4的类型是：{type(t4)},t4的内容是：{t4}")
#元组的嵌套
t5 = ((1,2,3),(4,5,6))
print(f"t5的类型是：{type(t5)}{t5}")
name = t5[1][2]
print(f"{name}")
#元组的操作，Index查找方法
t6 = ("heima",666,"gogle",666,888,666)
# index = t6.index("gogle")
#print(f"在元组t6中查找gogle的下标是：{index}")
num = t6.count(666)
print(f"{num}")
num_1 = len(t6)
print(f"元组t6中的元素一共有{num_1}个")
#while 元组的遍历
index = 0
while index < len(t6):
    print(f"1元组的元素有：{t6[index]}")
    index +=1
#for 元组的遍历
for element in t6 :
    print(f"2元组的元素有：{element}")
#修改元组内容 在元组中嵌套list 修改list中的元素可以修改
t7 = (1,2,["itheima","youyou",999])
print("t9的内容是：{t9}")
t7[2][0] = "sucess"
t7[2][1] = "船只"
print(f"t7的内容是：{t7}")
#元组题目
ti = ('周杰伦',11,['football','music'])
index = ti.index(11)
print(f"周杰伦的年龄的下标位置 {index}")
name = ti[0]
print(f"学生的姓名{name}")
ti[2][0] = "codding"
print (f"{ti}")

print(f"周杰伦的年龄的下标位置 {index}")
name = ti[0]
print(f"学生的姓名{name}")
ti[2][0] = "codding"
print (f"{ti}")

