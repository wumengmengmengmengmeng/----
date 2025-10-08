# 1.列表中的元素不受限制 [元素1，元素2....]
name_list = ['itheima',888,True]
# 2.index 查找元素
index = name_list.index("itheima")#查找索引值
num1 = name_list[1]#取出第一个元素
print(f"itheima在列表中的下标索引值是：{index}")
# 3.将列表中的元素重新赋值
name_list[0] = "船只"
# 4.在指定的下标位置插入元素
name_list.insert(1,"best")
print(f"列表插入元素后，结果是，{name_list}")
# 5.追加元素 自动放在最后 append
name_list.append("勇者无敌")
print(f"列表在追加元素后，结果是{name_list}")
# 6.追加一批元素 extend
mylist_2 = [1,2,3]
name_list.extend(mylist_2)
print(f"再追加了一批元素之后，结果是：{name_list}")
# 7.删除指定下标索引的元素（两种方式）
#法一 del 列表[下标]
del name_list[2]
print(f"列表删除下标2的元素后结果是：{name_list}")
#法2 列表.pop(下标)
name_list.pop(1)
print(f"被pop取出后还剩{name_list}")
# 8.删除某元素在列表中的第一个匹配项 remove 内直接为列表中对应的数值
#从前到后 指定删除一个
your_list = ["天地","直达",999,888,'itheima',888,888]
your_list.remove("天地")
print(f"使用remove 删除后还剩{your_list}")
#9.清空列表
#your_list.clear()
print(f"使用clear后，{your_list}")
#10.统计表内某元素的数量 count
your_list = ["天地","直达",999,888,'itheima',888,888]
count = your_list.count(888)
print(f"列表中888的数量是：{count}")
#11.列表的查询功能 len 查找个数
count_1 = len(your_list)
print(f"列表中的元素数量总共有：{count_1}个")

print(type(name_list))
my_list = [[1,2,3],[4,5,6]]
print(my_list)
print(type(my_list))
print(name_list[0])
print(name_list[-1])
print(my_list[0])
print(my_list[1][1])#嵌套列表取数