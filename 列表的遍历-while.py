'''
my_list = ["预习",'you',999,888]
index = 0
while index < len(my_list):
    element = my_list[index]
    print(f"列表的元素：{element}")
    index += 1
def list_for_func():
    my_list = [1,2,3,4]
    for element in my_list:
        print(f"{element}")
list_for_func()
'''
#while 要手动结束循环 index+1
your_list = [1,2,3,4,5,6,7,8,9,10]
you_list = []
index = 0
while index < len(your_list):
    element = your_list[index]
    if element % 2 == 0:
        you_list.append(element)
    index +=1
#for 循环
print(f"{you_list}")
my_list = [1,2,3,4,5,6,7,8,9,10]
me_list = []
for element in my_list:
    if element % 2 == 0:
        me_list.append(element)
print(f"{me_list}")