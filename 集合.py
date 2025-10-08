my_set = {"you","upip","io","you","upip","io","you","upip","io"}
my_set_empty = set()
print(f"{my_set},{type(my_set)}")
#集合不是序列，没有顺序 不支持下标索引 增加
my_set.add("python")
my_set.add("you")#去重 本来就有
print(f"{my_set}")
#移除 remove
my_set.remove("you")
print(f"{my_set}")
#pop 随机取出一个元素
element = my_set.pop()
print(f"{my_set}")
#清空集合
my_set.clear()
print(f"{my_set}")#空集合set()
#差集 不同的数字
set1 = {1,2,3}
set2 = {1,5,6}
set3 = set1.difference(set2)#1中和2不同的数字
print(f"{set3}")
#消除两个集合的差集  去除 1中 与 2中相同的
set1 = {1,2,3}
set2 = {1,5,6}
set1.difference_update(set2)
print(f"{set1}")
#合并 2个集合合并
set1 = {1,2,3}
set2 = {1,5,6}
set3 = set1.union(set2)
print(f"{set3}")
#统计集合数量 len
set1 ={12,1,2,3}#去重 相同的元素不会统计
num = len(set1)
#没有索引 所以不用while遍历 使用for进行遍历
my_list = ["you","upip","io","you","upip","io","you","upip","io"]
#定义一个空集合
my_set = set()
for element in my_list:
    my_set.add(element)#将list的元素 去重
print(f"{my_set}")